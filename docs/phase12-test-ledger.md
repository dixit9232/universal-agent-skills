# Phase 12 — Consolidated qualification ledger

Date: 2026-12-15. Historical results below attach to exact commits, never cumulative unique checks or production behavior.

| Scope | Exact candidate | Run | Evidence |
|---|---|---|---|
| Phase 05 Batch C retry | 7e1d8ae | 49512081848 | 187 passed, 2 expected skips, 0 failed |
| Phase 09.3 | 29c5e15 | 49521263008 | 376 passed, 2 expected skips |
| Phase 09.4 | 12c2868 | 49522073560 | 385 passed, 2 expected skips |
| Phase 10 | 8428fe4 | 49523849964 | 394 passed, 2 expected skips |
| Phase 11 | 9099f0d | 49525294968 | 394 passed, 2 expected skips |
| Recovery and reference | 40d764b | 49557754883 | Recovery PASS 227 files, restored 132 tests; upstream PASS 12/12 |
| Phase 04 exact macOS retry | 8c70e91 | 49507442702 | Retry requested; exact macOS pending at checkpoint |
| Final stabilization | pending | pending | 134 structural methods expected; projection, recovery and benchmark repeat pending |

[Recovery manifest](phase12-recovery-manifest.json) is the original actual drill result. See [project state](project-state.md) for additional historical milestones and [Phase 09 qualification](phase09-qualification.md) for dated dependency evidence (12/12 public advisory queries; 36 exact wheel observations and 16 hashes).

| Mandatory remaining gate | State |
|---|---|
| Independent G03–G09 and specialist secure-coding reviews | NOT RUN/HOLD |
| Actual native behavioral evidence | 0/170 cases; 0/483 sessions |
| Mandatory dependency closure | 0/7 validated |
| Native host compatibility, target application/browser/AT/API/DB/backend/Flutter | NOT RUN |
| Native compiled notices, source rights and independent authenticity | HOLD |
| Context efficiency and native performance | NOT RUN |
| Approved release scope, archive, final G10 and publication | NO-GO |

No model credentials or host runtime available in this chat environment; no actual agent runs, review sign-off, release or deployment. No gate waiver. See [continuity](phase12-continuity.md) and [release checklist](release-checklist.md).
