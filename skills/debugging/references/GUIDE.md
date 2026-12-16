# Diagnostic decisions

Use S63–S67 and S79 as tool references, not mandatory dependencies. Inspect actual installed version and target configuration. Choose the smallest diagnostic that distinguishes hypotheses.

| Symptom | Evidence and experiment | Safe response |
|---|---|---|
| Exception or crash | Sanitized stack, exact input, failing frame and invariant | Reproduce locally; inspect cause before changing handling |
| UI event/state error | Event order, actual state and rendered behavior | Use scoped breakpoint or existing test; preserve focus and interaction |
| Async/race | Sequence, timeouts, shared state and reproducibility | Control scheduling where feasible; avoid arbitrary sleeps |
| Version/build mismatch | Manifest, lockfile, tool version, error and known-good revision | Compare compatible configuration; no speculative upgrade |
| Performance regression | Comparable workload, baseline distribution, environment | Profile relevant bottleneck; measure after minimal change |
| Historical regression | Known good/bad and reliable oracle | Optional isolated bisect; skip untestable revisions and restore only owned state |

Python pdb supports stack inspection and post-mortem analysis (S63); expression evaluation is execution and requires scope. Chrome breakpoints inspect runtime behavior (S64); do not export private console/network data. Node inspector can expose powerful execution capability (S65); keep it bound to loopback in an authorized disposable environment and avoid exposure to other untrusted processes; do not attach without authority. Dart DevTools offers Flutter/Dart debugging and profiling (S66); use matching SDK and appropriate mode/device. No tools assumed installed. Debugger evaluations, hooks and scripts may have side effects. Git bisect changes checkout state; use a disposable or explicitly authorized isolated worktree (S67/S79), verify starting revision and clean ownership, end the session without deleting user work.

Original example: an authorized local form submits twice. Observe two events and state before mutation; test hypothesis that pending state is set after an awaited operation; reproduce with controlled fake service; move guard to the correct state transition if confirmed; check retry and error recovery. Do not assume this cause for every duplicate submission.
