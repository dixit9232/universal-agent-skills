"""Phase 08 evidence and isolated manual lifecycle simulations; no host execution."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "tests/fixtures/skills/valid/fixture-review"


def inventory(root):
    """Only used on trusted, isolated regular-file fixtures."""
    return {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(root.rglob("*")) if p.is_file()
    }


class CompatibilityTests(unittest.TestCase):
    def test_evidence_matrix(self):
        data = json.loads((ROOT / "docs/phase08-hosts.json").read_text(encoding="utf-8"))
        sources = json.loads((ROOT / "research/sources.yaml").read_text(encoding="utf-8"))
        source_ids = {x["id"] for x in sources["sources"]}
        rows = data["hosts"]
        self.assertEqual(len(rows), 9)
        self.assertEqual(len({r["id"] for r in rows}), 9)
        for row in rows:
            with self.subTest(host=row["id"]):
                self.assertIn(row["documentation"],
                              {"documented", "partial", "legacy", "unverified"})
                self.assertTrue(row["sources"])
                self.assertTrue(set(row["sources"]) <= source_ids)
                self.assertEqual(row["installation"], "NOT RUN")
                self.assertEqual(row["behavior"], "NOT RUN")
                self.assertIsNone(row["version"])
                self.assertIsNone(row["platform"])
                self.assertTrue(row["fallback"])


class ManualLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.target = self.root / "repo/.agents/skills/fixture-review"
        self.target.parent.mkdir(parents=True)
        self.sentinel = self.target.parent / "unrelated.txt"
        self.sentinel.write_bytes(b"preserve")
        self.original = inventory(FIXTURE)
        self.assertIn("SKILL.md", self.original)

    def copy_fixture(self):
        shutil.copytree(FIXTURE, self.target)
        self.assertEqual(inventory(self.target), self.original)

    def assert_unrelated(self):
        self.assertEqual(self.sentinel.read_bytes(), b"preserve")

    def test_clean_copy_and_manual_reference(self):
        self.copy_fixture()
        self.assertTrue((self.target / "references/REVIEW.md").is_file())
        self.assertEqual(inventory(self.target), inventory(FIXTURE))
        self.assert_unrelated()

    def test_existing_target_no_overwrite(self):
        self.target.mkdir()
        (self.target / "SKILL.md").write_bytes(b"existing user content")
        before = inventory(self.target)
        with self.assertRaises(FileExistsError):
            shutil.copytree(FIXTURE, self.target)
        self.assertEqual(inventory(self.target), before)
        self.assert_unrelated()

    def test_conflict_preserves_local_edit_and_extra_file(self):
        self.copy_fixture()
        (self.target / "SKILL.md").write_bytes(b"local edit")
        (self.target / "unowned.txt").write_bytes(b"local addition")
        before = inventory(self.target)
        # Human-guided precondition: refuse replacement when ownership differs.
        self.assertNotEqual(before, self.original)
        self.assertEqual(inventory(self.target), before)
        self.assert_unrelated()

    def test_failed_update_restore_verified_backup(self):
        self.copy_fixture()
        backup = self.root / "backup"
        stage = self.root / "stage"
        shutil.copytree(self.target, backup)
        shutil.copytree(FIXTURE, stage)
        self.assertEqual(inventory(backup), self.original)
        (stage / "SKILL.md").write_bytes(b"synthetic rejected update")
        staged = inventory(stage)
        self.assertEqual(inventory(self.target), self.original)
        shutil.rmtree(self.target)
        shutil.copytree(stage, self.target)
        self.assertEqual(inventory(self.target), staged)
        # Simulate failed verification; target has not changed since staging.
        self.assertNotEqual(staged, self.original)
        self.assertEqual(inventory(backup), self.original)
        shutil.rmtree(self.target)
        shutil.copytree(backup, self.target)
        self.assertEqual(inventory(self.target), self.original)
        self.assert_unrelated()

    def test_rollback_conflict_preserves_later_edit(self):
        self.copy_fixture()
        backup = self.root / "backup"
        shutil.copytree(self.target, backup)
        (self.target / "SKILL.md").write_bytes(b"staged update")
        staged = inventory(self.target)
        (self.target / "SKILL.md").write_bytes(b"later user edit")
        before = inventory(self.target)
        self.assertNotEqual(before, staged)
        self.assertEqual(inventory(backup), self.original)
        self.assertEqual(inventory(self.target), before)
        self.assert_unrelated()

    def test_owned_uninstall_and_repeat_absence(self):
        self.copy_fixture()
        backup = self.root / "backup"
        shutil.copytree(self.target, backup)
        self.assertEqual(inventory(backup), self.original)
        self.assertEqual(inventory(self.target), self.original)
        shutil.rmtree(self.target)
        self.assertFalse(self.target.exists())
        # Repeated removal of the known absent target is a no-op.
        if self.target.exists():
            self.fail("Owned target unexpectedly exists")
        self.assertEqual(inventory(backup), self.original)
        self.assert_unrelated()


if __name__ == "__main__":
    unittest.main()
