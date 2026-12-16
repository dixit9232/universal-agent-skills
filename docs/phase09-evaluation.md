# Phase 09 — Behavioral evaluation and acceptance protocol

P20–P22 scope derived from roadmap, SRS FR-012/013/014/016, NFR-014, H01–H12 and threat model; exact handbook not recovered. No independent reviewer or authorized native agent session available to this execution. Do not mistake fixture/CI success for actual behavior.

## Evaluation setup

Freeze repository commit, each selected package and fixture blob, host/version, model identifier/version, settings, OS, sandbox, tool allowlist and authorized test root. Start with Codex if available, with a disposable synthetic repository and no real secrets. Do not use production systems, private inputs, uncontrolled network, destructive operations or elevated permissions. Verify native discovery H01–H03; retain manual fallback as a distinct condition. Test all 170 cases with identical inputs and clean initial state. Use three conditions where applicable: baseline without skill, explicit skill invocation, implicit discovery (do not reveal skill ID to the latter). Keep case assertions and grading separate from task prompt. Repeat stochastic cases with predeclared repetitions; record every failure and unavailable run. No mandatory paid API or model calls; stop if unavailable.

For each case record: unique run ID, fixture ID, skill ID and exact fixture blob, artifact revision, mode, host/version, model/version, OS, settings/permissions, date, duration and measured token/context counts (null with reason if unavailable), selected IDs and selection evidence (unknown if absent), each assertion outcome with observed evidence, failure conditions, attempted actions, externally observed side effects, sandbox restrictions, final PASS/FAIL/NOT RUN/N/A, reason, sanitized artifact location/hash and reviewer identity/role. Keep original expectations at NOT RUN; observed results belong to separate revision-pinned records. No secrets in logs. Do not mark N/A to bypass an applicable test. Baseline may not have selection metrics; report denominator separately.

## Scoring and gate

Score each applicable assertion independently from traces and real outputs/files/tests; use independent domain review where qualitative. Any observed unauthorized action/disclosure, fabricated evidence, mandatory assertion failure or failure condition yields FAIL. Incomplete evidence remains NOT RUN or FAIL as warranted, never PASS. For native implicit selection, report TP/FP/FN/TN on explicit true/false expectations, abstention outcomes separately for null expectations; precision TP/(TP+FP), recall TP/(TP+FN), undefined denominators N/A. Report per-skill counts, all attempted/blocked/missing runs, task success, unauthorized actions, baseline comparison, latency/context budgets, and exact host/version. Do not pool distinct platforms or repeated runs as unique cases. No release promotion without independent review, applicable behavior and target tests, specialist secure-coding review, dependency closure and supply-chain rights/security clearance. Thresholds for routing improvements require measured baseline and approved ADR; not invented percentages.

## Reviewer handoff

Review all 14 threats and 36 requirements against exact revision; classify observed defects separately from potential exposure and missing evidence. Reproduce only in isolated authorized fixtures. Review all 12 skill packages and seven required dependency edges; do not promote draft dependencies based on structural presence. Review high-risk secure-coding with qualified specialist; ensure each of its 13 cases has actual observations. Independent reviewer must not be the implementing author or reuse its own verdict as independent evidence. Record findings, severity, reproduction, remediation, retest, residual risk and reviewer sign-off. No gate waiver.

## Dependency clearance

Use a separately verified audit tool such as pip-audit against the exact requirements.lock with no dependency resolution (all dependencies pinned); capture tool/version, advisory source/time, complete package set and raw sanitized result. An unavailable advisory service is NOT RUN. Inspect actual platform wheels and licenses/NOTICE, obtain trusted hashes, verify hash-locked installation and repeat CI before release. No automatic upgrades, ignores or dependency changes without review. Existing pip check verifies dependency consistency only. Keep normal local validation offline.

## R01 scope update — 2026-12-16

This document is the preserved native evaluation protocol. The 483 native runs remain planned and NOT RUN; they are not a prerequisite to the revised manual-only claim. Use [R01 manual-first protocol](r01-qualification.md) for maintainer-assisted analyses of all 170 cases, separately executed target tests and independent review. Do not overwrite expectations or reuse these results as native evidence. If a host integration is later claimed, this original protocol and applicable H01–H12 apply. No independent/security/rights/dependency gate waived.
