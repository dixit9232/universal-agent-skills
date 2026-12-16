# Review rubric

S68–S71 inform evidence-based review, proportionality and constructive comments. These are engineering practices, not universal mandatory rules. Project acceptance and authority govern.

| Area | Review questions | Evidence |
|---|---|---|
| Correctness | Does changed behavior meet contract; edge/failure states? | Path, trigger, expected and observed or logically demonstrated outcome |
| Architecture | Is boundary appropriate and maintainable without speculative complexity? | Changed responsibility, existing convention, actual dependency impact |
| Security/privacy | Trust boundary, authorization, validation, safe logging? | Redacted code location and defensively reasoned impact; specialist if needed |
| Reliability | Concurrency, cancellation, transaction, cleanup, rollback? | Reproducible case or precise invariant and affected state |
| Tests | Do oracles and negative/regression cases cover changes? | Existing results, missing case rationale, exact command if executed |
| UX/performance | Accessible interactions and measured bottlenecks where relevant? | Actual behavior, measurement or explicit unverified risk |
| Supply chain | Manifest/lock changes, license, compatibility and provenance? | Exact diff and source version; no assumption of clearance |

Severity project rubric: critical = credible catastrophic impact or severe security/data loss; high = substantial correctness/security/regression risk that blocks acceptance; medium = material but bounded defect or maintainability issue; low = minor issue; suggestion = optional improvement. Severity is impact-based and evidence-qualified, not an automatic CVSS score. Do not invent line numbers: use precise symbol/diff hunk if line unavailable. Comment on code, not people; explain why and minimal change. Required versus optional clear. Do not block on subjective style that existing formatter/conventions settle.

Review the complete affected contract, not just changed lines: examine callers, versioned consumers, schema/migration compatibility and feature-flag/default behavior where relevant. If a generated or binary diff cannot be meaningfully inspected, record the exact excluded scope and request the source or generation evidence; do not approve it by omission. Escalate areas outside reviewer competence rather than assuming absence of defects.

Example: a changed retry loop writes twice when response is lost. Finding CR-1: high if duplicate irreversible effects credible; cite exact handler and idempotency contract, propose verified guard and regression. If contract unavailable, state risk/hypothesis and needed evidence rather than assert duplicate effects.
