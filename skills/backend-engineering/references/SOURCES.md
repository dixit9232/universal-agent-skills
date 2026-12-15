# Source matrix

New records checked 2026-12-15; reused records retain original date. Primary documentary evidence, original procedures/examples; no upstream skill code imported. Review further reuse rights.

| ID | Source | Version | Claim |
|---|---|---|---|
| S105 | [Node.js: Release schedule](https://nodejs.org/en/about/previous-releases) | Living release schedule | Select supported runtime from actual project constraints and verify lifecycle. |
| S106 | [Node.js: Don't Block the Event Loop](https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop) | Living guidance | Bound event-loop and worker-pool work, including adversarial input. |
| S107 | [Express: Production security](https://expressjs.com/en/advanced/best-practice-security/) | Living guide; match installed major | Use secure transport, input handling, dependency maintenance and appropriate middleware. |
| S108 | [NestJS: Providers](https://docs.nestjs.com/providers) | Living guide | Dependency injection enables replaceable service and infrastructure boundaries. |
| S109 | [Laravel: Validation](https://laravel.com/php/docs/12.x/validation) | Laravel 12.x reference, not latest | Form requests support structured validation and authorization; use validated data. |
| S110 | [Laravel: Authorization](https://laravel.com/php/docs/12.x/authorization) | Laravel 12.x | Policies and gates distinguish authentication from resource permissions. |
| S111 | [Laravel: Database](https://laravel.com/php/docs/12.x/database) | Laravel 12.x | Use transaction boundaries and monitor query time; account for implicit commits. |
| S112 | [Laravel: Queues](https://laravel.com/php/docs/12.x/queues) | Laravel 12.x | After-commit dispatch avoids premature job visibility; configure retry and timeout semantics. |
| S113 | [Python Software Foundation: Coroutines and tasks](https://docs.python.org/3.13/library/asyncio-task.html) | Python 3.13 | Structured concurrency, deadlines and cancellation; do not swallow cancellation. |
| S114 | [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/) | Living guide | Compose typed dependency boundaries, including request-scoped resources. |
| S115 | [Django: Database transactions](https://docs.djangoproject.com/en/6.0/topics/db/transactions/) | Django 6.0 reference | Atomic transaction boundaries and post-commit callbacks; callbacks do not undo committed data. |
| S116 | [OpenTelemetry: Signals](https://opentelemetry.io/docs/concepts/signals/) | Living guide | Use correlated traces, metrics and logs for observable service behavior. |
| S117 | [Laravel: HTTP tests](https://laravel.com/php/docs/12.x/http-tests) | Laravel 12.x | Exercise HTTP behavior with appropriate response and state assertions. |
| S118 | [FastAPI: Testing](https://fastapi.tiangolo.com/tutorial/testing/) | Living guide | Use test clients and matching asynchronous tests where necessary. |
| S119 | [Node.js: Test runner](https://nodejs.org/api/test.html) | Living API reference; verify installed major | Use built-in test runner where supported; preserve existing test stack. |
| S51 | [OWASP: Application Security Verification Standard](https://owasp.org/projects/asvs) | Stable 5.0.0 observed | Security verification requirements for web applications; choose applicable scope and version. |
| S53 | [OWASP: Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Living guidance | Deny by default, least privilege, server-side authorization for every relevant request. |
| S54 | [OWASP: Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) | Living guidance | Validate syntax and business semantics at trust boundaries; validation is not authorization. |
| S55 | [OWASP: SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) | Living guidance | Parameterized queries for values, approved mapping for dynamic identifiers. |
| S59 | [OWASP: Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Living guidance | Useful security events with sensitive data excluded and log protection. |
| S88 | [IETF: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | RFC 9110, June 2022 | Method semantics, conditional requests, status codes and idempotence; non-idempotent retries require care. |
| S93 | [gRPC project: Deadlines](https://grpc.io/docs/guides/deadlines/) | Living guide | Clients need explicit realistic deadlines; propagate budget and stop unnecessary work on cancellation. |
| S96 | [PostgreSQL project: Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html) | PostgreSQL 18 | Isolation changes visible anomalies; serialization failures may need whole-transaction retry. |
