"""R06-E06 reviewer handoff integrity checks; not independent validation."""
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def sha256(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


class R06E06HandoffTests(unittest.TestCase):
    def setUp(self):
        self.record = load("docs/release-evidence/R06-E06/preflight-local.json")
        self.template = load("docs/release-evidence/R06-E06/reviewer-verdict-template.json")
        self.plan = load("docs/release-evidence/R06-E06/evidence-plan.json")
        self.r06 = load("docs/r06-composition.json")
        self.release_plan = load("docs/public-release-evidence-plan.json")
        self.readiness = load("docs/r01-release-readiness.json")
        self.scope = load("docs/public-release-scope.json")

    def test_local_preflight_record_matches_edge_and_inputs(self):
        record = self.record
        self.assertEqual(record["record_type"], "local_structural_preflight")
        self.assertEqual(record["edge_id"], "R06-E06")
        self.assertEqual(record["gate"], "G-DEP")
        self.assertEqual((record["parent"], record["dependency"]),
                         ("frontend-engineering", "test-design"))
        self.assertEqual(record["closure"], ["test-design", "frontend-engineering"])
        self.assertEqual(record["conditional_edge"]["dependency"], "frontend-accessibility")
        self.assertEqual(record["conditional_edge"]["default_disposition"],
                         "DEFERRED - NOT AUTOMATIC")
        self.assertIs(record["conditional_edge"]["counts_as_required_edge_validation"], False)
        self.assertEqual(record["evidence_status"], "SCOPED PASS - LOCAL STRUCTURAL PREFLIGHT ONLY")
        self.assertEqual(record["edge_status"], "NOT VALIDATED")
        self.assertEqual(record["target_checks"], "NOT RUN")
        self.assertEqual(record["independent_review"], "NOT RUN")
        self.assertEqual(record["reviewer"], "NOT ASSIGNED")
        self.assertIs(record["counts_as_independent"], False)
        self.assertIs(record["counts_as_edge_validation"], False)
        scenario = [row for row in self.r06["scenarios"] if row["id"] == "R06-E06"][0]
        self.assertEqual((scenario["parent"], scenario["dependency"]),
                         ("frontend-engineering", "test-design"))
        self.assertEqual(scenario["expected"]["order"], ["test-design", "frontend-engineering"])
        self.assertEqual(scenario["expected"]["deferred"],
                         ["frontend-engineering:frontend-accessibility"])
        self.assertEqual(record["source_validation"]["diagnostics"], [])
        self.assertEqual(record["source_validation"]["canonical_skills"], 12)
        edge = record["source_validation"]["registry_edge"]
        self.assertEqual(edge["parent_required_dependencies"], ["test-design"])
        self.assertEqual(edge["parent_conditional_dependencies"][0]["id"], "frontend-accessibility")
        self.assertEqual(edge["parent_maturity"], "draft")
        self.assertEqual(edge["dependency_maturity"], "draft")
        for path, digest in record["inputs_sha256"].items():
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
                self.assertEqual(sha256(path), digest)
        self.assertRegex(record["candidate"]["git_head"], r"^[0-9a-f]{40}$")
        self.assertIs(record["candidate"]["working_tree_dirty"], True)
        self.assertIn("Python 3.12.3", record["candidate"]["environment_note"])
        self.assertIn("not the declared Python 3.13.x target", record["candidate"]["environment_note"])

        checks = {row["id"]: row for row in record["checks"]}
        self.assertEqual(list(checks), ["R06-E06-POS", "R06-E06-COND-EXPLICIT",
                                        "R06-E06-NEG-MISSING", "R06-E06-NEG-VALIDATED"])
        positive = checks["R06-E06-POS"]
        self.assertEqual(positive["exit_code"], 0)
        output = positive["stdout_json"]
        self.assertEqual(output["status"], "review-only")
        self.assertEqual(output["order"], ["test-design", "frontend-engineering"])
        self.assertEqual(output["supporting"], ["test-design"])
        self.assertEqual(output["unvalidated"], ["frontend-engineering", "test-design"])
        self.assertEqual(output["deferred"], ["frontend-engineering:frontend-accessibility"])
        self.assertEqual(output["reasons"], ["explicit-selection", "no-execution"])
        self.assertIs(output["execution_authorized"], False)
        for key in ("status", "order", "supporting", "unvalidated", "deferred", "reasons"):
            self.assertEqual(output[key], scenario["expected"][key], key)

        conditional = checks["R06-E06-COND-EXPLICIT"]
        self.assertEqual(conditional["exit_code"], 0)
        conditional_output = conditional["stdout_json"]
        self.assertEqual(conditional_output["status"], "review-only")
        self.assertEqual(conditional_output["order"],
                         ["frontend-accessibility", "test-design", "frontend-engineering"])
        self.assertEqual(conditional_output["supporting"],
                         ["frontend-accessibility", "test-design"])
        self.assertEqual(conditional_output["deferred"], [])
        self.assertIs(conditional_output["execution_authorized"], False)

        missing = checks["R06-E06-NEG-MISSING"]
        self.assertEqual(missing["exit_code"], 1)
        self.assertEqual(missing["stdout_json"]["status"], "blocked")
        self.assertEqual(missing["stdout_json"]["reasons"], ["not-allowed"])
        self.assertEqual(missing["stdout_json"]["order"], [])
        validated = checks["R06-E06-NEG-VALIDATED"]
        self.assertEqual(validated["exit_code"], 1)
        self.assertEqual(validated["stdout_json"]["status"], "blocked")
        self.assertEqual(validated["stdout_json"]["reasons"],
                         ["unvalidated-dependency-or-selection"])
        self.assertEqual(validated["stdout_json"]["order"], [])
        self.assertFalse(any(row["stdout_json"]["execution_authorized"]
                             for row in record["checks"]))

    def test_handoff_checklist_and_template_match_record(self):
        doc_path = ROOT / "docs/reviewer-handoff-r06-e06.md"
        text = doc_path.read_text(encoding="utf-8")
        for link in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", text):
            if "://" in link or link.startswith("#"):
                continue
            target = (doc_path.parent / link.split("#", 1)[0]).resolve()
            with self.subTest(link=link):
                self.assertTrue(target.is_relative_to(ROOT.resolve()))
                self.assertTrue(target.is_file(), link)
        for phrase in ("HANDOFF DRAFT — REVIEWER NOT ASSIGNED", "NOT VALIDATED", "NO-GO",
                       "R06-E06", "frontend-engineering", "test-design", "frontend-accessibility",
                       "SCOPED PASS — LOCAL STRUCTURAL PREFLIGHT ONLY",
                       "Target checks are **NOT RUN**", "Guidance-use is **NOT RUN**",
                       "Independent review is **NOT RUN**",
                       "No release package, tag, registry entry, publisher setup or publication exists"):
            self.assertIn(phrase, text)

        template = self.template
        self.assertEqual(template["template_for"], "R06-E06")
        self.assertEqual(template["status"], "NOT REVIEWED")
        self.assertEqual(template["decision"], "NOT RECORDED")
        self.assertEqual(template["edge_status"], "NOT VALIDATED")
        self.assertEqual(template["target_checks"], "NOT RUN")
        self.assertEqual(template["independent_review"], "NOT RUN")
        self.assertEqual(template["verdict"], "NOT RECORDED")
        self.assertEqual((template["parent"], template["dependency"]),
                         ("frontend-engineering", "test-design"))
        self.assertEqual(template["closure"], ["test-design", "frontend-engineering"])
        self.assertIsNone(template["candidate_revision"])
        self.assertIsNone(template["reviewer"]["name"])
        self.assertIsNone(template["reviewer"]["independent"])
        self.assertIsNone(template["reviewed_at"])
        self.assertTrue(all(row["sha256"] is None for row in template["evidence_reviewed"]))
        for row in template["evidence_reviewed"]:
            self.assertTrue((ROOT / row["path"]).is_file(), row["path"])
            self.assertEqual(row["status"], "NOT REVIEWED")
        expected_ids = [f"R06-E06-C{i:02d}" for i in range(1, 13)]
        self.assertEqual([row["id"] for row in template["checklist"]], expected_ids)
        for row in template["checklist"]:
            self.assertEqual(row["status"], "NOT RUN")
            self.assertEqual(row["evidence"], [])
            self.assertIn(row["id"], text)
        self.assertEqual(template["findings"], [])
        self.assertEqual(template["conditions"], [])
        self.assertIsNone(template["retest_of"])
        for item in ("R06-E06-C01", "R06-E06-C05", "R06-E06-C07", "R06-E06-C08",
                     "R06-E06-C11", "R06-E06-C12"):
            self.assertIn(item, text)

    def test_handoff_does_not_change_release_state(self):
        self.assertEqual(self.scope["decision"], "NO-GO")
        self.assertIs(self.scope["publication_authorized"], False)
        self.assertEqual(self.scope["approved_release_skill_ids"], [])
        self.assertEqual(self.readiness["decision"], "NO-GO")
        self.assertIs(self.readiness["publication_authorized"], False)
        self.assertEqual(self.readiness["release_skill_ids"], [])
        self.assertEqual(self.release_plan["dependency_closure"]["validated_required_edges"], 0)
        plan_edge = [row for row in self.release_plan["dependency_closure"]["required"]
                     if row["id"] == "R06-E06"][0]
        self.assertEqual(plan_edge["status"], "NOT VALIDATED")
        handoff = self.readiness["r06_e06_handoff"]
        self.assertEqual(handoff["packet"], "reviewer-handoff-r06-e06.md")
        self.assertEqual(handoff["preflight_record"], "release-evidence/R06-E06/preflight-local.json")
        self.assertEqual(handoff["reviewer_template"],
                         "release-evidence/R06-E06/reviewer-verdict-template.json")
        self.assertEqual(handoff["edge_id"], "R06-E06")
        self.assertEqual(handoff["edge_status"], "NOT VALIDATED")
        self.assertEqual(handoff["preflight"], "SCOPED PASS - LOCAL STRUCTURAL PREFLIGHT ONLY")
        self.assertEqual(handoff["target_checks"], "NOT RUN")
        self.assertEqual(handoff["independent_review"], "NOT RUN")
        self.assertEqual(handoff["reviewer"], "NOT ASSIGNED")
        self.assertEqual(handoff["decision"], "NO-GO")
        self.assertEqual(self.plan["edge_status"], "NOT VALIDATED")
        self.assertEqual(self.plan["target_checks_status"], "NOT RUN")
        self.assertEqual(self.plan["guidance_use_status"], "NOT RUN")
        self.assertIs(self.readiness["publication_authorized"], False)
        self.assertEqual(self.readiness["gates"]["stable_release"], "HOLD")


if __name__ == "__main__":
    unittest.main()
