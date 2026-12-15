"""Small deterministic style/syntax check for contributor Python sources."""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    failures = []
    paths = sorted([*ROOT.glob("tools/*.py"), *ROOT.glob("tests/phase04/*.py")])
    for path in paths:
        relative = path.relative_to(ROOT).as_posix()
        data = path.read_bytes()
        try:
            text = data.decode("utf-8")
            ast.parse(text, filename=relative)
        except (UnicodeError, SyntaxError):
            failures.append(f"{relative}: invalid UTF-8 or syntax")
            continue
        if b"\r" in data or not data.endswith(b"\n"):
            failures.append(f"{relative}: use LF and final newline")
        for n, line in enumerate(text.splitlines(), 1):
            if line.rstrip() != line or "\t" in line[:len(line) - len(line.lstrip())]:
                failures.append(f"{relative}:{n}: trailing whitespace or tab indentation")
    for failure in failures:
        print(failure)
    if not failures:
        print(f"PASS: style and syntax for {len(paths)} Python files")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
