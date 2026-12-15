"""Check the advisory workflow library, not runtime execution."""
import copy
import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        schema = json.loads((ROOT / "schemas/workflow.schema.json").read_text())
        Draft202012Validator.check_schema(schema)
        self.validator = Draft202012Validator(schema)
        self.data = json.loads((ROOT / "workflows/catalog.json").read_text())

    def test_shape(self):
        self.validator.validate(self.data)
        self.assertEqual(len(self.data["workflows"]), 12)

    def test_dependencies_and_order(self):
        ids = {w["id"] for w in self.data["workflows"]}
        self.assertEqual(len(ids), len(self.data["workflows"]))
        for workflow in self.data["workflows"]:
            self.assertTrue(set(workflow["dependencies"]) <= ids - {workflow["id"]})
            seen = set()
            for step in workflow["steps"]:
                self.assertNotIn(step["id"], seen)
                self.assertTrue(set(step["depends_on"]) <= seen)
                seen.add(step["id"])

    def test_invalid_execution(self):
        bad = copy.deepcopy(self.data)
        bad["workflows"][0]["execution"] = "automatic"
        self.assertFalse(self.validator.is_valid(bad))

    def test_missing_rollback(self):
        bad = copy.deepcopy(self.data)
        del bad["workflows"][0]["rollback"]
        self.assertFalse(self.validator.is_valid(bad))


if __name__ == "__main__":
    unittest.main()
