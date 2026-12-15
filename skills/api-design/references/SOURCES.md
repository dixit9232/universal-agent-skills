# Source matrix

New records checked 2026-12-15; reused records retain original checked date. Documentary only, original procedures/examples, no imported skill code. Review rights for further reuse.

| ID | Source | Version | Claim |
|---|---|---|---|
| S88 | [IETF: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | RFC 9110, June 2022 | Method semantics, conditional requests, status codes and idempotence; non-idempotent retries require care. |
| S89 | [IETF: HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) | RFC 9111, June 2022 | Cache controls, validators and invalidation; shared cache restrictions for authenticated responses. |
| S90 | [IETF: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) | RFC 9457, July 2023 | Machine-readable HTTP error details; avoid disclosing implementation internals. |
| S91 | [OpenAPI Initiative: OpenAPI Specification](https://spec.openapis.org/oas/v3.1.1.html) | 3.1.1; explicit reference baseline, not latest | Describe HTTP operations, schemas, responses and security requirements; use version-matched tooling. |
| S92 | [GraphQL Foundation: GraphQL Specification](https://spec.graphql.org/September2025/) | September 2025 edition | Typed schema, operation validation, execution, nullability and partial errors. |
| S93 | [gRPC project: Deadlines](https://grpc.io/docs/guides/deadlines/) | Living guide | Clients need explicit realistic deadlines; propagate budget and stop unnecessary work on cancellation. |
| S94 | [gRPC project: Status Codes](https://grpc.io/docs/guides/status-codes/) | Living guide | Use appropriate RPC status semantics and distinguish retryable conditions from permanent failure. |
| S51 | [OWASP: Application Security Verification Standard](https://owasp.org/projects/asvs) | Stable 5.0.0 observed | Security verification requirements for web applications; choose applicable scope and version. |
| S53 | [OWASP: Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Living guidance | Deny by default, least privilege, server-side authorization for every relevant request. |
| S54 | [OWASP: Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) | Living guidance | Validate syntax and business semantics at trust boundaries; validation is not authorization. |
