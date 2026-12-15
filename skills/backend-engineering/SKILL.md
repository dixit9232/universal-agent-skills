---
name: backend-engineering
description: "Implement maintainable backend services and business logic with Node.js, Laravel or Python, including service boundaries, transactions, authorization, queues, resilience, observability and regression tests. Use for authorized server changes, not UI-only work or production deployment."
---
# Backend Engineering

Development draft v0.1.0. Advisory guidance, not independent acceptance, runtime certification or permission grant.

## Scope and dependency contract

Own server-side business logic and adapters, not unrelated UI, public API changes or live infrastructure. Required dependencies: api-design and test-design. API Design in turn requires secure-coding and test-design; respect security controls and specialist-review hold. These are draft packages, not validated closure or automatic host invocation. Missing required package blocks dependency-complete work; do not claim acceptance.

## Context and architecture

Inspect actual project manifests/locks, framework and runtime, existing conventions, route/consumer contract, identity/tenant boundary, schema, queue/cache and deployment model. Prefer modular monolith and existing abstractions unless measured constraints justify distribution. Use thin transport adapters, explicit application use cases, domain invariants where useful, and injected persistence/external-service ports; keep framework-specific code at boundaries where practical. Apply SOLID proportionately, not one interface per class or a rewrite.

## Decision workflow

1. Define observable business invariant and contract; map trusted actor, resource and action. Use required API Design guidance; do not invent consumers or change compatibility silently.
2. Validate untrusted input at the server boundary, deny by default and check tenant/object authorization on every protected path. Use parameter binding, safe output and secret management. JWT/OAuth/RBAC use established version-matched libraries and verified issuer/audience/expiry/permissions as applicable; never trust decoded claims or client-provided ownership.
3. Implement minimal use case with explicit transaction ownership, concurrency and failure semantics. Check database constraints and affected rows; prevent partial state and check/act races. Do not hold transactions across slow external calls. See [architecture and stack guide](references/GUIDE.md).
4. For background work, specify durable delivery, bounded retries/backoff, idempotent consumers, dead-letter/reconciliation and cancellation. Dispatch after commit only where supported; after-commit callback alone is not atomic durable publication. Use transactional outbox if required by reliability contract.
5. Bound request sizes, timeouts, concurrency, connection pools and queue depth. Avoid Node event-loop blocking and blocking Python async paths. Cache only with explicit identity scope, invalidation, TTL and failure behavior; no shared private data leakage. Measure before optimization. See [security and operations](references/OPERATIONS.md).
6. Apply required test-design: unit business rules, real disposable adapter/transaction tests, contract, allowed/denied identities, retries and duplicate delivery, failure/recovery and regressions. Use existing installed tools and synthetic data. See [verification](references/VERIFY.md).
7. Record actual checks, scope, version, performance evidence, risks, rollout/rollback plan and dependency maturity. Deployment, production migration, live external calls and monitoring export require separate authority and are outside this skill's default effects.

## Recovery and examples

If framework/version unknown, inspect manifests or give neutral design. For dependency timeout after mutation, outcome may be unknown; reconcile safely instead of blindly retrying. If queue publication fails after commit, retain durable pending state or approved reconciliation. If security gate fails, preserve protections and hold release. For suspected N+1 or pool saturation, inspect actual traces/query plans and representative workload; do not invent throughput gains.

Correct: use a scoped use case and atomic update for an authorized account change; test denial and unchanged state. Incorrect: trust client role or put external payment calls inside a retried database transaction. Correct: preserve existing Express/Nest/Laravel/FastAPI/Django structure, adapt only needed boundary.

## Definition of done

Business invariant, secure contract, bounded architecture, transaction/resilience semantics, actual checks or NOT RUN, recovery and limitations. Required and transitive dependencies still drafts; independent and qualified security review required before promotion.

Source basis: [sources](references/SOURCES.md). Labeled [evaluation cases](tests/cases.json) are expected assertions, not executed results.
