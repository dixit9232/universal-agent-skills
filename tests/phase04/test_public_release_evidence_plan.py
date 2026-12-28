"""Draft public release evidence-plan integrity checks; not execution evidence."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class PublicReleaseEvidencePlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = load("docs/public-release-evidence-plan.json")
        self.registry = load("registry/registry.json")
        self.r06 = load("docs/r06-composition.json")
        self.scope = load("docs/public-release-scope.json")
        self.readiness = load("docs/r01-release-readiness.json")

    def test_required_edges_match_registry_and_remain_unvalidated(self):
        plan = self.plan
        closure = plan["dependency_closure"]
        registry_pairs = set()
        conditional_pairs = set()
        for skill in self.registry["skills"]:
            for dep in skill.get("required_dependencies", []):
                registry_pairs.add((skill["id"], dep))
            for dep in skill.get("conditional_dependencies", []):
                conditional_pairs.add((skill["id"], dep["id"]))
        edges = closure["required"]
        self.assertEqual(len(edges), 7)
        self.assertEqual(closure["required_edges"], 7)
        self.assertEqual(closure["validated_required_edges"], 0)
        self.assertEqual(closure["independent_validation"], "NOT RUN")
        self.assertEqual({(e["parent"], e["dependency"]) for e in edges}, registry_pairs)
        self.assertEqual([e["order"] for e in edges], list(range(1, 8)))
        self.assertEqual([e["id"] for e in edges],
                         ["R06-E05", "R06-E06", "R06-E07", "R06-E01", "R06-E02", "R06-E04", "R06-E03"])
        r06_by_id = {row["id"]: row for row in self.r06["scenarios"]}
        for edge in edges:
            self.assertEqual(edge["status"], "NOT VALIDATED")
            self.assertIs(edge["validated"], False)
            scenario = r06_by_id[edge["maintainer_scenario"]]
            self.assertEqual(scenario["kind"], "required")
            self.assertEqual((scenario["parent"], scenario["dependency"]),
                             (edge["parent"], edge["dependency"]))
            closure_ids = edge["closure"]
            self.assertEqual(closure_ids[-1], edge["parent"])
            self.assertEqual(closure_ids[0], "secure-coding" if "secure-coding" in closure_ids else "test-design")
            by_skill = {row["id"]: row for row in self.registry["skills"]}
            for skill_id in closure_ids:
                self.assertIn(skill_id, by_skill)
            positions = {skill_id: index for index, skill_id in enumerate(closure_ids)}
            for skill_id in closure_ids:
                for dep in by_skill[skill_id].get("required_dependencies", []):
                    if dep in positions:
                        self.assertLess(positions[dep], positions[skill_id])
            self.assertTrue(set(closure_ids).issubset(set(scenario["allowed"])))
            self.assertEqual(edge["specialist_review_required"], "secure-coding" in edge["closure"])
            self.assertTrue(edge["focus"])
            self.assertEqual(closure["required_evidence_per_edge"], [
                "exact_candidate_and_registry_snapshot", "edge_composition_order",
                "dependency_guidance_use", "missing_or_unvalidated_negative_control",
                "applicable_target_checks", "skill_independent_review",
                "specialist_security_review_when_required", "independent_edge_verdict"])
        self.assertEqual(conditional_pairs, {("frontend-engineering", "frontend-accessibility")})
        self.assertEqual(len(closure["conditional"]), 1)
        cond = closure["conditional"][0]
        self.assertEqual((cond["parent"], cond["dependency"]), ("frontend-engineering", "frontend-accessibility"))
        self.assertEqual(cond["status"], "NOT VALIDATED")
        self.assertIs(cond["validated"], False)
        self.assertEqual(cond["scenarios"], ["R06-C01", "R06-C02"])
        self.assertIn("R06-C01", r06_by_id)
        self.assertIn("R06-C02", r06_by_id)
        summary = closure["maintainer_scenarios"]
        self.assertIs(summary["counts_as_independent"], False)
        self.assertEqual((summary["scenario_count"], summary["required_edge_scenarios"],
                          summary["conditional_edge_scenarios"], summary["negative_scenarios"]),
                         (12, 7, 2, 3))

    def test_gates_match_contract_and_do_not_authorize(self):
        plan = self.plan
        self.assertEqual(plan["status"], "DRAFT - NOT APPROVED")
        self.assertEqual(plan["decision"], "NO-GO")
        self.assertIs(plan["publication_authorized"], False)
        self.assertIs(plan["packaging_implemented"], False)
        self.assertIs(plan["publication_performed"], False)
        self.assertEqual(plan["contract"], self.scope["contract"])
        self.assertEqual(plan["scope"], "public-release-scope.json")
        self.assertIn("packaging implementation", plan["out_of_scope_now"])
        self.assertIn("publication or announcement", plan["out_of_scope_now"])
        gates = {row["id"]: row for row in plan["gates"]}
        self.assertEqual(list(gates),
                         ["G-OWNER", "G-INDEP", "G-SEC", "G-BEHAV", "G-DEP",
                          "G-CI", "G-NATIVE", "G-RIGHTS", "G-SUPPLY", "G-PKG", "G-PUB"])
        for gate in gates.values():
            self.assertIn(gate["current_status"], ("HOLD", "NOT RUN"))
            self.assertTrue(gate["evidence_required"])
            self.assertTrue(gate["acceptance"])
        self.assertEqual(gates["G-DEP"]["current_status"], "HOLD")
        self.assertEqual(gates["G-PKG"]["current_status"], "NOT RUN")
        self.assertEqual(gates["G-PUB"]["current_status"], "HOLD")
        self.assertEqual(gates["G-NATIVE"]["current_status"], "NOT RUN")
        self.assertEqual(gates["G-INDEP"]["current_status"], "HOLD")
        self.assertEqual(gates["G-RIGHTS"]["current_status"], "HOLD")
        self.assertEqual(gates["G-SUPPLY"]["current_status"], "HOLD")
        for field in ("id", "gate", "edge_id", "candidate_revision", "artifact_path",
                      "artifact_sha256", "command", "environment", "platform",
                      "reviewer_role", "reviewer_independent", "observed_result",
                      "assertions", "failure_conditions", "status", "limitations",
                      "date", "retest_of"):
            self.assertIn(field, plan["evidence_record_fields"])
        self.assertEqual(set(plan["status_rules"]),
                         {"PASS", "SCOPED PASS", "HOLD", "NOT RUN", "FAIL", "N/A"})
        record = self.readiness["public_release_evidence_plan"]
        self.assertEqual(record["plan"], "public-release-evidence-plan.md")
        self.assertEqual(record["manifest"], "public-release-evidence-plan.json")
        self.assertEqual(record["decision"], "NO-GO")
        self.assertIs(record["publication_authorized"], False)
        self.assertIs(record["packaging_implemented"], False)
        self.assertEqual(record["first_edge"], "R06-E05")
        self.assertEqual(record["required_edges"], 7)
        self.assertEqual(record["validated_edges"], 0)
        self.assertEqual(record["gate_count"], len(plan["gates"]))
        self.assertTrue((ROOT / "docs" / record["plan"]).is_file())
        self.assertTrue((ROOT / "docs" / record["manifest"]).is_file())
        self.assertIs(self.readiness["publication_authorized"], False)
        self.assertEqual(self.readiness["release_skill_ids"], [])

    def test_plan_document_links_edges_and_boundaries(self):
        path = ROOT / "docs/public-release-evidence-plan.md"
        text = path.read_text(encoding="utf-8")
        for link in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", text):
            if "://" in link or link.startswith("#"):
                continue
            target = (path.parent / link.split("#", 1)[0]).resolve()
            with self.subTest(link=link):
                self.assertTrue(target.is_relative_to(ROOT.resolve()))
                self.assertTrue(target.is_file(), link)
        for phrase in ("DRAFT — NOT APPROVED OR EXECUTED", "NO-GO", "0/7", "R06-E05",
                       "R06-E06", "R06-E07", "R06-E01", "R06-E02", "R06-E04", "R06-E03",
                       "frontend-accessibility", "NOT RUN", "Packaging remains not started"):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
