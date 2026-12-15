# P12 — Debugging domain research

Checked 2026-12-15; domain assurance.debugging. Scope: Reproduce and diagnose a defect. No target project or host runtime supplied. Python 3.13 pdb docs, current Chrome/Node/Dart and Git manuals; inspect target SDK, runtime, platform, debugger and Git versions. No target runtime compatibility claimed.

| ID | Primary source | Version and supported claim | Reuse |
|---|---|---|---|
| S63 | [Python 3.13 pdb](https://docs.python.org/3.13/library/pdb.html) | 3.13 documentation; page 3.13.18; Breakpoints, stack inspection and post-mortem debugging; expression evaluation can execute code. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S64 | [Pause your code with breakpoints](https://developer.chrome.com/docs/devtools/javascript/breakpoints?hl=en) | Living documentation; Choose breakpoint type by observed behavior; inspect runtime execution. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S65 | [Debugging Node.js](https://nodejs.org/learn/getting-started/debugging) | Living documentation; Inspector access can execute code; keep debugging endpoint private and scoped. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S66 | [Dart DevTools](https://dart.dev/tools/dart-devtools) | Living documentation; Debugger and performance tools for Dart and Flutter; verify SDK and target support. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S67 | [git-bisect](https://git-scm.com/docs/git-bisect) | Living version-selectable manual; Narrow a reproducible regression between known good and bad revisions; skip untestable revisions. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S79 | [git-worktree](https://git-scm.com/docs/git-worktree) | Living version-selectable manual; Linked worktrees isolate checkouts while sharing repository data; respect branch checkout constraints. | Reference only; independently authored guidance and examples; verify upstream terms before copying |

## Task and decision research

Use S63–S67 as tool references, not mandatory dependencies. Inspect actual installed version and target configuration. Choose the smallest diagnostic that distinguishes hypotheses.

| Symptom | Evidence and experiment | Safe response |
|---|---|---|
| Exception or crash | Sanitized stack, exact input, failing frame and invariant | Reproduce locally; inspect cause before changing handling |
| UI event/state error | Event order, actual state and rendered behavior | Use scoped breakpoint or existing test; preserve focus and interaction |
| Async/race | Sequence, timeouts, shared state and reproducibility | Control scheduling where feasible; avoid arbitrary sleeps |
| Version/build mismatch | Manifest, lockfile, tool version, error and known-good revision | Compare compatible configuration; no speculative upgrade |
| Performance regression | Comparable workload, baseline distribution, environment | Profile relevant bottleneck; measure after minimal change |
| Historical regression | Known good/bad and reliable oracle | Optional isolated bisect; skip untestable revisions and restore only owned state |

Python pdb supports stack inspection and post-mortem analysis (S63); expression evaluation is execution and requires scope. Chrome breakpoints inspect runtime behavior (S64); do not export private console/network data. Node inspector can expose powerful execution capability (S65); never bind it publicly or attach without authority. Dart DevTools offers Flutter/Dart debugging and profiling (S66); use matching SDK and appropriate mode/device. No tools assumed installed. Debugger evaluations, hooks and scripts may have side effects. Git bisect changes checkout state; use a disposable or explicitly authorized isolated worktree (S67/S79), verify starting revision and clean ownership, end the session without deleting user work.

Original example: an authorized local form submits twice. Observe two events and state before mutation; test hypothesis that pending state is set after an awaited operation; reproduce with controlled fake service; move guard to the correct state transition if confirmed; check retry and error recovery. Do not assume this cause for every duplicate submission.

## Verification, risks and maintenance

Record ID, actual revision, environment/version, expected/observed, sanitized reproduction, hypotheses and discriminating observations, root-cause confidence, change scope, regression and related checks, limitations. Use observed failure before repair when possible; if unavailable say NOT RUN or not reproduced. A passing check after unrelated change does not prove causality.

For flaky failures report sample count, failure count and conditions; for performance report workload, duration, p50/p95 or other relevant statistic with denominator and measurement setup. Avoid production logs, credentials and external traces. If evidence is insufficient, report the next safe discriminating experiment. No destructive resets, broad retries or suppressing checks.

Collaboration: task-planning sequences complex repair; debugging owns diagnosis; test-design owns test strategy; secure-coding covers affected trust boundaries; git-safe-workflow governs authorized Git changes. No automatic activation or grant. Independently review exact fix and actual regression evidence before acceptance.

## Scope, overlap and version gaps

Activation: Observed error, crash, unexpected behavior, regression or failed check. Intermittent failure or measured performance regression needing causal diagnosis. Exclusions: New feature or architecture proposal without a defect. Pure review request without authorized reproduction or repair. Unauthorized production debugging, sensitive data capture or live third-party testing. Prerequisites: Authorized scope and expected versus observed behavior, affected revision and relevant environment; missing facts marked. Relevant reproducible input or sanitized failure evidence; existing user changes preserved. Actual runtime/tool versions and safe local or disposable environment before executing checks. Existing engineering, trust/permissions and verification policies apply. No new required or conditional graph edge. Verify actual versions, tool capabilities and applicable source changes before version-sensitive actions. Re-run relevant regression and independent checks after changes; actual host and application evidence NOT RUN. No other skill authored in this domain.
