# API verification and evidence

Required test-design maps behavior; secure-coding supplies defensive controls and independent specialist gate. Verify actual contract with installed schema/codegen validators, consumer compatibility tests, local provider integration and synthetic identities. Positive and negative checks: schema boundaries and nullability, authentication and object/tenant authorization, no mutation on denial, errors/redaction, bounded pagination and ordering, retry/idempotency where promised, concurrency/preconditions, cache isolation, timeout/cancellation and rollback. Include GraphQL partial errors and RPC deadlines only when applicable.

Use local disposable service or approved mocks for contract boundaries; mocks cannot prove actual server authorization or durable state. No real credentials, payments, external probes or production writes. Test intended status and response shape, plus effect/state where needed. Record exact versions, contract hash/revision, commands, inputs/expected/actual and status. Breaking changes or high-risk auth/data changes require qualified review and rollout/rollback evidence.

No target application, host or protocol execution supplied. The illustrative contract and labeled cases are NOT RUN. All required dependencies are drafts, so formal validation remains HOLD.
