# P12 — Test Design domain research

Checked 2026-12-15; domain assurance.testing. Scope: Design tests for expected and adverse behavior. No target application, installed framework, host or live evaluation supplied. Source ledger IDs S46, S47, S48, S49, S50. Official unittest, pytest and Playwright docs; actual tool versions from project manifests. Existing foundation uses Python 3.13 unittest; no target application test runner or browser verified.

## Source matrix

| ID | Source | Version and supported claim | Confidence / reuse |
|---|---|---|---|
| S46 | [Parametrize fixtures and test functions](https://docs.pytest.org/en/stable/how-to/parametrize.html) | Stable docs; installed version unknown; Parameterized test inputs with separate expected outcomes. | Documentary high for scoped claim; Reference only; independently authored procedure; verify rights before copying |
| S47 | [How to use fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html) | Stable docs; installed version unknown; Explicit test setup, fixture scope and cleanup. | Documentary high for scoped claim; Reference only; independently authored procedure; verify rights before copying |
| S48 | [Best Practices](https://playwright.dev/docs/best-practices) | Living docs; installed version unknown; Isolate tests, assert user-visible behavior, use resilient locators and waiting assertions. | Documentary high for scoped claim; Reference only; independently authored procedure; verify rights before copying |
| S49 | [unittest](https://docs.python.org/3/library/unittest.html) | Current documentation; project uses Python 3.13, consult matching version; Test cases, fixtures, setup/cleanup and independent suites. | Documentary high for scoped claim; Reference only; independently authored procedure; verify rights before copying |
| S50 | [Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) | 2018 article; practitioner guidance; Favor fast focused tests with selected integration and user-facing checks; not a mandated ratio. | Documentary high for scoped claim; Reference only; independently authored procedure; verify rights before copying |

## Task and decision research

Sources S46–S50 inform parameterization, fixture lifecycle, isolated tests, observable browser assertions and layered verification. Use the installed runner's version-matched API; examples are conceptual and not a required new dependency.

| Scenario | Level | Oracle |
|---|---|---|
| Pure amount/validation rule | Unit | Exact expected result and rejected boundaries |
| Persisted record or transaction | Integration | Actual durable state, rollback and constraints |
| API schema and consumers | Contract/integration | Status, response shape, error semantics and compatibility |
| Authorization | Integration | Correct owner allowed; other owner denied; no state mutation |
| Critical web journey | End-to-end | User-visible outcome, roles/names and relevant state |
| Slow/flaky check | Focused reproduction | Observable condition, deterministic fixtures, explain failure |

Original example: a limit of 10 items. Input counts 9 and 10 are accepted, 11 rejected, negative/non-integer rejected per contract; verify rejection leaves store unchanged. If requirements do not specify negative values, flag assumption instead of blessing behavior. A synthetic two-user matrix checks access to owned and unowned records with same role. Check real database transactions in a disposable environment; a mocked repository cannot establish database integrity.

For async flows, wait on meaningful completion condition with bounded timeout; capture failure evidence. Use fake clock for unit logic only when appropriate. For performance, record baseline, workload and environment before thresholds; avoid treating CI duration as production SLA. Use minimal fixtures and explicit cleanup to reduce runtime without hiding failures.

## Verification, risks and maintenance

For each check, capture ID, requirement, layer, inputs, expected outcome, actual outcome, environment/version, exact command, status and evidence location. Count scheduled, executed, passed, failed and skipped separately; parameterized subcases may not be counted as distinct test methods. A skipped check is not a pass. If runner returns zero tests, do not claim meaningful success.

Reproduction: establish baseline, select failing test where practical, patch within authority, re-run targeted and related tests. Preserve prior failure evidence. If flaky, record repeat behavior and investigate root cause; no unlimited retries. Use synthetic data, no secrets, cleanup disposable state.

Example collaboration: task-planning defines acceptance for account edits, secure-coding specifies owner-denial invariant, test-design implements authorized synthetic tests, frontend-accessibility evaluates relevant web form interactions. No automatic invocation or scope expansion.

Independent review checks oracle quality, mutation safety, relevant negative cases and reproducibility. No real target runner/host supplied for this draft; all labeled behavior cases remain NOT RUN.

## Scope, overlap and version gaps

Activation: New feature or bug requiring test cases, coverage or regression checks. Testing strategy, boundary/failure cases, flaky tests or risk-based verification. Exclusions: Documentation-only wording or informational request with no behavior to verify. Independent review of unrelated implementation without test-design scope. Production load, live external service mutation or unauthorized security testing. Context: Observable requirements or known defect and actual expected behavior. Relevant authorized code and existing test commands/fixtures, or explicit test-design-only mode. Installed versions, runner/platform and data boundaries known where execution is requested. Shared engineering, permissions and verification policies already apply. No new graph edge. Preserve existing architecture and select the smallest appropriate change; inspect actual versions and tools before version-specific advice. Recheck source changes, dependencies and regression evidence at maintenance. Independent review and actual host/application evidence NOT RUN. P13 creates one draft with original examples and labeled cases. No other catalog ID authored in this domain.
