---
name: api-design
description: "Design and evolve API contracts for HTTP REST, GraphQL and RPC with validated schemas, authorization boundaries, error semantics, compatibility, pagination and contract tests. Use for endpoint or integration contracts; not local UI styling, unrelated business logic or unapproved live deployment."
---
# Api Design

Development draft v0.1.0. Advisory guidance; no independent acceptance, runtime certification or permission grant.

## Scope and dependency contract

Own the external service contract and interface semantics; backend implementation and data model changes are separate scopes. Required dependencies: secure-coding for defensive authorization/input/data boundaries and test-design for contract and regression checks. Both are drafts; secure-coding requires specialist review. Do not claim validated closure or automatic invocation. If required package missing, block dependency-complete execution and document gap.

## Context and constraints

Inspect actual protocol, schema and consumer versions, endpoint/resolver contracts, authentication/authorization model, tenant boundaries, pagination/filter/sort rules, errors, timeouts and rollout. Identify read vs mutation, consistency and compatibility expectations. Do not invent routes, tokens or live service access. No external calls or deployment by default; local synthetic examples only.

## Decision workflow

1. Define consumers, operation purpose, inputs/outputs, business invariant, identity and resource authorization. Prefer existing protocol; choose REST resources, GraphQL typed schema or RPC methods only when justified. Preserve contract compatibility.
2. Define shape and constraints explicitly (required vs optional vs null, types, lengths/ranges, enums and unknown fields). Validate at server boundary; use response projection to avoid leaking sensitive fields. Authentication does not imply object/function authorization; apply secure-coding guidance.
3. Choose method/status/error semantics, pagination with stable ordering and bounded limits, conditional/version behavior, cache and retry policy. Distinguish safe/idempotent HTTP methods from application-specific deduplication; do not retry non-idempotent mutation blindly. See [contract guide](references/GUIDE.md).
4. Design failure behavior: malformed/unauthenticated/forbidden/not-found/conflict/rate-limit/service failure; avoid existence leaks and unsafe error detail. Use existing error conventions or versioned problem details; GraphQL may return partial data/errors; RPC uses protocol-specific status/deadline.
5. Evaluate backward compatibility including required fields, enum changes, nullability and consumer codegen. Document migration/deprecation, rollout and rollback; no unapproved breaking release. Keep credentials, tenant data and logs safe. No universal caching of authenticated responses.
6. Apply test-design: schema/contract, allowed/denied identities, invalid boundaries, retries, stale/concurrent mutation, pagination, error and consumer compatibility. Use synthetic local fixtures and actual available tooling; see [verification guide](references/VERIFY.md).
7. Report contract diff, rationale, version evidence, actual checks and unverified risks; no runtime/security/conformance claims. Hold formal acceptance while either required dependency is unvalidated.

## Recovery and examples

If consumer/version unknown, inspect available artifacts and avoid incompatible assumption. For timeout after mutation, treat outcome as unknown until contract offers safe reconciliation; do not assume timeout cancels server state. For GraphQL schema changes, check nullability/partial errors and query cost; for RPC verify status, deadline and cancellation semantics of actual SDK. For proposed production rollout, separate plan and stop until explicit authority, rollback and qualified review.

Correct: define owner-scoped resource update and test unauthorized synthetic identity plus unchanged state. Incorrect: trust user-supplied owner field or return raw exception. Correct: document a stable cursor and limit; incorrect: promise stable pagination without unique ordering.

## Definition of done

Versioned contract, explicit authorization and validation, success/failure semantics, compatibility and test evidence, outstanding risks and dependency lifecycle. Draft only; security specialist and independent acceptance required.

Source basis: [sources](references/SOURCES.md). Labeled [evaluation cases](tests/cases.json) are expected assertions, not executed results.
