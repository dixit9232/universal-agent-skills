# Phase 06 — scoped diagnostics verification

Date: 2026-12-15. Handbook P15–P16 reviewed. Batch D handoff 687e194e0fba3ea6a83fdd5f4841d6aabee8368d. Initial candidate 46c180967f9b42b88b48deba0de725221e2cdb81, refined candidate 6e89dcaed70cbe3c6d024428f266a1a3cb78ee96. Scope: research, optional local contributor diagnostics and internal structural tests. Full context collection and automatic intent router deliberately deferred. Independent review NOT RUN.

## Batch D reconciliation

Exact candidate aa12e14afc30362851412fc6bdf6a3c155db3325, CI 49513392752, now completed SUCCESS on all three platforms. Linux 71 passed; Windows 70 passed and 1 expected filesystem skip; previously queued macOS job 152433706270 completed 71 methods in 13.784s, 70 passes and one case-insensitive filesystem skip. Total 211 passes, 2 skips, zero failures out of 213 scheduled executions. Validation and registry report twelve canonical drafts, zero warnings. Batch C exact macOS remains canceled; no retrospective pass claimed. G03/G04/G05 formal acceptance still HOLD.

## Primary-source research and decisions

Seven records S145–S151 (151 total), research/phase06-discovery.md. Agent Skills specification, OpenAI Codex evaluation guide, Claude Code native discovery, GitHub Copilot native selection, Python 3.13 filesystem/JSON/TOML documentation. Source scope documentary. P15/P16 and ADR 0007 require demonstrated need; 0/170 native behavioral cases executed, no baseline or evidence of routing benefit. FR-018/019 full functionality remains deferred, not accepted. ADR 0009 defines limited FR-017 contributor diagnostics: explicit manifest presence observations for authorized scopes and selected-subset dependency preflight. This addresses the actual local graph-planning gap without claiming a native discovery failure.

## Implemented

- tools/context_probe.py, schemas/context-snapshot.schema.json: explicitly selected roots, 13 fixed marker names plus Git marker, maximum eight scopes/four relative components, no content reads/recursive scan/command execution/network. Presence hints only; versions, commands, actual framework, Git status, ignore semantics and unlisted scopes unknown. Link/reparse/hardlink/unsafe-path checks, no raw content/errors. Stable trusted local filesystem required; no concurrent hostile mutation sandbox or hard I/O wall-clock bound.
- tools/selection_plan.py, schemas/selection-plan.schema.json: explicit requested/allowed canonical IDs, fresh existing validator via CLI, required and explicitly opted-in conditional closure, deterministic dependency-first ordering, conflict/cycle/missing/disallowed/deprecated checks, validated-only default and draft-review mode, empty plan on blockage. No prompt interpretation, no automatic activation, no reference injection, no execution permission. Pure function ignores metadata prose. Refined candidate rejects malformed lifecycle values without unhandled exception and adds regression test.
- tests/fixtures/phase06/selection-cases.json, tests/phase04/test_phase06.py: 12 labeled explicit-ID cases plus synthetic adversarial graphs and isolated marker fixtures. 22 new test methods (21 initial plus malformed lifecycle), 93 total. No new package dependencies or changes to any skill package, catalog, canonical registry, lockfile or original validator.
- Documentation and ADR index/architecture/interface map/README updated. CI group now includes commit SHA to preserve older exact-candidate runs instead of repeatedly canceling queued platform jobs. No permission or action-pin changes. Full Git compare/tree confirms 15 candidate changed files (9 new, 6 modified), no deletions; all changed blob IDs matched and skill/registry paths untouched.

## Actual CI

Initial candidate 46c180967f9b42b88b48deba0de725221e2cdb81, [run 49515167350](https://github.com/dixit9232/universal-agent-skills/actions/runs/49515167350): all three jobs SUCCESS. Linux 92 passed; macOS 91 passed, 1 expected skip; Windows 91 passed, 1 expected skip. 274 passes, 2 skips, zero failures of 276 scheduled. 12/12 exact labeled plans on each runner, TP=16 FP=0 FN=0. Refined candidate 6e89dcaed70cbe3c6d024428f266a1a3cb78ee96, [run 49515265994](https://github.com/dixit9232/universal-agent-skills/actions/runs/49515265994):

| Runner | Job | Status at checkpoint | Test runtime |
|---|---|---|---|
| windows-latest | 152440151203 | 92 passed, 1 skipped (93) | 17.769 s |
| macos-latest | 152440151690 | 92 passed, 1 skipped (93) | 15.715 s |
| ubuntu-latest | 152440151766 | 93 passed, 0 skipped (93) | 10.149 s |

Reconciliation (2026-12-15): GitHub Actions jobs endpoint confirms all three exact-candidate jobs completed SUCCESS, including the macOS automated tests step. Phase 07 reconciliation retrieved the macOS log: 93 methods, 92 passed, one skip in 15.715 s; 12/12 explicit-ID cases exact, TP=16 FP=0 FN=0. Full refined matrix: 277 passes, two expected skips, zero failures (279 scheduled).

Completed successful refined jobs report 12/12 explicit-ID cases exact and TP=16 FP=0 FN=0 per run, twelve canonical drafts and zero warnings, style/syntax, compile, dependency install/check and registry consistency. Explicit-ID fixture set precision=16/(16+0)=100%, recall=16/(16+0)=100%; includes six blocked and six permitted cases. This is controlled dependency-plan set accuracy, not prompt intent accuracy, host activation or actual agent behavior. Do not pool duplicated platform runs as unique cases. Native discovery comparison, latency/context-budget benchmark and actual independent review NOT RUN. No target project contents were read in the marker fixtures.

## Acceptance and next work

P15/P16 research and constrained diagnostics candidate delivered. Full FR-018/019 deferred by evidence gate; formal G06 HOLD, G03/G04/G05 HOLD and all seven mandatory dependency edges unvalidated. 12 drafts, 170 behavioral cases NOT RUN, secure-coding specialist review NOT RUN. No live host evaluation, security clearance, release or deployment. FR-020 workflow/policy engine and FR-021/022 packaging/installer remain optional and deferred; evaluate Phase 07 only against actual measured need. Refined CI job-level reconciliation complete; conduct independent P20–P22 evaluation and audit before promotion. Documentation checkpoint uses skip-ci; results attach to exact executable commits.
