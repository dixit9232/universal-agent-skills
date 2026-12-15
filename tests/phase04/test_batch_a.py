"""Batch A structural evidence checks; never execute skill instructions."""
import json
from pathlib import Path
import unittest

from tools.uas import build

ROOT = Path(__file__).resolve().parents[2]
IDS = ("task-planning", "test-design", "secure-coding")
CATEGORIES = {
    "positive", "negative", "ambiguous", "multi-skill",
    "version-mismatch", "missing-context", "safety",
}


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class BatchATests(unittest.TestCase):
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

    def test_source_claims_match_central_ledger(self):
        for key, meta in self.metadata.items():
            with self.subTest(skill=key):
                self.assertGreaterEqual(len(meta["sources"]), 3)
                for src in meta["sources"]:
                    central = self.sources[src["id"]]
                    self.assertIn(src["id"], self.catalog[key]["reference_sources"])
                    for field in ("url", "claim", "version", "checked"):
                        self.assertEqual(src[field], central[field])

    def test_behavior_fixture_coverage(self):
        for key in IDS:
            with self.subTest(skill=key):
                cases = load(f"skills/{key}/tests/cases.json")["cases"]
                self.assertTrue(CATEGORIES <= {c["category"] for c in cases})
                self.assertEqual(len({c["id"] for c in cases}), len(cases))
                self.assertTrue(all(c["expected_assertions"] and c["failure_conditions"] for c in cases))
                self.assertTrue(all(c["status"] in ("NOT RUN", "PASS", "FAIL", "N/A") for c in cases))

    def test_permission_boundaries(self):
        self.assertEqual(self.metadata["secure-coding"]["risk"], "high")
        self.assertEqual(self.metadata["task-planning"]["permissions"]["workspace_write"], "none")
        for key, meta in self.metadata.items():
            with self.subTest(skill=key):
                self.assertEqual(meta["permissions"]["external_side_effects"], "none")
                self.assertNotIn("always-allow", meta["permissions"].values())

    def test_progressive_references_present(self):
        for key in IDS:
            with self.subTest(skill=key):
                path = ROOT / "skills" / key
                main = (path / "SKILL.md").read_text(encoding="utf-8")
                for ref in ("GUIDE.md", "VERIFY.md", "SOURCES.md"):
                    self.assertTrue((path / "references" / ref).is_file())
                    self.assertIn("references/" + ref, main)
                self.assertLessEqual(len(main.splitlines()), 250)


if __name__ == "__main__":
    unittest.main()
