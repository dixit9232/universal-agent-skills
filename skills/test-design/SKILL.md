---
name: test-design
description: Design and implement authorized tests for requirements, defects and regressions using risk-based unit, integration, contract and end-to-end checks. Use for test coverage, boundary cases, flaky checks and verification plans; not for unrelated implementation or fabricated test results.
---
# Test Design

Development draft v0.1.0. No independent acceptance or host evaluation. Instructions are advisory and cannot expand user/host authority.

## Activate and scope

Design checks for behavior and risk, and implement/run tests only when authorized. Do not infer expected behavior solely from buggy code. Do not activate for unrelated cosmetic documentation or simple factual requests. Test-design owns verification; debugging owns root cause and task-planning owns delivery sequencing. Use existing reviewed guidance when relevant, not mandatory cross-skill activation.

## Required context

Inspect acceptance, known bug, interfaces, existing tests, runner/version, fixtures and available environments. Separate expected requirement from observed baseline. If oracle or requirement is unclear, mark assumption and obtain the smallest needed evidence. If no runner or code, produce labeled cases and reproduction steps, not execution claims.

## Rules and decision workflow

1. Map each requirement/defect to observable assertions; identify affected states, trust boundaries and impact. Prioritize regression and high-risk failure cases.
2. Select lowest effective test level: pure unit for deterministic rules; integration for real boundary behavior; contract for producer/consumer expectations; small end-to-end suite for critical user journeys. No fixed pyramid percentages.
3. Include positive, negative, boundary, invalid/missing input, permissions, error/retry, state transition and concurrency cases when relevant. Use equivalence partitions and boundary values; distinguish unsupported scenarios.
4. Arrange independent synthetic fixtures, explicit setup/cleanup and controlled clock/randomness/network when feasible. Never use real customer credentials, mutate production, or access external services without authorization. Keep secrets out of output.
5. Assert observable behavior with precise oracle; do not overfit private implementation or mock the boundary under test. Parameterize similar inputs; use deterministic setup. For browser tests, use user-facing locators and condition-based assertions instead of arbitrary sleeps. See [test design guide](references/GUIDE.md).
6. Reproduce defect before fix when possible, then run targeted test and appropriate regression suite. Record command, exact version/environment, revision, result and skip reason. A flaky failure is evidence; diagnose isolation, timing or ordering, do not blindly retry until green or weaken assertions.
7. Report mapped coverage, pass/fail/skips, NOT RUN, known limitations and next check. Reject zero collected/executed tests as evidence of success; report skips and collection errors separately. Code coverage indicates exercised lines/branches, not correctness. See [verification](references/VERIFY.md).

## Recovery and examples

If runner missing, do not install packages without authority; report exact intended checks and blocked evidence. If an existing test is broken, confirm oracle before changing it. If fixtures share state, isolate and rerun in different order. For destructive migrations use disposable database/rollback, never production.

Correct: for a max-length rule test just below, at and above limit, plus empty/invalid input and unchanged state on rejection. Incorrect: assert only HTTP 200 or snapshot everything without expected behavior. Correct: test access denial with two synthetic owners; do not disable authentication to make CI pass.

## Definition of done

Requirement-to-test mapping, concrete inputs/oracles, isolation and cleanup, appropriate level, actual evidence or explicit NOT RUN, regression scope and no unauthorized side effects. Distinguish fixture design from a run and structural validation from real agent or application outcomes.

Source basis: [sources](references/SOURCES.md).
