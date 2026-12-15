# P12 — Backend Engineering domain research

Checked 2026-12-15. Scope applications.backend: Implement backend business logic and boundaries. Documentary evidence; actual target project and installed versions unknown. Node.js supported release schedule; Express/NestJS living guides; Laravel 12.x selected reference (13.x also documented); Python 3.13, FastAPI living guide and Django 6.0 reference. Inspect actual runtime, package/composer/Python locks, framework, database/queue and deployment targets. No universal support claim.

| ID | Source | Version and supported claim | Reuse |
|---|---|---|---|
| S105 | [Release schedule](https://nodejs.org/en/about/previous-releases) | Living release schedule; Select supported runtime from actual project constraints and verify lifecycle. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S106 | [Don't Block the Event Loop](https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop) | Living guidance; Bound event-loop and worker-pool work, including adversarial input. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S107 | [Production security](https://expressjs.com/en/advanced/best-practice-security/) | Living guide; match installed major; Use secure transport, input handling, dependency maintenance and appropriate middleware. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S108 | [Providers](https://docs.nestjs.com/providers) | Living guide; Dependency injection enables replaceable service and infrastructure boundaries. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S109 | [Validation](https://laravel.com/php/docs/12.x/validation) | Laravel 12.x reference, not latest; Form requests support structured validation and authorization; use validated data. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S110 | [Authorization](https://laravel.com/php/docs/12.x/authorization) | Laravel 12.x; Policies and gates distinguish authentication from resource permissions. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S111 | [Database](https://laravel.com/php/docs/12.x/database) | Laravel 12.x; Use transaction boundaries and monitor query time; account for implicit commits. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S112 | [Queues](https://laravel.com/php/docs/12.x/queues) | Laravel 12.x; After-commit dispatch avoids premature job visibility; configure retry and timeout semantics. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S113 | [Coroutines and tasks](https://docs.python.org/3.13/library/asyncio-task.html) | Python 3.13; Structured concurrency, deadlines and cancellation; do not swallow cancellation. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S114 | [Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/) | Living guide; Compose typed dependency boundaries, including request-scoped resources. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S115 | [Database transactions](https://docs.djangoproject.com/en/6.0/topics/db/transactions/) | Django 6.0 reference; Atomic transaction boundaries and post-commit callbacks; callbacks do not undo committed data. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S116 | [Signals](https://opentelemetry.io/docs/concepts/signals/) | Living guide; Use correlated traces, metrics and logs for observable service behavior. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S117 | [HTTP tests](https://laravel.com/php/docs/12.x/http-tests) | Laravel 12.x; Exercise HTTP behavior with appropriate response and state assertions. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S118 | [Testing](https://fastapi.tiangolo.com/tutorial/testing/) | Living guide; Use test clients and matching asynchronous tests where necessary. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S119 | [Test runner](https://nodejs.org/api/test.html) | Living API reference; verify installed major; Use built-in test runner where supported; preserve existing test stack. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S51 | [Application Security Verification Standard](https://owasp.org/projects/asvs) | Stable 5.0.0 observed; Security verification requirements for web applications; choose applicable scope and version. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |
| S53 | [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Living guidance; Deny by default, least privilege, server-side authorization for every relevant request. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |
| S54 | [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) | Living guidance; Validate syntax and business semantics at trust boundaries; validation is not authorization. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |
| S55 | [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) | Living guidance; Parameterized queries for values, approved mapping for dynamic identifiers. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |
| S59 | [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Living guidance; Useful security events with sensitive data excluded and log protection. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |
| S88 | [HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | RFC 9110, June 2022; Method semantics, conditional requests, status codes and idempotence; non-idempotent retries require care. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S93 | [Deadlines](https://grpc.io/docs/guides/deadlines/) | Living guide; Clients need explicit realistic deadlines; propagate budget and stop unnecessary work on cancellation. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S96 | [Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html) | PostgreSQL 18; Isolation changes visible anomalies; serialization failures may need whole-transaction retry. | Reference only; original guidance and examples; verify upstream license before additional reuse |

## Architecture and stack research

Choose existing conventions and the smallest testable boundary. Clean Architecture is a dependency direction, not a mandatory folder tree. Transport translates request/response; application service coordinates policy and domain behavior; infrastructure implements persistence, queue and external adapters. Keep pure business rules independent of network/ORM when beneficial. Prefer single deployable modular service until evidence supports microservices.

| Concern | Node.js | Laravel | Python |
|---|---|---|---|
| Entry boundary | Existing Express middleware/router or Nest controller/guards | Form request, middleware, controller and policy | FastAPI dependency/router or Django view/service |
| Business logic | Inject service/repository through existing module conventions | Application action/service; Eloquent behind appropriate boundary | Plain use case with injected dependencies; framework adapters |
| Concurrency | Bound I/O and CPU work; avoid synchronous long handlers | Short transactions, explicit queue worker limits | Match sync/async libraries, cancellation and resource lifetime |
| Persistence | Parameterized driver/ORM, explicit transaction | DB transaction; check implicit DDL commits | Django atomic or actual ORM session transaction |
| Tests | Existing runner or node:test when supported | Existing PHPUnit/Pest HTTP and database tests | Existing pytest/unittest and matching test client |

Version decisions: S105 release lifecycle, S106 event loop, S107 Express, S108 Nest providers. Verify Node major, module system, middleware/error semantics and package lock; don't assume Express 4/5 async error behavior is identical. S109–S112 Laravel 12.x reference and S117 tests: use actual composer.lock, PHP version, FormRequest validated fields, resource policies, scoped queries, DB transactions and job timing. Laravel 13.x exists; do not upgrade by default. S113 Python 3.13 cancellation, S114 FastAPI dependencies, S115 Django 6.0 atomic/on_commit, S118 tests; check actual Python, ASGI/WSGI, Pydantic/ORM and sync/async support. Do not block the event loop with synchronous I/O or swallow cancellation; cleanup resources in finally. S119 Node tests; retain installed test stack.

Original framework-neutral TypeScript-shaped pseudocode, not target-tested:

~~~ts
async function changeTitle(actor, command, deps) {
  return deps.db.transaction(async (tx) => {
    const task = await tx.tasks.findForUpdate(actor.tenantId, command.id);
    if (!task || !deps.policy.canEdit(actor, task)) {
      throw new DomainError("Not allowed");
    }
    const title = deps.rules.validateTitle(command.title);
    await tx.tasks.updateTitle(task.id, actor.tenantId, title);
    await tx.outbox.add({ type: "TitleChanged", taskId: task.id });
    return { id: task.id, title };
  });
}
~~~

Illustrative interfaces only: confirm actual locking, atomicity, parameter binding, tenant scoping and error mapping; outbox in same transaction where reliable publication is required. Do not infer exactly-once delivery. If external effects occur, isolate them from transaction retries and handle deduplication/reconciliation. Avoid leaking existence of unauthorized records. API Design owns contract semantics, Database Design can advise on schema but no new graph edge, Test Design owns verification. Secure Coding is transitively required through API Design.

## Security and operations research

Production-oriented guidance, not production authority. Use S51/S53/S54/S55/S59 and actual stack controls. Authenticate via established libraries, validate token signature and expected issuer/audience/expiry for relevant token type; derive tenant/actor from trusted context, use policy checks for objects and actions, deny by default. OAuth/OIDC redirect and token flows use established provider/library configuration. Do not invent cryptography, disable TLS verification, expose debug or log credentials. Use parameterized values and allowlisted dynamic identifiers; prevent mass assignment and unsafe serialization. Rate-limit costly actions with appropriate identity and storage; distinguish abuse controls from authorization. Limit request body and file processing, validate content and isolate untrusted data. Use environment-specific secret stores, least privilege, redaction and rotation; no live secret retrieval.

| Failure mode | Decision | Evidence |
|---|---|---|
| Duplicate command/delivery | Atomic business invariant and durable deduplication if contract requires | Duplicate, concurrent and retry cases |
| Timeout/dependency outage | Bounded deadline, retry only safe operation, backoff/jitter, circuit/bulkhead when justified | Fault injection and recovery |
| Commit vs message publication | After-commit for visibility; outbox for atomic persistence of publication intent, retry/reconcile | Crash between commit and dispatch, duplicate consumer |
| Pool/queue pressure | Bound concurrent work and queue length; reject/degrade predictably | Representative saturation metrics |
| Tenant-specific caching | Private scoped keys or no cache; invalidate after relevant state change | Cross-tenant denial and stale-data cases |

S116 OpenTelemetry signals: use existing structured logging and correlation identifiers; traces/metrics where installed and appropriate. Measure p50/p95/p99 latency with sample count, throughput, errors, saturation, event-loop delay or worker/DB/queue metrics as relevant. Avoid sensitive payloads and unbounded metric labels. No exporter or external telemetry endpoint without authorization. Measure comparable workload and environment before optimization; test query shape/index before cache or architecture changes. Local health/readiness checks should avoid exposing internal data; readiness reflects dependencies needed for service traffic, liveness should not amplify dependency outages. Graceful shutdown stops admission and drains/cancels bounded in-flight work according to runtime. No guaranteed SLA without measurement.

Rollout plan: backwards-compatible contract/schema, configuration and artifact integrity, local tests, recovery trigger, previous compatible artifact and verified data recovery. Separate approval for deployment, infrastructure, production migration and secrets. Do not claim rollback reverses committed external effects. Microservices introduce network failure, consistency and observability costs; require evidence before splitting.

## Verification and maintenance

Use required API Design and Test Design. Map acceptance to actual behavior and state. In a disposable environment, check pure rules, allowed and denied synthetic identities/tenant objects, invalid data and safe error mapping, actual DB constraints/rollback/concurrency, API contract compatibility, duplicate command and job delivery, dependency timeout/cancel, queue publication and recovery, cache isolation/invalidation, limits, graceful shutdown and log redaction where relevant. Mock external services with explicit contract; mocks do not prove database durability or authorization at an actual deployed boundary.

Use installed project commands only (examples: node --test if supported, php artisan test if configured, python -m pytest if installed). Check lint/type/static analysis, integration suite, exact runtime/framework/driver versions, and actual synthetic data cleanup. Record comparable measured baseline for performance; no live traffic/load or production mutation. Explicitly report blocked tests, actual command, environment, expected/actual, PASS/FAIL/NOT RUN/N/A, source revision and risk.

All labeled behavior cases and example snippets NOT RUN. CI validates skill package structure, not a backend service. Required API Design and Test Design and transitive Secure Coding remain unvalidated; specialist and independent gates remain HOLD.

## Scope and dependency disposition

Activation: Server-side feature, business rule, service refactor or persistence integration. Authorized backend reliability, queue, transaction or measured performance repair. Exclusions: Pure browser/native UI or contract-only design without service implementation. Unauthorized production access, deployment, data migration, credential access or live load testing. Unrequested architecture/framework migration or infrastructure provisioning. Prerequisites: Authorized service scope, actual manifests/locks, API contract, data invariants, identity/tenant model and existing tests. Runtime, framework, database, queue, cache, deployment topology and synthetic isolated test environment identified where applicable. Required api-design and test-design drafts available; api-design transitively requires secure-coding. All remain unvalidated; independent/specialist review HOLD. Required edges: api-design, test-design. Preserve exact graph; all targets remain draft. No new edge or automatic activation. Recheck manifests, primary sources, tests and specialist evidence when versions change. No live host/application acceptance.
