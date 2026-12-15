"""Verify the subject-facing subset excludes evaluation and controller artifacts."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from tools.uas import Workspace, frontmatter, links

ROOT = Path(__file__).resolve().parents[2]


class ReleaseIsolationTests(unittest.TestCase):
    def test_agent_facing_projection_resolves_local_links(self):
        registry = json.loads((ROOT / "registry/registry.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory(prefix="uas-subject-") as directory:
            root = Path(directory).resolve()
            (root / "skills").mkdir()
            ws = Workspace(root)
            for row in registry["skills"]:
                skill = row["id"]
                with self.subTest(skill=skill):
                    src = ROOT / "skills" / skill
                    dst = root / "skills" / skill
                    dst.mkdir()
                    shutil.copyfile(src / "SKILL.md", dst / "SKILL.md")
                    shutil.copytree(src / "references", dst / "references")
                    base = "skills/" + skill
                    self.assertEqual({p.name for p in dst.iterdir()}, {"SKILL.md", "references"})
                    main = base + "/SKILL.md"
                    _, body = frontmatter(ws.read(main), main, skill)
                    links(ws, main, body, base)
                    for path in (dst / "references").rglob("*.md"):
                        rel = path.relative_to(root).as_posix()
                        links(ws, rel, ws.read(rel, 2 * 1024 * 1024), base)
                    for path in dst.rglob("*.md"):
                        self.assertNotIn("tests/cases.json", path.read_text(encoding="utf-8"))
                    self.assertFalse((dst / "tests").exists())
                    self.assertFalse((dst / "skill.yaml").exists())

    def test_historical_recovery_manifest_integrity(self):
        evidence = json.loads((ROOT / "docs/phase12-recovery-manifest.json").read_text(encoding="utf-8"))
        rows = evidence["files"]
        summary = evidence["summary"]
        self.assertEqual(len(rows), summary["files"])
        self.assertEqual(sum(r["bytes"] for r in rows), summary["bytes"])
        self.assertEqual([r["path"] for r in rows], sorted({r["path"] for r in rows}))
        self.assertEqual(hashlib.sha256(json.dumps(rows, sort_keys=True,
                         separators=(",", ":")).encode()).hexdigest(),
                         summary["inventory_sha256"])
        self.assertTrue(summary["history_restored"])
        self.assertTrue(summary["validation_passed"])


if __name__ == "__main__":
    unittest.main()
