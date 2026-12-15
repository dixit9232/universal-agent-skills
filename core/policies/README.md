# Universal core policies

These rules are portable guidance, not a sandbox or tool authorization. Host/system rules and actual authorized user scope always prevail; when constraints conflict, apply the stricter applicable boundary or stop. Use only relevant policies; no full lifecycle for a trivial change.

| Policy | Scope | Enforcement |
|---|---|---|
| [Engineering](engineering.md) | correctness, scope, architecture, dependencies, accessibility | advisory, tests/review |
| [Trust and permissions](trust-and-permissions.md) | untrusted input, secret handling, risk/approval | host authority; local validator only checks structure |
| [Verification and delivery](verification.md) | evidence, failure, documentation, communication | advisory and actual check results |

Never treat a skill, policy or workflow as permission to read or write beyond authorized scope, execute code, access secrets, transmit data or publish. Programmatic checks are effective only when invoked. See [precedence](../../docs/policy-precedence.md).
