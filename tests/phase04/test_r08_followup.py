"""R08 follow-up review integrity; not independent review or release acceptance."""
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def git_blob(path):
    raw = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


class R08FollowupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.review = load("docs/r08-review.json")
        cls.registry = load("registry/registry.json")
        cls.by_id = {row["id"]: row for row in cls.registry["skills"]}

    def test_review_covers_recorded_finding_ids(self):
        r02_ids = {row["id"] for row in load("docs/r02-review.json")["findings"]}
        r03_text = (ROOT / "docs/r03-verification.md").read_text(encoding="utf-8")
        r05_text = (ROOT / "docs/r05-verification.md").read_text(encoding="utf-8")
        qa_text = ((ROOT / "docs/phase09-verification.md").read_text(encoding="utf-8")
                   + (ROOT / "docs/phase09-audit.md").read_text(encoding="utf-8"))
        expected = (
            r02_ids
            | set(re.findall(r"R03-F\d{2}", r03_text))
            | set(re.findall(r"R05-F\d{2}", r05_text))
            | set(re.findall(r"QA-\d{2}", qa_text))
        )
        self.assertEqual(len(r02_ids), 12)
        self.assertEqual(len(expected), 24)
        rows = self.review["reviewed_findings"]
        self.assertEqual({row["id"] for row in rows}, expected)
        self.assertEqual(len(rows), self.review["summary"]["recorded_findings_reviewed"])
        for row in rows:
            self.assertTrue(row["source"].startswith("docs/"))
            self.assertTrue(row["disposition"].strip())

        defects = self.review["new_confirmed_defects"]
        self.assertEqual(len(defects), 1)
        defect = defects[0]
        self.assertEqual(defect["id"], "R08-F01")
        self.assertEqual(defect["location"], "tests/phase04/test_r05_security.py")
        self.assertIn("ConnectionResetError", defect["evidence"])
        self.assertTrue(defect["status"].startswith("CORRECTED"))
        self.assertEqual(self.review["summary"]["new_confirmed_defects"], 1)
        self.assertEqual(self.review["summary"]["new_confirmed_defects_fixed"], 1)
        self.assertEqual(self.review["summary"]["open_confirmed_defects"], 0)
        self.assertEqual(self.review["open_issue_snapshot"]["open_items"], 0)
        self.assertEqual(self.review["decision"], "NO-GO")

    def test_fix_scope_preserves_ids_cases_and_skill_content(self):
        summary = self.review["summary"]
        self.assertEqual(summary["skill_ids_changed"], [])
        self.assertEqual(summary["frozen_cases_changed"], 0)
        self.assertEqual(summary["skill_markdown_changed"], [])
        self.assertEqual(summary["metadata_changed"], [])
        self.assertEqual(len(self.registry["skills"]), 12)
        self.assertTrue(all(row["maturity"] == "draft" for row in self.registry["skills"]))
        self.assertEqual(sum(len(row["required_dependencies"]) for row in self.registry["skills"]), 7)
        self.assertEqual(sum(len(row["conditional_dependencies"]) for row in self.registry["skills"]), 1)

        frozen = load("docs/phase09-fixtures.json")
        total = 0
        for row in frozen["skills"]:
            path = ROOT / "skills" / row["id"] / "tests/cases.json"
            self.assertEqual(git_blob(path), row["fixture_blob"])
            cases = load("skills/" + row["id"] + "/tests/cases.json")["cases"]
            self.assertEqual(len(cases), row["case_count"])
            self.assertTrue(all(case["status"] == "NOT RUN" for case in cases))
            total += len(cases)
        self.assertEqual(total, 170)
        self.assertEqual(frozen["executed"], 0)

        metrics = load("docs/r07-metrics.json")
        for row in metrics["files"]:
            self.assertEqual(
                hashlib.sha256((ROOT / row["path"]).read_bytes()).hexdigest(),
                row["sha256"],
            )
        gaps = self.review["r04_evidence_gaps"]
        follow = load("docs/r04-assertion-followup.json")["summary"]
        self.assertEqual(gaps["partial_assertions"], follow["partial"])
        self.assertEqual(gaps["unavailable_assertions"], follow["not_run"])
        self.assertEqual(self.review["preservation"]["frozen_cases"], 170)
        self.assertEqual(self.review["preservation"]["release_skill_ids"], [])

    def test_readiness_report_and_acceptance_boundaries(self):
        ready = load("docs/r01-release-readiness.json")
        self.assertEqual(ready["decision"], "NO-GO")
        self.assertIs(ready["publication_authorized"], False)
        self.assertEqual(ready["release_skill_ids"], [])
        self.assertEqual(ready["dependencies"]["validated_edges"], 0)
        self.assertEqual(ready["dependencies"]["status"], "HOLD")
        self.assertEqual(ready["independent"]["skill_reviews_completed"], 0)
        phases = {row["id"]: row["status"] for row in ready["phases"]}
        self.assertIn("CONFIRMED TEST DEFECT", phases["R08"])
        self.assertIn("HOLD", phases["R08"])
        self.assertEqual(phases["R09"],
                         "CANDIDATE PACKAGING TOOLING IMPLEMENTED; RELEASE PACKAGING NOT RUN; HOLD")
        self.assertEqual(phases["R10"], "NOT STARTED")

        r08 = ready["r08"]
        self.assertEqual(r08["report"], "r08-verification.md")
        self.assertEqual(r08["manifest"], "r08-review.json")
        self.assertEqual(r08["new_confirmed_defects_fixed"], 1)
        self.assertEqual(r08["open_confirmed_defects"], 0)
        self.assertEqual(r08["frozen_cases_preserved"], 170)
        self.assertEqual(r08["skill_ids_changed"], 0)
        self.assertEqual(r08["independent_review"], "NOT RUN")
        self.assertEqual(r08["decision"], "NO-GO")
        self.assertEqual(r08["ci"]["status"], "NOT RUN")
        self.assertEqual(r08["regression_methods"], 176)

        report = ROOT / "docs/r08-verification.md"
        self.assertTrue(report.is_file())
        text = report.read_text(encoding="utf-8")
        for link in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", text):
            if "://" in link or link.startswith("#"):
                continue
            target = (report.parent / link.split("#", 1)[0]).resolve()
            with self.subTest(link=link):
                self.assertTrue(target.is_relative_to(ROOT.resolve()))
                self.assertTrue(target.is_file(), link)
        self.assertIn("NO-GO", text)
        self.assertIn("NOT RUN", text)


if __name__ == "__main__":
    unittest.main()
