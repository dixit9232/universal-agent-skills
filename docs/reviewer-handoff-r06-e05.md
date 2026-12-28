# Independent reviewer handoff — R06-E05

Status: **HANDOFF DRAFT — REVIEWER NOT ASSIGNED**. Edge status: **NOT VALIDATED**. Release decision: **NO-GO**. Date: 2026-12-19.

This packet hands the first required dependency edge, **R06-E05**, to a separate qualified reviewer. It includes a local structural preflight record only. Target checks and independent review are **NOT RUN**. No reviewer has been engaged. This packet does not authorize packaging, publishing or skill promotion.

## 1. Edge identity

| Field | Value |
|---|---|
| Edge ID | R06-E05 |
| Gate | G-DEP: validated dependency closure |
| Parent skill | `database-design` (draft, version 0.1.0) |
| Required dependency | `test-design` (draft, version 0.1.0) |
| Kind | Required |
| Full closure | `test-design`, `database-design` |
| Required order | `test-design` before `database-design` |
| Task | Add a tenant-scoped uniqueness constraint and migration plan for a relational table. |
| R06 scenario | R06-E05 in [r06-composition.json](r06-composition.json) |
| Conditional edge | None in this closure |
| Specialist security review | Not required for this closure; the overall release gate G-SEC is still NOT RUN |

All 12 canonical skills remain drafts. The 7 required dependency edges remain unvalidated (0/7). This edge is first because its closure has two skills and no transitive skill.

## 2. Candidate snapshot and collected evidence

The only collected record is [preflight-local.json](release-evidence/R06-E05/preflight-local.json). It is a **local structural preflight record** with **SCOPED PASS — LOCAL STRUCTURAL PREFLIGHT ONLY**. It does not validate the edge.

- Candidate branch: `freebuff/cedd1c3cfd14c4944346560e`.
- Candidate HEAD: `10c32db63b292897a2c78b085a481cd722f019c8`.
- Working tree: dirty, uncommitted snapshot. HEAD alone does not pin inputs. The record lists SHA-256 hashes for the registry, scenario manifest, preflight tool, validator and both skill packages. A different hash means a new record or a retest record is needed.
- Environment: local isolated Python 3.12.3 on Linux x86_64, exact `requirements.lock` versions. This is not the declared Python 3.13.x target and not cross-platform CI.
- Source validation during collection: `tools.uas.build` returned 0 diagnostics for 12 canonical skills.
- Exact-candidate cross-platform CI: **NOT RUN**.
- No skill instruction, database engine, migration, target application or native host was run.
- No packaging, archive, tag, publisher setup or publication was made.

The record contains three local CLI checks:

| Check | Command | Observed result |
|---|---|---|
| R06-E05-POS | `.venv/bin/python -m tools.selection_plan --select database-design --allow database-design --allow test-design --draft-review` | Exit 0; `review-only`; order `test-design`, `database-design`; `execution_authorized: false` |
| R06-E05-NEG-MISSING | `.venv/bin/python -m tools.selection_plan --select database-design --allow database-design --draft-review` | Exit 1; `blocked`; reason `not-allowed`; empty order |
| R06-E05-NEG-VALIDATED | `.venv/bin/python -m tools.selection_plan --select database-design --allow database-design --allow test-design` | Exit 1; `blocked`; reason `unvalidated-dependency-or-selection`; empty order |

The positive result matches the R06-E05 expected structural plan. It still returns both skills as unvalidated and keeps `execution_authorized` false. These checks show graph order and blocking behavior only.

## 3. Exact evidence checklist

The reviewer must check every item. A missing mandatory item cannot be marked `PASS`. Use the status rules in [public-release-evidence-plan.md](public-release-evidence-plan.md).

| Checklist ID | Required evidence | Acceptance condition | Current state |
|---|---|---|---|
| R06-E05-C01 | Exact candidate identity: Git revision, branch, working-tree status, input SHA-256 values for registry, scenario manifest, preflight tool, validator and both skill packages | Hashes match the reviewed materials; any difference is recorded and retested | RECORDED — LOCAL UNCOMMITTED SNAPSHOT |
| R06-E05-C02 | Registry edge: `database-design` requires `test-design`; both are draft; closure contains only these two skills; no conditional edge or conflict in the closure | Exact edge, closure and maturity match the registry and R06 manifest | RECORDED — LOCAL |
| R06-E05-C03 | Positive structural preflight output: `review-only`, order `test-design`, `database-design`, both unvalidated, `execution_authorized: false` | Command, exit code and JSON match the R06-E05 record | SCOPED PASS — LOCAL PREFLIGHT |
| R06-E05-C04 | Negative structural controls: missing dependency blocks with `not-allowed`; validated-only mode blocks with `unvalidated-dependency-or-selection` | Commands, exit codes and blocked output are recorded and reproducible | SCOPED PASS — LOCAL PREFLIGHT |
| R06-E05-C05 | Exact-candidate cross-platform CI on Linux x86_64, macOS arm64 and Windows x86_64 with CPython 3.13.x | All three pass on one exact candidate; cancelled or local-only runs do not pass | NOT RUN |
| R06-E05-C06 | Actual guidance-use scenario for the R06-E05 task: original prompt, selected guidance and revisions, reading order, actual answer or plan, assertion-by-assertion result, every failure-condition disposition, model/environment or reason unknown | Both guidance packages are used in order; observed assertions pass; missing evidence is not a pass | NOT RUN |
| R06-E05-C07 | Actual applicable target checks for a tenant-scoped uniqueness constraint and migration plan: database engine and version, synthetic setup, concurrent insert, constraint, migration recovery, allowed/denied state and logs | Actual target results pass; unavailable mandatory targets remain NOT RUN and block validation | NOT RUN |
| R06-E05-C08 | Independent review of `database-design` and `test-design` at the exact revision, including all references | Separate qualified reviewer records attributable verdicts for both skills; overall count is 0/12 today | NOT RUN |
| R06-E05-C09 | Security specialist scope check | Confirm no `secure-coding` enters this closure. If the closure changes, specialist review is required. Overall release G-SEC remains separate | NOT REQUIRED FOR THIS CLOSURE; G-SEC NOT RUN |
| R06-E05-C10 | Findings and quality disposition | List each confirmed defect with severity, fix and retest. No unresolved high or critical finding applies | NOT RUN |
| R06-E05-C11 | Reviewer independence and qualification record | Reviewer names identity, role, qualification, conflicts and confirms no authorship or hidden-answer role in producing the reviewed work | NOT RUN — REVIEWER NOT ASSIGNED |
| R06-E05-C12 | Attributable edge verdict | `PASS` only when C01–C08, C10 and C11 meet their conditions. Otherwise record `HOLD` or `FAIL` and keep the edge NOT VALIDATED. Include exact revision, hashes, date, limits and retest links | NOT RUN — EDGE NOT VALIDATED |

## 4. Reviewer verdict template

Start from [reviewer-verdict-template.json](release-evidence/R06-E05/reviewer-verdict-template.json). The template starts with `status: NOT REVIEWED`, `decision: NOT RECORDED`, `edge_status: NOT VALIDATED` and every checklist entry `NOT RUN`. It contains null reviewer fields and no approval.

Reviewer steps:

1. Confirm the exact candidate and input hashes in [preflight-local.json](release-evidence/R06-E05/preflight-local.json).
2. Read the [contract](public-release-contract.md), [evidence plan](public-release-evidence-plan.md), [R06 report](r06-verification.md), [R06 composition](r06-composition.json) and [R01 qualification rule](r01-qualification.md).
3. Reproduce the local structural preflight commands or verify their recorded output.
4. Inspect the evidence for C05–C12. Do not fill a pass from expectation, code inspection alone or hypothetical test code.
5. Record only observed results. Keep target checks and review steps `NOT RUN` when real evidence is absent. Do not invent logs, model details, reviewer identity or target results.
6. Store the completed verdict as a new JSON file in `docs/release-evidence/R06-E05/`. Do not edit this packet, the preflight record or the template. Do not edit canonical skills or the registry.
7. Send the completed verdict for owner review. A reviewer verdict records one edge. It does not approve the public scope, skill maturity or publication. Only the owner can change the approved scope after all gates pass.

The verdict must include the fields in the template: reviewer identity and independence, exact candidate and artifact hashes, evidence reviewed, all 12 checklist entries, target-check status, findings, limits, date, retest links and decision.

## 5. Current outcome and limits

R06-E05 is **NOT VALIDATED**. Its local structural preflight is **SCOPED PASS**. Target checks are **NOT RUN**. Independent review is **NOT RUN**. The reviewer is **NOT ASSIGNED**. The release decision remains **NO-GO**. No package, archive, tag, registry entry, publisher setup or publication exists.
