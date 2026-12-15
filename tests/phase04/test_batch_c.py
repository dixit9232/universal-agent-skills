"""Batch C structural dependency and evidence checks; no target execution."""
import json
from pathlib import Path
import unittest

from tools.uas import build

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = {
    "frontend-engineering": ["test-design"],
    "api-design": ["secure-coding", "test-design"],
    "database-design": ["test-design"],
}
CONDITIONAL = {"frontend-engineering": ["frontend-accessibility"],
               "api-design": [], "database-design": []}
CATEGORIES = {"positive", "negative", "ambiguous", "multi-skill",
              "version-mismatch", "missing-context", "safety"}


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class BatchCTests(unittest.TestCase):
    def setUp(self):
        self.catalog = {s["id"]: s for s in load("registry/skill-catalog.yaml")["skills"]}
        self.sources = {s["id"]: s for s in load("research/sources.yaml")["sources"]}
        self.registry = {s["id"]: s for s in load("registry/registry.json")["skills"]}
        self.metadata = {key: load(f"skills/{key}/skill.yaml") for key in REQUIRED}

    def test_registry_matches_packages(self):
        _, actual, issues = build(ROOT)
        self.assertFalse([i for i in issues if i.severity == "error"])
        self.assertEqual(actual, load("registry/registry.json"))
        self.assertTrue(set(REQUIRED) <= set(self.registry))

    def test_exact_required_and_conditional_edges(self):
        for key, meta in self.metadata.items():
            with self.subTest(skill=key):
                expected = REQUIRED[key]
                self.assertEqual(meta["required_dependencies"], expected)
                self.assertEqual(self.catalog[key]["required_dependencies"], expected)
                self.assertEqual(self.registry[key]["required_dependencies"], expected)
                self.assertEqual(self.catalog[key]["conditional_dependencies"], CONDITIONAL[key])
                self.assertEqual([d["id"] for d in meta["conditional_dependencies"]], CONDITIONAL[key])
                self.assertEqual(self.registry[key]["conditional_dependencies"], meta["conditional_dependencies"])
                self.assertTrue(all(d["when"].strip() for d in meta["conditional_dependencies"]))
                self.assertEqual(meta["conflicts"], [])

    def test_dependency_availability_and_maturity(self):
        for key, meta in self.metadata.items():
            for dep in REQUIRED[key] + CONDITIONAL[key]:
                with self.subTest(skill=key, dependency=dep):
                    self.assertIn(dep, self.registry)
                    self.assertTrue((ROOT / "skills" / dep / "SKILL.md").is_file())
                    self.assertEqual(self.registry[dep]["maturity"], self.catalog[dep]["maturity"])
                    if meta["lifecycle"]["status"] == "validated" and dep in REQUIRED[key]:
                        self.assertEqual(self.registry[dep]["maturity"], "validated")
            self.assertEqual(meta["lifecycle"]["status"], self.catalog[key]["maturity"])

    def test_sources_match_ledger(self):
        for key, meta in self.metadata.items():
            self.assertGreaterEqual(len(meta["sources"]), 7)
            for src in meta["sources"]:
                with self.subTest(skill=key, source=src["id"]):
                    central = self.sources[src["id"]]
                    self.assertIn(src["id"], self.catalog[key]["reference_sources"])
                    for field in ("url", "claim", "version", "checked"):
                        self.assertEqual(src[field], central[field])

    def test_fixture_categories_and_global_uniqueness(self):
        seen = set()
        for key in self.registry:
            cases = load(f"skills/{key}/tests/cases.json")["cases"]
            for case in cases:
                self.assertNotIn(case["id"], seen)
                seen.add(case["id"])
            if key in REQUIRED:
                self.assertTrue(CATEGORIES <= {c["category"] for c in cases})
                self.assertTrue(all(c["expected_assertions"] and c["failure_conditions"] for c in cases))
                self.assertTrue(any("dependency" in c["prompt"].lower() or
                                    "draft" in c["prompt"].lower() or
                                    "test-design" in c["prompt"].lower() for c in cases))

    def test_permissions_and_no_production_side_effects(self):
        for key, meta in self.metadata.items():
            with self.subTest(skill=key):
                p = meta["permissions"]
                self.assertEqual(p["workspace_write"], "requires-authorization")
                self.assertEqual(p["process_execution"], "requires-authorization")
                self.assertEqual(p["external_side_effects"], "none")
                self.assertEqual(meta["risk"], self.catalog[key]["risk"])
        self.assertEqual(self.metadata["database-design"]["permissions"]["network"], "none")

    def test_progressive_references_and_dependency_gate(self):
        for key, meta in self.metadata.items():
            path = ROOT / "skills" / key
            main = (path / "SKILL.md").read_text(encoding="utf-8")
            refs = ["GUIDE.md", "VERIFY.md", "SOURCES.md"]
            if key == "database-design":
                refs.append("MIGRATION.md")
            for ref in refs:
                self.assertTrue((path / "references" / ref).is_file())
                self.assertIn("references/" + ref, main)
            self.assertLessEqual(len(main.splitlines()), 250)
            self.assertGreaterEqual(len(meta["quality_gates"]), 6)
            self.assertTrue(any("dependency" in g["verification"].lower()
                                and "HOLD" in g["verification"] for g in meta["quality_gates"]))

    def test_required_closure_is_acyclic(self):
        visited, active = set(), set()

        def visit(key):
            self.assertNotIn(key, active)
            if key in visited:
                return
            active.add(key)
            for dep in self.catalog[key]["required_dependencies"]:
                self.assertIn(dep, self.catalog)
                visit(dep)
            active.remove(key)
            visited.add(key)

        for key in self.catalog:
            visit(key)


if __name__ == "__main__":
    unittest.main()
