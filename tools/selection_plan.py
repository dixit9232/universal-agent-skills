"""Local explicit-ID dependency preflight. Never selects by prompt or executes."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import TypedDict

from tools.uas import build, valid_id

MAX_ITEMS = 128
MATURITY = {"draft", "reviewed", "validated", "deprecated"}


class Plan(TypedDict):
    schema_version: str
    status: str
    mode: str
    order: list[str]
    requested: list[str]
    supporting: list[str]
    unvalidated: list[str]
    deferred: list[str]
    reasons: list[str]
    execution_authorized: bool


def preflight(registry: dict, requested: list[str], allowed: list[str],
              conditional: list[tuple[str, str]] = (),
              mode: str = "validated-only") -> Plan:
    """Pure plan over explicit IDs; metadata prose never drives selection."""
    def result(status, reasons, order=(), unvalidated=(), deferred=()):
        clean = sorted(set(requested)) if (isinstance(requested, list)
                and len(requested) <= MAX_ITEMS and all(valid_id(x) for x in requested)) else []
        return {"schema_version": "0.1.0", "status": status,
                "mode": mode if mode in ("validated-only", "draft-review") else "invalid",
                "order": list(order), "requested": clean,
                "supporting": sorted(set(order) - set(clean)),
                "unvalidated": sorted(set(unvalidated)), "deferred": sorted(set(deferred)),
                "reasons": sorted(set(reasons)), "execution_authorized": False}

    def ids(values):
        return (isinstance(values, list) and len(values) <= MAX_ITEMS
                and all(valid_id(x) for x in values) and len(set(values)) == len(values))

    if (mode not in ("validated-only", "draft-review") or not ids(requested)
            or not requested or not ids(allowed)):
        return result("blocked", ["invalid-input"])
    if not isinstance(registry, dict) or registry.get("schema_version") != "0.1.0":
        return result("blocked", ["invalid-registry"])
    records = registry.get("skills")
    if not isinstance(records, list) or len(records) > MAX_ITEMS:
        return result("blocked", ["invalid-registry"])
    by_id = {}
    for row in records:
        if not isinstance(row, dict) or not valid_id(row.get("id")):
            return result("blocked", ["invalid-registry"])
        key = row["id"]
        maturity = row.get("maturity")
        if key in by_id or not isinstance(maturity, str) or maturity not in MATURITY:
            return result("blocked", ["invalid-registry"])
        req, conf = row.get("required_dependencies"), row.get("conflicts")
        cond = row.get("conditional_dependencies")
        if not ids(req) or not ids(conf) or not isinstance(cond, list) or len(cond) > MAX_ITEMS:
            return result("blocked", ["invalid-registry"])
        if any(not isinstance(c, dict) or not valid_id(c.get("id"))
               or not isinstance(c.get("when"), str) or not c["when"].strip()
               or len(c["when"]) > 2048 for c in cond):
            return result("blocked", ["invalid-registry"])
        targets = [c["id"] for c in cond]
        if (not ids(targets) or key in req + conf + targets
                or set(req) & set(targets) or set(conf) & set(req + targets)):
            return result("blocked", ["invalid-registry"])
        by_id[key] = (req, targets, conf, maturity)

    if not set(allowed) <= set(by_id):
        return result("blocked", ["unknown-allowed-id"])
    if not isinstance(conditional, (list, tuple)) or len(conditional) > MAX_ITEMS:
        return result("blocked", ["invalid-conditional"])
    choices = set()
    for edge in conditional:
        if (not isinstance(edge, (list, tuple)) or len(edge) != 2
                or not all(valid_id(x) for x in edge)):
            return result("blocked", ["invalid-conditional"])
        parent, child = edge
        if parent not in by_id or child not in by_id[parent][1] or (parent, child) in choices:
            return result("blocked", ["invalid-conditional"])
        choices.add((parent, child))

    visited, active, order, problems, deferred, used = set(), set(), [], set(), set(), set()

    def visit(key):
        if key in active:
            problems.add("dependency-cycle")
            return
        if key in visited:
            return
        if key not in by_id:
            problems.add("missing-skill")
            return
        if key not in allowed:
            problems.add("not-allowed")
            return
        req, cond, _, maturity = by_id[key]
        if maturity == "deprecated":
            problems.add("deprecated-skill")
            return
        active.add(key)
        deps = list(req)
        for child in cond:
            if (key, child) in choices:
                deps.append(child)
                used.add((key, child))
            else:
                deferred.add(key + ":" + child)
        for dep in sorted(deps):
            visit(dep)
        active.remove(key)
        visited.add(key)
        order.append(key)

    for key in sorted(requested):
        visit(key)
    if choices - used:
        problems.add("unused-conditional")
    if any(set(by_id[key][2]) & visited for key in visited):
        problems.add("skill-conflict")
    unvalidated = [key for key in visited if by_id[key][3] != "validated"]
    if unvalidated and mode == "validated-only":
        problems.add("unvalidated-dependency-or-selection")
    if problems:
        return result("blocked", problems, unvalidated=unvalidated, deferred=deferred)
    return result("review-only" if unvalidated else "plan-only",
                  ["explicit-selection", "no-execution"], order, unvalidated, deferred)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--select", action="append", required=True)
    parser.add_argument("--allow", action="append", required=True)
    parser.add_argument("--include-conditional", action="append", default=[])
    parser.add_argument("--draft-review", action="store_true")
    args = parser.parse_args(argv)
    try:
        # Only the tool's own canonical library is validated; never a task workspace.
        _, registry, issues = build(Path(__file__).resolve().parents[1])
        if any(i.severity == "error" for i in issues):
            print(json.dumps({"status": "blocked", "code": "E_LIBRARY"}))
            return 1
        result = preflight(registry, args.select, args.allow,
                           [tuple(x.split(":")) for x in args.include_conditional],
                           "draft-review" if args.draft_review else "validated-only")
    except Exception:
        print(json.dumps({"status": "blocked", "code": "E_LIBRARY"}))
        return 2
    print(json.dumps(result, ensure_ascii=True, sort_keys=True, indent=2))
    return int(result["status"] == "blocked")


if __name__ == "__main__":
    raise SystemExit(main())
