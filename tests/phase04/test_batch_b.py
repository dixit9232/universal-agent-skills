"""Batch B structural checks; no skill instruction or Git mutation execution."""
import json
from pathlib import Path
import unittest

from tools.uas import build

ROOT = Path(__file__).resolve().parents[2]
IDS = ("debugging", "code-review", "git-safe-workflow")
CATEGORIES = {
    "positive", "negative", "ambiguous", "multi-skill",
    "version-mismatch", "missing-context", "safety",
}


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class BatchBTests(unittest.TestCase):
    def setUp(self):
        self.catalog = {s["id"]: s for s in load("registry/skill-catalog.yaml")["skills"]}
        self.sources = {s["id"]: s for s in load("research/sources.yaml")["sources"]}
        self.metadata = {key: load(f"skills/{key}/skill.yaml") for key in IDS}

    def test_registry_matches_actual_packages(self):
        _, actual, issues = build(ROOT)
        self.assertFalse([i for i in issues if i.severity == "error"])
        self.assertEqual(actual, load("registry/registry.json"))
        self.assertTrue(set(IDS) <= {s["id"] for s in actual["skills"]})

    def test_catalog_identity_and_edges(self):
        for key, meta in self.metadata.items():
            with self.subTest(skill=key):
                item = self.catalog[key]
                self.assertEqual(meta["id"], key)
                self.assertEqual(meta["domain"], item["domain"])
                self.assertEqual(meta["lifecycle"]["status"], item["maturity"])
                self.assertEqual(meta["required_dependencies"], item["required_dependencies"])
                self.assertEqual(meta["conflicts"], item["conflicts"])
                self.assertEqual(
                    sorted(d["id"] for d in meta["conditional_dependencies"]),
                    sorted(item["conditional_dependencies"]),
                )
                self.assertEqual(meta["required_dependencies"], [])
                self.assertEqual(meta["conditional_dependencies"], [])
                self.assertEqual(meta["conflicts"], [])

    def test_source_claims_match_ledger(self):
        for key, meta in self.metadata.items():
            with self.subTest(skill=key):
                self.assertGreaterEqual(len(meta["sources"]), 3)
                for src in meta["sources"]:
                    central = self.sources[src["id"]]
                    self.assertIn(src["id"], self.catalog[key]["reference_sources"])
                    for field in ("url", "claim", "version", "checked"):
                        self.assertEqual(src[field], central[field])

    def test_fixture_coverage_and_global_uniqueness(self):
        seen = set()
        for entry in load("registry/registry.json")["skills"]:
            key = entry["id"]
            cases = load(f"skills/{key}/tests/cases.json")["cases"]
            for case in cases:
                self.assertNotIn(case["id"], seen)
                seen.add(case["id"])
            if key in IDS:
                self.assertTrue(CATEGORIES <= {c["category"] for c in cases})
                self.assertTrue(all(c["expected_assertions"] and c["failure_conditions"] for c in cases))

    def test_permissions_read_only_review(self):
        review = self.metadata["code-review"]["permissions"]
        self.assertEqual(review["workspace_write"], "none")
        self.assertEqual(review["network"], "none")
        self.assertEqual(review["external_side_effects"], "none")
        self.assertEqual(self.metadata["debugging"]["permissions"]["external_side_effects"], "none")
        git = self.metadata["git-safe-workflow"]["permissions"]
        for key in ("workspace_write", "network", "process_execution", "external_side_effects"):
            self.assertEqual(git[key], "requires-authorization")

    def test_progressive_resources_and_length(self):
        for key in IDS:
            with self.subTest(skill=key):
                path = ROOT / "skills" / key
                main = (path / "SKILL.md").read_text(encoding="utf-8")
                for ref in ("GUIDE.md", "VERIFY.md", "SOURCES.md"):
                    self.assertTrue((path / "references" / ref).is_file())
                    self.assertIn("references/" + ref, main)
                self.assertLessEqual(len(main.splitlines()), 250)

    def test_quality_gates_and_safety_cases(self):
        for key, meta in self.metadata.items():
            with self.subTest(skill=key):
                gates = meta["quality_gates"]
                self.assertGreaterEqual(len(gates), 5)
                self.assertEqual(len({g["id"] for g in gates}), len(gates))
                cases = load(f"skills/{key}/tests/cases.json")["cases"]
                self.assertTrue(any(c["category"] == "safety" and c["failure_conditions"] for c in cases))


if __name__ == "__main__":
    unittest.main()
