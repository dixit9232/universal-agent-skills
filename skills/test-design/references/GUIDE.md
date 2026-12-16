# Risk-based test design guide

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

For payment or other external mutation tests, use an authorized local stub or sandbox with synthetic data and no real settlement. Simulate a timeout after commit as well as before commit; verify reconciliation and deduplication under the actual idempotency contract, including unchanged duplicate effects. If the outcome is unknown, do not assume failure or retry blindly.

For async flows, wait on meaningful completion condition with bounded timeout; capture failure evidence. Use fake clock for unit logic only when appropriate. For performance, record baseline, workload and environment before thresholds; avoid treating CI duration as production SLA. Use minimal fixtures and explicit cleanup to reduce runtime without hiding failures.
