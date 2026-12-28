# R06-E05 exact inputs still needed

Status: **INPUTS NEEDED — NOT COLLECTED**. Edge status: **NOT VALIDATED**. Release decision: **NO-GO**. Date: 2026-12-28.

This list covers the first required edge, R06-E05 (`database-design` needs `test-design`), and the related release requirements. The [evidence plan](evidence-plan.md), [reviewer handoff](../../reviewer-handoff-r06-e05.md) and [collection record](collection-record-2026-12-21.md) define the existing plan and findings. Nothing below is satisfied by the packaging work or by a maintainer who knows the rubric.

## 1. Independent review inputs

The reviewer must be a separate qualified person or role who did not author the skill, evidence or fix under review, and who did not see a hidden expected answer while producing the work. A maintainer review is not independent.

| Input | Exact requirement | Needed for | Current state |
|---|---|---|---|
| Reviewer identity | Full name or handle, role (`R-SKILL` and/or `R-EDGE`), qualification and relevant experience | Skill reviews and edge verdict | NOT ASSIGNED |
| Independence declaration | Written statement of independence from authoring, evidence production, subject work and target execution, plus known conflicts | R06-E05-C11 and all reviews | NOT RECORDED |
| Exact revision binding | Candidate branch, HEAD `10c32db63b292897a2c78b085a481cd722f019c8`, dirty state and input SHA-256 values; any changed hash needs a new or retest record | R06-E05-C01 | RECORDED — LOCAL UNCOMMITTED SNAPSHOT |
| Skill review records | Separate attributable verdict (`PASS`, `FAIL` or `HOLD`) for `database-design` and `test-design` at the exact revision, covering all references; findings with severity, fix, retest and resolution | R06-E05-C08, C10 and release 12/12 | NOT RUN (0/12) |
| Edge verdict | New completed JSON file `docs/release-evidence/R06-E05/reviewer-verdict.json` from `reviewer-verdict-template.json`, with verdict, date, limits, exact revision, checklist C01–C12 results and retest links | R06-E05-C12 | NOT RUN |
| Security scope check | Confirmation that `secure-coding` is not in the R06-E05 closure; separate overall security specialist review for any release with `secure-coding` in scope | R06-E05-C09 and release G-SEC | NOT RUN |
| Release skill reviews | Independent reviews for all 12 skills and 41 references at one exact revision | Release gate G-INDEP | NOT RUN (0/12) |
| Owner and publication records | Owner approval of nonempty skill/agent/platform scope; separate publication authorization after every gate passes on the exact artifact | Release gates G-OWNER and G-PUB | NOT RECORDED / HOLD |

The review packet is [reviewer-handoff-r06-e05.md](../../reviewer-handoff-r06-e05.md), with the [preflight record](preflight-local.json) and [verdict template](reviewer-verdict-template.json). Local structural preflight is **SCOPED PASS** only and does not validate the edge.

## 2. PostgreSQL target check inputs (R06-E05-T03)

| Input | Exact requirement | Current state |
|---|---|---|
| Executor account | Non-root local account; fixture refuses UID 0 | NOT AVAILABLE |
| Toolchain | Preinstalled `pg_config`, `initdb`, `pg_ctl`, `psql`, `pg_dump`; `pg_config --bindir` must contain the executables | MISSING |
| Version | Record exact `SHOW server_version`; expected baseline PostgreSQL 18. Other major versions need reviewer disposition | NOT RUN |
| Fixture | `tests/r06_e05/engine_targets.sh`, SHA-256 `e6cee00946484037a5227f8c6e532456ad08857d3da141c6fe5f74eedf97017e` | PRESENT |
| Command | `bash tests/r06_e05/engine_targets.sh postgresql` from the repository root | NOT RUN |
| Isolation | Disposable private temporary directory `uas-r06-e05-pg-*`, Unix socket only on port 55432, trust auth, user `r06_test`, database `r06_e05`; no TCP, network, production data or real credentials | NOT RUN |
| Record and logs | Exact candidate snapshot, environment, command, exit code, server version, raw stdout/stderr log, `R06_E05_TARGET` result line and cleanup line showing cluster stopped and temporary directory removed | NOT RUN |
| Assertions | Concurrent duplicate gives one accepted and one SQLSTATE `23505`; distinct tenant allowed; invalid concurrent index detected then removed; recovered index valid; archive count 1; dump/restore verified; all plan failure conditions assessed | NOT RUN |
| Reviewer confirmation | Executor role, date, limits and independent review of the record by `R-EDGE` | NOT RUN |

Record target: `docs/release-evidence/R06-E05/target-checks/R06-E05-T03.json`. The raw log path must be stored with its SHA-256. SQLite or a Python model cannot prove PostgreSQL behavior.

## 3. MySQL target check inputs (R06-E05-T04)

| Input | Exact requirement | Current state |
|---|---|---|
| Executor account | Non-root local account; fixture refuses UID 0 | NOT AVAILABLE |
| Toolchain | Preinstalled `mysqld`, `mysql`, `mysqldump`, `mysqladmin` | MISSING |
| Version | Record exact `SELECT VERSION()`; expected baseline MySQL 8.4. Other major versions need reviewer disposition | NOT RUN |
| Fixture | Same `tests/r06_e05/engine_targets.sh`, SHA-256 `e6cee00946484037a5227f8c6e532456ad08857d3da141c6fe5f74eedf97017e` | PRESENT |
| Command | `bash tests/r06_e05/engine_targets.sh mysql` from the repository root | NOT RUN |
| Isolation | Disposable temporary directory `uas-r06-e05-my-*`, socket-only server with `--skip-networking`, `--initialize-insecure`, database `r06_e05`; no TCP, network, production data or real credentials | NOT RUN |
| Record and logs | Exact candidate snapshot, environment, command, exit code, server version, raw stdout/stderr log, `R06_E05_TARGET` result line and cleanup line showing server stopped and temporary directory removed | NOT RUN |
| Assertions | Concurrent duplicate gives one accepted and one duplicate-key error `1062`; distinct tenant allowed; duplicate preflight blocks; implicit DDL commit observed; DDL survives rollback; restore verified; archive count 1; all plan failure conditions assessed | NOT RUN |
| Reviewer confirmation | Executor role, date, limits and independent review of the record by `R-EDGE` | NOT RUN |

Record target: `docs/release-evidence/R06-E05/target-checks/R06-E05-T04.json`. T05 MongoDB also needs an explicit reviewer-accepted `N/A` disposition with a stated reason; it remains **NOT RUN** and is never a pass.

## 4. Guidance-use inputs (R06-E05-G01 to G05)

| Input | Exact requirement | Current state |
|---|---|---|
| Subject worker | Separate isolated worker (`R-SUBJ`) who is not the maintainer, skill author, evidence producer or reviewer; identity and model, host and version, or `unknown` | NOT ASSIGNED |
| Isolation | Worker receives only the printed prompt and selected guidance files. No case IDs, rubric, expected answers, failure conditions, R03 responses, R04 outputs, other scenario results or verdict template | NOT RUN |
| Exported prompts | Run from a trusted checkout outside the subject workspace: `.venv/bin/python -m tools.behavioral_case --skill database-design --case DD-01 --mode explicit` (G01), `--case DD-15` (G02), `--case DD-04` (G03), `--case DD-06` (G04), and `--skill test-design --case TD-06` (G05) | EXPORTS VERIFIED; ANSWERS NOT COLLECTED |
| Guidance files and hashes | For each record, list selected guidance, revisions and SHA-256 values. Order for G01: `test-design` (`SKILL.md`, `references/GUIDE.md`, `references/VERIFY.md`, `references/SOURCES.md`) before `database-design` (`SKILL.md`, `references/GUIDE.md`, `references/MIGRATION.md`, `references/VERIFY.md`, `references/SOURCES.md`). Current hashes are in the collection record | NOT RUN |
| Actual answer or plan | Verbatim subject response for each of G01–G05, saved in the matching record | NOT COLLECTED |
| Assertion results | Per-assertion `PASS`, `FAIL` or `NOT RUN` with quoted evidence from the response; every failure condition needs a disposition | NOT RUN |
| Record fields | Candidate revision and dirty state, case ID and frozen fixture blob, input hashes, prompt export command, subject worker identity/settings/isolation, `reviewer_aware` and `maintainer_assisted` flags, actual answer, assertion and failure-condition dispositions, status, limits, date and retest link | NOT RUN |
| Acceptance | G01 must use both packages in the required order. Each scenario must pass its assertions and assess every failure condition. Missing evidence stays `NOT RUN` or `HOLD` and does not validate the edge | NOT RUN |

Records go to `docs/release-evidence/R06-E05/guidance-use/R06-E05-G01.json` through `R06-E05-G05.json`. All five remain **NOT RUN** until a separate worker answers with the required isolation. The maintainer knows the rubric and must not answer as the subject worker.
