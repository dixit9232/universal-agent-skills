# P12 — Api Design domain research

Checked 2026-12-15. Scope applications.api: Design or change API contracts. Documentary evidence only; actual target project and installed versions unknown. HTTP RFC 9110/9111/9457; OpenAPI 3.1.1 selected reference baseline (not latest; match existing contract/tooling), GraphQL September 2025, gRPC living guides. Actual framework, schema dialect and client/SDK versions unknown.

| ID | Source | Version and supported claim | Reuse |
|---|---|---|---|
| S88 | [HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | RFC 9110, June 2022; Method semantics, conditional requests, status codes and idempotence; non-idempotent retries require care. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S89 | [HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) | RFC 9111, June 2022; Cache controls, validators and invalidation; shared cache restrictions for authenticated responses. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S90 | [Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) | RFC 9457, July 2023; Machine-readable HTTP error details; avoid disclosing implementation internals. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S91 | [OpenAPI Specification](https://spec.openapis.org/oas/v3.1.1.html) | 3.1.1; explicit reference baseline, not latest; Describe HTTP operations, schemas, responses and security requirements; use version-matched tooling. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S92 | [GraphQL Specification](https://spec.graphql.org/September2025/) | September 2025 edition; Typed schema, operation validation, execution, nullability and partial errors. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S93 | [Deadlines](https://grpc.io/docs/guides/deadlines/) | Living guide; Clients need explicit realistic deadlines; propagate budget and stop unnecessary work on cancellation. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S94 | [Status Codes](https://grpc.io/docs/guides/status-codes/) | Living guide; Use appropriate RPC status semantics and distinguish retryable conditions from permanent failure. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S51 | [Application Security Verification Standard](https://owasp.org/projects/asvs) | Stable 5.0.0 observed; Security verification requirements for web applications; choose applicable scope and version. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |
| S53 | [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Living guidance; Deny by default, least privilege, server-side authorization for every relevant request. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |
| S54 | [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) | Living guidance; Validate syntax and business semantics at trust boundaries; validation is not authorization. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |

## Decision research

Normative HTTP standards S88–S90, OpenAPI baseline S91, GraphQL spec S92, gRPC guidance S93–S94. Defensive references S51/S53/S54; select applicable controls, no compliance claim.

| Area | Design decision | Verification |
|---|---|---|
| HTTP operations | GET for retrieval; use intended method semantics; document status/headers/body; no body on 204 | Correct observable behavior and errors |
| Retry | Idempotent method effects differ from identical responses; for non-idempotent writes design explicit deduplication contract if required | Repeated request, key/payload mismatch, timeout-after-commit |
| Errors | Existing contract or RFC 9457 problem+json for HTTP; safe details and correlation; status consistent | No raw internal data; clients handle errors |
| Pagination | Bound page size; deterministic unique tie-break; define cursor opacity, filters and concurrent changes | No duplicates under promised consistency model; invalid cursor rejected |
| Cache | Declare appropriate private/no-store or explicit public caching per data sensitivity; validators when supported | Tenant isolation and invalidation |
| GraphQL | Schema nullability, field-level auth, operation validation, depth/cost limits where applicable, partial errors | Consumer schema checks, denied fields, error/partial-data cases |
| RPC | Versioned messages, compatible field evolution, explicit deadline and cancellation, status semantics | Deadline/unknown outcome, safe retry and client compatibility |

Original illustrative HTTP contract for a synthetic task list, not an implemented endpoint:

~~~yaml
openapi: 3.1.1
info:
  title: Task list example
  version: 1.0.0
paths:
  /tasks:
    get:
      parameters:
        - name: limit
          in: query
          schema:
            type: integer
            minimum: 1
            maximum: 100
      responses:
        "200":
          description: Authorized task list
          content:
            application/json:
              schema:
                type: object
                required: [items]
                properties:
                  items:
                    type: array
                    items:
                      type: object
                      required: [id, title]
                      properties:
                        id: {type: string}
                        title: {type: string}
        "400":
          description: Invalid query
        "401":
          description: Authentication required
~~~

This is a partial teaching example, not a complete production API: add actual security scheme, authorization contract, pagination cursor, errors, other responses and contract tests per project. Server derives actor/tenant from verified context; authentication scheme in OpenAPI documents intent but does not enforce it. For mutations, specify atomic deduplication scope/key retention, concurrency/precondition semantics if needed, and handling of same key with different payload. Do not retry arbitrary POST based on status alone. For conditional updates, use contract-defined validator and precondition (e.g. If-Match) only if server actually implements it.

OpenAPI 3.1.1 is a selected reference, not a forced upgrade; actual consumers and validator may use another supported version. GraphQL transport error conventions depend on server and transport; do not apply REST status rules indiscriminately. gRPC deadline exceeded can mean mutation succeeded after client stopped waiting. Preserve authorization, validate payload and reconcile outcome safely.

## Verification and maintenance

Required test-design maps behavior; secure-coding supplies defensive controls and independent specialist gate. Verify actual contract with installed schema/codegen validators, consumer compatibility tests, local provider integration and synthetic identities. Positive and negative checks: schema boundaries and nullability, authentication and object/tenant authorization, no mutation on denial, errors/redaction, bounded pagination and ordering, retry/idempotency where promised, concurrency/preconditions, cache isolation, timeout/cancellation and rollback. Include GraphQL partial errors and RPC deadlines only when applicable.

Use local disposable service or approved mocks for contract boundaries; mocks cannot prove actual server authorization or durable state. No real credentials, payments, external probes or production writes. Test intended status and response shape, plus effect/state where needed. Record exact versions, contract hash/revision, commands, inputs/expected/actual and status. Breaking changes or high-risk auth/data changes require qualified review and rollout/rollback evidence.

No target application, host or protocol execution supplied. The illustrative contract and labeled cases are NOT RUN. All required dependencies are drafts, so formal validation remains HOLD.

## Scope and dependency disposition

Activation: New or changed REST endpoint, GraphQL schema, RPC contract or service integration. API error model, compatibility, pagination, retry/idempotency or authorization contract review. Exclusions: Local UI styling or database-only modeling without API contract change. Unrelated internal business logic without interface impact. Unauthorized live endpoint probing, production mutation, release or certification. Prerequisites: Authorized contract scope, consumers, existing schema/implementation, identity/tenant boundary and relevant versions. Known business invariants, error/retry semantics, data sensitivity, compatibility and rollout constraints. Required secure-coding and test-design packages exist as drafts; independent security and dependency validation pending. Required edges: secure-coding, test-design. Conditional: none. Preserve exact catalog graph, no new edges. All referenced packages exist as drafts only; validated dependency closure HOLD. Recheck actual manifests, sources and tests when versions change. No independent or behavioral acceptance.
