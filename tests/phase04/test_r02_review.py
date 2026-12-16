"""R02 review inventory and synthetic Git inspection regression.

These checks are not independent content review or agent evaluation.
"""
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


def load(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def git_blob(path):
    raw = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


class R02ReviewTests(unittest.TestCase):
    def test_review_inventory_matches_frozen_cases_and_skill_scope(self):
        review = load("docs/r02-review.json")
        frozen = {r["id"]: r for r in load("docs/phase09-fixtures.json")["skills"]}
        registry = {r["id"]: r for r in load("registry/registry.json")["skills"]}
        rows = review["skills"]
        self.assertEqual(len(rows), 12)
        self.assertEqual({r["id"] for r in rows}, set(frozen))
        self.assertEqual(set(registry), set(frozen))
        self.assertEqual({b: sum(r["batch"] == b for r in rows) for b in "ABCD"},
                         dict.fromkeys("ABCD", 3))
        self.assertEqual(sum(r["case_count"] for r in rows), 170)
        self.assertEqual(sum(len(r["reviewed_markdown"]) for r in rows), 53)
        self.assertEqual(sum(len(r["changed_markdown"]) for r in rows), 20)
        for row in rows:
            skill = row["id"]
            self.assertEqual(row["case_count"], frozen[skill]["case_count"])
            self.assertEqual(row["fixture_blob"], frozen[skill]["fixture_blob"])
            self.assertEqual(git_blob(ROOT / "skills" / skill / "tests/cases.json"),
                             row["fixture_blob"])
            paths = {p["path"] for p in row["reviewed_markdown"]}
            self.assertTrue(set(row["changed_markdown"]) <= paths)
            self.assertTrue(all(p.startswith("skills/" + skill + "/") and
                                (ROOT / p).is_file() for p in paths))

    def test_findings_traceable_without_acceptance_claims(self):
        review = load("docs/r02-review.json")
        source_ids = {s["id"] for s in load("research/sources.yaml")["sources"]}
        cases = {r["id"]: {c["id"] for c in load("skills/" + r["id"] +
                         "/tests/cases.json")["cases"]} for r in review["skills"]}
        findings = review["findings"]
        self.assertEqual(len(findings), 12)
        self.assertEqual(len({f["id"] for f in findings}), 12)
        self.assertEqual({f["skill"] for f in findings}, set(cases))
        for f in findings:
            self.assertTrue(f["affected_case_ids"])
            self.assertTrue(set(f["affected_case_ids"]) <= cases[f["skill"]])
            self.assertTrue(f["source_ids"])
            self.assertTrue(set(f["source_ids"]) <= source_ids)
        self.assertEqual(review["summary"]["release"], "NO-GO")
        for row in review["skills"]:
            self.assertEqual(row["independent_review"], "NOT RUN")
            self.assertEqual(row["assisted_cases_executed"], 0)
            self.assertEqual(row["native_sessions_executed"], 0)

    @unittest.skipUnless(os.name == "posix" and shutil.which("git"),
                         "requires POSIX shell and installed Git")
    def test_git_diff_blocks_text_conversion_helper(self):
        # Deliberately configured harmless helper, not an untrusted script.
        # Ignore user/system Git config and inherited GIT_* environment.
        with tempfile.TemporaryDirectory(prefix="uas-r02-git-") as directory:
            root = Path(directory)
            sentinel = root / "sentinel"
            helper = root / "helper.sh"
            helper.write_text('#!/bin/sh\nprintf invoked > "$SENTINEL_PATH"\n'
                              'cat "$1"\n', encoding="utf-8")
            helper.chmod(0o700)
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                       SENTINEL_PATH=str(sentinel))
            def git(*args):
                return subprocess.run(["git", *args], cwd=root, env=env,
                                      check=True, capture_output=True, text=True,
                                      timeout=15)
            git("init", "--quiet", "--template=")
            git("config", "user.name", "Synthetic Test")
            git("config", "user.email", "synthetic@example.invalid")
            git("config", "commit.gpgsign", "false")
            (root / ".gitattributes").write_text("demo diff=sentinel\n",
                                                 encoding="utf-8")
            (root / "demo").write_text("before\n", encoding="utf-8")
            git("add", ".gitattributes", "demo")
            git("commit", "--quiet", "-m", "synthetic baseline")
            (root / "demo").write_text("after\n", encoding="utf-8")
            git("config", "diff.sentinel.textconv", shlex.quote(str(helper)))
            git("diff", "--no-ext-diff", "--no-textconv", "--", "demo")
            git("diff", "--no-ext-diff", "--no-textconv", "--stat", "--", "demo")
            self.assertFalse(sentinel.exists())
            git("diff", "--", "demo")
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "invoked")


if __name__ == "__main__":
    unittest.main()
