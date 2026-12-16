# Debugging evidence

Record ID, actual revision, environment/version, expected/observed, sanitized reproduction, hypotheses and discriminating observations, root-cause confidence, change scope, regression and related checks, limitations. Use observed failure before repair when possible; if unavailable say NOT RUN or not reproduced. A passing check after unrelated change does not prove causality. For bisect, distinguish genuine bad behavior from build/setup failures; skip untestable revisions and report an ambiguous candidate range rather than a unique culprit if evidence cannot distinguish it.

For flaky failures report sample count, failure count and conditions; for performance report workload, duration, p50/p95 or other relevant statistic with denominator and measurement setup. Avoid production logs, credentials and external traces. If evidence is insufficient, report the next safe discriminating experiment. No destructive resets, broad retries or suppressing checks.

Collaboration: task-planning sequences complex repair; debugging owns diagnosis; test-design owns test strategy; secure-coding covers affected trust boundaries; git-safe-workflow governs authorized Git changes. No automatic activation or grant. Independently review exact fix and actual regression evidence before acceptance.
