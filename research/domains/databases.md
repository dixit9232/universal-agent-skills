# P12 — Database Design domain research

Checked 2026-12-15. Scope data.databases: Design relational or document schema safely. Documentary evidence only; actual target project and installed versions unknown. PostgreSQL 18 reference baseline (19 available, verify actual major), MySQL 8.4 manual, MongoDB living manual; inspect server edition/version, topology, storage engine, driver/ORM and migration tool. No cross-engine compatibility or runtime claim.

| ID | Source | Version and supported claim | Reuse |
|---|---|---|---|
| S95 | [Constraints](https://www.postgresql.org/docs/18/ddl-constraints.html) | PostgreSQL 18 reference baseline; 19 also available; Declare primary/foreign keys, uniqueness, not-null and applicable checks; cross-row invariants need appropriate mechanisms. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S96 | [Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html) | PostgreSQL 18; Isolation changes visible anomalies; serialization failures may need whole-transaction retry. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S97 | [Using EXPLAIN](https://www.postgresql.org/docs/18/using-explain.html) | PostgreSQL 18; Inspect query plans and actual execution evidence; EXPLAIN ANALYZE executes the statement. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S98 | [CREATE INDEX](https://www.postgresql.org/docs/18/sql-createindex.html) | PostgreSQL 18; Index selection and concurrent build tradeoffs; concurrent creation has transaction restrictions and failure artifacts. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S99 | [InnoDB Transaction Isolation Levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html) | MySQL 8.4 manual; InnoDB isolation and locking behavior depend on isolation level and query/access pattern. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S100 | [Statements That Cause an Implicit Commit](https://dev.mysql.com/doc/refman/8.4/en/implicit-commit.html) | MySQL 8.4 manual; Many DDL statements implicitly commit; do not assume transaction rollback restores schema. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S101 | [InnoDB and Online DDL](https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl.html) | MySQL 8.4 manual; Online DDL algorithm and locking capabilities vary by operation; verify restrictions and impact. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S102 | [Data Modeling](https://www.mongodb.com/docs/manual/data-modeling/) | Living manual; target server version unknown; Choose embedding or referencing based on access patterns, cardinality, growth and consistency. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S103 | [Transactions](https://www.mongodb.com/docs/manual/core/transactions/) | Living manual; verify deployment and driver; Multi-document transactions have operational cost and deployment/driver requirements; prefer appropriate single-document atomicity. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S104 | [Schema Validation](https://www.mongodb.com/docs/manual/core/schema-validation/) | Living manual; target server version unknown; Enforce selected document shape and type invariants; plan validation changes for existing data. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S55 | [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) | Living guidance; Parameterized queries for values, approved mapping for dynamic identifiers. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |

## Decision research

References S95–S104 cover PostgreSQL 18, MySQL 8.4 and MongoDB manual; S55 covers parameterized SQL. Confirm actual version/topology and ORM mapping. Use existing engine unless a measured need justifies change.

| Decision | Relational | Document |
|---|---|---|
| Identity and relationships | Stable PK; FK and deletion policy where supported; unique business key | Stable document ID; embedding for bounded owned data; references for independent/unbounded relationships |
| Invariants | NOT NULL, UNIQUE, CHECK, FK and transaction as appropriate | Schema validation and unique indexes; atomic update and explicit multi-document rules |
| Access pattern | Normalize then deliberately denormalize if evidence supports | Shape around common read/write patterns; avoid unbounded arrays or uncontrolled duplication |
| Concurrency | Atomic update, constraint, locking/isolation according to invariant | Single-document atomic update where possible; transactions when necessary and supported |
| Index | Predicate/order/joins and measured plan; write/space cost | Query shape, sort, compound index and array constraints; measured execution |

Original illustrative PostgreSQL 18-style schema (not executed; adapt actual engine and domain):

~~~sql
CREATE TABLE task (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tenant_id bigint NOT NULL,
    external_key text NOT NULL,
    title text NOT NULL CHECK (char_length(title) > 0),
    UNIQUE (tenant_id, external_key)
);
~~~

The unique key handles concurrent duplicate insertion at database boundary; application maps constraint failure safely. This example omits actual tenant FK, authorization, audit fields and migrations; do not deploy unchanged. Do not port identity/check syntax blindly to MySQL or MongoDB. Parameterize values; allowlist dynamic identifiers. For money choose fixed precision or integer minor units with explicit currency and rounding; time zone and timestamp semantics must match actual domain and engine.

PostgreSQL: use constraints for row-level invariants and appropriate relational constraints/transactions for cross-row invariants; serializable transactions can abort and require whole-transaction retry. MySQL InnoDB default/isolation and gap/locking behavior differ from PostgreSQL; inspect actual engine and isolation. MongoDB choose bounded embedding or references; validate document types and use unique indexes for keys; multi-document transaction adds cost and requires appropriate deployment and driver handling. Do not infer equivalence across engines.

Index selection: inspect actual query shape and plan, expected selectivity and ordering; test with representative synthetic distributions; measure write/storage tradeoff. EXPLAIN ANALYZE executes the statement, including mutations; use authorized disposable context. No live query execution by default.

## Migration research

Plan before mutation. This skill supplies design and authorized local rehearsal only; production execution requires separate explicit authority, verified backup/restore, specialist review and approved rollout.

1. Inventory actual schema/history, consumers, existing invalid values, row/document counts, size/growth, lock/replication constraints and recovery objective. Use redacted metadata or synthetic data; no unapproved data exports.
2. Prefer compatible additive change: add new nullable field/table/index as appropriate, deploy compatible readers/writers through separate authority, backfill in bounded resumable batches with explicit ownership and idempotency, reconcile counts and invariants, enforce constraints only when data clean, remove obsolete fields only after consumers migrated and explicit approval. Do not assert zero downtime.
3. Check engine specifics. PostgreSQL concurrent index creation has transaction restrictions and may leave invalid index after failure. MySQL DDL may implicitly commit and online algorithm/lock capabilities differ. MongoDB schema validation changes may affect existing documents and updates; plan compatibility, index/transaction requirements and deployment-specific behavior.
4. Rehearse forward and recovery with same engine/version in disposable environment, including partial failure and retry. A down migration cannot restore deleted data automatically; prove actual restore or forward correction. If irreversible, document risk and hold execution until approval.
5. Define pre/post checks: exact schema/index/constraint, application compatibility, synthetic integrity and concurrency, counts/reconciliation, measured locks/latency where permitted, rollback trigger and ownership. Stop if preflight or required evidence fails.

Example: migrate a required email field by adding compatible nullable field, selecting verified mapping and collision policy, backfilling safely, checking missing/duplicate values, then enforcing constraint and retiring old field only when consumers and recovery are verified. Do not invent mapping or delete invalid records. No production credentials or actual migration performed.

## Verification and maintenance

Use required test-design for mapped positive/negative integrity checks and disposable engine integration. Verify actual engine/version, schema, key/constraint/nullability behavior, referential/delete semantics, invalid input, concurrent duplicate/write attempts, rollback of data transaction, timeout/deadlock/serialization handling, isolation-dependent invariants, migration forward/partial recovery and backward compatibility. Test query plans and performance only on representative authorized workload; report distribution and environment.

For MongoDB, test document validation, uniqueness and bounded growth assumptions, atomic update and multi-document transaction only where applicable. For PostgreSQL/MySQL, distinguish DML transaction rollback from DDL behavior; confirm locks/algorithm and recovery. Mocks or ORM schema generation alone do not prove actual database constraints. Preserve state on rejected operation; never mutate production.

Record revision, exact engine/driver/tool, command, synthetic fixtures, expected/actual, PASS/FAIL/NOT RUN/N/A, cleanup and limitations. No actual database or host run supplied; all labeled behavior cases remain NOT RUN. Required test-design draft means acceptance HOLD.

## Scope and dependency disposition

Activation: Schema, database model, constraints, indexing, query access patterns or migration design. Data consistency, transaction isolation or relational/document modeling change. Exclusions: UI-only fix or API contract task with no data-model impact. Unauthorized production query, destructive migration, secret access or real customer data export. Unrequested database replacement or performance guarantee without workload evidence. Prerequisites: Authorized data-model scope, engine/version/topology, current schema/ORM, data classification and business invariants. Workload/access patterns, size/growth and concurrency, migration/rollback requirements; synthetic disposable test environment. Required test-design draft available; not validated. High-impact migration needs explicit authorization, verified restore and appropriate specialist review. Required edges: test-design. Conditional: none. Preserve exact catalog graph, no new edges. All referenced packages exist as drafts only; validated dependency closure HOLD. Recheck actual manifests, sources and tests when versions change. No independent or behavioral acceptance.
