"""R07 guidance measurements and Markdown structure checks; not token or behavior evaluation."""
import hashlib
import json
from pathlib import Path
import re
import unittest

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[2]


def load(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def skill_markdown():
    return sorted(Path("skills").glob("*/SKILL.md")) + sorted(
        Path("skills").glob("*/references/*.md")
    )


class R07GuidanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load("docs/r07-metrics.json")
        cls.rows = cls.data["files"]
        cls.summary = cls.data["summary"]

    def test_metric_inventory_matches_current_skill_markdown(self):
        actual = [path.as_posix() for path in skill_markdown()]
        self.assertEqual([row["path"] for row in self.rows], actual)
        self.assertEqual(len(self.rows), 53)
        self.assertEqual(len({row["path"] for row in self.rows}), 53)
        for row in self.rows:
            with self.subTest(path=row["path"]):
                path = ROOT / row["path"]
                raw = path.read_bytes()
                text = raw.decode("utf-8")
                self.assertEqual(row["role"], "main" if path.name == "SKILL.md" else "reference")
                self.assertEqual(row["skill"], Path(row["path"]).parts[1])
                self.assertEqual(row["bytes"], len(raw))
                self.assertEqual(row["lines"], len(text.splitlines()))
                self.assertEqual(row["sha256"], hashlib.sha256(raw).hexdigest())
                self.assertEqual(row["tokens"], "NOT RUN")
                if row["role"] == "main":
                    self.assertLessEqual(row["lines"], 250)

        main = [row for row in self.rows if row["role"] == "main"]
        refs = [row for row in self.rows if row["role"] == "reference"]
        self.assertEqual(len(main), 12)
        self.assertEqual(len(refs), 41)
        self.assertEqual(self.summary["markdown_files"], len(self.rows))
        self.assertEqual(self.summary["main_skill_files"], len(main))
        self.assertEqual(self.summary["reference_files"], len(refs))
        self.assertEqual(self.summary["total_bytes"], sum(row["bytes"] for row in self.rows))
        self.assertEqual(self.summary["total_lines"], sum(row["lines"] for row in self.rows))
        self.assertEqual(self.summary["main_skill_bytes"], sum(row["bytes"] for row in main))
        self.assertEqual(self.summary["main_skill_lines"], sum(row["lines"] for row in main))
        self.assertEqual(self.summary["main_skill_max_lines"], max(row["lines"] for row in main))
        self.assertEqual(self.summary["main_skill_max_bytes"], max(row["bytes"] for row in main))
        self.assertEqual(self.summary["main_skill_over_250_lines"],
                         sum(row["lines"] > 250 for row in main))
        self.assertEqual(self.summary["main_skill_over_250_lines"], 0)

    def test_unmeasured_tokens_and_behavior_are_not_claimed(self):
        self.assertEqual(self.data["decision"], "NO-GO")
        tokenizer = self.data["tokenizer"]
        self.assertEqual(tokenizer["status"], "NOT RUN")
        self.assertIsNone(tokenizer["approved_tokenizer"])
        self.assertTrue(tokenizer["reason"].strip())
        for key in ("tokens", "agent_latency", "agent_accuracy"):
            self.assertEqual(self.summary[key], "NOT RUN")
        self.assertTrue(self.data["limitations"])

        ready = load("docs/r01-release-readiness.json")
        self.assertEqual(ready["decision"], "NO-GO")
        self.assertIs(ready["publication_authorized"], False)
        self.assertEqual(ready["dependencies"]["validated_edges"], 0)
        self.assertEqual(ready["dependencies"]["status"], "HOLD")
        r07 = ready["r07"]
        self.assertEqual(r07["report"], "r07-verification.md")
        self.assertEqual(r07["manifest"], "r07-metrics.json")
        self.assertEqual(r07["markdown_files"], 53)
        self.assertEqual(r07["main_skill_files"], 12)
        self.assertEqual(r07["reference_files"], 41)
        self.assertEqual(r07["tokens"], "NOT RUN")
        self.assertEqual(r07["agent_latency"], "NOT RUN")
        self.assertEqual(r07["agent_accuracy"], "NOT RUN")
        self.assertEqual(r07["independent_review"], "NOT RUN")
        self.assertEqual(r07["decision"], "NO-GO")
        self.assertEqual(r07["ci"]["status"], "NOT RUN")
        phases = {row["id"]: row["status"] for row in ready["phases"]}
        self.assertIn("MAINTAINER GUIDANCE METRICS", phases["R07"])
        self.assertIn("NOT RUN", phases["R07"])

    def test_skill_markdown_raw_and_parsed_structure(self):
        parser = MarkdownIt("commonmark", {"html": True})
        for row in self.rows:
            with self.subTest(path=row["path"]):
                text = (ROOT / row["path"]).read_text(encoding="utf-8")
                self.assertTrue(text.endswith("\n"))
                tokens = parser.parse(text)
                h1 = 0
                previous = 0
                raw_html = 0
                for token in tokens:
                    if token.type == "heading_open":
                        level = int(token.tag[1])
                        h1 += int(level == 1)
                        if previous:
                            self.assertLessEqual(level, previous + 1,
                                                 "heading level skips in " + row["path"])
                        previous = level
                    elif token.type in ("html_block", "html_inline"):
                        raw_html += 1
                    elif token.type == "image":
                        self.assertTrue(token.content.strip(),
                                        "image needs alt text in " + row["path"])
                self.assertEqual(h1, 1, "expected one H1 in " + row["path"])
                self.assertEqual(raw_html, 0, "raw HTML in " + row["path"])

    def test_report_links_and_scope_boundaries(self):
        report = ROOT / "docs/r07-verification.md"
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
