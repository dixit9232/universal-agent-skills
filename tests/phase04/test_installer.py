"""Local multi-agent installer behavior; not native host discovery evidence."""
import contextlib
import copy
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest

from tools.installer import (
    InstallError, _Transaction, install, load_agents, main as installer_main,
    resolve_agents, uninstall, update,
)
from tools.uas import build, main as uas_main, relative

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "tests/fixtures/skills/valid/fixture-review"
SKILL_IDS = ("api-design", "code-review", "debugging", "secure-coding", "test-design")
REQUIRED = {"api-design": ["secure-coding", "test-design"]}


def dump(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def make_source(destination):
    """Create one small valid source for repeated installer validation tests."""
    for name in ("schemas", "registry", "research", "skills"):
        (destination / name).mkdir(parents=True)
    shutil.copyfile(ROOT / "schemas/skill.schema.json",
                    destination / "schemas/skill.schema.json")
    dump(destination / "registry/taxonomy.yaml", {
        "schema_version": "0.1.0",
        "domains": [
            {"id": "engineering", "parent_id": None},
            {"id": "engineering.fundamentals", "parent_id": "engineering"},
        ],
    })
    dump(destination / "research/sources.yaml", {
        "schema_version": "0.1.0",
        "sources": [{"id": "S01", "url": "https://agentskills.io/specification"}],
    })
    dump(destination / "registry/skill-catalog.yaml", {
        "schema_version": "0.1.0",
        "skills": [
            {"id": sid, "name": sid, "domain": "engineering.fundamentals",
             "maturity": "draft", "priority": "MVP", "reference_sources": ["S01"],
             "required_dependencies": REQUIRED.get(sid, []),
             "conditional_dependencies": [], "conflicts": []}
            for sid in SKILL_IDS
        ],
    })
    base_meta = json.loads((FIXTURE / "skill.yaml").read_text(encoding="utf-8"))
    for sid in SKILL_IDS:
        skill = destination / "skills" / sid
        (skill / "references").mkdir(parents=True)
        (skill / "tests").mkdir()
        (skill / "SKILL.md").write_text(
            "---\n"
            f"name: {sid}\n"
            f"description: Synthetic fixture skill {sid} for installer tests. "
            "Use only for local validation; not for production work.\n"
            "---\n"
            f"# Synthetic {sid}\n\n"
            "This is a fixture package. It is not a canonical release skill.\n\n"
            "## Workflow\n\n"
            "Read [guide](references/GUIDE.md), [sources](references/SOURCES.md) "
            "and [checks](references/VERIFY.md).\n\n"
            "## Limits\n\nThis fixture grants no permissions and performs no actions.\n",
            encoding="utf-8")
        for name in ("GUIDE.md", "SOURCES.md", "VERIFY.md"):
            (skill / "references" / name).write_text(
                f"# {name[:-3]}\n\nSynthetic fixture reference for {sid}.\n",
                encoding="utf-8")
        shutil.copyfile(FIXTURE / "tests/cases.json", skill / "tests/cases.json")
        meta = copy.deepcopy(base_meta)
        meta["id"] = sid
        meta["title"] = "Synthetic " + sid
        meta["required_dependencies"] = REQUIRED.get(sid, [])
        dump(skill / "skill.yaml", meta)


def state_of(base):
    return json.loads((base / ".uas/install-state.json").read_text(encoding="utf-8"))


class InstallerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source_temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.source_temp.cleanup)
        cls.source = Path(cls.source_temp.name).resolve()
        make_source(cls.source)
        _, registry, issues = build(str(cls.source))
        errors = [issue for issue in issues if issue.severity == "error"]
        assert not errors, errors
        cls.skill_ids = [row["id"] for row in registry["skills"]]

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.base = self.root / "project"
        self.base.mkdir()

    def cli(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = uas_main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_agent_adapters_cover_multiple_hosts_and_safe_paths(self):
        agents = load_agents()
        self.assertEqual(len(agents), 9)
        self.assertEqual(resolve_agents("claude-code", agents), ["claude"])
        self.assertEqual(resolve_agents("github-copilot,opencode", agents), ["copilot", "opencode"])
        self.assertEqual(len(resolve_agents("all", agents)), 9)
        self.assertEqual(agents["copilot"]["global_root"], ".copilot/skills")
        self.assertEqual(agents["claude"]["project_root"], ".claude/skills")
        seen_roots = set()
        for row in agents.values():
            for key in ("project_root", "global_root"):
                root = str(relative(row[key]))
                self.assertFalse(root.startswith("/"))
                self.assertNotIn("..", root.split("/"))
                seen_roots.add(root)
        self.assertEqual(len(seen_roots), 8)
        code, out, err = self.cli(["list-agents"])
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        self.assertIn("PASS: 9 agent adapters", out)
        self.assertIn("opencode", out)
        with self.assertRaises(InstallError) as caught:
            resolve_agents("unknown-agent", agents)
        self.assertEqual(caught.exception.code, "E_AGENT")

    def test_draft_guard_and_dry_run_write_nothing(self):
        with self.assertRaises(InstallError) as caught:
            install(self.source, self.base, "claude", ["api-design"])
        self.assertEqual(caught.exception.code, "E_RELEASE")
        self.assertFalse((self.base / ".claude").exists())
        self.assertFalse((self.base / ".uas").exists())
        report = install(self.source, self.base, "claude", ["api-design"], include_drafts=True,
                         dry_run=True)
        self.assertTrue(report["dry_run"])
        self.assertIn("DRY RUN: no files changed", report["lines"][0])
        self.assertIn("api-design", report["draft_skills"])
        self.assertFalse((self.base / ".claude").exists())
        self.assertFalse((self.base / ".uas").exists())

    def test_install_closure_projection_state_and_multiple_agents(self):
        (self.base / ".claude").mkdir()
        (self.base / ".claude/sentinel.txt").write_text("keep", encoding="utf-8")
        report = install(self.source, self.base, "claude,copilot", ["api-design"],
                         include_drafts=True)
        self.assertEqual(report["command"], "install")
        self.assertEqual(report["draft_skills"], ["api-design", "secure-coding", "test-design"])
        for root, agents in ((".claude/skills", ["claude"]),
                             (".github/skills", ["copilot"])):
            with self.subTest(root=root):
                self.assertTrue((self.base / root / "api-design/SKILL.md").is_file())
                self.assertTrue((self.base / root / "secure-coding/SKILL.md").is_file())
                self.assertTrue((self.base / root / "test-design/SKILL.md").is_file())
                files = sorted(p.relative_to(self.base / root).as_posix()
                               for p in (self.base / root).rglob("*") if p.is_file())
                self.assertEqual(files, [
                    "api-design/SKILL.md",
                    "api-design/references/GUIDE.md",
                    "api-design/references/SOURCES.md",
                    "api-design/references/VERIFY.md",
                    "secure-coding/SKILL.md",
                    "secure-coding/references/GUIDE.md",
                    "secure-coding/references/SOURCES.md",
                    "secure-coding/references/VERIFY.md",
                    "test-design/SKILL.md",
                    "test-design/references/GUIDE.md",
                    "test-design/references/SOURCES.md",
                    "test-design/references/VERIFY.md",
                ])
                for rel in files:
                    src = self.source / "skills" / rel
                    self.assertEqual((self.base / root / rel).read_bytes(), src.read_bytes())
                self.assertFalse((self.base / root / "api-design/skill.yaml").exists())
                self.assertFalse((self.base / root / "api-design/tests").exists())
        self.assertEqual((self.base / ".claude/sentinel.txt").read_text(encoding="utf-8"), "keep")
        state = state_of(self.base)
        self.assertEqual(list(state["roots"]), [".claude/skills", ".github/skills"])
        self.assertEqual(state["roots"][".claude/skills"]["agents"], ["claude"])
        self.assertEqual(state["roots"][".github/skills"]["agents"], ["copilot"])
        self.assertEqual(sorted(state["roots"][".claude/skills"]["skills"]),
                         ["api-design", "secure-coding", "test-design"])
        record = state["roots"][".claude/skills"]["skills"]["api-design"]
        self.assertEqual(record["maturity"], "draft")
        self.assertEqual(record["version"], "0.1.0")
        self.assertEqual(
            record["files"]["api-design/SKILL.md"],
            hashlib.sha256((self.base / ".claude/skills/api-design/SKILL.md").read_bytes()).hexdigest(),
        )
        self.assertFalse((self.base / ".claude/skills/api-design/tests").exists())
        self.assertEqual((self.base / ".claude/sentinel.txt").read_text(encoding="utf-8"), "keep")

    def test_install_without_dependencies_and_install_all(self):
        report = install(self.source, self.base, "claude", ["api-design"], include_drafts=True,
                         include_dependencies=False)
        self.assertEqual([r["skills"] for r in report["roots"]], [["api-design"]])
        self.assertFalse((self.base / ".claude/skills/secure-coding").exists())

        other = self.root / "all-project"
        other.mkdir()
        report = install(self.source, other, "all", ["all"], include_drafts=True)
        roots = report["roots"]
        self.assertEqual(len(roots), 7)
        by_root = {r["root"]: r for r in roots}
        self.assertEqual(by_root[".agents/skills"]["agents"], ["antigravity", "codex", "universal"])
        self.assertEqual(len(by_root[".agents/skills"]["skills"]), len(self.skill_ids))
        self.assertEqual(len(by_root[".claude/skills"]["skills"]), len(self.skill_ids))
        for aid in ("claude", "copilot", "cursor", "gemini", "windsurf", "opencode"):
            self.assertTrue(any(aid in r["agents"] for r in roots))
        state = state_of(other)
        self.assertEqual(state["roots"][".agents/skills"]["agents"],
                         ["antigravity", "codex", "universal"])

    def test_global_scope_uses_global_roots(self):
        home = self.root / "home"
        home.mkdir()
        report = install(self.source, home, "copilot,codex", ["code-review"],
                         include_drafts=True, global_scope=True)
        self.assertEqual([r["root"] for r in report["roots"]],
                         [".copilot/skills", ".agents/skills"])
        self.assertTrue((home / ".copilot/skills/code-review/SKILL.md").is_file())
        self.assertTrue((home / ".agents/skills/code-review/SKILL.md").is_file())

    def test_install_conflict_and_force_safety(self):
        target = self.base / ".claude/skills/code-review/SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_text("user file\n", encoding="utf-8")
        with self.assertRaises(InstallError) as caught:
            install(self.source, self.base, "claude", ["code-review"], include_drafts=True)
        self.assertEqual(caught.exception.code, "E_CONFLICT")
        self.assertEqual(target.read_text(encoding="utf-8"), "user file\n")
        self.assertFalse((self.base / ".uas").exists())

        report = install(self.source, self.base, "claude", ["code-review"], include_drafts=True,
                         force=True)
        self.assertIn(".claude/skills/code-review/SKILL.md", report["roots"][0]["written"])
        self.assertEqual(target.read_bytes(),
                         (self.source / "skills/code-review/SKILL.md").read_bytes())

        extra = self.base / ".claude/skills/code-review/notes.txt"
        extra.write_text("local note\n", encoding="utf-8")
        with self.assertRaises(InstallError) as caught:
            install(self.source, self.base, "claude", ["code-review"], include_drafts=True,
                    force=True)
        self.assertEqual(caught.exception.code, "E_CONFLICT")
        self.assertEqual(extra.read_text(encoding="utf-8"), "local note\n")

    def test_update_adds_and_removes_files_and_protects_edits(self):
        source = self.root / "source"
        shutil.copytree(self.source, source)
        install(source, self.base, "claude", ["code-review"], include_drafts=True)
        skill = source / "skills/code-review"
        extra = skill / "references/EXTRA.md"
        extra.write_text("# Extra reference\n\nLocal fixture reference.\n", encoding="utf-8")
        report = update(source, self.base, "claude", ["code-review"], include_drafts=True)
        installed_extra = self.base / ".claude/skills/code-review/references/EXTRA.md"
        self.assertTrue(installed_extra.is_file())
        self.assertIn(".claude/skills/code-review/references/EXTRA.md",
                      report["roots"][0]["written"])
        extra.unlink()
        report = update(source, self.base, "claude", ["code-review"], include_drafts=True)
        self.assertFalse(installed_extra.exists())
        self.assertIn(".claude/skills/code-review/references/EXTRA.md",
                      report["roots"][0]["removed"])

        installed = self.base / ".claude/skills/code-review/SKILL.md"
        installed.write_text(installed.read_text(encoding="utf-8") + "\nlocal edit\n",
                             encoding="utf-8")
        before = installed.read_bytes()
        with self.assertRaises(InstallError) as caught:
            update(source, self.base, "claude", ["code-review"], include_drafts=True)
        self.assertEqual(caught.exception.code, "E_CONFLICT")
        self.assertEqual(installed.read_bytes(), before)
        update(source, self.base, "claude", ["code-review"], include_drafts=True, force=True)
        self.assertEqual(installed.read_bytes(),
                         (self.source / "skills/code-review/SKILL.md").read_bytes())

    def test_uninstall_preserves_unrelated_and_removes_only_owned(self):
        install(self.source, self.base, "claude", ["code-review"], include_drafts=True)
        unrelated = self.base / ".claude/skills/code-review/unowned.txt"
        unrelated.write_text("preserve", encoding="utf-8")
        installed = self.base / ".claude/skills/code-review/SKILL.md"
        installed.write_text("edited", encoding="utf-8")
        with self.assertRaises(InstallError) as caught:
            uninstall(self.base, "claude")
        self.assertEqual(caught.exception.code, "E_CONFLICT")
        self.assertTrue(installed.is_file())
        report = uninstall(self.base, "claude", force=True)
        self.assertEqual(len(report["roots"][0]["removed"]), 4)
        self.assertFalse(installed.exists())
        self.assertTrue(unrelated.is_file())
        self.assertEqual(unrelated.read_text(encoding="utf-8"), "preserve")
        self.assertFalse((self.base / ".uas/install-state.json").exists())
        with self.assertRaises(InstallError) as caught:
            uninstall(self.base, "claude")
        self.assertEqual(caught.exception.code, "E_STATE")

    def test_shared_root_uninstall_keeps_files_for_other_agent(self):
        install(self.source, self.base, "codex,universal", ["code-review", "debugging"],
                include_drafts=True)
        with self.assertRaises(InstallError) as caught:
            uninstall(self.base, "codex", ["code-review"])
        self.assertEqual(caught.exception.code, "E_CONFLICT")
        self.assertTrue((self.base / ".agents/skills/code-review/SKILL.md").is_file())
        report = uninstall(self.base, "codex")
        self.assertTrue(report["roots"][0]["removed"] == [])
        state = state_of(self.base)
        self.assertEqual(state["roots"][".agents/skills"]["agents"], ["universal"])
        self.assertTrue((self.base / ".agents/skills/code-review/SKILL.md").is_file())
        uninstall(self.base, "universal")
        self.assertFalse((self.base / ".agents/skills").exists())
        self.assertFalse((self.base / ".uas").exists())

    def test_uninstall_all_cleans_roots_but_keeps_unrelated(self):
        install(self.source, self.base, "all", ["code-review"], include_drafts=True)
        keep = self.base / ".agents/skills/notes.txt"
        keep.write_text("keep", encoding="utf-8")
        report = uninstall(self.base, "all")
        self.assertEqual(len(report["roots"]), 7)
        self.assertTrue(keep.is_file())
        self.assertFalse((self.base / ".claude/skills").exists())
        self.assertEqual(list((self.base / ".agents/skills").iterdir()), [keep])
        self.assertFalse((self.base / ".uas").exists())

    def test_symlinks_state_and_bad_source_are_rejected_without_writes(self):
        try:
            outside = self.root / "outside"
            outside.mkdir()
            os.symlink(outside, self.base / ".claude", target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("directory symlinks unavailable")
        with self.assertRaises(InstallError) as caught:
            install(self.source, self.base, "claude", ["code-review"], include_drafts=True)
        self.assertEqual(caught.exception.code, "E_PATH")
        self.assertEqual(list(outside.iterdir()), [])
        self.assertFalse((self.base / ".uas").exists())

        clean = self.root / "clean"
        clean.mkdir()
        state_dir = clean / ".uas"
        state_dir.mkdir()
        (state_dir / "install-state.json").write_text("{not json", encoding="utf-8")
        with self.assertRaises(InstallError) as caught:
            install(self.source, clean, "claude", ["code-review"], include_drafts=True)
        self.assertEqual(caught.exception.code, "E_STATE")
        self.assertFalse((clean / ".claude").exists())

        source = self.root / "bad-source"
        shutil.copytree(self.source, source)
        (source / "skills/code-review/SKILL.md").write_text("broken", encoding="utf-8")
        target = self.root / "bad-target"
        target.mkdir()
        with self.assertRaises(InstallError) as caught:
            install(source, target, "claude", ["code-review"], include_drafts=True)
        self.assertEqual(caught.exception.code, "E_SOURCE")
        self.assertFalse((target / ".claude").exists())

    def test_transaction_rollback_restores_and_removes(self):
        existing = self.base / "existing.txt"
        existing.write_bytes(b"old")
        new_file = self.base / "new.txt"
        transaction = _Transaction()
        transaction.write(existing, b"new", hashlib.sha256(b"old").hexdigest())
        transaction.write(new_file, b"created", None)
        self.assertEqual(existing.read_bytes(), b"new")
        self.assertEqual(new_file.read_bytes(), b"created")
        transaction.rollback()
        self.assertEqual(existing.read_bytes(), b"old")
        self.assertFalse(new_file.exists())

    def test_cli_install_update_uninstall_and_errors(self):
        code, out, err = self.cli([
            "install", "--source", str(self.source), "--project", str(self.base),
            "--agent", "claude", "--skill", "code-review", "--include-drafts",
        ])
        self.assertEqual((code, err), (0, ""))
        self.assertIn("PASS: install complete", out)
        self.assertIn("DRAFT:", out)
        code, out, err = self.cli([
            "update", "--source", str(self.source), "--project", str(self.base),
            "--agent", "claude", "--include-drafts", "--no-dependencies", "--dry-run",
        ])
        self.assertEqual((code, err), (0, ""))
        self.assertIn("DRY RUN: no files changed", out)
        code, out, err = self.cli([
            "uninstall", "--project", str(self.base), "--agent", "claude", "--dry-run",
        ])
        self.assertEqual((code, err), (0, ""))
        self.assertIn("DRY RUN: no files changed", out)
        code, out, err = self.cli([
            "install", "--source", str(self.source), "--project", str(self.base),
            "--agent", "claude", "--skill", "code-review",
        ])
        self.assertEqual(code, 1)
        self.assertIn("E_RELEASE", err)
        code, out, err = self.cli([
            "install", "--source", str(self.source), "--project", str(self.base),
            "--agent", "missing", "--include-drafts",
        ])
        self.assertEqual(code, 1)
        self.assertIn("E_AGENT", err)
        with self.assertRaises(SystemExit) as caught:
            installer_main(["--help"])
        self.assertEqual(caught.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
