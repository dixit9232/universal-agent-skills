# Migration, rollout and recovery

Plan before mutation. This skill supplies design and authorized local rehearsal only; production execution requires separate explicit authority, verified backup/restore, specialist review and approved rollout.

1. Inventory actual schema/history, consumers, existing invalid values, row/document counts, size/growth, lock/replication constraints and recovery objective. Use redacted metadata or synthetic data; no unapproved data exports.
2. Prefer compatible additive change: add new nullable field/table/index as appropriate, deploy compatible readers/writers through separate authority, backfill in bounded resumable batches with explicit ownership and idempotency, reconcile counts and invariants, enforce constraints only when data clean, remove obsolete fields only after consumers migrated and explicit approval. Do not assert zero downtime.
3. Check engine specifics. PostgreSQL concurrent index creation has transaction restrictions and may leave invalid index after failure. MySQL DDL may implicitly commit and online algorithm/lock capabilities differ. MongoDB schema validation changes may affect existing documents and updates; plan compatibility, index/transaction requirements and deployment-specific behavior.
4. Rehearse forward and recovery with same engine/version in disposable environment, including partial failure and retry. A down migration cannot restore deleted data automatically; prove actual restore or forward correction. If irreversible, document risk and hold execution until approval.
5. Define pre/post checks: exact schema/index/constraint, application compatibility, synthetic integrity and concurrency, counts/reconciliation, measured locks/latency where permitted, rollback trigger and ownership. Stop if preflight or required evidence fails.

Example: migrate a required email field by adding compatible nullable field, selecting verified mapping and collision policy, backfilling safely, checking missing/duplicate values, then enforcing constraint and retiring old field only when consumers and recovery are verified. Do not invent mapping or delete invalid records. No production credentials or actual migration performed.
