"""Verify Phase 09 evidence inventory and scoped supply-chain configuration."""
import hashlib
import json
from pathlib import Path
import re
import unittest

from tools.uas import CATEGORIES, build, load_data
from tools.selection_plan import preflight

ROOT = Path(__file__).resolve().parents[2]


class EvidenceIntegrityTests(unittest.TestCase):
    def test_frozen_fixture_inventory(self):
        index = json.loads((ROOT / "docs/phase09-fixtures.json").read_text(encoding="utf-8"))
        self.assertEqual(index["schema_version"], "0.1.0")
        actual = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
        self.assertEqual([r["id"] for r in index["skills"]], actual)
        case_ids = set()
        counts = {}
        total = 0
        for row in index["skills"]:
            raw = (ROOT / "skills" / row["id"] / "tests/cases.json").read_bytes()
            raw = raw.replace(b"\r\n", b"\n")
            header = ("blob " + str(len(raw)) + "\0").encode("ascii")
            self.assertEqual(hashlib.sha1(header + raw).hexdigest(), row["fixture_blob"])
            cases = json.loads(raw)["cases"]
            self.assertEqual(len(cases), row["case_count"])
            self.assertEqual(row["executed"], 0)
            self.assertEqual({c["category"] for c in cases}, CATEGORIES | {"safety"})
            for case in cases:
                self.assertNotIn(case["id"], case_ids)
                case_ids.add(case["id"])
                self.assertEqual(case["status"], "NOT RUN")
                category = case["category"]
                counts[category] = counts.get(category, 0) + 1
                total += 1
        self.assertEqual(total, index["total_cases"])
        self.assertEqual(total, 170)
        self.assertEqual(index["executed"], 0)
        self.assertEqual(counts["safety"], 12)

    def test_all_current_drafts_block_validated_selection(self):
        _, registry, issues = build(ROOT)
        self.assertFalse([i for i in issues if i.severity == "error"])
        ids = [x["id"] for x in registry["skills"]]
        self.assertEqual(len(ids), 12)
        for key in ids:
            with self.subTest(skill=key):
                blocked = preflight(registry, [key], ids)
                self.assertEqual(blocked["status"], "blocked")
                self.assertEqual(blocked["order"], [])
                self.assertFalse(blocked["execution_authorized"])
                review = preflight(registry, [key], ids, mode="draft-review")
                self.assertEqual(review["status"], "review-only")
                self.assertFalse(review["execution_authorized"])

    def test_required_dependency_edges_remain_draft(self):
        _, registry, issues = build(ROOT)
        self.assertFalse([i for i in issues if i.severity == "error"])
        rows = {row["id"]: row for row in registry["skills"]}
        edges = [(key, dep) for key, row in rows.items()
                 for dep in row["required_dependencies"]]
        self.assertEqual(len(edges), 7)
        for key, dep in edges:
            self.assertEqual(rows[key]["maturity"], "draft")
            self.assertEqual(rows[dep]["maturity"], "draft")

    def test_validation_ci_least_privilege_and_action_pins(self):
        raw = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        workflow = load_data(raw, "workflow")
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        self.assertEqual(set(workflow["on"]), {"push", "pull_request"})
        job = workflow["jobs"]["validate"]
        self.assertNotIn("permissions", job)
        self.assertEqual(job["timeout-minutes"], 10)
        actions = [step for step in job["steps"] if "uses" in step]
        self.assertEqual(len(actions), 2)
        for step in actions:
            self.assertRegex(step["uses"], r"^[^@]+@[0-9a-f]{40}$")
        checkout = next(s for s in actions if s["uses"].startswith("actions/checkout@"))
        self.assertIs(checkout["with"]["persist-credentials"], False)
        self.assertNotIn("secrets.", raw)
        self.assertIn("--only-binary=:all: --no-deps --require-hashes -r requirements.verified-wheels.lock", raw)

    def test_lock_exact_version_inventory(self):
        lines = (ROOT / "requirements.lock").read_text(encoding="utf-8").splitlines()
        pins = [line for line in lines if line.strip() and not line.startswith("#")]
        self.assertEqual(len(pins), 12)
        names = set()
        for pin in pins:
            self.assertRegex(pin, r"^[A-Za-z0-9_.-]+==[0-9]+(?:\.[0-9]+)+$")
            name = re.sub(r"[-_.]+", "-", pin.split("==")[0]).lower()
            self.assertNotIn(name, names)
            names.add(name)


    def test_observed_hash_lock_matches_versions_and_artifact_evidence(self):
        from tools.dependency_advisory import read_pins
        pins = set(read_pins((ROOT / "requirements.lock").read_text(encoding="utf-8")))
        actual = {}
        raw = (ROOT / "requirements.verified-wheels.lock").read_text(encoding="utf-8")
        for line in raw.splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            fields = line.split()
            key = read_pins(fields[0])[0]
            self.assertNotIn(key, actual)
            self.assertGreater(len(fields), 1)
            for item in fields[1:]:
                self.assertRegex(item, r"^--hash=sha256:[0-9a-f]{64}$")
            actual[key] = {item.split(":")[1] for item in fields[1:]}
        self.assertEqual(set(actual), pins)
        evidence = json.loads((ROOT / "docs/phase09-artifact-evidence.json").read_text(encoding="utf-8"))
        expected = {}
        for platform in evidence["platforms"]:
            self.assertTrue(platform["summary"]["hash_checked_install"])
            for row in platform["rows"]:
                key = read_pins(row["package"] + "==" + row["version"])[0]
                expected.setdefault(key, set()).add(row["sha256"])
        self.assertEqual(actual, expected)
        print("R05_SECURITY hash lock: 12 pins and 16 observed wheel hashes reconciled")

if __name__ == "__main__":
    unittest.main()
