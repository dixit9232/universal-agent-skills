"""Explicit wheel integrity and license evidence probe; separate from normal validation."""
import argparse
from email.parser import BytesParser
from email.policy import default
import hashlib
import json
from pathlib import Path, PurePosixPath
import platform
import re
import stat
import subprocess
import sys
import tempfile
from zipfile import ZipFile

from tools.dependency_advisory import fetch_json, normalize, read_pins

ROOT = Path(__file__).resolve().parents[1]
HEX = re.compile(r"[0-9a-f]{64}")
FILENAME = re.compile(r"[A-Za-z0-9_.+-]+\.whl")
MAX_WHEEL = 100 * 1024 * 1024
MAX_MEMBER = 2 * 1024 * 1024
MAX_TOTAL = 512 * 1024 * 1024


def digest(path):
    if path.stat().st_size > MAX_WHEEL:
        raise ValueError("wheel size exceeds budget")
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def safe_member(name):
    return (isinstance(name, str) and bool(name) and "\\" not in name
            and ":" not in name and not name.startswith("/")
            and all(p not in ("", ".", "..") for p in name.rstrip("/").split("/"))
            and all(ord(c) >= 32 for c in name))


def inspect_wheel(path, name, version, release):
    if not FILENAME.fullmatch(path.name):
        raise ValueError("invalid wheel filename")
    info = release["info"]
    if normalize(info["name"]) != name or info["version"] != version or info.get("yanked") is not False:
        raise ValueError("release identity or yanked status mismatch")
    matches = [r for r in release["urls"] if r.get("filename") == path.name]
    if len(matches) != 1:
        raise ValueError("missing or ambiguous index artifact")
    record = matches[0]
    expected = record.get("digests", {}).get("sha256")
    if (not isinstance(expected, str) or not HEX.fullmatch(expected)
            or record.get("packagetype") != "bdist_wheel" or record.get("yanked") is not False
            or record.get("size") != path.stat().st_size or digest(path) != expected):
        raise ValueError("artifact digest, size or type mismatch")
    with ZipFile(path) as archive:
        entries = archive.infolist()
        if len(entries) > 20000 or sum(e.file_size for e in entries) > MAX_TOTAL:
            raise ValueError("wheel archive exceeds budget")
        paths = {}
        folded = set()
        for entry in entries:
            key = entry.filename
            if (not safe_member(key) or key.casefold() in folded
                    or stat.S_ISLNK(entry.external_attr >> 16)):
                raise ValueError("unsafe or duplicate wheel member")
            folded.add(key.casefold())
            paths[key] = entry
        meta = [k for k in paths if re.fullmatch(r"[^/]+\.dist-info/METADATA", k)]
        if len(meta) != 1:
            raise ValueError("ambiguous wheel metadata")
        def read_member(key):
            entry = paths[key]
            if entry.is_dir() or entry.file_size > MAX_MEMBER:
                raise ValueError("invalid metadata member")
            return archive.read(entry)
        prefix = meta[0].rsplit("/", 1)[0] + "/"
        md = BytesParser(policy=default).parsebytes(read_member(meta[0]))
        if normalize(md.get("Name", "")) != name or md.get("Version") != version:
            raise ValueError("wheel metadata identity mismatch")
        declared = md.get_all("License-File", [])
        metadata_version = md.get("Metadata-Version", "")
        modern = tuple(map(int, metadata_version.split("."))) >= (2, 4)
        files = set()
        for relative in declared:
            if not safe_member(relative) or relative.endswith("/"):
                raise ValueError("unsafe declared license path")
            candidates = [prefix + "licenses/" + relative]
            if not modern:
                candidates.append(prefix + relative)
            present = [k for k in candidates if k in paths]
            if not present:
                raise ValueError("declared license file missing")
            files.update(present)
        for k, entry in paths.items():
            basename = PurePosixPath(k).name.lower()
            if not entry.is_dir() and (k.startswith(prefix + "licenses/") or
                    basename.startswith(("license", "licence", "copying", "notice", "copyright")) and
                    (k.startswith(prefix) or "/" not in k)):
                files.add(k)
        if len(files) > 128:
            raise ValueError("too many license files")
        licenses = []
        for k in sorted(files):
            content = read_member(k)
            if not content.strip():
                raise ValueError("empty license file")
            licenses.append({"path": k, "sha256": hashlib.sha256(content).hexdigest(),
                             "bytes": len(content)})
        legacy = md.get("License", "")
        return {"package": name, "version": version, "filename": path.name,
                "sha256": expected, "bytes": path.stat().st_size,
                "metadata_version": metadata_version,
                "license_expression": md.get("License-Expression"),
                "legacy_license_excerpt": legacy[:240],
                "legacy_license_sha256": hashlib.sha256(legacy.encode("utf-8")).hexdigest(),
                "license_classifiers": [x for x in md.get_all("Classifier", [])
                                        if x.startswith("License ::")],
                "license_files": licenses, "declared_license_files": declared}


def run():
    pins = read_pins((ROOT / "requirements.lock").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="uas-wheel-") as tmp:
        directory = Path(tmp)
        wheels = directory / "wheels"
        wheels.mkdir()
        lock = directory / "verified.lock"
        subprocess.run([sys.executable, "-m", "pip", "--isolated", "--disable-pip-version-check",
                        "download", "--no-cache-dir", "--no-deps", "--only-binary=:all:",
                        "--index-url", "https://pypi.org/simple", "--dest", str(wheels),
                        "-r", str(ROOT / "requirements.lock")], check=True)
        paths = sorted(wheels.iterdir())
        if len(paths) != len(pins) or any(not p.is_file() or p.is_symlink() for p in paths):
            raise ValueError("unexpected wheel inventory")
        rows = []
        for name, version in pins:
            matches = [p for p in paths if normalize(p.name.split("-")[0]) == name]
            if len(matches) != 1:
                raise ValueError("missing or ambiguous downloaded wheel")
            data = fetch_json(f"https://pypi.org/pypi/{name}/{version}/json")
            row = inspect_wheel(matches[0], name, version, data)
            rows.append(row)
            print("WHEEL_ROW " + json.dumps(row, sort_keys=True), flush=True)
        lock.write_text("".join(f'{r["package"]}=={r["version"]} --hash=sha256:{r["sha256"]}\n'
                                for r in rows), encoding="utf-8")
        env = directory / "venv"
        subprocess.run([sys.executable, "-m", "venv", str(env)], check=True)
        python = env / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
        subprocess.run([str(python), "-m", "pip", "--isolated", "--disable-pip-version-check",
                        "install", "--no-index", "--no-deps", "--only-binary=:all:",
                        "--require-hashes", "--find-links", str(wheels), "-r", str(lock)], check=True)
        subprocess.run([str(python), "-m", "pip", "--disable-pip-version-check", "check"], check=True)
        subprocess.run([str(python), "-m", "tools.uas", "check-registry"], cwd=ROOT, check=True)
        print("WHEEL_SUMMARY " + json.dumps({"platform": platform.system(),
              "machine": platform.machine(), "python": platform.python_version(),
              "wheels": len(rows), "hash_checked_install": True,
              "license_file_coverage": sum(bool(r["license_files"]) for r in rows)},
              sort_keys=True), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--qualify", action="store_true", required=True)
    parser.parse_args()
    try:
        run()
    except Exception:
        print("WHEEL_QUALIFICATION_FAILED: inspect preceding bounded CI output", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
