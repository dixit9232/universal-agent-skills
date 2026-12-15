"""Optional upstream-format comparison. Not an agent behavior test."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = "83021e2be457a9b6679148719c1f6074f0ad975e"


def main():
    from skills_ref import validate, __version__
    import skills_ref
    source = Path(sys.argv[1]).resolve()
    if not Path(skills_ref.__file__).resolve().is_relative_to(source / "skills-ref/src"):
        raise SystemExit("Unexpected reference import")
    head = subprocess.check_output(["git", "-C", str(source), "rev-parse", "HEAD"],
                                   text=True).strip()
    if head != UPSTREAM:
        raise SystemExit("Upstream revision mismatch")
    entries = sorted((ROOT / "skills").iterdir())
    if any(p.is_symlink() or (not p.is_dir() and p.name != "README.md") for p in entries):
        raise SystemExit("Unexpected canonical entry")
    skills = [p for p in entries if p.is_dir()]
    if len(skills) != 12:
        raise SystemExit("Unexpected canonical inventory")
    failures = 0
    for path in skills:
        errors = validate(path)
        failures += bool(errors)
        print("REFERENCE_ROW " + json.dumps({"skill": path.name, "errors": len(errors),
              "status": "FAIL" if errors else "PASS"}, sort_keys=True))
        for error in errors:
            print("REFERENCE_ERROR " + json.dumps(str(error)[:300]))
    print("REFERENCE_SUMMARY " + json.dumps({"revision": head, "version": __version__,
          "skills": len(skills), "passed": len(skills) - failures, "failed": failures}))
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
