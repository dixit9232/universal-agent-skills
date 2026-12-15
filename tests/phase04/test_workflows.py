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

    def assert_graph_valid(self, data):
        self.validator.validate(data)
        workflows = data["workflows"]
        ids = {w["id"] for w in workflows}
        self.assertEqual(len(ids), len(workflows), "Duplicate workflow ID")
        pending = {}
        for workflow in workflows:
            key = workflow["id"]
            dependencies = set(workflow["dependencies"])
            self.assertTrue(dependencies <= ids - {key}, "Invalid workflow dependency")
            pending[key] = dependencies
            seen = set()
            for step in workflow["steps"]:
                self.assertNotIn(step["id"], seen, "Duplicate stage ID")
                self.assertTrue(set(step["depends_on"]) <= seen, "Invalid stage order")
                seen.add(step["id"])

        # Static graph check only: never interpret actions, conditions or authority.
        while pending:
            ready = sorted(key for key, deps in pending.items() if not deps)
            self.assertTrue(ready, "Workflow dependency cycle")
            for key in ready:
                del pending[key]
            for deps in pending.values():
                deps.difference_update(ready)

    def test_dependencies_and_order(self):
        self.assert_graph_valid(self.data)

    def test_acyclic_cross_workflow_dependencies(self):
        data = copy.deepcopy(self.data)
        a, b, c = data["workflows"][:3]
        b["dependencies"] = [a["id"]]
        c["dependencies"] = [b["id"]]
        self.assert_graph_valid(data)

    def test_cross_workflow_cycle(self):
        data = copy.deepcopy(self.data)
        a, b, c = data["workflows"][:3]
        a["dependencies"] = [c["id"]]
        b["dependencies"] = [a["id"]]
        c["dependencies"] = [b["id"]]
        with self.assertRaisesRegex(AssertionError, "Workflow dependency cycle"):
            self.assert_graph_valid(data)

    def test_self_or_missing_workflow_dependency(self):
        for target in (self.data["workflows"][0]["id"], "absent-workflow"):
            with self.subTest(target=target):
                data = copy.deepcopy(self.data)
                data["workflows"][0]["dependencies"] = [target]
                with self.assertRaisesRegex(AssertionError, "Invalid workflow dependency"):
                    self.assert_graph_valid(data)

    def test_duplicate_workflow_id(self):
        data = copy.deepcopy(self.data)
        data["workflows"][1]["id"] = data["workflows"][0]["id"]
        with self.assertRaisesRegex(AssertionError, "Duplicate workflow ID"):
            self.assert_graph_valid(data)

    def test_duplicate_stage_id(self):
        data = copy.deepcopy(self.data)
        steps = data["workflows"][0]["steps"]
        steps[1]["id"] = steps[0]["id"]
        with self.assertRaisesRegex(AssertionError, "Duplicate stage ID"):
            self.assert_graph_valid(data)

    def test_self_forward_or_missing_stage_dependency(self):
        for target in ("S1", "S2", "S99"):
            with self.subTest(target=target):
                data = copy.deepcopy(self.data)
                data["workflows"][0]["steps"][0]["depends_on"] = [target]
                with self.assertRaisesRegex(AssertionError, "Invalid stage order"):
                    self.assert_graph_valid(data)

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
