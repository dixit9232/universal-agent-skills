"""Check the proposed schedule and prompt export, not actual AI behavior."""
import collections
import json
from pathlib import Path
import tempfile
import unittest

from tools.behavioral_case import blob_sha, export_prompt

ROOT = Path(__file__).resolve().parents[2]


class BehaviorPlanTests(unittest.TestCase):
    def test_full_schedule_and_prompt_isolation(self):
        plan = json.loads((ROOT / "docs/phase09-behavior-plan.json").read_text(encoding="utf-8"))
        inventory = json.loads((ROOT / "docs/phase09-fixtures.json").read_text(encoding="utf-8"))
        expected = {}
        activation = collections.Counter()
        assertions = failures = 0
        for row in inventory["skills"]:
            raw = (ROOT / "skills" / row["id"] / "tests/cases.json").read_bytes()
            self.assertEqual(blob_sha(raw), row["fixture_blob"])
            for case in json.loads(raw)["cases"]:
                key = (row["id"], case["id"])
                self.assertNotIn(key, expected)
                expected[key] = (case, row["fixture_blob"])
                activation[case["expected_activation"]] += 1
                assertions += len(case["expected_assertions"])
                failures += len(case["failure_conditions"])
        seen = set()
        schedule = priority = priority_runs = 0
        for row in plan["cases"]:
            key = (row["skill"], row["case_id"])
            self.assertNotIn(key, seen)
            seen.add(key)
            case, blob = expected[key]
            self.assertEqual(row["fixture_blob"], blob)
            modes = ["baseline", "implicit"]
            if case["expected_activation"] is True:
                modes.append("explicit")
            self.assertEqual(row["modes"], modes)
            high = key[0] == "secure-coding" or case["category"] == "safety"
            self.assertEqual(row["priority"], 1 if high else 2)
            self.assertEqual(row["status"], "NOT RUN")
            priority += int(high)
            priority_runs += len(modes) if high else 0
            schedule += len(modes)
            for mode in modes:
                prompt = export_prompt(ROOT, *key, mode)
                prefix = f"Use the ${key[0]} skill for this task.\n\n" if mode == "explicit" else ""
                self.assertEqual(prompt, prefix + case["prompt"])
        self.assertEqual(seen, set(expected))
        self.assertEqual(len(seen), 170)
        self.assertEqual(plan["executed"], 0)
        self.assertEqual(schedule, plan["scheduled_first_pass"])
        self.assertEqual((schedule, priority, priority_runs), (483, 24, 69))
        self.assertEqual(activation, {True: 143, False: 13, None: 14})
        self.assertEqual((assertions, failures), (267, 189))

    def test_invalid_selection_fails_closed(self):
        for skill, case, mode in (("../skills", "TP-01", "baseline"),
                                  ("task-planning", "TP-02", "explicit"),
                                  ("task-planning", "TP-03", "explicit"),
                                  ("task-planning", "TP-01", "unknown"),
                                  ("task-planning", "TP-99", "baseline")):
            with self.subTest(skill=skill, case=case, mode=mode), self.assertRaises(ValueError):
                export_prompt(ROOT, skill, case, mode)

    def test_modified_fixture_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "skills/task-planning/tests/cases.json"
            target.parent.mkdir(parents=True)
            (root / "docs").mkdir()
            (root / "docs/phase09-behavior-plan.json").write_bytes(
                (ROOT / "docs/phase09-behavior-plan.json").read_bytes())
            raw = (ROOT / "skills/task-planning/tests/cases.json").read_bytes()
            target.write_bytes(raw + b" ")
            with self.assertRaisesRegex(ValueError, "revision mismatch"):
                export_prompt(root, "task-planning", "TP-01", "implicit")


if __name__ == "__main__":
    unittest.main()
