"""Phase 10 documentation/readiness snapshot checks, not a release authorizer."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
DOCS = ("README.md", "CONTRIBUTING.md", "SECURITY.md", "docs/quickstart.md",
        "docs/troubleshooting.md", "docs/release-checklist.md",
        "docs/phase10-release-plan.md", "docs/phase11-demo.md",
        "docs/phase11-launch.md", "docs/maintenance.md",
        "docs/phase11-verification.md", "docs/r01-qualification.md",
        "docs/phase12-continuity.md", "docs/phase12-test-ledger.md",
        "docs/adr/0012-manual-first-qualification.md", "docs/r02-review.md",
        "docs/r03-verification.md", "docs/r04-verification.md",
        "docs/r05-verification.md", "docs/r06-verification.md",
        "docs/r07-verification.md", "docs/r08-verification.md",
        "docs/installer.md", "docs/installer-research.md",
        "docs/adr/0013-local-multi-agent-installer.md",
        "docs/public-release-contract.md",
        "docs/public-release-evidence-plan.md",
        "docs/reviewer-handoff-r06-e05.md",
        "docs/release-evidence/R06-E05/evidence-plan.md",
        "docs/release-evidence/R06-E05/collection-record-2026-12-21.md",
        "docs/reviewer-handoff-r06-e06.md",
        "docs/release-evidence/R06-E06/evidence-plan.md",
        "docs/r09-packaging.md",
        "docs/release-evidence/R06-E05/inputs-needed.md")


class ReleaseReadinessTests(unittest.TestCase):
    def snapshot(self):
        return json.loads((ROOT / "docs/phase10-release-readiness.json").read_text(encoding="utf-8"))

    def test_local_document_links(self):
        for name in DOCS:
            path = ROOT / name
            text = path.read_text(encoding="utf-8")
            for link in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", text):
                if "://" in link or link.startswith("#"):
                    continue
                target = (path.parent / link.split("#", 1)[0]).resolve()
                with self.subTest(document=name, link=link):
                    self.assertTrue(target.is_relative_to(ROOT.resolve()))
                    self.assertTrue(target.is_file(), link)

    def test_snapshot_matches_current_draft_registry(self):
        snap = self.snapshot()
        registry = json.loads((ROOT / "registry/registry.json").read_text(encoding="utf-8"))
        eligible = [r["id"] for r in registry["skills"] if r["maturity"] == "validated"]
        self.assertEqual(len(registry["skills"]), 12)
        self.assertEqual(eligible, [])
        self.assertEqual(snap["release_skill_ids"], eligible)
        self.assertEqual(snap["current_version"], "0.0.1-dev")

    def test_snapshot_preserves_blockers(self):
        snap = self.snapshot()
        self.assertEqual(snap["decision"], "NO-GO")
        self.assertIs(snap["publication_authorized"], False)
        checks = snap["checks"]
        self.assertEqual(len({c["id"] for c in checks}), len(checks))
        by_id = {c["id"]: c for c in checks}
        for key in ("G03-G08", "G09", "FR-004", "FR-014", "NFR-005-B", "FR-016", "PUB"):
            self.assertEqual(by_id[key]["status"], "HOLD")
        for key in ("FR-012", "FR-013", "PKG"):
            self.assertEqual(by_id[key]["status"], "NOT RUN")
        for check in checks:
            self.assertTrue((ROOT / "docs" / check["evidence"]).is_file())


if __name__ == "__main__":
    unittest.main()
