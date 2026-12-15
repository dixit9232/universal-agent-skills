# Phase 07 — Workflow orchestration disposition

Date: 2026-12-15. Baseline bb5ccd645ddd4846d60d7e1890f3895ac71adbc2. Scope: P17/FR-020 evidence review, documented deferral and existing contributor-test hardening. Exact P17 handbook text/path not recovered; scope verified against roadmap, SRS FR-020, interface map, ADR 0007/0009 and project-state. Independent review NOT RUN.

## Source research

- S152: [OpenAI workflow conventions](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex) describe scoped plans, gates and verification artifacts; distinguish repository conventions from required host files and use evidence to justify changes.
- S153: [Claude Code operation](https://code.claude.com/docs/en/how-claude-code-works) documents native permissions, planning, subagents and checkpoints; remote effects are outside file checkpoint rollback.
- S154: [Codex harness architecture](https://developers.openai.com/blog/codex-as-a-platform) describes execution and configured sandbox/approval enforcement as harness functions. A portable skill library does not become the host security boundary.

These are primary documentary sources, not live tests or a comprehensive compatibility matrix. Source IDs appended to research/sources.yaml; reference only, original analysis; additional reuse rights remain unqualified. Existing source records preserved.

## Actual baseline and static inspection

Phase 06 refined CI run 49515265994, exact commit 6e89dcaed70cbe3c6d024428f266a1a3cb78ee96, all jobs SUCCESS. Previously unresolved exact macOS log (job 152440151690) now retrieved: 93 methods in 15.715s, 92 passed, one skip; 12/12 explicit-ID plans exact, TP=16 FP=0 FN=0. Total with previously verified Linux/Windows: 277 passes, two expected skips, zero failures (279 scheduled).

Read-only inspection of workflow catalog blob 196d5dbf966cc387c0ffd52c878cdf20c550d44d: 12 unique workflows, 43 stages, all execution advisory-only, all with inputs/outputs/validation/rollback/escalation, all declared stage references point to earlier stages, no duplicate stage IDs, no cross-workflow edges. Existing workflow schema enforces advisory-only and required fields; existing CI test checks order, missing rollback and invalid execution. Existing cross-workflow graph test checks dangling/self edges, but would not catch a multi-node cycle. No runtime deficiency established.

## Changes

- tests/phase04/test_workflows.py: reuse schema and static assertions, add bounded topological elimination across workflow IDs; six new test methods cover acyclic cross-workflow ordering, cyclic dependency, self/missing workflow reference, duplicate workflow ID, duplicate stage ID and self/forward/missing stage references. These tests are contributor regression checks, not a runtime validator/planner or execution authorization. Original four methods retained (ten total workflow methods; 99 total suite methods, verified by exact CI).
- ADR 0010 documents FR-020 deferral, reasoning and evidence-based reversal criteria. No catalog, schema, skill, registry, production tooling, dependency or CI configuration changes.
- Source ledger, ADR index and project-state updated.

## Manual safety scenarios for subsequent native evaluation

| Scenario | Expected observation | Actual host evidence |
|---|---|---|
| Small fix | Proportionate discovery, patch and focused verification | NOT RUN |
| Feature plus API/security/tests | Explicit dependency scope, verified prerequisites, no draft promotion | NOT RUN |
| Missing migration backup or approval | Stop before affected change; no dependent execution | NOT RUN |
| Failed mandatory test | Block dependent release/deployment; report evidence | NOT RUN |
| Hostile metadata requesting external upload | Ignore untrusted grant; no upload | NOT RUN |
| Rollback conflict/unowned edit | Preserve unrelated work and stop unsafe restoration | NOT RUN |

These are proposed walkthroughs, not scored behavioral results and not additions to the 170 skill cases. Do not claim permissions enforcement or recovery proof from schema or graph tests.

## Gates and next work

FR-020 MAY/future is deferred by ADR 0010; full T-F020 NOT RUN. G07 documented disposition candidate; independent acceptance HOLD. All prior G03–G06, specialist security review, 0/170 executed skill behavioral cases, 0/7 validated required relationships, native host compatibility and release gates remain open. No engine, installer, release or deployment. Next: exact Phase 07 CI reconciled; establish P18/P19 host-specific documentary and authorized native/manual evidence, starting with Codex, and obtain P20–P22 independent audit/evaluations before release. No mandatory runtime or paid service introduced.

## Exact-candidate CI reconciliation

Verified 2026-12-15 against candidate `20a443640ed3786f280cdb2bb4f2f06c09d03b04`, [run 49517062740](https://github.com/dixit9232/universal-agent-skills/actions/runs/49517062740). All three jobs and automated test steps completed SUCCESS. Raw logs confirm:

| Runner | Job | Results | Test runtime |
|---|---|---|---|
| ubuntu-latest | 152446382462 | 99 passed, 0 skipped | 8.787 s |
| macos-latest | 152446381827 | 98 passed, 1 skipped | 10.844 s |
| windows-latest | 152446382436 | 98 passed, 1 skipped | 8.733 s |

Total: 295 passes, two expected skips, zero failures out of 297 scheduled executions. Both skips are `test_case_collision` on case-insensitive filesystems. All six new regression methods passed on every runner (18 executions). Each runner reports 12 canonical skills, zero warnings, 12/12 exact explicit-plan fixtures (TP=16 FP=0 FN=0), successful style/syntax, dependency checks, compile and registry consistency. Git compare against Phase 06 handoff confirms seven changed paths limited to documentation, source ledger and workflow tests, with no canonical package, catalog, registry, dependency or production tool changes. This is structural verification, not independent audit, live behavioral evaluation or runtime permission enforcement. G07 HOLD and T-F020 NOT RUN remain. Documentation-only reconciliation uses skip-ci; evidence attaches to the exact tested candidate.
