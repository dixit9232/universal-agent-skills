# Data modeling and engine decisions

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

Tenant-scoped foreign keys should include tenant identity where the relationship must stay within a tenant; foreign keys alone do not authorize reads or writes. In PostgreSQL a CHECK that evaluates to NULL is not a rejection, and ordinary UNIQUE permits multiple NULL values; use explicit NOT NULL or a version-appropriate uniqueness policy when required. Test actual engine semantics rather than transferring these defaults to another database.

PostgreSQL: use constraints for row-level invariants and appropriate relational constraints/transactions for cross-row invariants; serializable transactions can abort and require whole-transaction retry. MySQL InnoDB default/isolation and gap/locking behavior differ from PostgreSQL; inspect actual engine and isolation. MongoDB choose bounded embedding or references; validate document types and use unique indexes for keys; multi-document transaction adds cost and requires appropriate deployment and driver handling. Do not infer equivalence across engines.

Index selection: inspect actual query shape and plan, expected selectivity and ordering; test with representative synthetic distributions; measure write/storage tradeoff. EXPLAIN ANALYZE executes the statement, including mutations; use authorized disposable context. No live query execution by default.
