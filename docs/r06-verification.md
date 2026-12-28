# R06 — Manual dependency composition and closure

Date: 2026-12-19. Baseline 10c32db63b292897a2c78b085a481cd722f019c8. ADR 0012 manual-first scope. Maintainer-side structural and explicit composition evidence only. No independent validation, native host execution, target application run, skill promotion, release or additional mandatory spending.

## Scope and graph inventory

R06 evaluates the seven required edges and the one conditional edge with explicit manual composition scenarios. The canonical registry still has twelve draft packages, seven required edges, one conditional edge and no conflict edges. This work does not validate package maturity or replace an independent reviewer.

| Edge | Parent | Dependency | Kind | Recorded manual order |
|---|---|---|---|---|
| R06-E01 | api-design | secure-coding | required | secure-coding, test-design, api-design |
| R06-E02 | api-design | test-design | required | secure-coding, test-design, api-design |
| R06-E03 | backend-engineering | api-design | required | secure-coding, test-design, api-design, backend-engineering |
| R06-E04 | backend-engineering | test-design | required | secure-coding, test-design, api-design, backend-engineering |
| R06-E05 | database-design | test-design | required | test-design, database-design |
| R06-E06 | frontend-engineering | test-design | required | test-design, frontend-engineering |
| R06-E07 | flutter-engineering | test-design | required | test-design, flutter-engineering |
| R06-C01/C02 | frontend-engineering | frontend-accessibility | conditional | deferred when not applicable; frontend-accessibility, test-design, frontend-engineering when explicitly included |

## Manual composition scenarios

[r06-composition.json](r06-composition.json) records 12 scenarios: seven required-edge scenarios, two conditional-edge scenarios and three negative scenarios. Each scenario records an explicit task, the manual reading order, requested IDs, allowed IDs, optional conditional choice, mode and expected preflight result.

- **Required edges:** each scenario places the dependency before the dependent package. `api-design` and `backend-engineering` show the same transitive order in every applicable scenario. All orders return `review-only`, list every package as unvalidated and keep `execution_authorized` false.
- **Conditional edge:** with no explicit inclusion, the edge is listed as deferred and `frontend-accessibility` is not placed in the order. With explicit inclusion, it appears before both `test-design` and `frontend-engineering`. Conditional prose is never interpreted automatically.
- **Negative scenarios:** omitting a required dependency from allowed IDs blocks with `not-allowed`. Validated-only mode blocks the all-draft required closure and the explicitly included conditional closure with `unvalidated-dependency-or-selection`.
- **Conflict context:** the canonical MVP graph has no conflict edges. A synthetic two-package registry with a conflict is blocked with `skill-conflict` and an empty order. Unvalidated transitive closure is also blocked in validated-only mode.

These scenarios read the actual canonical registry and exercise the pure preflight function. They do not execute skill instructions, call a model, run a host, test a target application or establish independent acceptance.

## Executed checks

Local environment: Python 3.12.3 (not the declared Python 3.13 contributor runtime), isolated `.venv`, exact versions from `requirements.lock` installed. The hash-enforced lock was not used because Python 3.12 wheel selections are outside the recorded three-platform qualification. This is a local maintainer check, not an exact-package cross-platform CI result.

- `python -m unittest tests.phase04.test_r06_composition -v`: 4 tests PASS in 2.423s.
- `python -m unittest discover -s tests/phase04 -p "test_*.py" -v`: 168 tests PASS in 33.199s.
- The R06 tests call the canonical `tools.uas.build` and report no validation errors. Four new structural methods bring the suite from 164 to 168.
- Exact-candidate cross-platform CI for R06: **NOT RUN**.
- Independent dependency-closure validation: **NOT RUN**.

## Acceptance boundary and next task

Maintainer-side R06 composition preflight is delivered as scoped structural evidence. Independent validated closure remains **0/7**, FR-004 remains **HOLD**, all twelve skills remain drafts, and the release decision remains **NO-GO**. No promotion, package, tag or publication is authorized. R07 is next under the [R01 protocol](r01-qualification.md) and [roadmap](roadmap.md).
