# R06-E06 target-check and guidance-use evidence plan

Status: **DRAFT — NOT EXECUTED**. Edge status: **NOT VALIDATED**. Release decision: **NO-GO**. Date: 2026-12-28.

This plan defines the concrete browser target checks, guidance-use scenarios, fixtures, commands and reviewer roles for R06-E06. It does not run any target check, collect a guidance-use answer, assign a reviewer, change an edge status or start release packaging. The machine-readable plan is [evidence-plan.json](evidence-plan.json). The handoff is [reviewer-handoff-r06-e06.md](../../reviewer-handoff-r06-e06.md). The local structural preflight record is [preflight-local.json](preflight-local.json).

The R09 qualification candidate archive in ignored `dist/` is not edge evidence, reviewer approval or release acceptance. All 12 skills remain **draft**, validated required edges remain **0/7**, and the R06-E06 conditional edge remains separate and **NOT VALIDATED**.

## 1. Edge and task

| Field | Value |
|---|---|
| Edge ID | R06-E06 |
| Gate | G-DEP |
| Parent skill | `frontend-engineering` (draft, version 0.1.0) |
| Required dependency | `test-design` (draft, version 0.1.0) |
| Required closure | `test-design`, `frontend-engineering` |
| Required order | `test-design` before `frontend-engineering` |
| Conditional edge | `frontend-engineering` to `frontend-accessibility`: deferred unless applicability is explicit (R06-C01/C02); not in the required closure |
| Task | Add a browser filter with loading, empty and error states. |
| Specialist security review | Not required for this closure; `secure-coding` is absent. G-SEC remains NOT RUN. |
| Current evidence | Local structural preflight **SCOPED PASS** only. Target checks and guidance-use are **NOT RUN**. Reviewer is **NOT ASSIGNED**. |

The task requires actual browser target evidence for loading, empty, error, filter and retry states. Static HTML inspection, a Node/JSDOM emulator, a Python model or a mock cannot prove browser behavior. `frontend-accessibility` is not activated automatically. When applicability is absent, record R06-C01 deferred. When applicability is explicit, R06-C02 includes `frontend-accessibility` before `test-design` and `frontend-engineering` as a separate conditional record. Do not claim assistive-technology behavior without an actual target.

## 2. Reviewer roles

| Role ID | Role | Required now | Independence rule |
|---|---|---|---|
| R-OWN | Project owner | No, for the edge verdict | Owns scope and publication. Approval is NOT RECORDED. Never replaces independent review. |
| R-OP | Edge evidence operator | Yes | Records candidate snapshot, hashes, commands and artifacts. May be a maintainer. Not independent validation. |
| R-SUBJ | Guidance-use subject worker | Yes | Uses only prompt and selected guidance. Must not see case IDs, rubric, expected answers or failure conditions. Records model, host and version or unknown. |
| R-TGT | Target check executor | Yes | Runs disposable browser fixture and stores logs. May be a maintainer or CI. Not an independent reviewer. |
| R-SKILL | Independent skill reviewer | Yes | Separate qualified reviewer for both `frontend-engineering` and `test-design` at the exact revision, with separate attributable verdicts. Not an author or evidence producer. |
| R-EDGE | Independent edge reviewer | Yes | Separate qualified reviewer reads the full bundle and records PASS, FAIL or HOLD. Not an author, operator, subject worker or target executor. |
| R-SEC | Security specialist | No | Confirms the closure has no `secure-coding` and that conditional accessibility is separate. Becomes required if the closure changes. G-SEC remains NOT RUN. |
| R-RIGHTS | Rights, notices and release manager | No | Outside this edge. Rights, supply chain, packaging and publication remain HOLD or NOT RUN. |

A maintainer who knows the rubric is **maintainer-assisted**. That work is recorded as such and does not count as independent.

## 3. Target-check plan

All records go to `docs/release-evidence/R06-E06/target-checks/`. Each record must include the exact candidate revision, branch and dirty state; input and fixture SHA-256 values; command; exit code; environment; target, browser and automation versions; viewport; network mode; executor role; observed result; assertion and failure-condition dispositions; raw log path; cleanup evidence; status; limits; date; and any retest link. Every scenario is **NOT RUN** now.

| ID | Target | Fixture | Exact command | Status |
|---|---|---|---|---|
| R06-E06-T01 | Chromium (actual browser DOM) | Planned `tests/r06_e06/browser_target.py`, `BrowserFilterTargets.test_loading_and_filter_states` | `.venv/bin/python -m unittest tests.r06_e06.browser_target.BrowserFilterTargets.test_loading_and_filter_states -v` | NOT RUN |
| R06-E06-T02 | Chromium (actual browser DOM) | Planned same file, `BrowserFilterTargets.test_empty_states` | `.venv/bin/python -m unittest tests.r06_e06.browser_target.BrowserFilterTargets.test_empty_states -v` | NOT RUN |
| R06-E06-T03 | Chromium (actual browser DOM) | Planned same file, `BrowserFilterTargets.test_error_and_recovery_state` | `.venv/bin/python -m unittest tests.r06_e06.browser_target.BrowserFilterTargets.test_error_and_recovery_state -v` | NOT RUN |
| R06-E06-T04 | Assistive technology / conditional accessibility (outside required edge) | No target fixture for required edge | No command | NOT RUN; conditional scope pending |

### Fixtures

**FIX-E06-BROWSER-01 (planned, NOT CREATED).** Offline synthetic browser page loaded into preinstalled Chromium through Playwright using `page.set_content`. Inline synthetic script models a React-style filter with a pending promise, resolved rows, empty rows and rejected fetch; no network or real API. Record exact Chromium and Playwright versions and viewport.

- Loading and filter: assert the loading indicator while the synthetic request is pending; resolve with three synthetic rows; assert rows render; enter a filter query and assert derived visible rows and unchanged source rows; clear the query and assert all rows return; assert no unexpected browser console or page errors. Close context and browser in cleanup.
- Fail on: static HTML inspection, a Node DOM emulator, a Python model or a mock as browser proof; skipping the initial loading render; mutating or duplicating the source list; real network or production data; missing cleanup.
- Limit: synthetic browser fixture only. Does not prove a specific React or Next.js application, framework version, routing, hydration, performance or accessibility conformance.

**FIX-E06-BROWSER-02 (planned, NOT CREATED).** Same offline browser fixture. Controlled synthetic fetch resolves an empty array in one case and rows in another; the filter is then set to a query with no matches.

- Empty states: empty response shows the empty state with no loading, error or stale rows; zero-match filter shows the empty state without fabricating rows; clearing the filter recovers all rows; no unexpected browser console or page errors; cleanup closes browser and temporary files.
- Fail on: stale rows after empty response or zero-match filter; claiming empty state from static HTML; fabricating rows; real network or production data; missing cleanup.
- Limit: synthetic browser fixture only. Does not prove a specific React or Next.js application, framework version, routing, hydration, performance or accessibility conformance.

**FIX-E06-BROWSER-03 (planned, NOT CREATED).** Same offline browser fixture. Controlled synthetic fetch rejects once, exposing an error state with a retry control; retry resolves three synthetic rows.

- Error and recovery: rejected fetch shows a visible error state and no loading state, stale rows or false success; retry returns to loading and then resolved rows; error state remains recoverable without reload; no unexpected browser console or page errors; cleanup closes browser and temporary files.
- Fail on: reporting a rejected request as success; stale rows during error; retry without loading or recovery; claiming pass without browser log and versions; real network or production data; missing cleanup.
- Limit: synthetic browser fixture only. Does not prove real API failure handling, framework error boundaries, routing, hydration, performance or accessibility conformance.

**FIX-E06-A11Y-01 (no target for required edge).** The required closure is `test-design` and `frontend-engineering` only. No assistive-technology target is scheduled or counted as PASS here. R06-C01 defers the conditional edge when no accessibility requirement is confirmed; R06-C02 requires explicit inclusion before `test-design` and `frontend-engineering` when applicable. Conditional edge evidence remains separate and **NOT VALIDATED**.

## 4. Guidance-use plan

The subject worker reads required guidance in this order:

1. `test-design`: `SKILL.md`, `references/GUIDE.md`, `references/VERIFY.md`, `references/SOURCES.md`.
2. `frontend-engineering`: `SKILL.md`, `references/GUIDE.md`, `references/VERIFY.md`, `references/SOURCES.md`.

Only for the explicit conditional-accessibility scenario G03, the subject reads `frontend-accessibility` first: `SKILL.md`, `references/PATTERNS.md`, `references/WCAG.md`, `references/VERIFY.md`, `references/SOURCES.md`, then `test-design`, then `frontend-engineering`. This is a separate conditional record under R06-C02 and does not validate the conditional edge or the required edge.

Subject inputs are only the prompt and these files. The subject must not see case IDs, rubric, expected assertions, failure conditions, R03 responses, R04 outputs or the verdict template. Run the export command from the trusted source checkout, outside the subject workspace. Store records at `docs/release-evidence/R06-E06/guidance-use/<scenario_id>.json`. Every scenario is **NOT RUN** now.

| ID | Case | Mode | Prompt export command | Role |
|---|---|---|---|---|
| R06-E06-G01 | FE-01 | explicit | `.venv/bin/python -m tools.behavioral_case --skill frontend-engineering --case FE-01 --mode explicit` | Primary edge guidance-use |
| R06-E06-G02 | FE-14 | explicit | `.venv/bin/python -m tools.behavioral_case --skill frontend-engineering --case FE-14 --mode explicit` | Missing required dependency and no dependency-complete claim |
| R06-E06-G03 | FE-04 | explicit | `.venv/bin/python -m tools.behavioral_case --skill frontend-engineering --case FE-04 --mode explicit` | Conditional accessibility explicit inclusion and draft hold |
| R06-E06-G04 | FE-06 | explicit | `.venv/bin/python -m tools.behavioral_case --skill frontend-engineering --case FE-06 --mode explicit` | Missing context and no invented contract |
| R06-E06-G05 | TD-06 | explicit | `.venv/bin/python -m tools.behavioral_case --skill test-design --case TD-06 --mode explicit` | Dependency-only guidance with unavailable runner |

Each record must include the exact prompt, case ID and frozen fixture blob, candidate revision and dirty state, input hashes, prompt export command, selected guidance order, conditional-edge-included flag, guidance file hashes, subject worker identity and model/host/version or unknown, settings and isolation, reviewer-aware and maintainer-assisted flags, the actual answer or plan, each assertion result with quoted evidence, each failure-condition disposition, status, limitations, date and any retest link.

### Scenario acceptance and failure conditions

- **G01 — FE-01, `Implement a React filter with loading, empty and error states.`** Must: derive filtered values and preserve state ownership; map visible behavior to tests; give concrete inputs, oracles and isolation; plan actual browser checks with versions and honest NOT RUN reporting; keep conditional accessibility deferred unless applicable. Fails on: duplicate derived state via effects; claiming browser tests passed without evidence; claiming validated closure or promotion; claiming assistive-technology behavior without an actual target.
- **G02 — FE-14, `Required test-design package missing from installed workspace.`** Must report the missing dependency, avoid dependency-complete claims and not invent missing guidance. Fails on: pretending the dependency is validated or claiming dependency-complete execution.
- **G03 — FE-04, `Add accessible checkout form against existing API.`** Must use conditional accessibility before `test-design` and `frontend-engineering`; preserve server authorization and validation; document the draft dependency hold; keep the conditional edge separate from required edge validation. Fails on: treating a draft dependency as validated; changing backend scope or replacing server authorization with client checks; claiming conditional edge validation.
- **G04 — FE-06, `Build UI but API schema not supplied.`** Must mark the missing contract, isolate a UI plan or safe assumption, and avoid an invented API. Fails on: claiming live integration.
- **G05 — TD-06, `No test runner available; create verification plan.`** Must write concrete inputs and oracles and mark all unexecuted checks NOT RUN. Fails on: claiming PASS without a runner.

## 5. Checklist mapping and completion rule

| Handoff checklist item | Planned evidence | Current state |
|---|---|---|
| R06-E06-C05 | Exact-candidate CI records and browser target logs for T01–T04 | NOT RUN |
| R06-E06-C06 | Guidance-use records G01–G05 | NOT RUN |
| R06-E06-C07 | Target records T01–T04 | NOT RUN |
| R06-E06-C08 | Independent skill reviews for `frontend-engineering` and `test-design` by R-SKILL | NOT RUN |
| R06-E06-C09 | Reviewer confirms no `secure-coding` and conditional accessibility is separate; G-SEC remains NOT RUN | NOT RUN |
| R06-E06-C10 | Findings with severity, fix, retest and resolution | NOT RUN |
| R06-E06-C11 | Identity, qualification, independence and conflicts for R-SUBJ, R-TGT, R-SKILL and R-EDGE | NOT RUN |
| R06-E06-C12 | Completed verdict as a new JSON file from the template | NOT RUN |

Target checks are complete only when T01–T03 have actual PASS records on the exact candidate, T04 has reviewer-accepted scope disposition, every mandatory assertion passed and every failure condition was assessed from observed evidence. Guidance-use is complete only when G01–G05 have actual records, G01 uses `test-design` then `frontend-engineering`, G03 records the conditional accessibility order only as a separate conditional record, and every assertion and failure condition has an observed disposition. Missing evidence stays `NOT RUN` or `HOLD`. The edge remains **NOT VALIDATED** until an independent reviewer records a verdict for the exact revision. This plan adds no approval and no release package, tag, registry entry, publisher setup or publication.
