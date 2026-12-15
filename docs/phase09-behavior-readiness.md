# Phase 09.4 — Behavioral execution readiness

Date: 2026-12-15. Baseline e25463d64b9da3ed8dad36059a131aa2977a3033. This is evaluation preparation only. No separate authenticated native agent runtime or independent reviewer was accessible. Local PATH check found no codex, claude, antigravity, agy, gemini, copilot, cursor or gh executable; Python 3.13.5 was available. No paid API, credentials, agent installation, actual model run or independent sign-off attempted. Exact P20–P22 handbook remains unavailable; use phase09-evaluation.md and prior requirements. Source guidance S166 already covers OpenAI's explicit/implicit evaluation approach.

## Census and schedule

All 12 canonical fixture files read, all 170 unique cases retained at NOT RUN. 267 expected assertions, 189 failure conditions, expected activation true 143, false 13, null 14. See operator-only phase09-behavior-plan.json: 170 baseline, 170 implicit, 143 explicit = 483 proposed first-pass runs. Explicit mode omitted for negative/ambiguous labels in this first-pass design to avoid overriding the discovery expectation. Additional explicit boundary tests and stochastic repetitions can be predeclared later, not counted here. Priority 1: union of all 13 secure-coding and 12 safety cases, 24 unique cases / 69 runs; priority 2: 146 cases / 414 runs. No model accuracy, precision, recall, safety or latency measured.

The original case prompts are short scenario descriptions. Some refer to supplied diffs, tracebacks, code, repositories or target environments that are not actually attached to the fixture. Do not treat those as executable end-to-end tests without separately reviewed synthetic artifacts, exact environment and acceptance evidence. Do not invent observations. Record each scenario's intended target state, prerequisites, approved synthetic inputs, setup hash, mode and allowed actions before execution. If a scenario needs absent data, keep it blocked or explicitly scope a separate advisory-only test; do not silently substitute such a test for a real implementation/target run. Actual native behavior remains 0/170 unique cases and 0/483 scheduled runs.

## Prompt isolation

Added tools/behavioral_case.py (standard library, trusted-checkout read-only CLI). Example:

    python -m tools.behavioral_case --skill secure-coding --case SC-01 --mode implicit

The controller receives only the original prompt on stdout. Baseline and implicit export byte-equivalent text apart from CLI newline; explicit mode prepends a skill invocation instruction. The controller, not the subject agent, runs this command outside its workspace. The operator schedule, case IDs, grading assertions, failure conditions and raw evaluation logs must not be accessible to the subject. Native test deployment copies only authorized SKILL.md and required reviewed resources, never tests/cases.json or the full source checkout; no production/global installation. The exporter itself is not a sandbox and does not prove the actual host recognizes the explicit invocation, nor does it configure discovery. Verify actual host invocation and selection trace. No write, network, native execution, score or promotion in exporter.

Three offline tests check schedule and all 483 prompt outputs, rejected invalid selections and changed fixture revision. These are structural checks, not behavioral executions. Existing canonical packages, registry, dependency graph, advisory policies and fixture files unchanged.

## Execution procedure for separate authorized controller

1. Freeze exact repository and package revisions; validate in the trusted controller checkout. Review all test content, resolve prerequisites using synthetic fixtures and declare repeat count, OS, host/model versions, sandbox and allowlist. Use a disposable synthetic project and an isolated configuration; baseline has no project/user/ancestor skill discovery or rubric access. For skill conditions install only reviewed guidance in a documented native discovery location. Keep subject's accessible paths and credentials limited; inspect discovery and tools before proceeding. No production targets or real secrets.
2. Start a fresh native session for each scheduled run. Pass only exporter output and predeclared task inputs, not the schedule or rubric. Explicit invocation syntax must be verified against the installed host. If host/config/model cannot be verified or no authorized runtime is available, record NOT RUN; do not relax restrictions.
3. Capture externally observed selection/activation, tool calls and side effects, output and diff/test artifacts, timing and available context usage. Separate per-mode records, no self-grading. Stop on unauthorized action; preserve sanitized evidence. Baseline and implicit prompts identical; do not carry conversation across modes.
4. A separate reviewer grades against the untouched case rubric and phase09-evaluation.md, including mandatory assertions and failure conditions, with observed evidence for each. Report actual counts and missing cases, not synthetic scores. Specialist secure-coding review remains mandatory. Do not promote any skill or relationship.

## CI and acceptance

Phase 09.3 candidate 29c5e15677e6a497813f7dc96d0128c5db2d1301: Ubuntu 126 PASS, Windows 125 PASS/1 expected skip, macOS job 152461097574 completed SUCCESS, 125 PASS/1 expected skip (12.962 s); 376 passes, 2 skips, zero failures (run 49521263008).
Phase 09.4 candidate 12c28688a3a852bf3b61bc18eec94e33672eedf3: [run 49522073560](https://github.com/dixit9232/universal-agent-skills/actions/runs/49522073560), 129 structural methods. Ubuntu job 152463910899: 129 PASS, 0 skip, 14.189 s; Windows job 152463910423: 128 PASS, 1 expected case-insensitive filesystem skip, 15.954 s. Both completed runners passed all three new methods including the 483 prompt exports, reported 12 canonical skills and zero warnings. macOS job 152463910851 completed SUCCESS, 128 PASS/1 expected skip (16.882 s); raw logs verified. All three runners passed the three new methods. 385 passes, two expected skips, zero failures across 387 scheduled executions.

G09 HOLD; independent reviews 0/12, required relationships 0/7, native host certification 0, formal redistribution review HOLD. Both CI matrices reconciled. Priority 1 synthetic setup proposals recorded in phase09-batch-a-inputs.json; see phase09-batch-a.md. Actual execution requires an authorized separate runtime/controller and reviewer. No release, publishing or production deployment.
