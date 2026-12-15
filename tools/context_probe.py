"""Opt-in marker-only inspection of explicitly authorized project directories."""
from __future__ import annotations

import argparse
import json
import re
import stat
from pathlib import Path
from typing import TypedDict

from tools.uas import Invalid, Workspace, linked, relative

MAX_SCOPES = 8
MAX_DEPTH = 4
MARKERS = {
    "package.json": ("javascript-project", "manifest"),
    "package-lock.json": ("npm-lock-present", "lockfile"),
    "pnpm-lock.yaml": ("pnpm-lock-present", "lockfile"),
    "yarn.lock": ("yarn-lock-present", "lockfile"),
    "tsconfig.json": ("typescript-config", "configuration"),
    "composer.json": ("php-project", "manifest"),
    "composer.lock": ("composer-lock-present", "lockfile"),
    "pyproject.toml": ("python-project", "manifest"),
    "requirements.txt": ("python-requirements-present", "manifest"),
    "pubspec.yaml": ("dart-project", "manifest"),
    "pubspec.lock": ("dart-lock-present", "lockfile"),
    "AGENTS.md": ("instructions-present", "instructions"),
    ".gitignore": ("ignore-rules-present", "configuration"),
}
SAFE_SCOPE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")
DENIED = {"node_modules", "vendor", "build", "dist", "secrets", "credentials",
          "keys", "private", "env", "venv"}


class Marker(TypedDict):
    path: str
    kind: str
    status: str
    hint: str


class Scope(TypedDict):
    root: str
    markers: list[Marker]
    hints: list[str]
    git_marker: str
    unknowns: list[str]
    risk_flags: list[str]


class Snapshot(TypedDict):
    schema_version: str
    mode: str
    scopes: list[Scope]
    content_bytes_read: int
    commands_executed: int


def approved_scope(value: str) -> str:
    if value == ".":
        return value
    parts = relative(value).parts
    if (len(parts) > MAX_DEPTH or any(not SAFE_SCOPE.fullmatch(p)
                                     or p.casefold() in DENIED for p in parts)):
        raise ValueError("E_SCOPE")
    return value


def inspect_marker(directory: Path, name: str, git: bool = False) -> str:
    """Check metadata only; never open, enumerate or follow a marker."""
    try:
        entry = (directory / name).lstat()
    except FileNotFoundError:
        return "absent"
    except OSError:
        return "unavailable"
    if linked(entry):
        return "unsafe"
    if stat.S_ISREG(entry.st_mode) and entry.st_nlink == 1:
        return "present"
    if git and stat.S_ISDIR(entry.st_mode):
        return "present"
    return "unsafe"


def probe(root: Path, scopes: list[str]) -> Snapshot:
    if not scopes or len(scopes) > MAX_SCOPES:
        raise ValueError("E_SCOPE")
    checked = [approved_scope(s) for s in scopes]
    if len(set(s.casefold() for s in checked)) != len(checked):
        raise ValueError("E_SCOPE")
    ws = Workspace(root)
    result: list[Scope] = []
    for scope in sorted(checked):
        directory = ws.root if scope == "." else ws.path(scope)
        if not directory.is_dir():
            raise ValueError("E_SCOPE")
        evidence: list[Marker] = []
        hints = []
        flags = set()
        for name, (hint, kind) in sorted(MARKERS.items()):
            status = inspect_marker(directory, name)
            if status == "absent":
                continue
            rel = name if scope == "." else scope + "/" + name
            evidence.append({"path": rel, "kind": kind, "status": status,
                             "hint": hint if status == "present" else "unknown"})
            if status == "present":
                hints.append(hint)
            else:
                flags.add("marker-not-trusted")
        git_marker = inspect_marker(directory, ".git", git=True)
        if git_marker in ("unsafe", "unavailable"):
            flags.add("git-marker-not-trusted")
        if len(set(hints) & {"npm-lock-present", "pnpm-lock-present", "yarn-lock-present"}) > 1:
            flags.add("multiple-js-lockfiles")
        result.append({"root": scope, "markers": evidence, "hints": sorted(hints),
                       "git_marker": git_marker,
                       "unknowns": ["actual-frameworks", "versions", "commands",
                                    "git-state", "ignore-rules", "unlisted-project-roots"],
                       "risk_flags": sorted(flags)})
    return {"schema_version": "0.1.0", "mode": "marker-only",
            "scopes": result, "content_bytes_read": 0, "commands_executed": 0}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--scope", action="append", required=True)
    args = parser.parse_args(argv)
    try:
        result = probe(args.project, args.scope)
    except (Invalid, ValueError, OSError):
        print(json.dumps({"status": "blocked", "code": "E_SCOPE"}))
        return 1
    print(json.dumps(result, sort_keys=True, ensure_ascii=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
