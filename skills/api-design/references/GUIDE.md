# API contract decision guide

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

This is a partial teaching example, not a complete production API. A cursor is not authorization: bind cursor interpretation to the relevant query and authorized scope; reject invalid or incompatible cursors. For authenticated responses, do not infer shared-cache safety from the mere presence of cache headers. Before deployment, add actual security scheme, authorization contract, pagination cursor, errors, other responses and contract tests per project. Server derives actor/tenant from verified context; authentication scheme in OpenAPI documents intent but does not enforce it. For mutations, specify atomic deduplication scope/key retention, concurrency/precondition semantics if needed, and handling of same key with different payload. Do not retry arbitrary POST based on status alone. For conditional updates, use contract-defined validator and precondition (e.g. If-Match) only if server actually implements it. HTTP If-Match uses strong entity-tag comparison; enforce the check atomically with the protected mutation, reject stale preconditions with the applicable 412 response (RFC 9110 permits a success response when prior completion can be established), and test that stale requests do not overwrite newer state.

OpenAPI 3.1.1 is a selected reference, not a forced upgrade; actual consumers and validator may use another supported version. GraphQL transport error conventions depend on server and transport; do not apply REST status rules indiscriminately. gRPC deadline exceeded can mean mutation succeeded after client stopped waiting. Preserve authorization, validate payload and reconcile outcome safely.
