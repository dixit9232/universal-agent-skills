"""Scoped NFR-007 validator benchmark; synthetic copies are never published."""
import json
import math
import os
from pathlib import Path
import platform
import shutil
import statistics
import tempfile
import time

from tools.uas import build

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests/fixtures/skills/valid/fixture-review"


def write(path, data):
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8")


def make_fixture(root, count):
    for part in ("schemas", "registry", "research", "skills"):
        (root / part).mkdir()
    shutil.copyfile(ROOT / "schemas/skill.schema.json", root / "schemas/skill.schema.json")
    write(root / "registry/taxonomy.yaml", {"schema_version": "0.1.0", "domains": [
        {"id": "engineering", "parent_id": None},
        {"id": "engineering.fundamentals", "parent_id": "engineering"}]})
    write(root / "research/sources.yaml", {"schema_version": "0.1.0", "sources": [
        {"id": "S01", "url": "https://agentskills.io/specification"}]})
    catalog = []
    for n in range(count):
        name = f"fixture-review-{n:04d}"
        dst = root / "skills" / name
        shutil.copytree(FIX, dst)
        md = dst / "SKILL.md"
        md.write_text(md.read_text(encoding="utf-8").replace("name: fixture-review", "name: " + name),
                      encoding="utf-8")
        metadata = json.loads((dst / "skill.yaml").read_text(encoding="utf-8"))
        metadata["id"] = name
        write(dst / "skill.yaml", metadata)
        case_file = dst / "tests/cases.json"
        cases = json.loads(case_file.read_text(encoding="utf-8"))
        for case in cases["cases"]:
            case["id"] = f"B{n:04d}-" + case["id"]
        write(case_file, cases)
        catalog.append({"id": name, "name": name, "domain": metadata["domain"],
                        "maturity": "draft", "reference_sources": ["S01"],
                        "required_dependencies": [], "conditional_dependencies": [], "conflicts": []})
    write(root / "registry/skill-catalog.yaml", {"schema_version": "0.1.0", "skills": catalog})


def measure(root, count, repeats, scope):
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        _, registry, issues = build(root)
        elapsed = time.perf_counter() - start
        if len(registry["skills"]) != count or any(i.severity == "error" for i in issues):
            raise ValueError("benchmark fixture failed structural validation")
        samples.append(elapsed)
    p95 = sorted(samples)[math.ceil(.95 * len(samples)) - 1]
    result = {"skills": count, "scope": scope, "samples_seconds": [round(x, 6) for x in samples],
              "median_seconds": round(statistics.median(samples), 6), "p95_seconds": round(p95, 6),
              "p95_method": "nearest-rank; limited sample calibration"}
    if count == 100:
        result["proposed_target_seconds"] = 5
        result["target_met"] = p95 <= 5
    print("BENCHMARK_ROW " + json.dumps(result, sort_keys=True), flush=True)


def main():
    print("BENCHMARK_ENV " + json.dumps({"os": platform.platform(), "machine": platform.machine(),
          "python": platform.python_version(), "logical_cpu_count": os.cpu_count()}), flush=True)
    measure(ROOT, 12, 5, "actual canonical drafts")
    for count, repeats in ((100, 5), (1000, 3)):
        with tempfile.TemporaryDirectory(prefix="uas-benchmark-") as directory:
            root = Path(directory).resolve()
            make_fixture(root, count)
            measure(root, count, repeats, "synthetic educational fixture copies")


if __name__ == "__main__":
    main()
