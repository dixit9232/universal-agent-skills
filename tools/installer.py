"""Local multi-agent skill installer with per-file ownership and safe rollback.

Preview implementation. It copies only the agent-facing projection of validated
canonical skills. Draft skills require an explicit flag. No network access,
package publishing, host configuration edit or automatic skill activation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import tempfile

from tools.uas import Invalid, Workspace, build, linked, relative, valid_id

ROOT = Path(__file__).resolve().parents[1]
AGENTS_FILE = ROOT / "installer/agents.json"
SCHEMA = "0.1.0"
STATE_REL = ".uas/install-state.json"
FILE_LIMIT = 2 * 1024 * 1024
STATE_LIMIT = 4 * 1024 * 1024
HEX = set("0123456789abcdef")


class InstallError(Exception):
    def __init__(self, code, message):
        self.code = code
        self.message = message
        super().__init__(code)


def _error(code, message):
    raise InstallError(code, message)


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _valid_hash(value):
    return isinstance(value, str) and len(value) == 64 and set(value) <= HEX


def load_agents(config_path=None):
    path = Path(config_path) if config_path else AGENTS_FILE
    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
    except (OSError, ValueError):
        _error("E_INTERNAL", "Cannot read agent adapter configuration")
    if not isinstance(data, dict) or data.get("schema_version") != SCHEMA:
        _error("E_SCHEMA", "Unsupported agent adapter schema")
    rows = data.get("agents")
    if not isinstance(rows, list) or not rows:
        _error("E_SCHEMA", "Agent adapter list is missing")
    agents, names = {}, set()
    allowed_docs = {"documented", "partial", "legacy", "unverified", "upstream-mapped"}
    for row in rows:
        if not isinstance(row, dict):
            _error("E_SCHEMA", "Invalid agent adapter record")
        aid = row.get("id")
        aliases = row.get("aliases")
        if (not valid_id(aid) or aid in names or not isinstance(row.get("display_name"), str)
                or not row["display_name"].strip() or not isinstance(aliases, list)
                or any(not valid_id(a) for a in aliases)
                or row.get("documentation") not in allowed_docs
                or not isinstance(row.get("notes"), str)
                or not isinstance(row.get("sources"), list)
                or any(not isinstance(s, str) for s in row["sources"])):
            _error("E_SCHEMA", "Invalid agent adapter fields")
        roots = []
        for key in ("project_root", "global_root"):
            try:
                root = str(relative(row.get(key)))
            except Invalid:
                _error("E_SCHEMA", "Unsafe agent install root")
            if root.startswith(".uas") or root == ".uas":
                _error("E_SCHEMA", "Agent root conflicts with installer state")
            roots.append(root)
        for alias in [aid] + aliases:
            if alias in names:
                _error("E_SCHEMA", "Duplicate agent id or alias")
            names.add(alias)
        agents[aid] = dict(row)
        agents[aid]["project_root"], agents[aid]["global_root"] = roots
    return agents


def resolve_agents(requested, agents):
    raw = "universal" if requested is None else requested
    values = [part.strip() for part in str(raw).split(",") if part.strip()]
    if not values:
        _error("E_AGENT", "No agent selected")
    alias = {}
    for aid, row in agents.items():
        alias[aid] = aid
        for name in row["aliases"]:
            alias[name] = aid
    result = []
    for value in values:
        if value == "all":
            for aid in agents:
                if aid not in result:
                    result.append(aid)
            continue
        aid = alias.get(value)
        if aid is None:
            _error("E_AGENT", "Unknown agent: " + value)
        if aid not in result:
            result.append(aid)
    return result


def _hash_file(path):
    try:
        st = path.lstat()
        if linked(st) or not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
            _error("E_PATH", "Target path is not a safe regular file")
        if st.st_size > FILE_LIMIT:
            _error("E_LIMIT", "Target file exceeds size limit")
        return _sha(path.read_bytes())
    except FileNotFoundError:
        return None
    except OSError:
        _error("E_IO", "Cannot read target file")


def _read_target(path):
    try:
        st = path.lstat()
        if linked(st) or not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
            _error("E_PATH", "Target path is not a safe regular file")
        if st.st_size > FILE_LIMIT:
            _error("E_LIMIT", "Target file exceeds size limit")
        return path.read_bytes()
    except FileNotFoundError:
        return None
    except OSError:
        _error("E_IO", "Cannot read target file")


def _check_base(base):
    path = Path(base).absolute()
    try:
        st = path.lstat()
    except OSError:
        _error("E_PATH", "Install base directory is missing")
    if linked(st) or not stat.S_ISDIR(st.st_mode):
        _error("E_PATH", "Install base must be a real directory")
    if path.resolve() != path:
        _error("E_PATH", "Install base resolves through a link")
    return path


def _full(base, rel):
    return base.joinpath(*relative(rel).parts)


def _check_existing_chain(base, rel):
    """Check every existing component; reject links and non-directory ancestors."""
    parts = relative(rel).parts
    current = base
    for index, part in enumerate(parts):
        current = current / part
        try:
            st = current.lstat()
        except FileNotFoundError:
            return _full(base, rel), False
        except OSError:
            _error("E_IO", "Cannot inspect target path")
        if linked(st):
            _error("E_PATH", "Link or reparse point in target path")
        if index < len(parts) - 1 and not stat.S_ISDIR(st.st_mode):
            _error("E_PATH", "Target ancestor is not a directory")
    return current, True


def _check_target_file(base, rel):
    path, exists = _check_existing_chain(base, rel)
    if not exists:
        return path, False
    try:
        st = path.lstat()
    except OSError:
        _error("E_IO", "Cannot inspect target file")
    if linked(st) or not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
        _error("E_CONFLICT", "Target path is not a safe regular file")
    return path, True


def _scan_skill_tree(base, root_rel, skill_id):
    skill_rel = root_rel + "/" + skill_id
    path, exists = _check_existing_chain(base, skill_rel)
    if not exists:
        return {}
    st = path.lstat()
    if linked(st):
        _error("E_PATH", "Link or reparse point in target skill path")
    if not stat.S_ISDIR(st.st_mode):
        _error("E_CONFLICT", "Target skill path is not a directory")
    files = {}
    count = 0

    def walk(directory, prefix):
        nonlocal count
        try:
            entries = sorted(os.scandir(directory), key=lambda e: e.name)
        except OSError:
            _error("E_IO", "Cannot inspect target skill directory")
        for entry in entries:
            count += 1
            if count > 10_000:
                _error("E_LIMIT", "Target skill file count exceeds limit")
            child = Path(entry.path)
            try:
                child_st = child.lstat()
            except OSError:
                _error("E_IO", "Cannot inspect target skill entry")
            if linked(child_st):
                _error("E_PATH", "Link or reparse point in target skill tree")
            if stat.S_ISDIR(child_st.st_mode):
                walk(child, prefix + "/" + entry.name)
            elif stat.S_ISREG(child_st.st_mode):
                if child_st.st_nlink != 1:
                    _error("E_PATH", "Hard-linked file in target skill tree")
                rel = PurePosixPath(skill_id) / prefix.strip("/") / entry.name
                files[str(rel)] = child
            else:
                _error("E_PATH", "Unsupported entry in target skill tree")

    walk(path, "")
    return files


def _state_file(base):
    return _full(base, STATE_REL)


def _validate_state(state):
    if (not isinstance(state, dict) or state.get("schema_version") != SCHEMA
            or state.get("library") != "universal-agent-skills"
            or not isinstance(state.get("roots"), dict)):
        _error("E_STATE", "Install state has an unsupported shape")
    for root_rel, root in state["roots"].items():
        try:
            root_rel = str(relative(root_rel))
        except Invalid:
            _error("E_STATE", "Unsafe root in install state")
        if (not isinstance(root, dict) or not isinstance(root.get("agents"), list)
                or not root["agents"] or any(not valid_id(a) for a in root["agents"])
                or len(root["agents"]) != len(set(root["agents"]))
                or not isinstance(root.get("skills"), dict)):
            _error("E_STATE", "Invalid root record in install state")
        for skill_id, record in root["skills"].items():
            if (not valid_id(skill_id) or not isinstance(record, dict)
                    or not isinstance(record.get("version"), str)
                    or record.get("maturity") not in ("draft", "reviewed", "validated", "deprecated")
                    or not isinstance(record.get("files"), dict) or not record["files"]):
                _error("E_STATE", "Invalid skill record in install state")
            for file_rel, digest in record["files"].items():
                try:
                    rel = relative(file_rel)
                except Invalid:
                    _error("E_STATE", "Unsafe file path in install state")
                if rel.parts[0] != skill_id or not _valid_hash(digest):
                    _error("E_STATE", "Invalid file ownership record")
    return state


def _load_state(base):
    path = _state_file(base)
    target, exists = _check_target_file(base, STATE_REL)
    if not exists:
        return {"schema_version": SCHEMA, "library": "universal-agent-skills", "roots": {}}
    data = _read_target(target)
    if data is None:
        return {"schema_version": SCHEMA, "library": "universal-agent-skills", "roots": {}}
    if len(data) > STATE_LIMIT:
        _error("E_LIMIT", "Install state exceeds size limit")
    try:
        state = json.loads(data.decode("utf-8"))
    except (UnicodeError, ValueError):
        _error("E_STATE", "Install state is not valid JSON")
    return _validate_state(state)


def _dump_state(state):
    return (json.dumps(state, ensure_ascii=True, sort_keys=True, indent=2) + "\n").encode("utf-8")


def _read_source_file(ws, rel):
    try:
        path = ws.path(rel)
        before = path.lstat()
        if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1:
            _error("E_PATH", "Source is not a single-link regular file")
        if before.st_size > FILE_LIMIT:
            _error("E_LIMIT", "Source file exceeds size limit")
        flags = (os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
                 | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0))
        fd = os.open(path, flags)
        with os.fdopen(fd, "rb") as stream:
            opened = os.fstat(stream.fileno())
            if not stat.S_ISREG(opened.st_mode) or opened.st_nlink != 1 or not os.path.samestat(before, opened):
                _error("E_PATH", "Source file changed during open")
            data = stream.read(FILE_LIMIT + 1)
            after = os.fstat(stream.fileno())
        current = ws.path(rel).lstat()
        if (len(data) > FILE_LIMIT or not os.path.samestat(after, current)
                or opened.st_mtime_ns != after.st_mtime_ns or opened.st_size != after.st_size):
            _error("E_LIMIT", "Source file changed or exceeds size limit")
        return data
    except Invalid:
        _error("E_PATH", "Source path is unsafe")
    except OSError:
        _error("E_IO", "Cannot read source file")


def _load_source(source):
    source = Path(source).absolute()
    try:
        ws = Workspace(source)
    except Invalid:
        _error("E_SOURCE", "Source root is unsafe")
    _, registry, issues = build(str(source))
    if any(issue.severity == "error" for issue in issues):
        _error("E_SOURCE", "Canonical source validation failed")
    return ws, {row["id"]: row for row in registry["skills"]}


def _projection(ws, skill_id):
    base = "skills/" + skill_id
    files = {}
    for rel, is_dir in ws.inventory(base):
        if is_dir:
            continue
        inside = rel[len(base) + 1:]
        if inside != "SKILL.md" and not inside.startswith("references/"):
            continue
        out = str(PurePosixPath(skill_id) / inside)
        files[out] = _read_source_file(ws, rel)
    if str(PurePosixPath(skill_id) / "SKILL.md") not in files:
        _error("E_RESOURCE", "Skill has no SKILL.md")
    return files


def _clean_skill_args(values):
    if not values:
        return ["all"]
    result = []
    for value in values:
        for part in value.split(","):
            part = part.strip()
            if part and part not in result:
                result.append(part)
    return result or ["all"]


def _expand_skills(registry, requested, include_dependencies):
    if "all" in requested:
        selected = set(registry)
    else:
        unknown = sorted(set(requested) - set(registry))
        if unknown:
            _error("E_ID", "Unknown skill: " + ", ".join(unknown))
        selected = set(requested)
    if not include_dependencies:
        return sorted(selected)
    ordered, visiting, done = [], set(), set()

    def visit(skill_id):
        if skill_id in done:
            return
        if skill_id in visiting:
            _error("E_CYCLE", "Dependency cycle in selected skills")
        visiting.add(skill_id)
        for dep in sorted(registry[skill_id]["required_dependencies"]):
            if dep not in registry:
                _error("E_DEPENDENCY", "Missing required dependency: " + dep)
            visit(dep)
        visiting.remove(skill_id)
        done.add(skill_id)
        ordered.append(skill_id)

    for skill_id in sorted(selected):
        visit(skill_id)
    return ordered


def _check_maturity(rows, allow_drafts):
    drafts = [skill_id for skill_id, row in rows.items() if row["maturity"] != "validated"]
    if drafts and not allow_drafts:
        _error("E_RELEASE", "Draft skills require explicit --include-drafts: " + ", ".join(sorted(drafts)))
    return sorted(drafts)


class _Transaction:
    def __init__(self):
        self.undo = []
        self.created_dirs = []

    def ensure_dir(self, path):
        missing, current = [], path
        while not current.exists():
            missing.append(current)
            if current.parent == current:
                break
            current = current.parent
        if not current.is_dir() or linked(current.lstat()):
            _error("E_PATH", "Target directory path is unsafe")
        for directory in reversed(missing):
            if directory.exists() or directory.is_symlink():
                st = directory.lstat()
                if linked(st) or not stat.S_ISDIR(st.st_mode):
                    _error("E_PATH", "Target directory path is unsafe")
                continue
            os.mkdir(directory)
            self.created_dirs.append(directory)

    def write(self, path, data, expected_old):
        current = path.lstat() if path.exists() else None
        if current is not None:
            old = _read_target(path)
            if old is None or _sha(old) != expected_old:
                _error("E_CONFLICT", "Target changed during operation")
            if linked(current) or not stat.S_ISREG(current.st_mode) or current.st_nlink != 1:
                _error("E_PATH", "Target file is unsafe")
            self.undo.append(("restore", path, old))
        else:
            if expected_old is not None:
                _error("E_CONFLICT", "Target changed during operation")
            self.undo.append(("unlink", path, None))
        self.ensure_dir(path.parent)
        fd, temp = tempfile.mkstemp(prefix=".uas-", dir=path.parent)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            os.chmod(temp, 0o644)
            os.replace(temp, path)
        finally:
            if os.path.exists(temp):
                os.unlink(temp)

    def remove(self, path, expected_old):
        if not path.exists():
            return
        st = path.lstat()
        if linked(st) or not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
            _error("E_PATH", "Target file is unsafe")
        old = _read_target(path)
        if old is None or _sha(old) != expected_old:
            _error("E_CONFLICT", "Target changed during operation")
        self.undo.append(("restore", path, old))
        path.unlink()

    def rollback(self):
        for action, path, old in reversed(self.undo):
            try:
                if action == "restore":
                    fd, temp = tempfile.mkstemp(prefix=".uas-", dir=path.parent)
                    try:
                        with os.fdopen(fd, "wb") as stream:
                            stream.write(old)
                            stream.flush()
                            os.fsync(stream.fileno())
                        os.chmod(temp, 0o644)
                        os.replace(temp, path)
                    finally:
                        if os.path.exists(temp):
                            os.unlink(temp)
                else:
                    if path.exists() and not linked(path.lstat()):
                        path.unlink()
            except OSError:
                pass
        for directory in reversed(self.created_dirs):
            try:
                directory.rmdir()
            except OSError:
                pass


def _apply_writes(transaction, base, root_rel, writes, removes):
    for file_rel, expected_old in removes:
        transaction.remove(_full(base, root_rel + "/" + file_rel), expected_old)
    for file_rel, (data, expected_old) in sorted(writes.items()):
        transaction.write(_full(base, root_rel + "/" + file_rel), data, expected_old)


def _prune_inside(base, start, stop):
    current = start
    while current != stop and current.is_dir() and not any(current.iterdir()):
        try:
            current.rmdir()
        except OSError:
            break
        current = current.parent


def _prepare_write_plan(base, root_rel, old_root, agents_to_add, skill_ids,
                        projections, registry, force):
    old_skills = old_root["skills"] if old_root else {}
    new_skills = {key: {"version": value["version"], "maturity": value["maturity"],
                        "files": dict(value["files"])} for key, value in old_skills.items()}
    writes, removes, unchanged = {}, [], []
    old_agents = old_root["agents"] if old_root else []
    for skill_id in skill_ids:
        new_files = projections[skill_id]
        old_record = old_skills.get(skill_id)
        old_files = old_record["files"] if old_record else {}
        existing_tree = _scan_skill_tree(base, root_rel, skill_id)
        extra = sorted(set(existing_tree) - set(old_files) - set(new_files))
        if extra:
            _error("E_CONFLICT", "Unowned files exist in target skill: " + skill_id)
        for file_rel in sorted(set(old_files) - set(new_files)):
            target, exists = _check_target_file(base, root_rel + "/" + file_rel)
            if not exists:
                continue
            actual = _hash_file(target)
            if actual != old_files[file_rel] and not force:
                _error("E_CONFLICT", "Installed file was modified: " + root_rel + "/" + file_rel)
            removes.append((file_rel, actual))
        state_files = {}
        for file_rel, data in sorted(new_files.items()):
            digest = _sha(data)
            state_files[file_rel] = digest
            target, exists = _check_target_file(base, root_rel + "/" + file_rel)
            if exists:
                actual = _hash_file(target)
                if actual == digest:
                    unchanged.append(root_rel + "/" + file_rel)
                    continue
                old_digest = old_files.get(file_rel)
                if old_digest is None:
                    if not force:
                        _error("E_CONFLICT", "Target file exists and is not managed: " + root_rel + "/" + file_rel)
                elif actual != old_digest and not force:
                    _error("E_CONFLICT", "Installed file was modified: " + root_rel + "/" + file_rel)
                writes[file_rel] = (data, actual)
            else:
                writes[file_rel] = (data, None)
        row = registry[skill_id]
        new_skills[skill_id] = {"version": row["version"], "maturity": row["maturity"],
                                "files": state_files}
    return {
        "root": root_rel,
        "old_root": old_root,
        "agents": sorted(set(old_agents) | set(agents_to_add)),
        "skills": new_skills,
        "writes": writes,
        "removes": removes,
        "unchanged": unchanged,
    }


def _root_groups(agent_ids, agents, global_scope):
    groups = {}
    for aid in agent_ids:
        row = agents[aid]
        root = row["global_root"] if global_scope else row["project_root"]
        groups.setdefault(root, []).append(aid)
    return groups


def _report(command, dry_run, targets, drafts, state_changed, state_rel, base):
    lines = []
    if dry_run:
        lines.append("DRY RUN: no files changed")
    for target in targets:
        lines.append("root " + target["root"] + " <- " + ", ".join(target["agents"]))
        for skill_id in target.get("skills", []):
            row = target.get("selected", {}).get(skill_id)
            suffix = f" {row['version']} ({row['maturity']})" if row else ""
            lines.append("skill " + skill_id + suffix)
        for file_rel, _ in target.get("removes", []):
            lines.append("- " + target["root"] + "/" + file_rel)
        for file_rel in sorted(target.get("writes", {})):
            lines.append("+ " + target["root"] + "/" + file_rel)
        if target.get("shared_noop"):
            lines.append("= shared root kept for other agents")
    if drafts:
        lines.append("DRAFT: selected skills are not independently reviewed or release-approved")
    return {
        "command": command,
        "dry_run": dry_run,
        "roots": [{"root": t["root"], "agents": t["agents"],
                   "skills": t.get("skills", []),
                   "written": sorted(t["root"] + "/" + f for f in t.get("writes", {})),
                   "removed": sorted(t["root"] + "/" + f for f, _ in t.get("removes", [])),
                   "unchanged": sorted(t.get("unchanged", [])),
                   } for t in targets],
        "draft_skills": drafts,
        "state": state_rel if state_changed else None,
        "lines": lines,
    }


def install(source, base, agent="universal", skills=None, global_scope=False,
            include_drafts=False, include_dependencies=True, dry_run=False, force=False):
    ws, registry = _load_source(source)
    agents = load_agents()
    agent_ids = resolve_agents(agent, agents)
    selected_args = _clean_skill_args(skills)
    ordered = _expand_skills(registry, selected_args, include_dependencies)
    selected_rows = {sid: registry[sid] for sid in ordered}
    drafts = _check_maturity(selected_rows, include_drafts)
    projections = {sid: _projection(ws, sid) for sid in ordered}
    base_path = _check_base(base)
    state = _load_state(base_path)
    groups = _root_groups(agent_ids, agents, global_scope)
    targets = []
    writes_total, removes_total = 0, 0
    plans = []
    for root_rel, group_agents in groups.items():
        old_root = state["roots"].get(root_rel)
        plan = _prepare_write_plan(base_path, root_rel, old_root, group_agents,
                                   ordered, projections, registry, force)
        plan["selected"] = {sid: registry[sid] for sid in ordered}
        plans.append((root_rel, plan))
        writes_total += len(plan["writes"])
        removes_total += len(plan["removes"])
        targets.append({"root": root_rel, "agents": plan["agents"], "skills": ordered,
                        "selected": plan["selected"], "writes": plan["writes"],
                        "removes": plan["removes"], "unchanged": plan["unchanged"]})
    new_state = {"schema_version": SCHEMA, "library": "universal-agent-skills",
                 "roots": {key: dict(value) for key, value in state["roots"].items()}}
    for root_rel, plan in plans:
        new_state["roots"][root_rel] = {"agents": plan["agents"], "skills": plan["skills"]}
    state_changed = new_state != state
    report = _report("install", dry_run, targets, drafts, state_changed, STATE_REL, base_path)
    if dry_run:
        return report
    transaction = _Transaction()
    try:
        for root_rel, plan in plans:
            _apply_writes(transaction, base_path, root_rel, plan["writes"], plan["removes"])
        if state_changed:
            state_path = _state_file(base_path)
            old_bytes = _read_target(state_path) if state_path.exists() else None
            old_hash = _sha(old_bytes) if old_bytes is not None else None
            transaction.write(state_path, _dump_state(new_state), old_hash)
    except Exception:
        transaction.rollback()
        raise
    for root_rel, plan in plans:
        for file_rel, _ in plan["removes"]:
            _prune_inside(base_path, _full(base_path, root_rel + "/" + file_rel).parent,
                          _full(base_path, root_rel))
    report["lines"].append(
        f"PASS: install complete; roots={len(plans)} skills={len(ordered)} "
        f"written={writes_total} removed={removes_total}")
    return report


def update(source, base, agent="universal", skills=None, global_scope=False,
           include_drafts=False, include_dependencies=True, dry_run=False, force=False):
    ws, registry = _load_source(source)
    agents = load_agents()
    agent_ids = resolve_agents(agent, agents)
    base_path = _check_base(base)
    state = _load_state(base_path)
    if not state["roots"]:
        _error("E_STATE", "No managed installation found")
    selected_args = _clean_skill_args(skills)
    groups = _root_groups(agent_ids, agents, global_scope)
    plans, targets, all_drafts = [], [], set()
    for root_rel, group_agents in groups.items():
        old_root = state["roots"].get(root_rel)
        if old_root is None or not set(group_agents) <= set(old_root["agents"]):
            _error("E_STATE", "No managed installation for agent at " + root_rel)
        installed = set(old_root["skills"])
        if "all" in selected_args:
            requested = sorted(installed)
        else:
            requested = sorted(set(selected_args))
            missing = sorted(set(requested) - installed)
            if missing:
                _error("E_STATE", "Skill is not installed for this root: " + ", ".join(missing))
        if include_dependencies:
            ordered = _expand_skills(registry, requested, True)
        else:
            ordered = sorted(sid for sid in requested)
        missing_source = sorted(set(ordered) - set(registry))
        if missing_source:
            _error("E_SOURCE", "Installed skill missing from source: " + ", ".join(missing_source))
        selected_rows = {sid: registry[sid] for sid in ordered}
        drafts = _check_maturity(selected_rows, include_drafts)
        projections = {sid: _projection(ws, sid) for sid in ordered}
        plan = _prepare_write_plan(base_path, root_rel, old_root, [], ordered,
                                   projections, registry, force)
        plan["selected"] = selected_rows
        plans.append((root_rel, plan))
        all_drafts.update(drafts)
        targets.append({"root": root_rel, "agents": plan["agents"], "skills": ordered,
                        "selected": selected_rows, "writes": plan["writes"],
                        "removes": plan["removes"], "unchanged": plan["unchanged"]})
    new_state = {"schema_version": SCHEMA, "library": "universal-agent-skills",
                 "roots": {key: dict(value) for key, value in state["roots"].items()}}
    for root_rel, plan in plans:
        new_state["roots"][root_rel] = {"agents": plan["agents"], "skills": plan["skills"]}
    state_changed = new_state != state
    report = _report("update", dry_run, targets, sorted(all_drafts), state_changed,
                     STATE_REL, base_path)
    if dry_run:
        return report
    if not any(plan["writes"] or plan["removes"] for _, plan in plans) and not state_changed:
        report["lines"].append("PASS: update complete; already up to date")
        return report
    transaction = _Transaction()
    try:
        for root_rel, plan in plans:
            _apply_writes(transaction, base_path, root_rel, plan["writes"], plan["removes"])
        if state_changed:
            state_path = _state_file(base_path)
            old_bytes = _read_target(state_path) if state_path.exists() else None
            old_hash = _sha(old_bytes) if old_bytes is not None else None
            transaction.write(state_path, _dump_state(new_state), old_hash)
    except Exception:
        transaction.rollback()
        raise
    for root_rel, plan in plans:
        for file_rel, _ in plan["removes"]:
            _prune_inside(base_path, _full(base_path, root_rel + "/" + file_rel).parent,
                          _full(base_path, root_rel))
    written = sum(len(plan["writes"]) for _, plan in plans)
    removed = sum(len(plan["removes"]) for _, plan in plans)
    report["lines"].append(
        f"PASS: update complete; roots={len(plans)} written={written} removed={removed}")
    return report


def uninstall(base, agent="universal", skills=None, global_scope=False,
              dry_run=False, force=False):
    agents = load_agents()
    agent_ids = resolve_agents(agent, agents)
    base_path = _check_base(base)
    state = _load_state(base_path)
    if not state["roots"]:
        _error("E_STATE", "No managed installation found")
    selected_args = _clean_skill_args(skills)
    groups = _root_groups(agent_ids, agents, global_scope)
    plans, targets = [], []
    found = False
    for root_rel, group_agents in groups.items():
        root = state["roots"].get(root_rel)
        if root is None:
            continue
        requested_here = [aid for aid in group_agents if aid in root["agents"]]
        if not requested_here:
            continue
        found = True
        all_skills = set(root["skills"])
        if "all" in selected_args:
            remove_skills = sorted(all_skills)
        else:
            if "all" in agent_ids:
                remove_skills = sorted(set(selected_args) & all_skills)
            else:
                missing = sorted(set(selected_args) - all_skills)
                if missing:
                    _error("E_STATE", "Skill is not installed for this root: " + ", ".join(missing))
                remove_skills = sorted(set(selected_args) & all_skills)
        if not remove_skills:
            continue
        other_agents = sorted(set(root["agents"]) - set(requested_here))
        shared = bool(other_agents)
        if shared and set(remove_skills) != all_skills:
            _error("E_CONFLICT", "Shared root; select all skills or all agents for uninstall")
        removes, unchanged = [], []
        if not shared:
            for skill_id in remove_skills:
                record = root["skills"][skill_id]
                for file_rel, digest in sorted(record["files"].items()):
                    target, exists = _check_target_file(base_path, root_rel + "/" + file_rel)
                    if not exists:
                        continue
                    actual = _hash_file(target)
                    if actual != digest and not force:
                        _error("E_CONFLICT", "Installed file was modified: " + root_rel + "/" + file_rel)
                    removes.append((file_rel, actual))
        if shared:
            new_agents = sorted(set(root["agents"]) - set(requested_here))
            new_skills = dict(root["skills"])
        else:
            new_skills = {key: value for key, value in root["skills"].items()
                          if key not in remove_skills}
            new_agents = sorted(root["agents"]) if new_skills else []
        if not new_agents and not new_skills:
            new_root = None
        elif not new_agents:
            _error("E_STATE", "Install state would keep skills without an owning agent")
        else:
            new_root = {"agents": new_agents, "skills": new_skills}
        plans.append({"root": root_rel, "new_root": new_root, "removes": removes,
                      "shared_noop": shared, "skills": [] if shared else remove_skills})
        targets.append({"root": root_rel, "agents": sorted(requested_here),
                        "skills": [] if shared else remove_skills, "writes": {},
                        "removes": removes, "unchanged": unchanged,
                        "shared_noop": shared})
    if not found:
        _error("E_STATE", "No managed installation for the selected agent")
    new_state = {"schema_version": SCHEMA, "library": "universal-agent-skills",
                 "roots": {key: dict(value) for key, value in state["roots"].items()}}
    for plan in plans:
        if plan["new_root"] is None:
            new_state["roots"].pop(plan["root"], None)
        else:
            new_state["roots"][plan["root"]] = plan["new_root"]
    state_changed = new_state != state
    report = _report("uninstall", dry_run, targets, [], state_changed, STATE_REL, base_path)
    if dry_run:
        return report
    transaction = _Transaction()
    try:
        for plan in plans:
            if not plan["shared_noop"]:
                _apply_writes(transaction, base_path, plan["root"], {}, plan["removes"])
        state_path = _state_file(base_path)
        if not new_state["roots"]:
            if state_path.exists():
                old_bytes = _read_target(state_path)
                transaction.remove(state_path, _sha(old_bytes))
        elif state_changed:
            old_bytes = _read_target(state_path) if state_path.exists() else None
            old_hash = _sha(old_bytes) if old_bytes is not None else None
            transaction.write(state_path, _dump_state(new_state), old_hash)
    except Exception:
        transaction.rollback()
        raise
    for plan in plans:
        root_path = _full(base_path, plan["root"])
        if not plan["shared_noop"]:
            for file_rel, _ in plan["removes"]:
                _prune_inside(base_path, _full(base_path, plan["root"] + "/" + file_rel).parent,
                              root_path)
            if plan["new_root"] is None:
                try:
                    root_path.rmdir()
                except OSError:
                    pass
    if not new_state["roots"]:
        state_dir = _state_file(base_path).parent
        try:
            state_dir.rmdir()
        except OSError:
            pass
    removed = sum(len(plan["removes"]) for plan in plans)
    report["lines"].append(
        f"PASS: uninstall complete; roots={len(plans)} removed={removed}")
    return report


def _build_parser():
    parser = argparse.ArgumentParser(
        prog="uas",
        description="Install, update or remove canonical skills for supported agents.")
    sub = parser.add_subparsers(dest="command", required=True)

    def common_write(command):
        command.add_argument("--source", default=str(ROOT), help="Canonical repository root")
        command.add_argument("--project", default=None,
                             help="Project root, or base directory with --global")
        command.add_argument("--global", dest="global_scope", action="store_true",
                             help="Use agent global roots under the selected base")
        command.add_argument("--agent", default="universal",
                             help="Agent id, comma list, alias or all")
        command.add_argument("--skill", action="append", default=[], dest="skills",
                             help="Skill id or all; may be repeated or comma-separated")
        command.add_argument("--include-drafts", action="store_true",
                             help="Allow unreviewed draft skills (preview only)")
        command.add_argument("--dry-run", action="store_true", help="Preview without writing")
        command.add_argument("--force", action="store_true",
                             help="Overwrite or remove managed files that changed")
        command.add_argument("--no-dependencies", action="store_true",
                             help="Do not add required dependency skills")
        command.add_argument("--no-deps", action="store_true", help=argparse.SUPPRESS)

    install_p = sub.add_parser("install", help="Install selected skills")
    common_write(install_p)
    update_p = sub.add_parser("update", help="Refresh installed skills from source")
    common_write(update_p)
    remove_p = sub.add_parser("uninstall", help="Remove installed skills")
    remove_p.add_argument("--project", default=None)
    remove_p.add_argument("--global", dest="global_scope", action="store_true")
    remove_p.add_argument("--agent", default="universal")
    remove_p.add_argument("--skill", action="append", default=[], dest="skills")
    remove_p.add_argument("--dry-run", action="store_true")
    remove_p.add_argument("--force", action="store_true")
    sub.add_parser("list-agents", help="List supported agent adapters")
    return parser


def _print_report(report):
    for line in report["lines"]:
        print(line)


def main(argv=None):
    parser = _build_parser()
    try:
        args = parser.parse_args(argv)
        if args.command == "list-agents":
            agents = load_agents()
            for aid, row in agents.items():
                print(f"{aid}: {row['display_name']} | project={row['project_root']} "
                      f"| global={row['global_root']} | docs={row['documentation']}")
            print(f"PASS: {len(agents)} agent adapters")
            return 0
        base = Path(args.project) if args.project is not None else (
            Path.home() if args.global_scope else Path.cwd())
        if args.command == "install":
            no_deps = args.no_dependencies or args.no_deps
            report = install(args.source, base, args.agent, args.skills,
                             args.global_scope, args.include_drafts, not no_deps,
                             args.dry_run, args.force)
        elif args.command == "update":
            no_deps = args.no_dependencies or args.no_deps
            report = update(args.source, base, args.agent, args.skills,
                            args.global_scope, args.include_drafts, not no_deps,
                            args.dry_run, args.force)
        else:
            report = uninstall(base, args.agent, args.skills, args.global_scope,
                               args.dry_run, args.force)
        _print_report(report)
        return 0
    except InstallError as exc:
        print(f"{exc.code}: {exc.message}", file=sys.stderr)
        return 1
    except Invalid as exc:
        print(f"{exc.issue.code}: {exc.issue.message}", file=sys.stderr)
        return 1
    except Exception:
        print("E_INTERNAL: installer operation failed", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
