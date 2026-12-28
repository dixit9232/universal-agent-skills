"""Deterministic candidate packaging for the 12-skill qualification scope.

Candidate packages are not releases. They include only the agent-facing
projection plus LICENSE, NOTICE and a candidate notice. Release packaging stays
blocked while the approved scope is empty. No network or publishing action is
performed.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import sys
import tarfile
import tempfile

from tools.installer import (
    InstallError,
    _expand_skills,
    _load_source,
    _projection,
    _read_source_file,
    _sha,
)
from tools.uas import Invalid, linked, relative, valid_id

SCHEMA = "0.1.0"
PACKAGE_FORMAT = "uas-candidate-tar-gz"
PACKAGE_KIND = "QUALIFICATION CANDIDATE - NOT A RELEASE"
SCOPE_REL = "docs/public-release-scope.json"
REGISTRY_REL = "registry/registry.json"
FILE_LIMIT = 2 * 1024 * 1024
ARCHIVE_LIMIT = 16 * 1024 * 1024
TOTAL_LIMIT = 32 * 1024 * 1024
HEX = set("0123456789abcdef")
FIXED_TOP = ("LICENSE", "NOTICE", "CANDIDATE-NOTICE.txt")
EXCLUDED = [
    "skill.yaml",
    "tests/",
    "evaluation fixtures and cases.json",
    "controller and review records",
    "installer state and runtime tooling",
]
NOTICE_TEMPLATE = """UNIVERSAL AGENT SKILLS - QUALIFICATION CANDIDATE - NOT A RELEASE

Package: universal-agent-skills-{version}-candidate
Target version: {target_version}
Package kind: {package_kind}

This archive is a local packaging qualification candidate. It is not an
approved release. All {count} included skills are draft skills. The release
decision is NO-GO, the approved public scope is empty and publication is not
authorized. Do not publish, redistribute or claim public support from it.

It contains only agent-facing guidance: SKILL.md and references/ for each
candidate skill, plus LICENSE, NOTICE and this notice. It excludes skill
metadata, tests, evaluation fixtures, rubrics, controller records and tools.
See PACKAGE-MANIFEST.json for hashes, scope, dependency order and limits.
"""


class PackageError(Exception):
    def __init__(self, code, message):
        self.code = code
        self.message = message
        super().__init__(code)


def _error(code, message):
    raise PackageError(code, message)


def _from_installer(function, *args):
    try:
        return function(*args)
    except InstallError as exc:
        _error(exc.code, exc.message)


def _json_bytes(data):
    return (json.dumps(data, ensure_ascii=True, sort_keys=True, indent=2) + "\n").encode("utf-8")


def _load(source):
    return _from_installer(_load_source, source)


def _read_scope(ws):
    try:
        raw = _read_source_file(ws, SCOPE_REL)
    except InstallError as exc:
        _error("E_SCOPE", "Cannot read public release scope: " + exc.message)
    try:
        scope = json.loads(raw.decode("utf-8"))
    except (UnicodeError, ValueError):
        _error("E_SCOPE", "Public release scope is not valid JSON")
    if not isinstance(scope, dict) or scope.get("schema_version") != SCHEMA:
        _error("E_SCOPE", "Unsupported public release scope record")
    candidate = scope.get("candidate_scope")
    approved = scope.get("approved_release_skill_ids")
    if not isinstance(candidate, dict) or not isinstance(candidate.get("skill_ids"), list):
        _error("E_SCOPE", "Candidate scope skill list is missing")
    if not isinstance(approved, list):
        _error("E_SCOPE", "Approved release skill list is missing")
    for label, values in (("candidate", candidate["skill_ids"]), ("approved", approved)):
        if any(not valid_id(value) for value in values) or len(set(values)) != len(values):
            _error("E_SCOPE", "Invalid or duplicate " + label + " skill ID")
    return scope, raw


def _draft_check(registry, skill_ids, include_drafts):
    drafts = sorted(skill_id for skill_id in skill_ids
                    if registry[skill_id]["maturity"] != "validated")
    if drafts and not include_drafts:
        _error("E_RELEASE", "Draft skills require explicit --include-drafts: " + ", ".join(drafts))
    return drafts


def _manifest(scope, scope_raw, registry, order, files, source_state):
    skill_rows = []
    for skill_id in sorted(order):
        row = registry[skill_id]
        conditional = [{"id": item["id"], "when": item["when"]}
                       for item in sorted(row["conditional_dependencies"], key=lambda item: item["id"])]
        skill_rows.append({
            "id": skill_id,
            "version": row["version"],
            "maturity": row["maturity"],
            "required_dependencies": sorted(row["required_dependencies"]),
            "conditional_dependencies": conditional,
        })
    candidate_ids = sorted(scope["candidate_scope"]["skill_ids"])
    return {
        "schema_version": SCHEMA,
        "package_format": PACKAGE_FORMAT,
        "package_kind": PACKAGE_KIND,
        "package_name": "universal-agent-skills-" + str(scope["current_version"]) + "-candidate",
        "release_ready": False,
        "published": False,
        "signed": False,
        "version": scope["current_version"],
        "target_version": scope["target_version"],
        "scope": {
            "source": SCOPE_REL,
            "status": scope.get("status"),
            "decision": scope.get("decision"),
            "publication_authorized": scope.get("publication_authorized"),
            "candidate_skill_ids": candidate_ids,
            "approved_release_skill_ids": sorted(scope["approved_release_skill_ids"]),
            "scope_sha256": _sha(scope_raw),
        },
        "skills": skill_rows,
        "dependency_order": list(order),
        "required_dependency_edges": sum(len(row["required_dependencies"]) for row in skill_rows),
        "conditional_dependency_edges": sum(len(row["conditional_dependencies"]) for row in skill_rows),
        "files": [
            {"path": path, "bytes": len(data), "sha256": _sha(data)}
            for path, data in sorted(files.items())
        ],
        "excluded": list(EXCLUDED),
        "limits": [
            "All 12 candidate skills are draft; 0/12 are independently reviewed and 0 have release acceptance.",
            "Required dependency closure is not independently validated (0/7); behavior and target evidence is incomplete.",
            "Rights and notices, supply chain provenance, exact-candidate CI and native discovery are not cleared.",
            "Candidate only. Not a release, not for publication and not a public support claim.",
        ],
        "source": {"registry_sha256": source_state["registry_sha256"]},
        "publication": "NONE",
    }


def _prepare_candidate(source, include_drafts):
    ws, registry = _load(source)
    scope, scope_raw = _read_scope(ws)
    candidate_ids = sorted(scope["candidate_scope"]["skill_ids"])
    if candidate_ids != sorted(registry):
        _error("E_SCOPE", "Candidate scope must match the canonical registry exactly")
    drafts = _draft_check(registry, candidate_ids, include_drafts)
    order = _from_installer(_expand_skills, registry, candidate_ids, True)
    files = {}
    for skill_id in order:
        projection = _from_installer(_projection, ws, skill_id)
        for rel, data in projection.items():
            files["skills/" + rel] = data
    for name in ("LICENSE", "NOTICE"):
        try:
            files[name] = _read_source_file(ws, name)
        except InstallError as exc:
            _error("E_RESOURCE", "Missing package policy file " + name + ": " + exc.message)
    notice = NOTICE_TEMPLATE.format(
        version=scope["current_version"],
        target_version=scope["target_version"],
        package_kind=PACKAGE_KIND,
        count=len(candidate_ids),
    )
    files["CANDIDATE-NOTICE.txt"] = notice.encode("utf-8")
    try:
        registry_raw = _read_source_file(ws, REGISTRY_REL)
    except InstallError as exc:
        _error("E_SOURCE", "Cannot hash registry: " + exc.message)
    source_state = {"registry_sha256": _sha(registry_raw)}
    manifest = _manifest(scope, scope_raw, registry, order, files, source_state)
    manifest_bytes = _json_bytes(manifest)
    covered = dict(files)
    covered["PACKAGE-MANIFEST.json"] = manifest_bytes
    sums = "".join(f"{_sha(data)}  {path}\n" for path, data in sorted(covered.items()))
    entries = dict(covered)
    entries["SHA256SUMS"] = sums.encode("utf-8")
    return entries, manifest, drafts


def _check_output_parent(output):
    parent = output.parent
    try:
        st = parent.lstat()
    except OSError:
        _error("E_PATH", "Output directory does not exist")
    if linked(st) or not stat.S_ISDIR(st.st_mode):
        _error("E_PATH", "Output directory must be a real directory")
    if parent.resolve() != parent.absolute():
        _error("E_PATH", "Output directory resolves through a link")
    if output.exists() or output.is_symlink():
        _error("E_CONFLICT", "Output already exists; candidate packages never overwrite")


def _write_archive(output, entries):
    output = Path(output).absolute()
    _check_output_parent(output)
    try:
        buffer = io.BytesIO()
        with gzip.GzipFile(filename="", mode="wb", fileobj=buffer, mtime=0, compresslevel=9) as gz:
            with tarfile.open(fileobj=gz, mode="w", format=tarfile.USTAR_FORMAT) as tar:
                for name in sorted(entries):
                    data = entries[name]
                    if len(name.encode("utf-8")) > 100:
                        _error("E_PATH", "Archive path exceeds deterministic USTAR limit")
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    info.mtime = 0
                    info.mode = 0o644
                    info.uid = 0
                    info.gid = 0
                    info.uname = ""
                    info.gname = ""
                    tar.addfile(info, io.BytesIO(data))
        payload = buffer.getvalue()
        fd, temporary = tempfile.mkstemp(prefix=".uas-package-", dir=output.parent)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            os.chmod(temporary, 0o644)
            if output.exists() or output.is_symlink():
                _error("E_CONFLICT", "Output already exists; candidate packages never overwrite")
            os.replace(temporary, output)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
    except PackageError:
        raise
    except (OSError, tarfile.TarError, ValueError) as exc:
        _error("E_IO", "Cannot write candidate archive")


def build_candidate(source, output, include_drafts=False):
    entries, manifest, drafts = _prepare_candidate(source, include_drafts)
    output = Path(output).absolute()
    _write_archive(output, entries)
    archive_bytes = output.read_bytes()
    report = {
        "command": "build-candidate",
        "output": str(output),
        "archive_sha256": hashlib.sha256(archive_bytes).hexdigest(),
        "archive_bytes": len(archive_bytes),
        "package_kind": PACKAGE_KIND,
        "release_ready": False,
        "skill_ids": [row["id"] for row in manifest["skills"]],
        "draft_skills": drafts,
        "file_count": len(entries),
        "payload_count": len(manifest["files"]),
    }
    report["lines"] = [
        f"CANDIDATE: {len(report['skill_ids'])} candidate skills; NOT A RELEASE; all listed draft status is preserved",
        "PASS: candidate package built: " + str(output),
        "archive sha256: " + report["archive_sha256"],
    ]
    return report


def build_release(source, output):
    ws, registry = _load(source)
    scope, _ = _read_scope(ws)
    approved = sorted(scope["approved_release_skill_ids"])
    if not approved:
        _error("E_RELEASE", "Approved release scope is empty; release packaging is blocked")
    if scope.get("decision") != "GO":
        _error("E_RELEASE", "Release decision is not GO; release packaging is blocked")
    non_validated = sorted(skill_id for skill_id in approved
                           if skill_id not in registry or registry[skill_id]["maturity"] != "validated")
    if non_validated:
        _error("E_RELEASE", "Release contains non-validated skills: " + ", ".join(non_validated))
    closure = scope.get("gates", {}).get("dependency_closure")
    if not isinstance(closure, dict) or closure.get("validated") != closure.get("required"):
        _error("E_RELEASE", "Required dependency closure is not validated")
    _error("E_RELEASE", "Release packaging is not implemented in candidate tooling")


def _archive_bytes(archive):
    path = Path(archive).absolute()
    try:
        st = path.lstat()
    except OSError:
        _error("E_PATH", "Archive is missing")
    if linked(st) or not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
        _error("E_PATH", "Archive must be a single-link regular file")
    if st.st_size > ARCHIVE_LIMIT:
        _error("E_LIMIT", "Archive exceeds size limit")
    try:
        return path.read_bytes()
    except OSError:
        _error("E_IO", "Cannot read archive")


def _parse_sums(text, entries):
    lines = text.splitlines()
    if not lines:
        _error("E_SCHEMA", "SHA256SUMS is empty")
    parsed, paths = {}, []
    for line in lines:
        if len(line) < 67 or line[64:66] != "  ":
            _error("E_SCHEMA", "Malformed SHA256SUMS line")
        digest, name = line[:64], line[66:]
        if len(digest) != 64 or set(digest) - HEX:
            _error("E_SCHEMA", "Invalid SHA-256 in SHA256SUMS")
        try:
            if name != str(relative(name)):
                _error("E_PATH", "Unsafe path in SHA256SUMS")
        except Invalid:
            _error("E_PATH", "Unsafe path in SHA256SUMS")
        if name in parsed:
            _error("E_SCHEMA", "Duplicate path in SHA256SUMS")
        parsed[name] = digest
        paths.append(name)
    if paths != sorted(paths):
        _error("E_SCHEMA", "SHA256SUMS entries are not sorted")
    expected = set(entries) - {"SHA256SUMS"}
    if set(parsed) != expected:
        _error("E_SCHEMA", "SHA256SUMS coverage differs from archive contents")
    for name, digest in parsed.items():
        if _sha(entries[name]) != digest:
            _error("E_SCHEMA", "Archive checksum mismatch: " + name)


def _manifest_check(manifest, entries):
    if not isinstance(manifest, dict) or manifest.get("schema_version") != SCHEMA:
        _error("E_SCHEMA", "Unsupported package manifest schema")
    if manifest.get("package_format") != PACKAGE_FORMAT:
        _error("E_SCHEMA", "Unsupported package format")
    if manifest.get("package_kind") != PACKAGE_KIND:
        _error("E_SCHEMA", "Package is not a qualification candidate")
    if manifest.get("release_ready") is not False or manifest.get("published") is not False:
        _error("E_RELEASE", "Candidate manifest must not claim release or publication")
    if manifest.get("signed") is not False:
        _error("E_SCHEMA", "Candidate archive signature state is inconsistent")
    skills = manifest.get("skills")
    if not isinstance(skills, list) or not skills:
        _error("E_SCHEMA", "Package skill list is missing")
    skill_ids, by_id = [], {}
    for row in skills:
        if (not isinstance(row, dict) or not valid_id(row.get("id")) or not isinstance(row.get("version"), str)
                or not isinstance(row.get("maturity"), str) or not row["maturity"]
                or not isinstance(row.get("required_dependencies"), list)
                or not isinstance(row.get("conditional_dependencies"), list)):
            _error("E_SCHEMA", "Invalid package skill record")
        skill_ids.append(row["id"])
        by_id[row["id"]] = row
    if skill_ids != sorted(skill_ids) or len(set(skill_ids)) != len(skill_ids):
        _error("E_SCHEMA", "Package skill records are not sorted and unique")
    scope = manifest.get("scope")
    if not isinstance(scope, dict) or not isinstance(scope.get("candidate_skill_ids"), list):
        _error("E_SCHEMA", "Package scope record is missing")
    if sorted(scope["candidate_skill_ids"]) != skill_ids:
        _error("E_SCOPE", "Package skills differ from candidate scope")
    order = manifest.get("dependency_order")
    if not isinstance(order, list) or sorted(order) != skill_ids or len(set(order)) != len(order):
        _error("E_SCHEMA", "Invalid package dependency order")
    positions = {skill_id: index for index, skill_id in enumerate(order)}
    for skill_id, row in by_id.items():
        deps = row["required_dependencies"]
        if any(not isinstance(dep, str) or dep not in by_id for dep in deps):
            _error("E_DEPENDENCY", "Package dependency closure is incomplete")
        if any(positions[dep] >= positions[skill_id] for dep in deps):
            _error("E_DEPENDENCY", "Package dependency order is invalid")
    rows = manifest.get("files")
    if not isinstance(rows, list) or not rows:
        _error("E_SCHEMA", "Package file manifest is missing")
    if any(not isinstance(row, dict) or not isinstance(row.get("path"), str) for row in rows):
        _error("E_SCHEMA", "Invalid package file manifest row")
    paths = [row["path"] for row in rows]
    if paths != sorted(paths) or len(set(paths)) != len(paths):
        _error("E_SCHEMA", "Package file manifest is not sorted and unique")
    payload_paths = set(entries) - {"PACKAGE-MANIFEST.json", "SHA256SUMS"}
    if set(paths) != payload_paths:
        _error("E_SCHEMA", "Package file manifest differs from archive files")
    for row in rows:
        data = entries[row["path"]]
        if row.get("bytes") != len(data) or row.get("sha256") != _sha(data):
            _error("E_SCHEMA", "Package file manifest hash mismatch: " + row["path"])
    if not {"LICENSE", "NOTICE", "CANDIDATE-NOTICE.txt"}.issubset(payload_paths):
        _error("E_SCHEMA", "Package policy or candidate notice is missing")
    for path in payload_paths:
        if path in FIXED_TOP:
            continue
        parts = path.split("/")
        if (len(parts) >= 3 and parts[0] == "skills" and parts[1] in by_id
                and ((parts[2] == "SKILL.md" and len(parts) == 3)
                     or (parts[2] == "references" and len(parts) >= 4))):
            continue
        _error("E_PATH", "Unexpected file in candidate package: " + path)
    for skill_id in skill_ids:
        if "skills/" + skill_id + "/SKILL.md" not in payload_paths:
            _error("E_SCHEMA", "Candidate skill has no SKILL.md: " + skill_id)
    if not isinstance(manifest.get("excluded"), list) or not manifest["excluded"]:
        _error("E_SCHEMA", "Candidate package must record excluded content")
    if not isinstance(manifest.get("limits"), list) or not manifest["limits"]:
        _error("E_SCHEMA", "Candidate package must record limits")


def _read_verified(archive):
    raw = _archive_bytes(archive)
    entries, names, seen_case = {}, [], set()
    total = 0
    try:
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tar:
            for info in tar.getmembers():
                if not info.isreg() or info.issym() or info.islnk() or info.isdir():
                    _error("E_PATH", "Archive contains a non-regular entry")
                name = info.name
                try:
                    if name != str(relative(name)):
                        _error("E_PATH", "Unsafe archive path")
                except Invalid:
                    _error("E_PATH", "Unsafe archive path")
                if name in entries:
                    _error("E_SCHEMA", "Duplicate archive path: " + name)
                if name.casefold() in seen_case:
                    _error("E_SCHEMA", "Case-insensitive archive collision: " + name)
                seen_case.add(name.casefold())
                if (info.mtime != 0 or info.uid != 0 or info.gid != 0
                        or info.uname != "" or info.gname != "" or info.mode != 0o644):
                    _error("E_SCHEMA", "Archive metadata is not deterministic")
                if info.size < 0 or info.size > FILE_LIMIT:
                    _error("E_LIMIT", "Archive entry exceeds size limit")
                stream = tar.extractfile(info)
                if stream is None:
                    _error("E_SCHEMA", "Cannot read archive entry: " + name)
                data = stream.read(FILE_LIMIT + 1)
                if len(data) != info.size:
                    _error("E_SCHEMA", "Archive entry size mismatch: " + name)
                total += len(data)
                if total > TOTAL_LIMIT:
                    _error("E_LIMIT", "Archive exceeds total size limit")
                entries[name] = data
                names.append(name)
    except PackageError:
        raise
    except (tarfile.TarError, OSError, EOFError, ValueError):
        _error("E_SCHEMA", "Malformed or unsupported archive")
    if not entries:
        _error("E_SCHEMA", "Archive is empty")
    if names != sorted(names):
        _error("E_SCHEMA", "Archive entries are not sorted")
    if "PACKAGE-MANIFEST.json" not in entries or "SHA256SUMS" not in entries:
        _error("E_SCHEMA", "Package manifest or checksums are missing")
    try:
        sums_text = entries["SHA256SUMS"].decode("utf-8")
    except UnicodeError:
        _error("E_SCHEMA", "SHA256SUMS is not UTF-8")
    _parse_sums(sums_text, entries)
    try:
        manifest = json.loads(entries["PACKAGE-MANIFEST.json"].decode("utf-8"))
    except (UnicodeError, ValueError):
        _error("E_SCHEMA", "Package manifest is not valid JSON")
    _manifest_check(manifest, entries)
    return raw, entries, manifest


def _extract_entries(entries, destination):
    destination = Path(destination).absolute()
    created_dirs, created_files, created_root = [], [], False
    if destination.exists() or destination.is_symlink():
        st = destination.lstat()
        if linked(st) or not stat.S_ISDIR(st.st_mode):
            _error("E_PATH", "Extraction destination is unsafe")
        try:
            if any(destination.iterdir()):
                _error("E_CONFLICT", "Extraction destination must be empty")
        except OSError:
            _error("E_IO", "Cannot inspect extraction destination")
    else:
        parent = destination.parent
        if not parent.is_dir() or parent.resolve() != parent.absolute():
            _error("E_PATH", "Extraction parent directory is unsafe")
        try:
            destination.mkdir()
            created_root = True
        except OSError:
            _error("E_IO", "Cannot create extraction directory")
    try:
        for name in sorted(entries):
            parts = relative(name).parts
            current = destination
            for part in parts[:-1]:
                current = current / part
                if current.exists() or current.is_symlink():
                    st = current.lstat()
                    if linked(st) or not stat.S_ISDIR(st.st_mode):
                        _error("E_PATH", "Unsafe extraction path")
                else:
                    current.mkdir()
                    created_dirs.append(current)
            target = current / parts[-1]
            if target.exists() or target.is_symlink():
                _error("E_CONFLICT", "Extraction target already exists")
            with open(target, "xb") as stream:
                stream.write(entries[name])
            os.chmod(target, 0o644)
            created_files.append(target)
    except PackageError:
        for path in reversed(created_files):
            try:
                path.unlink()
            except OSError:
                pass
        for path in reversed(created_dirs):
            try:
                path.rmdir()
            except OSError:
                pass
        if created_root:
            try:
                destination.rmdir()
            except OSError:
                pass
        raise
    except (OSError, Invalid):
        _error("E_IO", "Cannot extract candidate package")


def verify_archive(archive, extract_to=None):
    raw, entries, manifest = _read_verified(archive)
    if extract_to is None:
        with tempfile.TemporaryDirectory(prefix="uas-package-verify-") as temporary:
            _extract_entries(entries, Path(temporary) / "extracted")
    else:
        _extract_entries(entries, Path(extract_to))
    skill_ids = [row["id"] for row in manifest["skills"]]
    return {
        "command": "verify",
        "archive": str(Path(archive).absolute()),
        "archive_sha256": hashlib.sha256(raw).hexdigest(),
        "archive_bytes": len(raw),
        "verified": True,
        "package_kind": manifest["package_kind"],
        "release_ready": False,
        "skill_ids": skill_ids,
        "files_verified": len(entries),
        "payload_files": len(manifest["files"]),
        "extracted": str(Path(extract_to).absolute()) if extract_to is not None else "TEMPORARY CLEAN EXTRACTION PASS",
        "lines": [
            f"PASS: candidate package verified: {len(entries)} files, {len(skill_ids)} skills",
            "CANDIDATE: NOT A RELEASE; release_ready=false",
        ],
    }


def _build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    candidate = sub.add_parser("build-candidate", help="Build deterministic 12-skill candidate archive")
    candidate.add_argument("--source", default=".")
    candidate.add_argument("--output", required=True)
    candidate.add_argument("--include-drafts", action="store_true")
    release = sub.add_parser("build-release", help="Guarded release packaging; blocked now")
    release.add_argument("--source", default=".")
    release.add_argument("--output", required=True)
    verify = sub.add_parser("verify", help="Verify and clean-extract a candidate archive")
    verify.add_argument("--archive", required=True)
    verify.add_argument("--extract", default=None)
    return parser


def main(argv=None):
    raw = list(sys.argv[1:]) if argv is None else list(argv)
    parser = _build_parser()
    try:
        args = parser.parse_args(raw)
        if args.command == "build-candidate":
            report = build_candidate(args.source, args.output, args.include_drafts)
        elif args.command == "build-release":
            report = build_release(args.source, args.output)
        else:
            report = verify_archive(args.archive, args.extract)
        for line in report["lines"]:
            print(line)
        return 0
    except PackageError as exc:
        print(f"{exc.code}: {exc.message}", file=sys.stderr)
        return 1
    except Exception:
        print("E_INTERNAL: packaging operation failed", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
