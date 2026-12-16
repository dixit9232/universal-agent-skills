"""R01 scope integrity checks; not behavioral tests or release authorization."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class RevisedQualificationTests(unittest.TestCase):
    def test_requirements_and_verification_ids_preserved(self):
        srs = (ROOT / "docs/srs.md").read_text(encoding="utf-8")
        baseline = (ROOT / "docs/requirements-traceability.md").read_text(encoding="utf-8")
        expected = {}
        for line in baseline.splitlines():
            if re.match(r"^\| (FR|NFR)-\d{3} \|", line):
                fields = [part.strip() for part in line.split("|")[1:-1]]
                expected[fields[0]] = tuple(fields[i] for i in (1, 2, 4))
        rows = load("docs/r01-traceability.json")["requirements"]
        self.assertEqual(len(rows), 36)
        self.assertEqual(len(expected), 36)
        self.assertEqual(set(re.findall(r"^### ((?:FR|NFR)-\d{3}) ", srs, re.M)), set(expected))
        self.assertEqual({r["id"]: (r["priority"], r["target"], r["verification_id"])
                          for r in rows}, expected)
        for row in rows:
            self.assertTrue((ROOT / "docs" / row["evidence"]).is_file())
            if row["priority"] == "MAY":
                self.assertEqual(row["status"], "DEFERRED")
                self.assertEqual(row["formal_acceptance"], "DEFERRED")
            else:
                self.assertIn(row["status"], ("SCOPED PASS", "HOLD", "NOT RUN"))
                self.assertEqual(row["formal_acceptance"], "HOLD")

    def test_no_implicit_native_or_independent_acceptance(self):
        snap = load("docs/r01-release-readiness.json")
        self.assertEqual(snap["release_scope"], "manual-portable-guidance")
        self.assertEqual(snap["mandatory_additional_spend_inr"], 0)
        self.assertEqual(snap["decision"], "NO-GO")
        self.assertIs(snap["publication_authorized"], False)
        self.assertEqual(snap["release_skill_ids"], [])
        self.assertIs(snap["native"]["mandatory_for_manual_scope"], False)
        self.assertIs(snap["native"]["required_for_claimed_integration"], True)
        self.assertEqual(snap["native"]["status"], "NOT RUN")
        self.assertEqual(snap["native"]["hosts_certified"], 0)
        self.assertEqual(snap["native"]["executed_sessions"], 0)
        self.assertIs(snap["assisted"]["counts_as_native"], False)
        self.assertIs(snap["assisted"]["counts_as_independent"], False)
        assisted = snap["assisted"]
        self.assertLessEqual(0, assisted["completed_cases"])
        self.assertLessEqual(assisted["completed_cases"], assisted["attempted_cases"])
        self.assertLessEqual(assisted["attempted_cases"], assisted["total_cases"])
        self.assertEqual(assisted["completed_cases"] + assisted["partial_cases"],
                         assisted["attempted_cases"])
        self.assertEqual(assisted["attempted_cases"] + assisted["unattempted_cases"],
                         assisted["total_cases"])
        self.assertIs(snap["independent"]["required"], True)
        self.assertIs(snap["independent"]["security_specialist_required"], True)
        self.assertEqual(snap["independent"]["skill_reviews_completed"], 0)
        self.assertEqual(snap["dependencies"]["validated_edges"], 0)
        self.assertEqual(snap["gates"]["stable_release"], "HOLD")
        self.assertEqual(snap["gates"]["source_rights"], "HOLD")
        self.assertEqual(snap["gates"]["packaging"], "NOT RUN")

    def test_original_case_inventory_and_draft_scope(self):
        snap = load("docs/r01-release-readiness.json")
        registry = load("registry/registry.json")["skills"]
        self.assertEqual(len(registry), 12)
        self.assertTrue(all(row["maturity"] == "draft" for row in registry))
        self.assertEqual(sum(len(row["required_dependencies"]) for row in registry), 7)
        cases = []
        for row in registry:
            data = load("skills/" + row["id"] + "/tests/cases.json")
            cases.extend(data["cases"])
        self.assertEqual(len(cases), snap["assisted"]["total_cases"])
        self.assertEqual(len(cases), 170)
        self.assertTrue(all(case["status"] == "NOT RUN" for case in cases))
        self.assertEqual(snap["assisted"]["priority_cases"] + snap["assisted"]["remaining_cases"], 170)
        self.assertEqual(snap["native"]["planned_sessions"], 483)


if __name__ == "__main__":
    unittest.main()
