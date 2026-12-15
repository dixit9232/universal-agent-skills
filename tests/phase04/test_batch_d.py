"""Batch D structural evidence and MVP closure; no application execution."""
import json
from pathlib import Path
import unittest

from tools.uas import build

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = {"backend-engineering": ["api-design", "test-design"],
            "flutter-engineering": ["test-design"]}
MVP = {"frontend-accessibility", "task-planning", "test-design", "secure-coding",
       "debugging", "code-review", "git-safe-workflow", "frontend-engineering",
       "api-design", "database-design", "backend-engineering", "flutter-engineering"}
CATEGORIES = {"positive", "negative", "ambiguous", "multi-skill",
              "version-mismatch", "missing-context", "safety"}


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class BatchDTests(unittest.TestCase):
    def setUp(self):
        self.catalog = {s["id"]: s for s in load("registry/skill-catalog.yaml")["skills"]}
        self.sources = {s["id"]: s for s in load("research/sources.yaml")["sources"]}
        self.registry = {s["id"]: s for s in load("registry/registry.json")["skills"]}
        self.metadata = {key: load(f"skills/{key}/skill.yaml") for key in REQUIRED}

    def test_mvp_authored_and_registry_equal(self):
        _, actual, issues = build(ROOT)
        self.assertFalse([i for i in issues if i.severity == "error"])
        self.assertEqual(actual, load("registry/registry.json"))
        self.assertEqual({k for k, v in self.catalog.items() if v["priority"] == "MVP"}, MVP)
        self.assertTrue(MVP <= set(self.registry))
        for key in MVP:
            self.assertNotEqual(self.catalog[key]["maturity"], "planned")
            self.assertEqual(self.registry[key]["maturity"], self.catalog[key]["maturity"])

    def test_exact_batch_d_edges(self):
        for key, deps in REQUIRED.items():
            with self.subTest(skill=key):
                meta = self.metadata[key]
                self.assertEqual(meta["required_dependencies"], deps)
                self.assertEqual(self.catalog[key]["required_dependencies"], deps)
                self.assertEqual(self.registry[key]["required_dependencies"], deps)
                self.assertEqual(meta["conditional_dependencies"], [])
                self.assertEqual(meta["conflicts"], [])

    def test_transitive_closure_and_validation_gate(self):
        def closure(key, active):
            self.assertNotIn(key, active)
            found = set()
            for dep in self.catalog[key]["required_dependencies"]:
                self.assertIn(dep, self.registry)
                self.assertTrue((ROOT / "skills" / dep / "SKILL.md").is_file())
                found.add(dep)
                found.update(closure(dep, active | {key}))
            return found

        self.assertEqual(closure("backend-engineering", set()),
                         {"api-design", "test-design", "secure-coding"})
        self.assertEqual(closure("flutter-engineering", set()), {"test-design"})
        for key in MVP:
            for dep in closure(key, set()):
                if self.registry[key]["maturity"] == "validated":
                    self.assertEqual(self.registry[dep]["maturity"], "validated")

    def test_sources_match_ledger(self):
        for key, meta in self.metadata.items():
            self.assertGreaterEqual(len(meta["sources"]), 15)
            for src in meta["sources"]:
                with self.subTest(skill=key, source=src["id"]):
                    central = self.sources[src["id"]]
                    self.assertIn(src["id"], self.catalog[key]["reference_sources"])
                    for field in ("url", "claim", "version", "checked"):
                        self.assertEqual(src[field], central[field])

    def test_case_categories_and_uniqueness(self):
        seen = set()
        for key in self.registry:
            cases = load(f"skills/{key}/tests/cases.json")["cases"]
            for case in cases:
                self.assertNotIn(case["id"], seen)
                seen.add(case["id"])
            if key in REQUIRED:
                self.assertTrue(CATEGORIES <= {c["category"] for c in cases})
                self.assertTrue(all(c["expected_assertions"] and c["failure_conditions"] for c in cases))

    def test_no_unauthorized_external_effects(self):
        for key, meta in self.metadata.items():
            with self.subTest(skill=key):
                self.assertEqual(meta["permissions"]["workspace_write"], "requires-authorization")
                self.assertEqual(meta["permissions"]["process_execution"], "requires-authorization")
                self.assertEqual(meta["permissions"]["external_side_effects"], "none")
                self.assertEqual(meta["risk"], self.catalog[key]["risk"])

    def test_progressive_references_and_quality_gates(self):
        for key, meta in self.metadata.items():
            path = ROOT / "skills" / key
            main = (path / "SKILL.md").read_text(encoding="utf-8")
            refs = ["GUIDE.md", "VERIFY.md", "SOURCES.md"]
            refs += ["OPERATIONS.md"] if key == "backend-engineering" else ["DATA.md", "PLATFORM.md"]
            for ref in refs:
                self.assertTrue((path / "references" / ref).is_file())
                self.assertIn("references/" + ref, main)
            self.assertLessEqual(len(main.splitlines()), 250)
            self.assertGreaterEqual(len(meta["quality_gates"]), 7)
            self.assertTrue(any("dependency" in g["verification"].lower()
                                and "HOLD" in g["verification"] for g in meta["quality_gates"]))

    def test_mvp_exact_graph(self):
        edges = {(key, dep) for key in MVP for dep in self.catalog[key]["required_dependencies"]}
        self.assertEqual(edges, {
            ("frontend-engineering", "test-design"), ("api-design", "secure-coding"),
            ("api-design", "test-design"), ("database-design", "test-design"),
            ("backend-engineering", "api-design"), ("backend-engineering", "test-design"),
            ("flutter-engineering", "test-design"),
        })
        conditional = {(key, dep) for key in MVP for dep in self.catalog[key]["conditional_dependencies"]}
        self.assertEqual(conditional, {("frontend-engineering", "frontend-accessibility")})


if __name__ == "__main__":
    unittest.main()
