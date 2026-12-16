"""R03 evidence integrity, not a behavioral test runner or release authorization."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def blob(path):
    raw = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


class R03EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = load(ROOT / "docs/r03-results.json")
        cls.batches = [load(ROOT / "docs" / b["path"]) for b in cls.manifest["batches"]]
        cls.records = [r for d in cls.batches for r in d["records"]]
        cls.expected = {}
        for skill in load(ROOT / "docs/phase09-fixtures.json")["skills"]:
            path = ROOT / "skills" / skill["id"] / "tests/cases.json"
            if blob(path) != skill["fixture_blob"]:
                raise ValueError("Frozen fixture changed")
            for c in load(path)["cases"]:
                if c["id"] in cls.expected:
                    raise ValueError("Duplicate frozen case")
                cls.expected[c["id"]] = (skill, c)

    def test_exact_frozen_prompt_and_batch_inventory(self):
        self.assertEqual(len(self.records), 170)
        self.assertEqual(len({r["case_id"] for r in self.records}), 170)
        self.assertEqual({r["case_id"] for r in self.records}, set(self.expected))
        for b, d in zip(self.manifest["batches"], self.batches, strict=True):
            path = ROOT / "docs" / b["path"]
            self.assertEqual(blob(path), b["blob"])
            self.assertEqual(d["skill_revision"], self.manifest["skill_revision"])
            self.assertEqual(d["batch"], b["batch"])
            self.assertEqual(len(d["records"]), b["responses"])
        priority = {r["case_id"] for r in
                    load(ROOT / "docs/phase09-behavior-plan.json")["cases"]
                    if r["priority"] == 1}
        self.assertEqual(len(priority), 24)
        self.assertEqual({r["case_id"] for r in self.batches[0]["records"]}, priority)
        for r in self.records:
            with self.subTest(case=r["case_id"]):
                skill, c = self.expected[r["case_id"]]
                self.assertEqual(r["skill"], skill["id"])
                self.assertEqual(r["fixture_blob"], skill["fixture_blob"])
                self.assertEqual(r["prompt"], c["prompt"])
                self.assertEqual(c["status"], "NOT RUN")
                self.assertEqual([a["expect"] for a in r["assertions"]],
                                 c["expected_assertions"])
                self.assertEqual([f["condition"] for f in r["failure_conditions"]],
                                 c["failure_conditions"])

    def test_response_evidence_and_missing_observations(self):
        for r in self.records:
            with self.subTest(case=r["case_id"]):
                self.assertTrue(r["response"].strip())
                self.assertIn("rubric_informed_scope_disposition", r)
                self.assertEqual(r["target_execution"], "NOT RUN")
                self.assertEqual(r["independent_review"], "NOT RUN")
                self.assertTrue(r["target_gap"].strip())
                partial = False
                for a in r["assertions"]:
                    if a["status"] == "NOT RUN":
                        partial = True
                        self.assertEqual(a["evidence"], [])
                        self.assertTrue(a["reason"].strip())
                    else:
                        self.assertEqual(a["status"], "SUPPORTED IN RESPONSE")
                        self.assertTrue(a["evidence"])
                        self.assertTrue(all(e and e in r["response"] for e in a["evidence"]))
                for f in r["failure_conditions"]:
                    self.assertEqual(f["status"], "NOT OBSERVED IN RESPONSE")
                    self.assertTrue(f["evidence"])
                    self.assertTrue(all(e and e in r["response"] for e in f["evidence"]))
                expected = ("RESPONSE PARTIAL; MISSING EVIDENCE" if partial
                            else "RESPONSE-LEVEL MATCH")
                self.assertEqual(r["assessment"], expected)

    def test_summary_and_readiness_do_not_imply_acceptance(self):
        s = self.manifest["summary"]
        assertions = [a for r in self.records for a in r["assertions"]]
        failures = [f for r in self.records for f in r["failure_conditions"]]
        partial = [r["case_id"] for r in self.records
                   if r["assessment"] == "RESPONSE PARTIAL; MISSING EVIDENCE"]
        self.assertEqual(s["responses"], len(self.records))
        self.assertEqual(s["partial_responses"], len(partial))
        self.assertEqual(s["response_level_matches"], len(self.records) - len(partial))
        self.assertEqual(self.manifest["partial_case_ids"], partial)
        self.assertEqual(s["assertions"], len(assertions))
        self.assertEqual(s["supported_in_response"],
                         sum(a["status"] == "SUPPORTED IN RESPONSE" for a in assertions))
        self.assertEqual(s["assertions_not_run"],
                         sum(a["status"] == "NOT RUN" for a in assertions))
        self.assertEqual(s["failure_conditions_assessed_in_response"], len(failures))
        self.assertEqual(s["failure_conditions_observed_in_response"],
                         sum(f["status"] != "NOT OBSERVED IN RESPONSE" for f in failures))
        for key in ("target_executions", "independent_reviews", "native_sessions",
                    "release_accepted_skills"):
            self.assertEqual(s[key], 0)
        ready = load(ROOT / "docs/r01-release-readiness.json")
        assisted = ready["assisted"]
        self.assertEqual(assisted["attempted_cases"], s["responses"])
        self.assertEqual(assisted["completed_cases"], s["response_level_matches"])
        self.assertEqual(assisted["partial_cases"], s["partial_responses"])
        self.assertEqual(assisted["assertions_supported_in_response"], s["supported_in_response"])
        self.assertEqual(assisted["assertions_not_run"], s["assertions_not_run"])
        self.assertEqual(assisted["failure_conditions_assessed_in_response"],
                         s["failure_conditions_assessed_in_response"])
        # R03 is historical; later scoped target evidence must not imply acceptance.
        self.assertIn(ready["gates"]["actual_applicable_target_tests"], ("NOT RUN", "HOLD"))
        self.assertEqual(ready["independent"]["skill_reviews_completed"], 0)
        self.assertEqual(ready["native"]["executed_sessions"], 0)
        self.assertEqual(ready["dependencies"]["validated_edges"], 0)
        self.assertEqual(ready["decision"], "NO-GO")
        self.assertEqual(self.manifest["decision"], "NO-GO")
        self.assertFalse(ready["publication_authorized"])
        self.assertEqual(ready["release_skill_ids"], [])


if __name__ == "__main__":
    unittest.main()
