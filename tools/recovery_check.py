"""Contributor-only recovery drill in a disposable full-history checkout.

No publication, remote mutation or backup upload. Creates a temporary bundle and
restores it into a second temporary repository; removes both on completion.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], timeout=120)


def inventory(root):
    rows = []
    for entry in git(root, "ls-tree", "-r", "-z", "HEAD").split(b"\0"):
        if not entry:
            continue
        fields, name = entry.split(b"\t", 1)
        mode, kind, blob = fields.decode("ascii").split()
        path = name.decode("utf-8")
        if (kind != "blob" or mode not in ("100644", "100755")
                or not re.fullmatch(r"[A-Za-z0-9_. /-]+", path)
                or any(p in ("", ".", "..", ".git") for p in path.split("/"))):
            raise ValueError("unsupported tracked path or file mode")
        local = root / path
        if local.is_symlink() or not local.is_file() or not local.resolve().is_relative_to(root):
            raise ValueError("unsafe checkout path")
        raw = git(root, "cat-file", "blob", blob)
        if local.read_bytes() != raw:
            raise ValueError("checkout bytes differ from Git object")
        rows.append({"path": path, "mode": mode, "blob": blob,
                     "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
    return sorted(rows, key=lambda r: r["path"])


def main():
    if sys.platform != "linux":
        raise SystemExit("Run the byte-exact drill on Linux with checkout normalization disabled.")
    if git(ROOT, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise SystemExit("Full history required.")
    if git(ROOT, "status", "--porcelain", "--untracked-files=all"):
        raise SystemExit("Clean disposable checkout required.")
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    original = inventory(ROOT)
    with tempfile.TemporaryDirectory(prefix="uas-recovery-") as tmp:
        base = Path(tmp)
        bundle = base / "recovery.bundle"
        restored = base / "restored"
        # HEAD is a full reachable-history ref; never include unrelated refs.
        git(ROOT, "bundle", "create", str(bundle), "HEAD")
        git(ROOT, "bundle", "verify", str(bundle))
        subprocess.run(["git", "-c", "core.autocrlf=false", "clone",
                        "--no-checkout", str(bundle), str(restored)],
                       check=True, timeout=120)
        git(restored, "-c", "core.autocrlf=false", "checkout", "--detach", head)
        git(restored, "fsck", "--full")
        if git(restored, "rev-parse", "HEAD").decode().strip() != head:
            raise ValueError("commit mismatch")
        recovered = inventory(restored)
        if original != recovered:
            raise ValueError("restored inventory mismatch")
        if git(restored, "status", "--porcelain", "--untracked-files=all"):
            raise ValueError("restored checkout is dirty")
        for args in (("-m", "pip", "check"), ("-m", "tools.check_style"),
                     ("-m", "tools.uas", "validate"),
                     ("-m", "unittest", "discover", "-s", "tests/phase04", "-p", "test_*.py", "-v"),
                     ("-m", "tools.uas", "check-registry")):
            subprocess.run([sys.executable, *args], cwd=restored, check=True, timeout=180)
        for row in original:
            print("RECOVERY_FILE " + json.dumps(row, sort_keys=True))
        summary = {"commit": head, "tree": git(ROOT, "rev-parse", "HEAD^{tree}").decode().strip(),
                   "files": len(original), "bytes": sum(r["bytes"] for r in original),
                   "bundle_sha256": hashlib.sha256(bundle.read_bytes()).hexdigest(),
                   "inventory_sha256": hashlib.sha256(json.dumps(original, sort_keys=True,
                       separators=(",", ":")).encode()).hexdigest(),
                   "history_restored": True, "validation_passed": True}
        print("RECOVERY_SUMMARY " + json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
