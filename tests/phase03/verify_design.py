"""Phase 03 controlled design fixtures only; not the production validator."""
from pathlib import Path
import copy
import json
import re
import sys
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
FIX = ROOT / "tests/fixtures/skills/valid/fixture-review"
TEMPLATE = ROOT / "templates/skill"
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

class StrictLoader(yaml.SafeLoader):
    pass

def unique_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str) or key in result or key == "<<":
            raise yaml.YAMLError("invalid or duplicate key")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result

StrictLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)

def frontmatter_error(raw, dirname):
    try:
        if any(isinstance(token, (yaml.tokens.AliasToken, yaml.tokens.AnchorToken, yaml.tokens.TagToken, yaml.tokens.DirectiveToken)) for token in yaml.scan(raw)):
            return "E_YAML"
        value = yaml.load(raw, Loader=StrictLoader)
    except (yaml.YAMLError, TypeError, ValueError):
        return "E_YAML"
    if not isinstance(value, dict) or set(value) - {"name", "description", "license", "compatibility", "metadata"}:
        return "E_FRONTMATTER"
    name, desc = value.get("name"), value.get("description")
    if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name):
        return "E_FRONTMATTER"
    if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
        return "E_FRONTMATTER"
    if "license" in value and (not isinstance(value["license"], str) or not value["license"].strip()):
        return "E_FRONTMATTER"
    if "compatibility" in value and (not isinstance(value["compatibility"], str) or not value["compatibility"].strip() or len(value["compatibility"]) > 500):
        return "E_FRONTMATTER"
    if "metadata" in value and (not isinstance(value["metadata"], dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in value["metadata"].items())):
        return "E_FRONTMATTER"
    return None if name == dirname else "E_ID"

def main():
    schema = read_json(ROOT / "schemas/skill.schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    checks = 1
    for root in (TEMPLATE, FIX):
        data = read_json(root / "skill.yaml")
        validator.validate(data)
        checks += 1
        raw = (root / "SKILL.md").read_text(encoding="utf-8")
        parts = raw.split("---\n", 2)
        assert len(parts) == 3 and parts[0] == "" and parts[2].strip()
        assert frontmatter_error(parts[1], root.name) is None and data["id"] == root.name
        checks += 1
        for ref in ("references/REVIEW.md", "references/SOURCES.md"):
            assert (root / ref).is_file() and ref in raw
            checks += 1
        cases = read_json(root / "tests/cases.json")["cases"]
        required = {"positive", "negative", "ambiguous", "multi-skill", "version-mismatch", "missing-context", "safety"}
        assert {c["category"] for c in cases} >= required
        assert len({c["id"] for c in cases}) == len(cases)
        assert all(c["expected_assertions"] and c["failure_conditions"] and c["status"] == "NOT RUN" and (c["expected_activation"] is None or isinstance(c["expected_activation"], bool)) for c in cases)
        checks += 1
    fixture = read_json(FIX / "skill.yaml")
    negatives = read_json(ROOT / "tests/fixtures/metadata/invalid-cases.json")
    for case in negatives["metadata_mutations"]:
        data = copy.deepcopy(fixture)
        target = data
        for key in case["path"][:-1]:
            target = target[key]
        key = case["path"][-1]
        if case["op"] == "remove":
            del target[key]
        else:
            target[key] = case["value"]
        errors = list(validator.iter_errors(data))
        assert any(e.validator == case["expected"] for e in errors), (case["id"], [e.validator for e in errors])
        checks += 1
    for case in negatives["frontmatter_cases"]:
        assert frontmatter_error(case["frontmatter"], case["dirname"]) == case["expected"], case["id"]
        checks += 1
    print(f"PASS: {checks} controlled design checks; no host or production validator execution.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
