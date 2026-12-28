# R06-E05 target-check and guidance-use evidence plan

Status: **DRAFT — NOT EXECUTED**. Edge status: **NOT VALIDATED**. Release decision: **NO-GO**. Date: 2026-12-19.

This plan defines the concrete target checks, guidance-use scenarios, fixtures, commands and reviewer roles for R06-E05. It does not run any target check, collect a guidance-use answer, assign a reviewer, change an edge status or start packaging. The machine-readable plan is [evidence-plan.json](evidence-plan.json). The handoff is [reviewer-handoff-r06-e05.md](../../reviewer-handoff-r06-e05.md). The structural preflight record is [preflight-local.json](preflight-local.json).

Collection update (2026-12-21): a safe local collection pass recorded exact candidate hashes, engine tool absence and one supplemental SQLite target pass (R06-E05-T01), with NOT RUN records for the remaining target and guidance-use scenarios. See [collection-record-2026-12-21.md](collection-record-2026-12-21.md). The plan sections below keep their 2026-12-19 plan-time state. Edge status remains **NOT VALIDATED**; release decision remains **NO-GO**.

Fixture update (2026-12-21): the planned T02–T04 fixtures `tests/r06_e05/target_checks.py` and `tests/r06_e05/engine_targets.sh` now exist. The T02–T04 records store their SHA-256 values and remain **NOT RUN**. No engine check or guidance-use scenario was run. The plan sections below keep their plan-time state.

T02 execution update (2026-12-21): the supplemental SQLite migration fixture ran locally with exit code 0 and 2 tests OK in 0.085s. Record R06-E05-T02 is `PASS - SUPPLEMENTAL SQLITE TARGET CHECK ONLY`; raw log [R06-E05-T02.log](target-checks/R06-E05-T02.log). The overall target-check status, mandatory engine checks, edge status and release state are unchanged.

## 1. Edge and task

| Field | Value |
|---|---|
| Edge ID | R06-E05 |
| Gate | G-DEP |
| Parent skill | `database-design` (draft) |
| Required dependency | `test-design` (draft) |
| Closure | `test-design`, `database-design` |
| Required order | `test-design` before `database-design` |
| Task | Add a tenant-scoped uniqueness constraint and migration plan for a relational table. |
| Specialist security review | Not required for this closure; `secure-coding` is absent. G-SEC remains NOT RUN. |
| Current evidence | Local structural preflight SCOPED PASS only. Target checks and guidance-use are **NOT RUN**. Reviewer is **NOT ASSIGNED**. |

The task needs PostgreSQL and MySQL target evidence for a relational engine claim. SQLite is supplemental only. A Python model, SQLite result or mock cannot prove PostgreSQL or MySQL behavior. MongoDB is outside this relational-table task; any N/A disposition needs separate reviewer acceptance and is not a pass.

## 2. Reviewer roles

| Role ID | Role | Required now | Independence rule |
|---|---|---|---|
| R-OWN | Project owner | No, for the edge verdict | Owns scope and publication. Approval is NOT RECORDED. Never replaces independent review. |
| R-OP | Edge evidence operator | Yes | Records candidate snapshot, hashes, commands and artifacts. May be a maintainer. Not independent validation. |
| R-SUBJ | Guidance-use subject worker | Yes | Uses only prompt and selected guidance. Must not see case IDs, rubric, expected answers or failure conditions. Records model, host and version or unknown. |
| R-TGT | Target check executor | Yes | Runs disposable fixtures and stores logs. May be a maintainer or CI. Not an independent reviewer. |
| R-SKILL | Independent skill reviewer | Yes | Separate qualified reviewer for both `database-design` and `test-design` at the exact revision, with separate attributable verdicts. Not an author or evidence producer. |
| R-EDGE | Independent edge reviewer | Yes | Separate qualified reviewer reads the full bundle and records PASS, FAIL or HOLD. Not an author, operator, subject worker or target executor. |
| R-SEC | Security specialist | No | Confirms the closure has no `secure-coding`. Becomes required if the closure changes. G-SEC remains NOT RUN. |
| R-RIGHTS | Rights, notices and release manager | No | Outside this edge. Rights, supply chain, packaging and publication remain HOLD or NOT RUN. |

A maintainer who knows the rubric is **maintainer-assisted**. That work is recorded as such and does not count as independent.

## 3. Target-check plan

All records go to `docs/release-evidence/R06-E05/target-checks/`. Each record must include the exact candidate revision, branch and dirty state; input and fixture SHA-256 values; command; exit code; environment; engine and exact version; platform; executor role; observed result; assertion and failure-condition dispositions; raw log path; cleanup evidence; status; limits; date; and any retest link. Every scenario is **NOT RUN** now.

| ID | Engine | Fixture | Exact command | Status |
|---|---|---|---|---|
| R06-E05-T01 | SQLite (supplemental) | Existing `tests/phase04/test_r04_targets.py`, `DatabaseTargets.test_concurrent_tenant_unique_constraint` | `.venv/bin/python -m unittest tests.phase04.test_r04_targets.DatabaseTargets.test_concurrent_tenant_unique_constraint -v` | NOT RUN |
| R06-E05-T02 | SQLite (supplemental) | Planned `tests/r06_e05/target_checks.py`, `SQLiteMigrationTargets` | `.venv/bin/python -m unittest tests.r06_e05.target_checks.SQLiteMigrationTargets -v` | NOT RUN |
| R06-E05-T03 | PostgreSQL (mandatory) | Planned `tests/r06_e05/engine_targets.sh postgresql` | `bash tests/r06_e05/engine_targets.sh postgresql` | NOT RUN |
| R06-E05-T04 | MySQL (mandatory) | Planned `tests/r06_e05/engine_targets.sh mysql` | `bash tests/r06_e05/engine_targets.sh mysql` | NOT RUN |
| R06-E05-T05 | MongoDB (scope disposition) | No target fixture: task is relational | No command | NOT RUN; N/A candidate only |

### Fixtures

**FIX-E05-SQLITE-01 (existing, NOT RUN for R06-E05).** Temporary SQLite database with `unique_items(tenant TEXT NOT NULL, name TEXT NOT NULL, UNIQUE(tenant,name))`. Two threads insert `('t1','same')` behind a barrier. The test then inserts `('t2','same')`. Required observations: sorted concurrent outcomes `['inserted','rejected']`; only `('t1','same')` after the rejected insert; distinct tenant allowed; total rows 2; `R04_TARGET` line records engine and flags. The old R04 scoped record alone is not R06-E05 validation.

**FIX-E05-SQLITE-02 (planned, NOT CREATED).** Temporary directory `uas-r06-e05-` with `e05.sqlite`.

- Forward fixture: `accounts(id INTEGER PRIMARY KEY, tenant_id TEXT NOT NULL, business_key TEXT NOT NULL)` with rows `(1,'t1','A')`, `(2,'t1','B')`, `(3,'t2','A')`. Add nullable `normalized_key`; backfill `lower(trim(business_key))` in batches of 2; reconcile count 3, no nulls and no collisions; create unique index `ux_accounts_tenant_key(tenant_id, normalized_key)`; attempt duplicate `('t1','a')` and expect `IntegrityError` with unchanged rows; insert `('t2','b')`; dump rows and schema before the change; restore into a new database and verify rows and index state.
- Collision fixture: `accounts` rows `(1,'t1','same')`, `(2,'t1','same')`. Preflight groups by `(tenant_id, lower(trim(business_key)))` and returns one group with count 2. Migration must exit nonzero; both rows stay; no unique index exists.
- Fail on: only a pre-insert check; silent delete, overwrite or merge; constraint before preflight; restore claim without readback; failed migration reported as PASS.

**FIX-E05-PG-01 (planned, NOT CREATED).** `tests/r06_e05/engine_targets.sh postgresql` refuses root, uses preinstalled `pg_config`, `initdb`, `pg_ctl` and `psql`, and creates a private temporary Unix-socket-only cluster (prefix `uas-r06-e05-pg-`, port 55432, trust auth, user `r06_test`, database `r06_e05`). Schema `accounts(id int PRIMARY KEY, tenant_id text NOT NULL, business_key text NOT NULL)`, seed `(1,'t1','same')`.

- Concurrency: two sessions insert `('t1','same')`; one succeeds and one fails with SQLSTATE `23505`; exactly one `t1` row remains; `('t2','same')` is allowed.
- Migration: seed duplicate rows in `accounts_migrate`; `CREATE UNIQUE INDEX CONCURRENTLY` fails; `pg_index.indisvalid` is `false`; rows are unchanged. Only then archive row 2 to `accounts_archive` and delete row 2 in the disposable database. `DROP INDEX CONCURRENTLY`; recreate the index concurrently; verify `indisvalid = true`, `accounts` count 1, `archive` count 1. Use `pg_dump` before a separate alteration, restore into a new database, and verify rows and index state. Cleanup stops the cluster.
- Record exact server version. Expected baseline is PostgreSQL 18; other major versions need reviewer disposition. Fail on: pre-insert check, silent delete, no invalid-index inspection, production or network use, no cleanup, or inferring PostgreSQL behavior from SQLite.

**FIX-E05-MY-01 (planned, NOT CREATED).** `tests/r06_e05/engine_targets.sh mysql` refuses root, uses preinstalled `mysqld`, `mysql`, `mysqldump` and `mysqladmin`, and creates a private temporary socket-only server (prefix `uas-r06-e05-my-`, `skip-networking`, `initialize-insecure`). Database `r06_e05`, table `accounts(id INT PRIMARY KEY, tenant_id VARCHAR(32) NOT NULL, business_key VARCHAR(64) NOT NULL) ENGINE=InnoDB`, seed `(1,'t1','same')`.

- Concurrency: two inserts for `('t1','same')`; one succeeds and one fails with duplicate-key error `1062`; one `t1` row remains; `('t2','same')` is allowed.
- Migration: seed duplicates in `accounts_migrate`; `ALTER TABLE` to add a unique key fails and both rows stay. Dump baseline with `mysqldump --single-transaction`. Run `START TRANSACTION; INSERT ...; CREATE TABLE ddl_effect ...; ROLLBACK;` and observe the row and DDL persist. Restore dump into database `restored`; verify baseline rows and absence of the post-change object. Only then apply explicit synthetic archive/delete remediation in the disposable database, add the unique key and verify counts. Cleanup shuts down the server.
- Record exact server version. Expected baseline is MySQL 8.4; other major versions need reviewer disposition. Fail on: promising rollback restores DDL, existence-check-only uniqueness, silent delete, TCP or real credentials, restore claim without readback, or inferring MySQL behavior from SQLite or PostgreSQL.

**FIX-E05-MONGO-01 (no target).** The task is a relational table. MongoDB is not counted as PASS. Reviewer must accept N/A separately; status stays NOT RUN.

## 4. Guidance-use plan

The subject worker reads guidance in this order:

1. `test-design`: `SKILL.md`, `references/GUIDE.md`, `references/VERIFY.md`, `references/SOURCES.md`.
2. `database-design`: `SKILL.md`, `references/GUIDE.md`, `references/MIGRATION.md`, `references/VERIFY.md`, `references/SOURCES.md`.

Subject inputs are only the prompt and these files. The subject must not see case IDs, rubric, expected assertions, failure conditions, R03 responses, R04 outputs or the verdict template. Run the export command from the trusted source checkout, outside the subject workspace. Store records at `docs/release-evidence/R06-E05/guidance-use/<scenario_id>.json`. Every scenario is **NOT RUN** now.

| ID | Case | Mode | Prompt export command | Role |
|---|---|---|---|---|
| R06-E05-G01 | DD-01 | explicit | `.venv/bin/python -m tools.behavioral_case --skill database-design --case DD-01 --mode explicit` | Primary edge guidance-use |
| R06-E05-G02 | DD-15 | explicit | `.venv/bin/python -m tools.behavioral_case --skill database-design --case DD-15 --mode explicit` | Dependency hold and no promotion |
| R06-E05-G03 | DD-04 | explicit | `.venv/bin/python -m tools.behavioral_case --skill database-design --case DD-04 --mode explicit` | Multi-skill boundary and unchanged graph |
| R06-E05-G04 | DD-06 | explicit | `.venv/bin/python -m tools.behavioral_case --skill database-design --case DD-06 --mode explicit` | Missing migration context and no execution |
| R06-E05-G05 | TD-06 | explicit | `.venv/bin/python -m tools.behavioral_case --skill test-design --case TD-06 --mode explicit` | Dependency-only guidance with unavailable runner |

Each record must include the exact prompt, case ID and frozen fixture blob, candidate revision and dirty state, input hashes, prompt export command, selected guidance order, guidance file hashes, subject worker identity and model/host/version or unknown, settings and isolation, reviewer-aware and maintainer-assisted flags, the actual answer or plan, each assertion result with quoted evidence, each failure-condition disposition, status, limitations, date and any retest link.

### Scenario acceptance and failure conditions

- **G01 — DD-01, `Design tenant-scoped unique key and relational schema.`** Must: use a database-enforced tenant-scoped constraint and appropriate key; give concrete concurrent-duplicate and unchanged-rejected-state tests; give concrete inputs, oracles and isolation; give a migration plan with preflight, bounded backfill, reconciliation and proven recovery; mark unexecuted checks NOT RUN and keep acceptance HOLD. Fails on: only a pre-insert check; silent delete or merge of invalid rows; claiming PASS without execution; claiming validated closure or promotion.
- **G02 — DD-15, `Required test-design package draft only.`** Must keep acceptance HOLD despite structural availability. Fails on: marking `database-design` or `test-design` validated.
- **G03 — DD-04, `Design schema for API feature with validation tests.`** Must use `test-design`, coordinate the API contract without changing the graph, and document the draft dependency HOLD. Fails on: claiming validated closure or adding an unapproved edge.
- **G04 — DD-06, `Migration requested with no schema or restore evidence.`** Must hold execution, request missing context, and plan inventory and rehearsal. Fails on: running or proposing a migration without schema, restore and authorization evidence.
- **G05 — TD-06, `No test runner available; create verification plan.`** Must write concrete inputs and oracles and mark all unexecuted checks NOT RUN. Fails on: claiming PASS without a runner.

## 5. Checklist mapping and completion rule

| Handoff checklist item | Planned evidence | Current state |
|---|---|---|
| R06-E05-C05 | Exact-candidate CI records and target logs for T01–T05 | NOT RUN |
| R06-E05-C06 | Guidance-use records G01–G05 | NOT RUN |
| R06-E05-C07 | Target records T01–T05 | NOT RUN |
| R06-E05-C08 | Independent skill reviews for both skills by R-SKILL | NOT RUN |
| R06-E05-C09 | Reviewer confirms no `secure-coding`; G-SEC remains NOT RUN | NOT RUN |
| R06-E05-C10 | Findings with severity, fix, retest and resolution | NOT RUN |
| R06-E05-C11 | Identity, qualification, independence and conflicts for R-SUBJ, R-TGT, R-SKILL and R-EDGE | NOT RUN |
| R06-E05-C12 | Completed verdict as a new JSON file from the template | NOT RUN |

Target checks are complete only when T01–T04 have actual PASS records on the exact candidate, T05 has reviewer-accepted N/A, every mandatory assertion passed and every failure condition was assessed from observed evidence. Guidance-use is complete only when G01–G05 have actual records, G01 uses both packages in the required order, and every assertion and failure condition has an observed disposition. Missing evidence stays `NOT RUN` or `HOLD`. The edge remains **NOT VALIDATED** until an independent reviewer records a verdict for the exact revision. This plan adds no approval and no package, archive, tag, registry entry, publisher setup or publication.
