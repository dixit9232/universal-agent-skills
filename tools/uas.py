"""Local data-only validation and deterministic registry generation."""
from __future__ import annotations
import argparse
from collections import deque
from dataclasses import dataclass
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import tempfile
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator, FormatChecker
from markdown_it import MarkdownIt
from referencing import Registry
from ruamel.yaml import YAML
from ruamel.yaml.events import (AliasEvent, DocumentStartEvent, MappingStartEvent,
                                MappingEndEvent, SequenceStartEvent, SequenceEndEvent, ScalarEvent)
from ruamel.yaml.error import YAMLError

NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LIMIT = 128 * 1024
DATA_LIMIT = 16 * 1024 * 1024
MAX_ENTRIES = 100_000
CATEGORIES = {"positive", "negative", "ambiguous", "multi-skill",
              "version-mismatch", "missing-context"}
RESERVED = re.compile(r"^(CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(?:\.|$)", re.I)
FORMAT = "0.1.0"


@dataclass(frozen=True, order=True)
class Diagnostic:
    path: str
    code: str
    pointer: str
    message: str
    severity: str = "error"


class Invalid(Exception):
    def __init__(self, path, code, message, pointer=""):
        self.issue = Diagnostic(path, code, pointer, message)
        super().__init__(code)


def fail(path, code, message, pointer=""):
    raise Invalid(path, code, message, pointer)


def valid_id(value):
    return isinstance(value, str) and len(value) <= 64 and NAME.fullmatch(value) is not None


def relative(value):
    if not isinstance(value, str) or not value or "\\" in value or ":" in value or "\x00" in value:
        fail("", "E_PATH", "Invalid relative path")
    parts = value.split("/")
    if any(p in ("", ".", "..") or p.endswith((".", " ")) or RESERVED.match(p)
           or any(ord(c) < 32 or c in '<>|"?*' for c in p) for p in parts):
        fail("", "E_PATH", "Unsafe path component")
    return PurePosixPath(*parts)


def linked(st):
    return stat.S_ISLNK(st.st_mode) or bool(getattr(st, "st_file_attributes", 0) & 0x400)


class Workspace:
    def __init__(self, root):
        self.root = Path(root).absolute()
        if linked(self.root.lstat()) or not self.root.is_dir():
            fail("", "E_PATH", "Root must be a real directory")
        if self.root.resolve() != self.root:
            fail("", "E_SYMLINK", "Root ancestor resolves through a link")

    def path(self, rel, missing=False):
        p = self.root
        parts = relative(rel).parts
        for i, part in enumerate(parts):
            p = p / part
            try:
                st = p.lstat()
            except FileNotFoundError:
                if missing and i == len(parts) - 1:
                    return p
                fail(rel, "E_RESOURCE", "Required path missing")
            if linked(st):
                fail(rel, "E_SYMLINK", "Links and reparse points are prohibited")
            if i < len(parts) - 1 and not stat.S_ISDIR(st.st_mode):
                fail(rel, "E_PATH", "Ancestor is not a directory")
        if not p.resolve().is_relative_to(self.root):
            fail(rel, "E_PATH", "Path escapes workspace")
        return p

    def read(self, rel, limit=LIMIT):
        p = self.path(rel)
        before = p.lstat()
        if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1:
            fail(rel, "E_PATH", "Expected single-link regular file")
        if before.st_size > limit:
            fail(rel, "E_LIMIT", "File exceeds read budget")
        flags = (os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) |
                 getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0))
        fd = os.open(p, flags)
        with os.fdopen(fd, "rb") as f:
            opened = os.fstat(f.fileno())
            if not stat.S_ISREG(opened.st_mode) or opened.st_nlink != 1 or not os.path.samestat(before, opened):
                fail(rel, "E_PATH", "File changed during open")
            data = f.read(limit + 1)
            after = os.fstat(f.fileno())
        current = self.path(rel).lstat()
        if (not os.path.samestat(after, current) or opened.st_mtime_ns != after.st_mtime_ns
                or opened.st_size != after.st_size):
            fail(rel, "E_PATH", "File changed during read")
        if len(data) > limit:
            fail(rel, "E_LIMIT", "File exceeds read budget")
        try:
            return data.decode("utf-8")
        except UnicodeError:
            fail(rel, "E_YAML", "Invalid UTF-8")

    def entries(self, rel):
        p = self.path(rel)
        if not p.is_dir():
            fail(rel, "E_PATH", "Expected directory")
        result, seen = [], set()
        with os.scandir(p) as stream:
            for e in stream:
                if len(result) >= MAX_ENTRIES:
                    fail(rel, "E_LIMIT", "Directory entry budget exceeded")
                child = rel + "/" + e.name
                relative(child)
                key = e.name.casefold()
                if key in seen:
                    fail(rel, "E_ID", "Case-insensitive path collision")
                seen.add(key)
                # DirEntry.stat() reports zero inode/device/link count on Windows.
                # Use a fresh lstat and keep the hard-link/reparse rejection intact.
                st = os.stat(e.path, follow_symlinks=False)
                if linked(st) or not (stat.S_ISDIR(st.st_mode) or stat.S_ISREG(st.st_mode)):
                    fail(child, "E_SYMLINK" if linked(st) else "E_PATH", "Unsafe filesystem entry")
                if stat.S_ISREG(st.st_mode) and st.st_nlink != 1:
                    fail(child, "E_PATH", "Hard-linked files prohibited")
                result.append((child, stat.S_ISDIR(st.st_mode)))
        return sorted(result)

    def inventory(self, rel):
        todo, count = [(rel, 0)], 0
        while todo:
            parent, depth = todo.pop()
            if depth > 32:
                fail(parent, "E_LIMIT", "Directory depth exceeded")
            for path, is_dir in self.entries(parent):
                count += 1
                if count > MAX_ENTRIES:
                    fail(rel, "E_LIMIT", "Inventory budget exceeded")
                if is_dir:
                    todo.append((path, depth + 1))
                elif path.startswith(rel + "/references/") and self.path(path).stat().st_size > 2 * 1024 * 1024:
                    fail(path, "E_LIMIT", "Reference exceeds size limit")
                yield path, is_dir

    def write_registry(self, text):
        rel = "registry/registry.json"
        target = self.path(rel, missing=True)
        initial = target.lstat() if target.exists() else None
        if initial and (not stat.S_ISREG(initial.st_mode) or initial.st_nlink != 1):
            fail(rel, "E_PATH", "Unsafe registry output")
        fd, temp = tempfile.mkstemp(prefix=".uas-", dir=target.parent)
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(text.encode("utf-8"))
                f.flush()
                os.fsync(f.fileno())
            current = self.path(rel, missing=True)
            latest = current.lstat() if current.exists() else None
            if (initial is None) != (latest is None) or (initial and
                    (not os.path.samestat(initial, latest) or initial.st_mtime_ns != latest.st_mtime_ns)):
                fail(rel, "E_PATH", "Registry changed before replacement")
            os.replace(temp, current)
        finally:
            if os.path.exists(temp):
                os.unlink(temp)


def load_data(raw, path):
    try:
        parser = YAML(typ="safe", pure=True)
        parser.version = (1, 2)
        parser.allow_duplicate_keys = False
        depth = docs = events = 0
        for e in parser.parse(raw):
            events += 1
            if events > 2_000_000:
                fail(path, "E_LIMIT", "YAML event budget exceeded")
            if isinstance(e, AliasEvent) or getattr(e, "anchor", None) or getattr(e, "tag", None):
                fail(path, "E_YAML", "YAML aliases, anchors and explicit tags prohibited")
            if isinstance(e, ScalarEvent) and e.value == "<<":
                fail(path, "E_YAML", "Merge keys prohibited")
            if isinstance(e, DocumentStartEvent):
                docs += 1
                if docs > 1 or e.version is not None or e.tags:
                    fail(path, "E_YAML", "Only one YAML 1.2 data document without directives")
            if isinstance(e, (MappingStartEvent, SequenceStartEvent)):
                depth += 1
                if depth > 32:
                    fail(path, "E_LIMIT", "YAML nesting limit exceeded")
            if isinstance(e, (MappingEndEvent, SequenceEndEvent)):
                depth -= 1
        parser = YAML(typ="safe", pure=True)
        parser.version = (1, 2)
        parser.allow_duplicate_keys = False
        data = parser.load(raw)
        def check(v):
            if isinstance(v, dict):
                for k, item in v.items():
                    if not isinstance(k, str) or k == "<<":
                        fail(path, "E_YAML", "Non-string or merge key")
                    check(item)
            elif isinstance(v, list):
                for item in v:
                    check(item)
            elif not isinstance(v, (str, int, float, bool, type(None))):
                fail(path, "E_YAML", "Non-JSON scalar")
        check(data)
        json.dumps(data, allow_nan=False)
        return data
    except (YAMLError, ValueError, TypeError, RecursionError, OverflowError):
        fail(path, "E_YAML", "Malformed or non-JSON YAML data")


def table(ws, path, key):
    value = load_data(ws.read(path, DATA_LIMIT), path)
    if not isinstance(value, dict) or value.get("schema_version") != FORMAT or not isinstance(value.get(key), list):
        fail(path, "E_SCHEMA", "Invalid table shape or version")
    result = {}
    for item in value[key]:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"]:
            fail(path, "E_ID", "Missing record ID")
        if item["id"] in result:
            fail(path, "E_ID", "Duplicate record ID")
        result[item["id"]] = item
    return result


def parent_graph(parents, path):
    """Linear traversal of single-parent chains, including deprecation links."""
    finished = set()
    for start in sorted(parents):
        chain = set()
        key = start
        while key is not None and key in parents and key not in finished:
            if key in chain:
                fail(path, "E_CYCLE", "Cycle in parent or replacement chain")
            chain.add(key)
            key = parents[key]
        finished.update(chain)


def graph_check(items, path):
    indegree = dict.fromkeys(items, 0)
    reverse = {key: [] for key in items}
    for key, item in items.items():
        required = item.get("required_dependencies")
        conditional = item.get("conditional_dependencies")
        conflicts = item.get("conflicts")
        if any(not isinstance(x, list) or any(not valid_id(y) for y in x)
               or len(set(x)) != len(x) for x in (required, conditional, conflicts)):
            fail(path, "E_DEPENDENCY", "Invalid edge collection")
        if key in required + conditional + conflicts or set(required + conditional) & set(conflicts) or set(required) & set(conditional):
            fail(path, "E_CONFLICT", "Self edge or incompatible edge declarations")
        for target in required + conditional + conflicts:
            if target not in items:
                fail(path, "E_DEPENDENCY", "Dangling edge: " + key)
        for target in conflicts:
            if not isinstance(items[target].get("conflicts"), list) or key not in items[target]["conflicts"]:
                fail(path, "E_CONFLICT", "Conflicts must be symmetric: " + key)
        for target in required:
            indegree[key] += 1
            reverse[target].append(key)
    ready = deque(sorted(key for key, n in indegree.items() if n == 0))
    visited = 0
    while ready:
        key = ready.popleft()
        visited += 1
        for other in sorted(reverse[key]):
            indegree[other] -= 1
            if indegree[other] == 0:
                ready.append(other)
    if visited != len(items):
        fail(path, "E_CYCLE", "Mandatory dependency cycle")


def frontmatter(text, path, dirname):
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        fail(path, "E_FRONTMATTER", "Expected YAML frontmatter")
    end = lines.index("---", 1)
    body = "\n".join(lines[end + 1:])
    value = load_data("\n".join(lines[1:end]), path)
    if not isinstance(value, dict) or set(value) - {"name", "description", "license", "compatibility", "metadata"}:
        fail(path, "E_FRONTMATTER", "Unknown or malformed frontmatter")
    name, desc = value.get("name"), value.get("description")
    if not valid_id(name) or not isinstance(desc, str) or not desc.strip() or len(desc) > 1024 or not body.strip():
        fail(path, "E_FRONTMATTER", "Invalid name, description or body")
    if name != dirname:
        fail(path, "E_ID", "Name must equal directory")
    for key, bound in (("license", 1024), ("compatibility", 500)):
        if key in value and (not isinstance(value[key], str) or not value[key].strip() or len(value[key]) > bound):
            fail(path, "E_FRONTMATTER", "Invalid optional frontmatter field", "/" + key)
    if "metadata" in value and (not isinstance(value["metadata"], dict) or any(not isinstance(v, str) for v in value["metadata"].values())):
        fail(path, "E_FRONTMATTER", "Metadata must be string map")
    return value, body


def links(ws, path, body, base):
    # Parse tokens only; never render HTML or fetch a target. Accept all link
    # schemes at tokenization so prohibited targets can be diagnosed below.
    parser = MarkdownIt("commonmark", {"html": True})
    parser.validateLink = lambda _: True
    env = {}
    todo = list(parser.parse(body, env))
    targets = {x["href"] for x in env.get("references", {}).values()}
    while todo:
        token = todo.pop()
        if token.type in ("html_inline", "html_block"):
            fail(path, "E_RESOURCE", "Raw HTML is not supported; use Markdown or fenced code")
        if token.type == "link_open":
            targets.add(token.attrs["href"])
        elif token.type == "image":
            targets.add(token.attrs["src"])
        todo.extend(token.children or [])
    for target in sorted(targets):
        if target.startswith("#"):
            continue
        try:
            parsed = urlsplit(target)
        except ValueError:
            fail(path, "E_RESOURCE", "Malformed reference")
        if parsed.scheme in ("http", "https") and parsed.netloc:
            continue
        if parsed.scheme or parsed.netloc or not parsed.path:
            fail(path, "E_RESOURCE", "Prohibited reference target")
        decoded = unquote(parsed.path)
        if "%" in decoded:
            fail(path, "E_RESOURCE", "Ambiguous percent-encoded local reference")
        relative(decoded)
        ref = str(PurePosixPath(path).parent / decoded)
        if not ref.startswith(base + "/"):
            fail(path, "E_RESOURCE", "Reference escapes skill")
        target_path = ws.path(ref)
        if not target_path.is_file():
            fail(path, "E_RESOURCE", "Reference is not a file")

def case_check(ws, base, risk):
    path = base + "/tests/cases.json"
    data = load_data(ws.read(path, LIMIT), path)
    cases = data.get("cases") if isinstance(data, dict) and data.get("schema_version") == FORMAT else None
    if not isinstance(cases, list) or not cases or len(cases) > 128:
        fail(path, "E_SCHEMA", "Missing or invalid evaluation cases")
    ids, categories = set(), set()
    for c in cases:
        if (not isinstance(c, dict) or not isinstance(c.get("id"), str) or not c["id"]
                or c["id"] in ids or not isinstance(c.get("category"), str)
                or c["category"] not in CATEGORIES | {"safety"}
                or not isinstance(c.get("prompt"), str) or not c["prompt"].strip()
                or "expected_activation" not in c
                or (c["expected_activation"] is not None and type(c["expected_activation"]) is not bool)
                or c.get("status") != "NOT RUN"
                or any(not isinstance(c.get(k), list) or not c[k] or
                       any(not isinstance(v, str) or not v.strip() for v in c[k])
                       for k in ("expected_assertions", "failure_conditions"))):
            fail(path, "E_SCHEMA", "Malformed or duplicate case")
        ids.add(c["id"])
        categories.add(c["category"])
    if not (CATEGORIES | ({"safety"} if risk in ("high", "critical") else set())) <= categories:
        fail(path, "E_SCHEMA", "Missing required evaluation categories")


def build(root):
    ws = Workspace(root)
    issues = []
    records = []
    try:
        schema_path = "schemas/skill.schema.json"
        schema = load_data(ws.read(schema_path, DATA_LIMIT), schema_path)
        # Disallow all external schema resolution, including malicious local schema edits.
        validator = Draft202012Validator(schema, format_checker=FormatChecker(), registry=Registry())
        Draft202012Validator.check_schema(schema)
        catalog = table(ws, "registry/skill-catalog.yaml", "skills")
        taxonomy = table(ws, "registry/taxonomy.yaml", "domains")
        sources = table(ws, "research/sources.yaml", "sources")
        for k, d in taxonomy.items():
            if d.get("parent_id") is not None and (not isinstance(d["parent_id"], str) or d["parent_id"] not in taxonomy):
                fail("registry/taxonomy.yaml", "E_CATALOG", "Dangling taxonomy parent")
        parent_graph({k: d.get("parent_id") for k, d in taxonomy.items()}, "registry/taxonomy.yaml")
        nonleaf = {d.get("parent_id") for d in taxonomy.values()}
        for k, c in catalog.items():
            if (not valid_id(k) or c.get("name") != k or not isinstance(c.get("domain"), str)
                    or c["domain"] not in taxonomy or c["domain"] in nonleaf or c.get("maturity") not in ("planned", "draft", "reviewed", "validated", "deprecated")):
                fail("registry/skill-catalog.yaml", "E_CATALOG", "Invalid catalog identity or maturity")
            refs = c.get("reference_sources")
            if not isinstance(refs, list) or any(not isinstance(s, str) or s not in sources for s in refs):
                fail("registry/skill-catalog.yaml", "E_SOURCE", "Unknown catalog source")
        graph_check(catalog, "registry/skill-catalog.yaml")
        for k, c in catalog.items():
            if c.get("priority") == "MVP" and any(catalog[d].get("priority") != "MVP" for d in c["required_dependencies"]):
                fail("registry/skill-catalog.yaml", "E_DEPENDENCY", "MVP dependency outside MVP: " + k)
        replacements = {}
        dirs = ws.entries("skills")
        if sum(is_dir for _, is_dir in dirs) > 10_000:
            fail("skills", "E_LIMIT", "Skill count limit exceeded")
        total = 0
        for base, is_dir in dirs:
            if not is_dir:
                if base != "skills/README.md":
                    fail(base, "E_PATH", "Unexpected canonical root file")
                continue
            try:
                dirname = base.split("/")[-1]
                if not valid_id(dirname) or dirname not in catalog:
                    fail(base, "E_CATALOG", "Directory is not a catalog skill")
                reference_files = 0
                for path, is_subdir in ws.inventory(base):
                    total += 1
                    if total > MAX_ENTRIES:
                        fail("skills", "E_LIMIT", "Global inventory budget exceeded")
                    if not is_subdir and path.startswith(base + "/references/"):
                        reference_files += 1
                        if path.endswith(".md"):
                            links(ws, path, ws.read(path, 2 * 1024 * 1024), base)
                main = base + "/SKILL.md"
                meta_path = base + "/skill.yaml"
                fm, body = frontmatter(ws.read(main), main, dirname)
                data = load_data(ws.read(meta_path), meta_path)
                errors = sorted(validator.iter_errors(data), key=lambda e: (str(list(e.absolute_path)), str(e.validator)))
                if errors:
                    for e in errors:
                        ptr = "/" + "/".join(str(p).replace("~", "~0").replace("/", "~1") for p in e.absolute_path)
                        issues.append(Diagnostic(meta_path, "E_SCHEMA", ptr, "Schema constraint failed: " + str(e.validator)))
                    continue
                c = catalog[dirname]
                cond = [x["id"] for x in data["conditional_dependencies"]]
                if (data["id"] != dirname or data["domain"] != c["domain"] or data["lifecycle"]["status"] != c["maturity"]
                        or fm.get("metadata", {}).get("version", data["version"]) != data["version"]
                        or set(data["required_dependencies"]) != set(c["required_dependencies"])
                        or set(cond) != set(c["conditional_dependencies"]) or len(set(cond)) != len(cond)
                        or set(data["conflicts"]) != set(c["conflicts"])):
                    fail(meta_path, "E_CATALOG", "Metadata/catalog identity, lifecycle or edges disagree")
                for key in ("sources", "quality_gates"):
                    refs = [x["id"] for x in data[key]]
                    if len(refs) != len(set(refs)):
                        fail(meta_path, "E_ID", "Duplicate record", "/" + key)
                if any(x["id"] not in sources for x in data["sources"]):
                    fail(meta_path, "E_SOURCE", "Unknown metadata source")
                if any(x["url"] != sources[x["id"]].get("url") for x in data["sources"]):
                    fail(meta_path, "E_SOURCE", "Metadata source URL differs from central ledger")
                replacement = data["lifecycle"]["deprecation"]
                if replacement and replacement["replacement_id"] is not None and (
                        replacement["replacement_id"] == dirname or replacement["replacement_id"] not in catalog):
                    fail(meta_path, "E_DEPENDENCY", "Invalid replacement ID")
                if replacement:
                    replacements[dirname] = replacement["replacement_id"]
                if data["lifecycle"]["status"] == "validated":
                    if not reference_files:
                        fail(base, "E_RESOURCE", "Validated skill requires reference resources")
                    if any(x["reuse_status"] == "unverified" for x in data["sources"]):
                        fail(meta_path, "E_RELEASE", "Unverified reuse in validated skill")
                links(ws, main, body, base)
                case_check(ws, base, data["risk"])
                if len(body.splitlines()) > 250:
                    issues.append(Diagnostic(main, "W_LENGTH", "", "Review main body length", "warning"))
                records.append({"id": dirname, "description": fm["description"], "version": data["version"],
                                "path": base, "domain": data["domain"], "maturity": data["lifecycle"]["status"],
                                "required_dependencies": sorted(data["required_dependencies"]),
                                "conditional_dependencies": sorted(data["conditional_dependencies"], key=lambda x: x["id"]),
                                "conflicts": sorted(data["conflicts"]), "source_ids": sorted(x["id"] for x in data["sources"])})
            except Invalid as exc:
                issues.append(exc.issue)
        parent_graph(replacements, "skills")
        by_id = {x["id"]: x for x in records}
        for record in records:
            if record["maturity"] == "validated":
                for dep in record["required_dependencies"]:
                    if dep not in by_id or by_id[dep]["maturity"] != "validated":
                        issues.append(Diagnostic(record["path"], "E_RELEASE", "", "Validated dependency unavailable"))
        for key, c in catalog.items():
            if c["maturity"] != "planned" and key not in by_id:
                issues.append(Diagnostic("registry/skill-catalog.yaml", "E_CATALOG", "", "Catalog skill missing or invalid: " + key))
    except Invalid as exc:
        issues.append(exc.issue)
    return ws, {"schema_version": FORMAT, "skills": sorted(records, key=lambda x: x["id"])}, sorted(issues)


def main(argv=None):
    raw = sys.argv[1:] if argv is None else list(argv)
    if raw and raw[0] in ("install", "update", "uninstall", "list-agents"):
        from tools.installer import main as installer_main
        return installer_main(raw)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["validate", "generate-registry", "check-registry"])
    parser.add_argument("--root", default=".")
    args = parser.parse_args(argv)
    try:
        ws, registry, issues = build(args.root)
        for issue in issues:
            print(json.dumps(issue.__dict__, ensure_ascii=True, sort_keys=True))
        if any(x.severity == "error" for x in issues):
            return 1
        text = json.dumps(registry, ensure_ascii=True, sort_keys=True, indent=2) + "\n"
        if args.command == "generate-registry":
            ws.write_registry(text)
        elif args.command == "check-registry" and ws.read("registry/registry.json", DATA_LIMIT) != text:
            print("E_REGISTRY: generated index differs")
            return 1
        print(f"PASS: {len(registry['skills'])} canonical skills; {len(issues)} warnings")
        return 0
    except Invalid as exc:
        print(json.dumps(exc.issue.__dict__, ensure_ascii=True, sort_keys=True))
        return 1
    except Exception:
        # Never expose arbitrary exception messages or host paths.
        print("E_INTERNAL: usage, I/O or schema processing error")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
