"""R04 target evidence integrity, not release acceptance."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def blob(path):
    raw = (ROOT / path).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


class R04EvidenceTests(unittest.TestCase):
    def test_followup_covers_exact_original_missing_assertions(self):
        expected = {}
        for batch in load("docs/r03-results.json")["batches"]:
            for r in load("docs/" + batch["path"])["records"]:
                for i, a in enumerate(r["assertions"]):
                    if a["status"] == "NOT RUN":
                        expected[(r["case_id"], i)] = (r["skill"], r["fixture_blob"], a["expect"])
        follow = load("docs/r04-assertion-followup.json")
        rows = follow["assertions"]
        self.assertEqual(len(rows), 35)
        self.assertEqual(len({r["case_id"] for r in rows}), 30)
        self.assertEqual(len({(r["case_id"], r["assertion_index"]) for r in rows}), 35)
        self.assertEqual({(r["case_id"], r["assertion_index"]):
                          (r["skill"], r["fixture_blob"], r["expect"]) for r in rows}, expected)
        for row in rows:
            self.assertEqual(row["r03_status"], "NOT RUN")
            self.assertEqual(row["original_application_acceptance"], "NOT RUN")
            self.assertEqual(row["independent_acceptance"], "NOT RUN")
            self.assertTrue(row["limitation"].strip())
        for key, status in (("scoped", "SCOPED SYNTHETIC EVIDENCE"),
                            ("partial", "PARTIAL SYNTHETIC EVIDENCE"),
                            ("not_run", "NOT RUN")):
            self.assertEqual(follow["summary"][key],
                             sum(r["r04_disposition"] == status for r in rows))

    def test_sources_observations_and_acceptance_boundaries(self):
        ci = load("docs/r04-ci-evidence.json")
        local = load("docs/r04-local-evidence.json")
        for item in ci["sources"]:
            self.assertEqual(blob(item["path"]), item["blob"])
        self.assertEqual(blob("docs/" + ci["local_evidence"]["path"]),
                         ci["local_evidence"]["blob"])
        observations = {"local": set(), "ci": set(), "engine": set()}
        for run in local["runs"]:
            self.assertEqual(run["exit_code"], 0)
            observations["local"].update(x["case"] for x in run["observations"])
        for job in ci["structural"]["jobs"]:
            if job["conclusion"] == "success":
                self.assertTrue(job["checkout_verified"])
                self.assertEqual(job["methods"], 152)
                self.assertEqual(len(job["target_rows"]), 9)
                observations["ci"].update(x["case"] for x in job["target_rows"])
        for job in ci["engine"]["jobs"]:
            self.assertTrue(job["checkout_verified"])
            self.assertEqual(job["observation"]["status"], "PASS")
            observations["engine"].add(job["observation"]["case"])
        follow = load("docs/r04-assertion-followup.json")
        for row in follow["assertions"]:
            if row["r04_disposition"] == "NOT RUN":
                self.assertIsNone(row["evidence_category"])
                self.assertIsNone(row["observation_key"])
            else:
                self.assertIn(row["observation_key"], observations[row["evidence_category"]])
        ready = load("docs/r01-release-readiness.json")
        self.assertEqual(ready["gates"]["actual_applicable_target_tests"], "HOLD")
        self.assertEqual(ready["r04"]["scoped_assertions"], follow["summary"]["scoped"])
        self.assertEqual(ready["r04"]["partial_assertions"], follow["summary"]["partial"])
        self.assertEqual(ready["r04"]["unavailable_assertions"], follow["summary"]["not_run"])
        self.assertEqual(ready["r04"]["original_application_acceptances"], 0)
        self.assertEqual(ready["decision"], "NO-GO")
        self.assertFalse(ready["publication_authorized"])


if __name__ == "__main__":
    unittest.main()
