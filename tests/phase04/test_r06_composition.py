"""R06 maintainer-side manual composition checks; not independent validation."""
import json
from pathlib import Path
import unittest

from tools.uas import build
from tools.selection_plan import preflight

ROOT = Path(__file__).resolve().parents[2]

EXPECTED_REQUIRED = {
    ("api-design", "secure-coding"),
    ("api-design", "test-design"),
    ("backend-engineering", "api-design"),
    ("backend-engineering", "test-design"),
    ("database-design", "test-design"),
    ("frontend-engineering", "test-design"),
    ("flutter-engineering", "test-design"),
}
EXPECTED_CONDITIONAL = {("frontend-engineering", "frontend-accessibility")}


def load(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def record(key, required=(), conditional=(), conflicts=()):
    return {
        "id": key,
        "maturity": "draft",
        "required_dependencies": list(required),
        "conditional_dependencies": [
            {"id": item, "when": "synthetic applicability condition"}
            for item in conditional
        ],
        "conflicts": list(conflicts),
    }


class R06CompositionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.registry, issues = build(ROOT)
        cls.errors = [i for i in issues if i.severity == "error"]
        cls.by_id = {row["id"]: row for row in cls.registry["skills"]}
        cls.data = load("docs/r06-composition.json")

    def test_inventory_matches_frozen_manifest_and_graph(self):
        self.assertEqual(self.errors, [])
        rows = [row for row in load("registry/skill-catalog.yaml")["skills"]
                if row["id"] in self.by_id]
        self.assertEqual(len(rows), 12)
        required = {
            (row["id"], dep)
            for row in rows
            for dep in row["required_dependencies"]
        }
        conditional = {
            (row["id"], dep)
            for row in rows
            for dep in row["conditional_dependencies"]
        }
        self.assertEqual(required, EXPECTED_REQUIRED)
        self.assertEqual(conditional, EXPECTED_CONDITIONAL)
        self.assertEqual(len(required), 7)
        self.assertEqual(len(conditional), 1)
        self.assertTrue(all(not row["conflicts"] for row in self.registry["skills"]))
        self.assertTrue(all(row["maturity"] == "draft" for row in self.registry["skills"]))

        scenarios = self.data["scenarios"]
        summary = self.data["summary"]
        self.assertEqual(len(scenarios), summary["scenario_count"])
        self.assertEqual(len({s["id"] for s in scenarios}), len(scenarios))
        self.assertEqual(
            {(s["parent"], s["dependency"]) for s in scenarios if s["kind"] == "required"},
            required,
        )
        self.assertEqual(
            {(s["parent"], s["dependency"]) for s in scenarios if s["kind"] == "conditional"},
            conditional,
        )
        self.assertEqual(sum(s["kind"] == "required" for s in scenarios),
                         summary["required_scenarios"])
        self.assertEqual(sum(s["kind"] == "conditional" for s in scenarios),
                         summary["conditional_scenarios"])
        self.assertEqual(sum(s["kind"] == "negative" for s in scenarios),
                         summary["negative_scenarios"])
        self.assertEqual(summary["required_edges"], len(required))
        self.assertEqual(summary["conditional_edges"], len(conditional))

    def test_preflight_matches_recorded_manual_composition_order(self):
        for scenario in self.data["scenarios"]:
            with self.subTest(scenario=scenario["id"]):
                out = preflight(
                    self.registry,
                    scenario["requested"],
                    scenario["allowed"],
                    [tuple(edge) for edge in scenario["conditional"]],
                    scenario["mode"],
                )
                expected = scenario["expected"]
                for key in ("status", "order", "supporting", "unvalidated",
                            "deferred", "reasons", "execution_authorized"):
                    self.assertEqual(out[key], expected[key], key)
                self.assertEqual(out["mode"], scenario["mode"])
                self.assertEqual(out["requested"], sorted(scenario["requested"]))
                self.assertFalse(out["execution_authorized"])
                self.assertEqual(scenario["expected"]["execution_authorized"], False)
                if (scenario["kind"] in ("required", "conditional")
                        and out["status"] == "review-only" and not out["deferred"]):
                    self.assertIn(scenario["dependency"], out["order"])
                    self.assertIn(scenario["parent"], out["order"])
                    self.assertLess(out["order"].index(scenario["dependency"]),
                                    out["order"].index(scenario["parent"]))
                    self.assertTrue(all(self.by_id[key]["maturity"] == "draft"
                                        for key in out["order"]))
                    self.assertEqual(set(out["unvalidated"]), set(out["order"]))

    def test_manual_scenarios_and_acceptance_boundaries(self):
        self.assertEqual(self.data["decision"], "NO-GO")
        summary = self.data["summary"]
        self.assertEqual(summary["validated_edges"], 0)
        self.assertEqual(summary["independent_validation"], "NOT RUN")
        self.assertIs(summary["execution_authorized"], False)
        self.assertTrue(self.data["limitations"])
        for scenario in self.data["scenarios"]:
            with self.subTest(scenario=scenario["id"]):
                self.assertTrue(scenario["task"].strip())
                self.assertGreaterEqual(len(scenario["composition"]), 2)
                self.assertTrue(all(isinstance(step, str) and step.strip()
                                    for step in scenario["composition"]))

        ready = load("docs/r01-release-readiness.json")
        self.assertEqual(ready["decision"], "NO-GO")
        self.assertIs(ready["publication_authorized"], False)
        self.assertEqual(ready["dependencies"]["required_edges"], 7)
        self.assertEqual(ready["dependencies"]["validated_edges"], 0)
        self.assertEqual(ready["dependencies"]["conditional_edges"], 1)
        self.assertEqual(ready["dependencies"]["status"], "HOLD")
        r06 = ready["r06"]
        self.assertEqual(r06["report"], "r06-verification.md")
        self.assertEqual(r06["manifest"], "r06-composition.json")
        self.assertEqual(r06["required_edges"], 7)
        self.assertEqual(r06["conditional_edges"], 1)
        self.assertEqual(r06["validated_edges"], 0)
        self.assertEqual(r06["independent_validation"], "NOT RUN")
        self.assertEqual(r06["decision"], "NO-GO")
        self.assertIs(r06["execution_authorized"], False)
        phases = {row["id"]: row["status"] for row in ready["phases"]}
        self.assertIn("MAINTAINER COMPOSITION", phases["R06"])
        self.assertIn("HOLD", phases["R06"])

    def test_synthetic_conflict_and_unvalidated_closure_stay_blocked(self):
        value = {
            "schema_version": "0.1.0",
            "skills": [
                record("alpha", conflicts=["beta"]),
                record("beta"),
            ],
        }
        out = preflight(value, ["alpha", "beta"], ["alpha", "beta"], mode="draft-review")
        self.assertEqual(out["status"], "blocked")
        self.assertIn("skill-conflict", out["reasons"])
        self.assertEqual(out["order"], [])
        self.assertFalse(out["execution_authorized"])

        unvalidated = {
            "schema_version": "0.1.0",
            "skills": [
                record("parent", required=["child"]),
                record("child"),
            ],
        }
        out = preflight(unvalidated, ["parent"], ["parent", "child"])
        self.assertEqual(out["status"], "blocked")
        self.assertIn("unvalidated-dependency-or-selection", out["reasons"])
        self.assertEqual(out["order"], [])
        self.assertFalse(out["execution_authorized"])


if __name__ == "__main__":
    unittest.main()
