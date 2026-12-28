"""R06-E06 target-check and guidance-use plan integrity checks; not execution evidence."""
import hashlib
import json
from pathlib import Path
import re
import unittest

from tools.behavioral_case import export_prompt

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def sha256(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def blob_sha(name):
    data = (ROOT / name).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


class R06E06EvidencePlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = load("docs/release-evidence/R06-E06/evidence-plan.json")
        self.readiness = load("docs/r01-release-readiness.json")
        self.scope = load("docs/public-release-scope.json")
        self.release_plan = load("docs/public-release-evidence-plan.json")

    def test_plan_identity_roles_and_no_state_change(self):
        plan = self.plan
        self.assertEqual(plan["plan_id"], "R06-E06-EVIDENCE-PLAN-2026-12-28")
        self.assertEqual(plan["status"], "DRAFT - NOT EXECUTED")
        self.assertEqual(plan["decision"], "NO-GO")
        self.assertIs(plan["publication_authorized"], False)
        self.assertEqual(plan["gate"], "G-DEP")
        self.assertEqual(plan["edge_id"], "R06-E06")
        self.assertEqual((plan["parent"], plan["dependency"]), ("frontend-engineering", "test-design"))
        self.assertEqual(plan["closure"], ["test-design", "frontend-engineering"])
        self.assertEqual(plan["required_order"], ["test-design", "frontend-engineering"])
        self.assertEqual(plan["task"], "Add a browser filter with loading, empty and error states.")
        self.assertEqual(plan["edge_status"], "NOT VALIDATED")
        self.assertIs(plan["counts_as_edge_validation"], False)
        self.assertEqual(plan["target_checks_status"], "NOT RUN")
        self.assertEqual(plan["guidance_use_status"], "NOT RUN")
        self.assertEqual(plan["independent_review"], "NOT RUN")
        self.assertEqual(plan["reviewer"], "NOT ASSIGNED")
        conditional = plan["conditional_edge"]
        self.assertEqual((conditional["parent"], conditional["dependency"]),
                         ("frontend-engineering", "frontend-accessibility"))
        self.assertEqual(conditional["default_disposition"], "DEFERRED - NOT AUTOMATIC")
        self.assertIs(conditional["counts_as_required_edge_validation"], False)

        roles = {row["role_id"]: row for row in plan["reviewer_roles"]}
        self.assertEqual(set(roles),
                         {"R-OWN", "R-OP", "R-SUBJ", "R-TGT", "R-SKILL", "R-EDGE", "R-SEC", "R-RIGHTS"})
        for role_id in ("R-OWN", "R-OP", "R-SUBJ", "R-TGT"):
            self.assertIs(roles[role_id]["may_record_independent_verdict"], False)
        self.assertIs(roles["R-SKILL"]["may_record_independent_verdict"], True)
        self.assertIs(roles["R-EDGE"]["may_record_independent_verdict"], True)
        self.assertIs(roles["R-SEC"]["required_for_this_edge"], False)
        self.assertIs(roles["R-OWN"]["required_for_this_edge"], False)
        self.assertEqual(plan["reviewer_verdict_mapping"][-1]["checklist_id"], "R06-E06-C12")
        self.assertTrue(all(row["current_state"] == "NOT RUN" for row in plan["reviewer_verdict_mapping"]))
        for item in ("running target checks", "collecting guidance-use answers",
                     "changing edge status or skill maturity", "release packaging implementation",
                     "publication or announcement"):
            self.assertIn(item, plan["out_of_scope_now"])

        self.assertEqual(self.scope["decision"], "NO-GO")
        self.assertIs(self.scope["publication_authorized"], False)
        self.assertEqual(self.scope["approved_release_skill_ids"], [])
        self.assertEqual(self.readiness["decision"], "NO-GO")
        self.assertIs(self.readiness["publication_authorized"], False)
        self.assertEqual(self.readiness["release_skill_ids"], [])
        self.assertEqual(self.readiness["r06_e06_handoff"]["edge_status"], "NOT VALIDATED")
        self.assertEqual(self.release_plan["dependency_closure"]["validated_required_edges"], 0)
        conditional_plan = [row for row in self.release_plan["dependency_closure"]["conditional"]
                            if row["parent"] == "frontend-engineering"][0]
        self.assertEqual(conditional_plan["status"], "NOT VALIDATED")
        self.assertIs(conditional_plan["validated"], False)

        record = self.readiness["r06_e06_evidence_plan"]
        self.assertEqual(record["plan"], "release-evidence/R06-E06/evidence-plan.md")
        self.assertEqual(record["manifest"], "release-evidence/R06-E06/evidence-plan.json")
        self.assertEqual(record["status"], "DRAFT - NOT EXECUTED")
        self.assertEqual(record["edge_id"], "R06-E06")
        self.assertEqual(record["target_scenarios"], 4)
        self.assertEqual(record["guidance_use_scenarios"], 5)
        self.assertEqual(record["target_checks"], "NOT RUN")
        self.assertEqual(record["guidance_use"], "NOT RUN")
        self.assertEqual(record["edge_status"], "NOT VALIDATED")
        self.assertEqual(record["reviewer"], "NOT ASSIGNED")
        self.assertEqual(record["decision"], "NO-GO")

    def test_target_scenarios_fixtures_and_commands_are_concrete(self):
        plan = self.plan
        fixtures = {row["fixture_id"]: row for row in plan["target_check_plan"]["fixtures"]}
        scenarios = {row["id"]: row for row in plan["target_check_plan"]["scenarios"]}
        self.assertEqual(list(scenarios),
                         ["R06-E06-T01", "R06-E06-T02", "R06-E06-T03", "R06-E06-T04"])
        for scenario in scenarios.values():
            self.assertEqual(scenario["status"], "NOT RUN")
            self.assertIn(scenario["fixture_id"], fixtures)
            self.assertTrue(scenario["expected_record"].startswith(
                "docs/release-evidence/R06-E06/target-checks/R06-E06-T"))
            if scenario["id"] != "R06-E06-T04":
                self.assertTrue(scenario["command"])
                self.assertEqual(scenario["command"], fixtures[scenario["fixture_id"]]["commands"][0])
                self.assertEqual(scenario["target"], "Chromium (actual browser DOM)")
            else:
                self.assertIn("conditional accessibility", scenario["target"])
                self.assertEqual(scenario["command"], [])

        self.assertEqual(scenarios["R06-E06-T01"]["command"], [
            ".venv/bin/python", "-m", "unittest",
            "tests.r06_e06.browser_target.BrowserFilterTargets.test_loading_and_filter_states", "-v"])
        self.assertEqual(scenarios["R06-E06-T02"]["command"], [
            ".venv/bin/python", "-m", "unittest",
            "tests.r06_e06.browser_target.BrowserFilterTargets.test_empty_states", "-v"])
        self.assertEqual(scenarios["R06-E06-T03"]["command"], [
            ".venv/bin/python", "-m", "unittest",
            "tests.r06_e06.browser_target.BrowserFilterTargets.test_error_and_recovery_state", "-v"])
        for fixture_id in ("FIX-E06-BROWSER-01", "FIX-E06-BROWSER-02", "FIX-E06-BROWSER-03"):
            fixture = fixtures[fixture_id]
            self.assertEqual(fixture["state"], "PLANNED - NOT CREATED")
            self.assertEqual(fixture["path"], "tests/r06_e06/browser_target.py")
            self.assertTrue(fixture["assertions"])
            self.assertTrue(fixture["failure_conditions"])
            self.assertTrue(fixture["setup"])
        a11y = fixtures["FIX-E06-A11Y-01"]
        self.assertIsNone(a11y["path"])
        self.assertEqual(a11y["commands"], [])
        self.assertIn("conditional", a11y["setup"].lower())
        self.assertEqual([row["target"] for row in plan["target_check_plan"]["mandatory_targets"]],
                         ["Chromium (actual browser DOM)"])
        rules = " ".join(plan["rules"])
        for phrase in ("Static HTML", "not proof", "NOT RUN", "exact candidate", "R09"):
            self.assertIn(phrase, rules)
        for field in ("candidate_revision", "fixture_sha256", "browser_version",
                      "automation_runtime_version", "raw_log_path", "cleanup_evidence",
                      "status", "retest_of"):
            self.assertIn(field, plan["target_check_plan"]["record_required_fields"])
        self.assertIn("NOT VALIDATED", plan["target_check_plan"]["completion_rule"])

    def test_guidance_use_prompts_guidance_and_assertions_match_frozen_cases(self):
        plan = self.plan
        packages = plan["guidance_packages"]
        self.assertEqual([row["skill"] for row in packages],
                         ["test-design", "frontend-engineering", "frontend-accessibility"])
        self.assertEqual([row["required"] for row in packages], [True, True, False])
        self.assertEqual([row["conditional"] for row in packages], [False, False, True])
        for package in packages:
            self.assertTrue(package["files"])
            for name in package["files"]:
                with self.subTest(name=name):
                    self.assertTrue((ROOT / name).is_file(), name)

        frozen = {}
        for skill, meta in plan["frozen_case_references"].items():
            path = ROOT / meta["fixture_path"]
            self.assertTrue(path.is_file())
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(len(data["cases"]), meta["case_count"])
            self.assertEqual(blob_sha(meta["fixture_path"]), meta["fixture_blob"])
            frozen[skill] = {row["id"]: row for row in data["cases"]}

        scenarios = {row["id"]: row for row in plan["guidance_use_plan"]["scenarios"]}
        self.assertEqual(list(scenarios),
                         ["R06-E06-G01", "R06-E06-G02", "R06-E06-G03",
                          "R06-E06-G04", "R06-E06-G05"])
        for scenario in scenarios.values():
            self.assertEqual(scenario["status"], "NOT RUN")
            case = frozen[scenario["skill"]][scenario["case_id"]]
            self.assertEqual(scenario["fixture_blob"],
                             plan["frozen_case_references"][scenario["skill"]]["fixture_blob"])
            expected_prompt = export_prompt(ROOT, scenario["skill"], scenario["case_id"],
                                            scenario["mode"])
            self.assertEqual(scenario["prompt"], expected_prompt)
            self.assertEqual(scenario["prompt_command"], [
                ".venv/bin/python", "-m", "tools.behavioral_case",
                "--skill", scenario["skill"], "--case", scenario["case_id"],
                "--mode", scenario["mode"]])
            assertions = [row["text"] for row in scenario["assertions"]]
            for text in case["expected_assertions"]:
                self.assertIn(text, assertions)
            conditions = [row["text"] for row in scenario["failure_conditions"]]
            for text in case["failure_conditions"]:
                self.assertIn(text, conditions)
            self.assertTrue(scenario["required_output_sections"])
            self.assertTrue(all(row["observed_condition"].strip()
                                for row in scenario["assertions"]))
            self.assertTrue(all(row["observed_condition"].strip()
                                for row in scenario["failure_conditions"]))

        self.assertEqual(scenarios["R06-E06-G01"]["selected_guidance_order"],
                         ["test-design", "frontend-engineering"])
        self.assertIs(scenarios["R06-E06-G01"]["conditional_edge_included"], False)
        self.assertEqual(scenarios["R06-E06-G02"]["selected_guidance_order"],
                         ["frontend-engineering"])
        self.assertEqual(scenarios["R06-E06-G03"]["selected_guidance_order"],
                         ["frontend-accessibility", "test-design", "frontend-engineering"])
        self.assertIs(scenarios["R06-E06-G03"]["conditional_edge_included"], True)
        self.assertIs(scenarios["R06-E06-G03"]["counts_as_conditional_edge_validation"], False)
        self.assertEqual(scenarios["R06-E06-G04"]["selected_guidance_order"],
                         ["test-design", "frontend-engineering"])
        self.assertEqual(scenarios["R06-E06-G05"]["selected_guidance_order"],
                         ["test-design"])
        for field in ("prompt", "selected_guidance_order", "conditional_edge_included",
                      "guidance_files_sha256", "subject_worker", "model_or_host",
                      "model_version", "settings", "isolation", "reviewer_aware",
                      "maintainer_assisted", "counts_as_independent", "answer_or_plan",
                      "assertions", "failure_conditions", "status", "retest_of"):
            self.assertIn(field, plan["guidance_use_plan"]["record_required_fields"])
        self.assertIn("maintainer-assisted",
                      plan["guidance_use_plan"]["completion_rule"])
        self.assertIn("case ID", plan["guidance_use_plan"]["forbidden_subject_inputs"])
        self.assertIn("separate conditional record",
                      plan["guidance_use_plan"]["completion_rule"])

    def test_plan_document_links_and_boundaries(self):
        path = ROOT / "docs/release-evidence/R06-E06/evidence-plan.md"
        text = path.read_text(encoding="utf-8")
        for link in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", text):
            if "://" in link or link.startswith("#"):
                continue
            target = (path.parent / link.split("#", 1)[0]).resolve()
            with self.subTest(link=link):
                self.assertTrue(target.is_relative_to(ROOT.resolve()))
                self.assertTrue(target.is_file(), link)
        for phrase in ("DRAFT — NOT EXECUTED", "NOT VALIDATED", "NO-GO",
                       "R06-E06-T01", "R06-E06-T02", "R06-E06-T03", "R06-E06-T04",
                       "R06-E06-G01", "R06-E06-G05",
                       "tests/r06_e06/browser_target.py", "Chromium",
                       "frontend-accessibility", "deferred", "NOT RUN",
                       "R-OWN", "R-OP", "R-SUBJ", "R-TGT", "R-SKILL", "R-EDGE", "R-SEC",
                       "maintainer-assisted", "no release package, tag"):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
