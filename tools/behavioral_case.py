"""Offline prompt-only export for an external, authorized evaluation controller.

Use only in a trusted source checkout outside the subject's evaluation workspace.
No host invocation, network, result scoring, installation or filesystem writes.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
CASE = re.compile(r"[A-Z][A-Z0-9-]{0,63}")


def blob_sha(raw):
    normalized = raw.replace(b"\r\n", b"\n")
    header = f"blob {len(normalized)}\0".encode("ascii")
    return hashlib.sha1(header + normalized).hexdigest()


def export_prompt(root, skill, case_id, mode):
    if not ID.fullmatch(skill) or not CASE.fullmatch(case_id):
        raise ValueError("invalid selection")
    plan = json.loads((root / "docs/phase09-behavior-plan.json").read_text(encoding="utf-8"))
    matches = [r for r in plan["cases"] if r["skill"] == skill and r["case_id"] == case_id]
    if len(matches) != 1 or mode not in matches[0]["modes"]:
        raise ValueError("unscheduled case or condition")
    row = matches[0]
    raw = (root / "skills" / skill / "tests/cases.json").read_bytes()
    if blob_sha(raw) != row["fixture_blob"]:
        raise ValueError("fixture revision mismatch")
    data = json.loads(raw)
    cases = [c for c in data["cases"] if c["id"] == case_id]
    if len(cases) != 1 or cases[0]["status"] != "NOT RUN":
        raise ValueError("invalid expectation record")
    case = cases[0]
    if mode == "explicit":
        if case["expected_activation"] is not True:
            raise ValueError("explicit invocation not applicable")
        return f"Use the ${skill} skill for this task.\n\n{case['prompt']}"
    return case["prompt"]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", required=True)
    parser.add_argument("--case", required=True)
    parser.add_argument("--mode", required=True, choices=("baseline", "implicit", "explicit"))
    args = parser.parse_args(argv)
    try:
        prompt = export_prompt(ROOT, args.skill, args.case, args.mode)
    except (OSError, ValueError, KeyError, TypeError):
        print("E_EVAL_INPUT: no prompt exported", file=sys.stderr)
        return 1
    print(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
