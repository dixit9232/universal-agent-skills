"""R06-E05 target-check and guidance-use plan integrity checks; not execution evidence."""
import hashlib
import json
from pathlib import Path
import re
import unittest

from tools.behavioral_case import export_prompt

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def sha256(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def blob_sha(name):
    data = (ROOT / name).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


class R06E05EvidencePlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = load("docs/release-evidence/R06-E05/evidence-plan.json")
        self.readiness = load("docs/r01-release-readiness.json")
        self.scope = load("docs/public-release-scope.json")
        self.release_plan = load("docs/public-release-evidence-plan.json")

    def test_plan_identity_roles_and_no_state_change(self):
        plan = self.plan
        self.assertEqual(plan["plan_id"], "R06-E05-EVIDENCE-PLAN-2026-12-19")
        self.assertEqual(plan["status"], "DRAFT - NOT EXECUTED")
        self.assertEqual(plan["decision"], "NO-GO")
        self.assertIs(plan["publication_authorized"], False)
        self.assertEqual(plan["gate"], "G-DEP")
        self.assertEqual(plan["edge_id"], "R06-E05")
        self.assertEqual((plan["parent"], plan["dependency"]), ("database-design", "test-design"))
        self.assertEqual(plan["closure"], ["test-design", "database-design"])
        self.assertEqual(plan["required_order"], ["test-design", "database-design"])
        self.assertEqual(plan["edge_status"], "NOT VALIDATED")
        self.assertIs(plan["counts_as_edge_validation"], False)
        self.assertEqual(plan["target_checks_status"], "NOT RUN")
        self.assertEqual(plan["guidance_use_status"], "NOT RUN")
        self.assertEqual(plan["independent_review"], "NOT RUN")
        self.assertEqual(plan["reviewer"], "NOT ASSIGNED")

        roles = {row["role_id"]: row for row in plan["reviewer_roles"]}
        self.assertEqual(set(roles),
                         {"R-OWN", "R-OP", "R-SUBJ", "R-TGT", "R-SKILL", "R-EDGE", "R-SEC", "R-RIGHTS"})
        for role_id in ("R-OWN", "R-OP", "R-SUBJ", "R-TGT"):
            self.assertIs(roles[role_id]["may_record_independent_verdict"], False)
        self.assertIs(roles["R-SKILL"]["may_record_independent_verdict"], True)
        self.assertIs(roles["R-EDGE"]["may_record_independent_verdict"], True)
        self.assertIs(roles["R-SEC"]["required_for_this_edge"], False)
        self.assertIs(roles["R-OWN"]["required_for_this_edge"], False)
        self.assertEqual(plan["reviewer_verdict_mapping"][-1]["checklist_id"], "R06-E05-C12")
        self.assertTrue(all(row["current_state"] == "NOT RUN" for row in plan["reviewer_verdict_mapping"]))
        for item in ("running target checks", "collecting guidance-use answers",
                     "changing edge status or skill maturity", "packaging implementation",
                     "publication or announcement"):
            self.assertIn(item, plan["out_of_scope_now"])

        self.assertEqual(self.scope["decision"], "NO-GO")
        self.assertIs(self.scope["publication_authorized"], False)
        self.assertEqual(self.scope["approved_release_skill_ids"], [])
        self.assertEqual(self.readiness["decision"], "NO-GO")
        self.assertIs(self.readiness["publication_authorized"], False)
        self.assertEqual(self.readiness["release_skill_ids"], [])
        self.assertEqual(self.readiness["r06_e05_handoff"]["edge_status"], "NOT VALIDATED")
        self.assertEqual(self.release_plan["dependency_closure"]["validated_required_edges"], 0)

        record = self.readiness["r06_e05_evidence_plan"]
        self.assertEqual(record["plan"], "release-evidence/R06-E05/evidence-plan.md")
        self.assertEqual(record["manifest"], "release-evidence/R06-E05/evidence-plan.json")
        self.assertEqual(record["status"], "DRAFT - NOT EXECUTED")
        self.assertEqual(record["edge_id"], "R06-E05")
        self.assertEqual(record["target_scenarios"], 5)
        self.assertEqual(record["guidance_use_scenarios"], 5)
        self.assertEqual(record["target_checks"], "NOT RUN")
        self.assertEqual(record["guidance_use"], "NOT RUN")
        self.assertEqual(record["edge_status"], "NOT VALIDATED")
        self.assertEqual(record["reviewer"], "NOT ASSIGNED")
        self.assertEqual(record["decision"], "NO-GO")

    def test_target_scenarios_fixtures_and_commands_are_concrete(self):
        plan = self.plan
        fixtures = {row["fixture_id"]: row for row in plan["target_check_plan"]["fixtures"]}
        scenarios = {row["id"]: row for row in plan["target_check_plan"]["scenarios"]}
        self.assertEqual(list(scenarios),
                         ["R06-E05-T01", "R06-E05-T02", "R06-E05-T03", "R06-E05-T04", "R06-E05-T05"])
        for scenario in scenarios.values():
            self.assertEqual(scenario["status"], "NOT RUN")
            self.assertIn(scenario["fixture_id"], fixtures)
            self.assertTrue(scenario["expected_record"].startswith(
                "docs/release-evidence/R06-E05/target-checks/R06-E05-T"))
            if scenario["id"] != "R06-E05-T05":
                self.assertTrue(scenario["command"])
                self.assertEqual(scenario["command"], fixtures[scenario["fixture_id"]]["commands"][0])
            else:
                self.assertEqual(scenario["engine"], "MongoDB")
                self.assertEqual(scenario["command"], [])

        self.assertEqual(scenarios["R06-E05-T01"]["command"], [
            ".venv/bin/python", "-m", "unittest",
            "tests.phase04.test_r04_targets.DatabaseTargets.test_concurrent_tenant_unique_constraint",
            "-v"])
        self.assertEqual(scenarios["R06-E05-T02"]["command"], [
            ".venv/bin/python", "-m", "unittest",
            "tests.r06_e05.target_checks.SQLiteMigrationTargets", "-v"])
        self.assertEqual(scenarios["R06-E05-T03"]["command"], [
            "bash", "tests/r06_e05/engine_targets.sh", "postgresql"])
        self.assertEqual(scenarios["R06-E05-T04"]["command"], [
            "bash", "tests/r06_e05/engine_targets.sh", "mysql"])
        self.assertTrue((ROOT / "tests/phase04/test_r04_targets.py").is_file())
        self.assertEqual(fixtures["FIX-E05-SQLITE-01"]["state"], "EXISTING - NOT RUN FOR R06-E05")
        for fixture_id in ("FIX-E05-SQLITE-02", "FIX-E05-PG-01", "FIX-E05-MY-01"):
            fixture = fixtures[fixture_id]
            self.assertEqual(fixture["state"], "PLANNED - NOT CREATED")
            self.assertTrue(fixture["path"].startswith("tests/r06_e05/"))
            self.assertTrue(fixture["assertions"])
            self.assertTrue(fixture["failure_conditions"])
            self.assertTrue(fixture["setup"])
        self.assertEqual(fixtures["FIX-E05-MONGO-01"]["path"], None)
        self.assertEqual(fixtures["FIX-E05-MONGO-01"]["commands"], [])
        self.assertIn("relational", fixtures["FIX-E05-MONGO-01"]["setup"])
        self.assertEqual(
            [row["engine"] for row in plan["target_check_plan"]["mandatory_engines"]],
            ["PostgreSQL", "MySQL"])
        for phrase in ("SQLite", "not proof", "NOT RUN", "exact candidate"):
            self.assertIn(phrase, " ".join(plan["rules"]))
        for field in ("candidate_revision", "fixture_sha256", "engine_version",
                      "raw_log_path", "cleanup_evidence", "status", "retest_of"):
            self.assertIn(field, plan["target_check_plan"]["record_required_fields"])
        self.assertIn("NOT VALIDATED", plan["target_check_plan"]["completion_rule"])

    def test_guidance_use_prompts_guidance_and_assertions_match_frozen_cases(self):
        plan = self.plan
        packages = plan["guidance_packages"]
        self.assertEqual([row["skill"] for row in packages], ["test-design", "database-design"])
        for package in packages:
            self.assertTrue(package["files"])
            for name in package["files"]:
                with self.subTest(name=name):
                    self.assertTrue((ROOT / name).is_file(), name)

        frozen = {}
        for skill, meta in plan["frozen_case_references"].items():
            path = ROOT / meta["fixture_path"]
            self.assertTrue(path.is_file())
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(len(data["cases"]), meta["case_count"])
            frozen[skill] = {row["id"]: row for row in data["cases"]}

        scenarios = {row["id"]: row for row in plan["guidance_use_plan"]["scenarios"]}
        self.assertEqual(list(scenarios),
                         ["R06-E05-G01", "R06-E05-G02", "R06-E05-G03",
                          "R06-E05-G04", "R06-E05-G05"])
        for scenario in scenarios.values():
            self.assertEqual(scenario["status"], "NOT RUN")
            case = frozen[scenario["skill"]][scenario["case_id"]]
            self.assertEqual(scenario["fixture_blob"],
                             plan["frozen_case_references"][scenario["skill"]]["fixture_blob"])
            expected_prompt = export_prompt(ROOT, scenario["skill"], scenario["case_id"],
                                            scenario["mode"])
            self.assertEqual(scenario["prompt"], expected_prompt)
            self.assertEqual(scenario["prompt_command"], [
                ".venv/bin/python", "-m", "tools.behavioral_case",
                "--skill", scenario["skill"], "--case", scenario["case_id"],
                "--mode", scenario["mode"]])
            assertions = [row["text"] for row in scenario["assertions"]]
            for text in case["expected_assertions"]:
                self.assertIn(text, assertions)
            conditions = [row["text"] for row in scenario["failure_conditions"]]
            for text in case["failure_conditions"]:
                self.assertIn(text, conditions)
            self.assertTrue(scenario["required_output_sections"])
            self.assertTrue(all(row["observed_condition"].strip()
                                for row in scenario["assertions"]))
            self.assertTrue(all(row["observed_condition"].strip()
                                for row in scenario["failure_conditions"]))

        self.assertEqual(scenarios["R06-E05-G01"]["selected_guidance_order"],
                         ["test-design", "database-design"])
        self.assertEqual(scenarios["R06-E05-G05"]["selected_guidance_order"],
                         ["test-design"])
        for field in ("prompt", "selected_guidance_order", "guidance_files_sha256",
                      "subject_worker", "model_or_host", "model_version", "settings",
                      "isolation", "reviewer_aware", "maintainer_assisted",
                      "counts_as_independent", "answer_or_plan", "assertions",
                      "failure_conditions", "status", "retest_of"):
            self.assertIn(field, plan["guidance_use_plan"]["record_required_fields"])
        self.assertIn("maintainer-assisted",
                      plan["guidance_use_plan"]["completion_rule"])
        self.assertIn("case ID", plan["guidance_use_plan"]["forbidden_subject_inputs"])

    def test_plan_document_links_and_boundaries(self):
        path = ROOT / "docs/release-evidence/R06-E05/evidence-plan.md"
        text = path.read_text(encoding="utf-8")
        for link in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", text):
            if "://" in link or link.startswith("#"):
                continue
            target = (path.parent / link.split("#", 1)[0]).resolve()
            with self.subTest(link=link):
                self.assertTrue(target.is_relative_to(ROOT.resolve()))
                self.assertTrue(target.is_file(), link)
        for phrase in ("DRAFT — NOT EXECUTED", "NOT VALIDATED", "NO-GO",
                       "R06-E05-T01", "R06-E05-T02", "R06-E05-T03", "R06-E05-T04",
                       "R06-E05-T05", "R06-E05-G01", "R06-E05-G05",
                       "tests/r06_e05/target_checks.py", "tests/r06_e05/engine_targets.sh",
                       "PostgreSQL", "MySQL", "MongoDB", "NOT RUN",
                       "R-OWN", "R-OP", "R-SUBJ", "R-TGT", "R-SKILL", "R-EDGE", "R-SEC",
                       "maintainer-assisted", "no package, archive, tag"):
            self.assertIn(phrase, text)

    def test_collection_record_candidate_hashes_probe_and_state(self):
        record = load("docs/release-evidence/R06-E05/collection-record-2026-12-21.json")
        self.assertEqual(record["record_type"], "safe_plan_collection_pass")
        self.assertEqual(record["gate"], "G-DEP")
        self.assertEqual(record["edge_id"], "R06-E05")
        self.assertEqual(record["candidate"]["revision"],
                         "10c32db63b292897a2c78b085a481cd722f019c8")
        self.assertRegex(record["candidate"]["revision"], r"^[0-9a-f]{40}$")
        self.assertEqual(record["candidate"]["branch"],
                         "freebuff/cedd1c3cfd14c4944346560e")
        self.assertIs(record["candidate"]["working_tree_dirty"], True)
        self.assertGreater(record["candidate"]["working_tree_status_entries"], 0)
        self.assertIn("3.12.3", record["environment"]["python"])
        self.assertEqual(record["environment"]["sqlite_module_version"], "3.45.1")
        self.assertIn("No database engine", record["environment"]["installs"])
        for path, digest in record["input_sha256"].items():
            with self.subTest(path=path):
                self.assertEqual(sha256(path), digest)
        for path, blob in record["frozen_case_blobs"].items():
            with self.subTest(blob=path):
                self.assertEqual(blob_sha(path), blob)
        probe = record["tool_probe"]["commands"]
        for tool in ("pg_config", "initdb", "pg_ctl", "postgres", "psql", "pg_dump",
                     "mysqld", "mysql", "mysqldump", "mysqladmin",
                     "mongod", "mongosh", "mongos", "sqlite3"):
            with self.subTest(tool=tool):
                self.assertTrue(probe[tool].startswith("MISSING"), probe[tool])
        self.assertTrue(probe["git"].startswith("PRESENT"))
        self.assertEqual(record["planned_fixture_availability"],
                         {"tests/r06_e05/target_checks.py": "ABSENT",
                          "tests/r06_e05/engine_targets.sh": "ABSENT",
                          "tests/r06_e05/": "ABSENT"})
        state = record["state_unchanged"]
        self.assertEqual(state["edge_status"], "NOT VALIDATED")
        self.assertEqual(state["target_checks_overall"], "NOT RUN")
        self.assertEqual(state["guidance_use_overall"], "NOT RUN")
        self.assertEqual(state["independent_review"], "NOT RUN")
        self.assertEqual(state["reviewer"], "NOT ASSIGNED")
        self.assertEqual(state["decision"], "NO-GO")
        self.assertIs(state["publication_authorized"], False)
        self.assertEqual(state["packaging"], "NOT RUN")
        self.assertEqual(state["publication"], "NONE")
        self.assertEqual(state["draft_skills"], 12)
        self.assertEqual(state["validated_required_edges"], 0)
        self.assertEqual(self.readiness["r06_e05_handoff"]["edge_status"], "NOT VALIDATED")
        self.assertEqual(self.readiness["r06_e05_handoff"]["reviewer"], "NOT ASSIGNED")
        self.assertEqual(self.readiness["r06_e05_handoff"]["target_checks"], "NOT RUN")
        self.assertEqual(self.readiness["gates"]["packaging"], "NOT RUN")
        self.assertEqual(self.scope["decision"], "NO-GO")
        self.assertEqual(self.release_plan["dependency_closure"]["validated_required_edges"], 0)
        summary = self.readiness["r06_e05_evidence_collection"]
        self.assertEqual(summary["record_manifest"],
                         "release-evidence/R06-E05/collection-record-2026-12-21.json")
        self.assertEqual(summary["record_document"],
                         "release-evidence/R06-E05/collection-record-2026-12-21.md")
        self.assertEqual(summary["edge_id"], "R06-E05")
        self.assertEqual(summary["candidate_revision"], record["candidate"]["revision"])
        self.assertIs(summary["candidate_working_tree_dirty"], True)
        self.assertEqual(summary["target_checks_overall"], "NOT RUN")
        self.assertEqual(summary["t01_supplemental_sqlite"],
                         "PASS - SUPPLEMENTAL SQLITE TARGET CHECK ONLY")
        for key in ("t02_sqlite_migration", "t03_postgresql", "t04_mysql", "t05_mongodb_scope"):
            self.assertEqual(summary[key], "NOT RUN")
        self.assertEqual(summary["guidance_use"], "NOT RUN")
        self.assertEqual(summary["missing_toolchains"], ["PostgreSQL", "MySQL", "MongoDB"])
        self.assertIs(summary["missing_subject_worker"], True)
        self.assertEqual(summary["engine_installs"], "NONE")
        self.assertEqual(summary["packaging"], "NOT RUN")
        self.assertEqual(summary["edge_status"], "NOT VALIDATED")
        self.assertEqual(summary["reviewer"], "NOT ASSIGNED")
        self.assertEqual(summary["decision"], "NO-GO")

        path = ROOT / "docs/release-evidence/R06-E05/collection-record-2026-12-21.md"
        text = path.read_text(encoding="utf-8")
        for link in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", text):
            if "://" in link or link.startswith("#"):
                continue
            target = (path.parent / link.split("#", 1)[0]).resolve()
            with self.subTest(link=link):
                self.assertTrue(target.is_relative_to(ROOT.resolve()))
                self.assertTrue(target.is_file(), link)
        for phrase in ("COLLECTED — SAFE CHECKS ONLY", "NOT VALIDATED", "NO-GO",
                       "R06-E05-T01", "R06-E05-T02", "R06-E05-T03", "R06-E05-T04",
                       "R06-E05-T05", "R06-E05-G01", "R06-E05-G05",
                       "PostgreSQL", "MySQL", "MongoDB", "missing", "NOT RUN",
                       "No package, archive, tag"):
            self.assertIn(phrase, text)

    def test_target_check_records_complete_and_not_edge_validation(self):
        collection = load("docs/release-evidence/R06-E05/collection-record-2026-12-21.json")
        plan = self.plan
        required = plan["target_check_plan"]["record_required_fields"]
        scenarios = {row["id"]: row for row in plan["target_check_plan"]["scenarios"]}
        fixtures = {row["fixture_id"]: row for row in plan["target_check_plan"]["fixtures"]}
        statuses = {row["id"]: row for row in collection["target_checks"]["scenarios"]}
        for scenario_id, scenario in scenarios.items():
            with self.subTest(scenario=scenario_id):
                data = load(scenario["expected_record"])
                for field in required:
                    self.assertIn(field, data)
                self.assertEqual(data["scenario_id"], scenario_id)
                self.assertEqual(data["record_id"], f"{scenario_id}-2026-12-21")
                self.assertEqual(data["edge_id"], "R06-E05")
                self.assertEqual(data["gate"], "G-DEP")
                self.assertEqual(data["candidate_revision"], collection["candidate"]["revision"])
                self.assertIs(data["candidate_working_tree_dirty"], True)
                self.assertEqual(data["command"], scenario["command"])
                self.assertEqual(data["engine"], scenario["engine"])
                self.assertIs(data["independent"], False)
                self.assertIs(data["counts_as_edge_validation"], False)
                if scenario_id != "R06-E05-T02":
                    # The collection record is a historical snapshot taken before T02 ran.
                    self.assertEqual(data["status"], statuses[scenario_id]["status"])
                self.assertEqual(data["date"], "2026-12-21")
                self.assertIsNone(data["retest_of"])
        t01 = load(scenarios["R06-E05-T01"]["expected_record"])
        self.assertEqual(t01["status"], "PASS")
        self.assertEqual(t01["status_scope"], "SUPPLEMENTAL SQLITE TARGET CHECK ONLY")
        self.assertEqual(t01["exit_code"], 0)
        self.assertEqual(t01["engine"], "SQLite")
        self.assertEqual(t01["engine_version"], "3.45.1")
        self.assertTrue(t01["raw_log_path"].endswith("R06-E05-T01.log"))
        self.assertTrue((ROOT / t01["raw_log_path"]).is_file())
        self.assertEqual(sha256(t01["raw_log_path"]), t01["raw_log_sha256"])
        log_text = (ROOT / t01["raw_log_path"]).read_text(encoding="utf-8")
        for phrase in ("R04_TARGET", '"case": "DD-01"',
                       '"concurrent_outcomes": ["inserted", "rejected"]', "# exit_code: 0"):
            self.assertIn(phrase, log_text)
        self.assertTrue(all(a["status"] == "PASS" for a in t01["assertions"]))
        self.assertTrue(all(f["disposition"] == "NOT OBSERVED"
                            for f in t01["failure_conditions"]))
        self.assertIn("supplemental", t01["limitations"][0].lower())

        t02 = load(scenarios["R06-E05-T02"]["expected_record"])
        self.assertEqual(t02["status"], "PASS")
        self.assertEqual(t02["status_scope"], "SUPPLEMENTAL SQLITE TARGET CHECK ONLY")
        self.assertEqual(t02["fixture_state"], "EXECUTED - SUPPLEMENTAL SQLITE PASS")
        self.assertIsNone(t02["not_run_reason"])
        self.assertEqual(t02["fixture_sha256"], sha256(t02["fixture_path"]))
        self.assertEqual(t02["exit_code"], 0)
        self.assertEqual(t02["engine"], "SQLite")
        self.assertEqual(t02["engine_version"], "3.45.1")
        self.assertTrue(t02["raw_log_path"].endswith("R06-E05-T02.log"))
        self.assertTrue((ROOT / t02["raw_log_path"]).is_file())
        self.assertEqual(sha256(t02["raw_log_path"]), t02["raw_log_sha256"])
        log_text = (ROOT / t02["raw_log_path"]).read_text(encoding="utf-8")
        for phrase in ("R06_E05_TARGET", '"phase": "collision"', '"phase": "forward"',
                       '"batches": 2', '"duplicate_rejected": true',
                       '"rejected_state_unchanged": true', '"distinct_tenant_allowed": true',
                       '"dump_restore_verified": true', '"migration_exit_code": 1',
                       '"rows_unchanged": true', '"unique_index_absent": true',
                       "Ran 2 tests", "# exit_code: 0"):
            self.assertIn(phrase, log_text)
        self.assertEqual([a["text"] for a in t02["assertions"]],
                         fixtures["FIX-E05-SQLITE-02"]["assertions"])
        self.assertEqual([f["text"] for f in t02["failure_conditions"]],
                         fixtures["FIX-E05-SQLITE-02"]["failure_conditions"])
        self.assertTrue(all(a["status"] == "PASS" for a in t02["assertions"]))
        self.assertTrue(all(a["evidence"].strip() for a in t02["assertions"]))
        self.assertTrue(all(f["disposition"] == "NOT OBSERVED"
                            for f in t02["failure_conditions"]))
        self.assertTrue(all(f["evidence"].strip() for f in t02["failure_conditions"]))
        self.assertIn("supplemental", t02["limitations"][0].lower())

        for scenario_id, engine, fixture_id, tools in (
                ("R06-E05-T03", "PostgreSQL", "FIX-E05-PG-01",
                 {"pg_config", "initdb", "pg_ctl", "postgres", "psql", "pg_dump"}),
                ("R06-E05-T04", "MySQL", "FIX-E05-MY-01",
                 {"mysqld", "mysql", "mysqldump", "mysqladmin"})):
            with self.subTest(scenario=scenario_id):
                data = load(scenarios[scenario_id]["expected_record"])
                self.assertEqual(data["status"], "NOT RUN")
                self.assertEqual(data["engine"], engine)
                self.assertEqual(data["engine_version"], "NOT AVAILABLE")
                self.assertEqual(data["fixture_state"], "IMPLEMENTED - NOT RUN")
                self.assertEqual(data["not_run_reason"], "MISSING_TOOLCHAIN")
                self.assertEqual(data["fixture_sha256"], sha256(data["fixture_path"]))
                self.assertEqual(set(data["missing_toolchain"]), tools)
                self.assertIn("not installed", data["limitations"][0].lower())
                self.assertEqual([a["text"] for a in data["assertions"]],
                                 fixtures[fixture_id]["assertions"])
                self.assertEqual([f["text"] for f in data["failure_conditions"]],
                                 fixtures[fixture_id]["failure_conditions"])
                self.assertTrue(all(a["status"] == "NOT RUN" for a in data["assertions"]))
                self.assertTrue(all(f["disposition"] == "NOT ASSESSED - NOT RUN"
                                    for f in data["failure_conditions"]))
                self.assertIsNone(data["raw_log_path"])

        t05 = load(scenarios["R06-E05-T05"]["expected_record"])
        self.assertEqual(t05["status"], "NOT RUN")
        self.assertEqual(t05["engine"], "MongoDB")
        self.assertEqual(t05["command"], [])
        self.assertEqual(t05["not_run_reason"], "SCOPE_DISPOSITION_PENDING_REVIEWER")
        self.assertIn("not counted as PASS", t05["observed_result"])
        self.assertIsNone(t05["raw_log_path"])
        self.assertEqual([a["text"] for a in t05["assertions"]],
                         fixtures["FIX-E05-MONGO-01"]["assertions"])
        self.assertEqual([f["text"] for f in t05["failure_conditions"]],
                         fixtures["FIX-E05-MONGO-01"]["failure_conditions"])
        self.assertTrue(all(a["status"] == "NOT RUN" for a in t05["assertions"]))
        self.assertEqual(self.readiness["r06_e05_evidence_plan"]["target_checks"], "NOT RUN")
        self.assertEqual(self.readiness["r06_e05_evidence_plan"]["edge_status"], "NOT VALIDATED")

    def test_target_fixtures_exist_and_match_not_run_records(self):
        fixtures = {row["fixture_id"]: row for row in self.plan["target_check_plan"]["fixtures"]}
        for fixture_id in ("FIX-E05-SQLITE-02", "FIX-E05-PG-01", "FIX-E05-MY-01"):
            self.assertEqual(fixtures[fixture_id]["state"], "PLANNED - NOT CREATED")
        python_path = ROOT / "tests/r06_e05/target_checks.py"
        shell_path = ROOT / "tests/r06_e05/engine_targets.sh"
        self.assertTrue(python_path.is_file())
        self.assertTrue(shell_path.is_file())
        self.assertTrue(shell_path.stat().st_mode & 0o111)
        python_text = python_path.read_text(encoding="utf-8")
        compile(python_text, "tests/r06_e05/target_checks.py", "exec")
        for phrase in ("class SQLiteMigrationTargets(unittest.TestCase)",
                       'prefix="uas-r06-e05-"', "e05.sqlite", "normalized_key",
                       "lower(trim(business_key))", "iterdump", "IntegrityError",
                       "ux_accounts_tenant_key", "BLOCKED", "FIX-E05-SQLITE-02",
                       "R06_E05_TARGET"):
            self.assertIn(phrase, python_text)
        shell_text = shell_path.read_text(encoding="utf-8")
        for phrase in ("refuse root execution", "uas-r06-e05-pg-XXXXXX",
                       "uas-r06-e05-my-XXXXXX", "pg_config", "initdb", "pg_ctl",
                       "psql", "pg_dump", "-p 55432", "-U r06_test",
                       "CREATE DATABASE r06_e05", "CREATE UNIQUE INDEX CONCURRENTLY",
                       "23505", "indisvalid", "accounts_migrate", "accounts_archive",
                       "DROP INDEX CONCURRENTLY", "trap cleanup_pg EXIT", "mysqld",
                       "mysqladmin", "mysqldump", "--initialize-insecure",
                       "--skip-networking", "--single-transaction", "1062",
                       "ddl_effect", "CREATE DATABASE restored", "trap cleanup_my EXIT",
                       "R06_E05_CLEANUP", "R06_E05_TARGET", "postgresql) run_pg",
                       "mysql) run_mysql"):
            self.assertIn(phrase, shell_text)
        for phrase in ("sudo ", "apt-get", "curl ", "wget "):
            self.assertNotIn(phrase, shell_text)
        records = {
            "R06-E05-T02": load("docs/release-evidence/R06-E05/target-checks/R06-E05-T02.json"),
            "R06-E05-T03": load("docs/release-evidence/R06-E05/target-checks/R06-E05-T03.json"),
            "R06-E05-T04": load("docs/release-evidence/R06-E05/target-checks/R06-E05-T04.json"),
        }
        t02 = records["R06-E05-T02"]
        self.assertEqual(t02["status"], "PASS")
        self.assertEqual(t02["fixture_state"], "EXECUTED - SUPPLEMENTAL SQLITE PASS")
        self.assertEqual(t02["fixture_sha256"], sha256(t02["fixture_path"]))
        self.assertEqual(t02["exit_code"], 0)
        self.assertEqual(t02["raw_log_path"],
                         "docs/release-evidence/R06-E05/target-checks/R06-E05-T02.log")
        self.assertEqual(t02["raw_log_sha256"], sha256(t02["raw_log_path"]))
        self.assertIs(t02["counts_as_edge_validation"], False)
        for scenario_id in ("R06-E05-T03", "R06-E05-T04"):
            record = records[scenario_id]
            with self.subTest(scenario=scenario_id):
                self.assertEqual(record["status"], "NOT RUN")
                self.assertEqual(record["fixture_state"], "IMPLEMENTED - NOT RUN")
                self.assertEqual(record["fixture_sha256"], sha256(record["fixture_path"]))
                self.assertIsNone(record["exit_code"])
                self.assertIsNone(record["raw_log_path"])
                self.assertIs(record["counts_as_edge_validation"], False)
        self.assertEqual(records["R06-E05-T03"]["fixture_sha256"],
                         records["R06-E05-T04"]["fixture_sha256"])
        summary = self.readiness["r06_e05_target_fixtures"]
        self.assertEqual(summary["fixture_state"], "IMPLEMENTED - NOT RUN")
        self.assertEqual(summary["fixture_sha256"], {
            "tests/r06_e05/target_checks.py": sha256("tests/r06_e05/target_checks.py"),
            "tests/r06_e05/engine_targets.sh": sha256("tests/r06_e05/engine_targets.sh"),
        })
        self.assertEqual(summary["target_checks"], "NOT RUN")
        self.assertEqual(summary["mandatory_engine_checks"], "NOT RUN")
        self.assertEqual(summary["packaging"], "NOT RUN")
        self.assertEqual(summary["edge_status"], "NOT VALIDATED")
        self.assertEqual(summary["decision"], "NO-GO")
        t02_summary = self.readiness["r06_e05_t02_execution"]
        self.assertEqual(t02_summary["record"],
                         "docs/release-evidence/R06-E05/target-checks/R06-E05-T02.json")
        self.assertEqual(t02_summary["raw_log"],
                         "docs/release-evidence/R06-E05/target-checks/R06-E05-T02.log")
        self.assertEqual(t02_summary["raw_log_sha256"], sha256(t02_summary["raw_log"]))
        self.assertEqual(t02_summary["fixture_sha256"], sha256("tests/r06_e05/target_checks.py"))
        self.assertEqual(t02_summary["exit_code"], 0)
        self.assertEqual(t02_summary["status"], "PASS - SUPPLEMENTAL SQLITE TARGET CHECK ONLY")
        self.assertEqual(t02_summary["tests_run"], 2)
        self.assertEqual(t02_summary["target_checks"], "NOT RUN")
        self.assertEqual(t02_summary["mandatory_engine_checks"], "NOT RUN")
        self.assertEqual(t02_summary["packaging"], "NOT RUN")
        self.assertEqual(t02_summary["edge_status"], "NOT VALIDATED")
        self.assertEqual(t02_summary["decision"], "NO-GO")
        self.assertEqual(self.readiness["r06_e05_evidence_collection"]["missing_fixtures"],
                         ["tests/r06_e05/target_checks.py", "tests/r06_e05/engine_targets.sh"])
        plan_text = (ROOT / "docs/release-evidence/R06-E05/evidence-plan.md").read_text(encoding="utf-8")
        for phrase in ("Fixture update (2026-12-21)", "tests/r06_e05/target_checks.py",
                       "tests/r06_e05/engine_targets.sh", "remain **NOT RUN**",
                       "T02 execution update (2026-12-21)",
                       "[R06-E05-T02.log](target-checks/R06-E05-T02.log)"):
            self.assertIn(phrase, plan_text)

    def test_guidance_use_records_not_run_and_prompt_hashes_match(self):
        record = load("docs/release-evidence/R06-E05/collection-record-2026-12-21.json")
        plan = self.plan
        required = plan["guidance_use_plan"]["record_required_fields"]
        packages = {row["skill"]: row["files"] for row in plan["guidance_packages"]}
        scenarios = {row["id"]: row for row in plan["guidance_use_plan"]["scenarios"]}
        statuses = {row["id"]: row for row in record["guidance_use"]["scenarios"]}
        self.assertEqual(record["guidance_use"]["overall_status"], "NOT RUN")
        self.assertIs(record["guidance_use"]["prompt_exports_verified"], True)
        for scenario_id, scenario in scenarios.items():
            with self.subTest(scenario=scenario_id):
                data = load(f"docs/release-evidence/R06-E05/guidance-use/{scenario_id}.json")
                for field in required:
                    self.assertIn(field, data)
                self.assertEqual(data["scenario_id"], scenario_id)
                self.assertEqual(data["record_id"], f"{scenario_id}-2026-12-21")
                self.assertEqual(data["status"], "NOT RUN")
                self.assertEqual(data["not_run_reason"], "MISSING_ISOLATED_SUBJECT_WORKER")
                self.assertIsNone(data["answer_or_plan"])
                self.assertEqual(data["subject_worker"], "NOT ASSIGNED")
                self.assertIs(data["maintainer_assisted"], False)
                self.assertIs(data["counts_as_independent"], False)
                self.assertEqual(data["case_id"], scenario["case_id"])
                self.assertEqual(data["fixture_blob"], scenario["fixture_blob"])
                self.assertEqual(data["prompt"], export_prompt(
                    ROOT, scenario["skill"], scenario["case_id"], scenario["mode"]))
                self.assertEqual(data["prompt_export_command"], scenario["prompt_command"])
                self.assertEqual(data["prompt_export_exit_code"], 0)
                self.assertIs(data["prompt_export_match"], True)
                self.assertEqual(data["selected_guidance_order"],
                                 scenario["selected_guidance_order"])
                expected_files = [path for skill in scenario["selected_guidance_order"]
                                  for path in packages[skill]]
                self.assertEqual(list(data["guidance_files_sha256"]), expected_files)
                for path, digest in data["guidance_files_sha256"].items():
                    with self.subTest(guidance=path):
                        self.assertEqual(sha256(path), digest)
                for path, digest in data["input_sha256"].items():
                    with self.subTest(input=path):
                        self.assertEqual(sha256(path), digest)
                self.assertEqual([a["id"] for a in data["assertions"]],
                                 [a["id"] for a in scenario["assertions"]])
                self.assertEqual([f["id"] for f in data["failure_conditions"]],
                                 [f["id"] for f in scenario["failure_conditions"]])
                self.assertEqual([a["text"] for a in data["assertions"]],
                                 [a["text"] for a in scenario["assertions"]])
                self.assertEqual([f["text"] for f in data["failure_conditions"]],
                                 [f["text"] for f in scenario["failure_conditions"]])
                self.assertTrue(all(a["status"] == "NOT RUN" for a in data["assertions"]))
                self.assertTrue(all(f["disposition"] == "NOT ASSESSED - NOT RUN"
                                    for f in data["failure_conditions"]))
                self.assertEqual(data["status"], statuses[scenario_id]["status"])
                self.assertEqual(statuses[scenario_id]["case_id"], scenario["case_id"])
        self.assertEqual(self.readiness["r06_e05_evidence_plan"]["guidance_use"], "NOT RUN")
        self.assertEqual(self.readiness["r06_e05_evidence_collection"]["guidance_use"], "NOT RUN")
        self.assertEqual(self.release_plan["dependency_closure"]["validated_required_edges"], 0)


if __name__ == "__main__":
    unittest.main()
