# Source matrix

New records checked 2026-12-15; reused records retain original checked date. Documentary only, original procedures/examples, no imported skill code. Review rights for further reuse.

| ID | Source | Version | Claim |
|---|---|---|---|
| S95 | [PostgreSQL project: Constraints](https://www.postgresql.org/docs/18/ddl-constraints.html) | PostgreSQL 18 reference baseline; 19 also available | Declare primary/foreign keys, uniqueness, not-null and applicable checks; cross-row invariants need appropriate mechanisms. |
| S96 | [PostgreSQL project: Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html) | PostgreSQL 18 | Isolation changes visible anomalies; serialization failures may need whole-transaction retry. |
| S97 | [PostgreSQL project: Using EXPLAIN](https://www.postgresql.org/docs/18/using-explain.html) | PostgreSQL 18 | Inspect query plans and actual execution evidence; EXPLAIN ANALYZE executes the statement. |
| S98 | [PostgreSQL project: CREATE INDEX](https://www.postgresql.org/docs/18/sql-createindex.html) | PostgreSQL 18 | Index selection and concurrent build tradeoffs; concurrent creation has transaction restrictions and failure artifacts. |
| S99 | [Oracle MySQL: InnoDB Transaction Isolation Levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html) | MySQL 8.4 manual | InnoDB isolation and locking behavior depend on isolation level and query/access pattern. |
| S100 | [Oracle MySQL: Statements That Cause an Implicit Commit](https://dev.mysql.com/doc/refman/8.4/en/implicit-commit.html) | MySQL 8.4 manual | Many DDL statements implicitly commit; do not assume transaction rollback restores schema. |
| S101 | [Oracle MySQL: InnoDB and Online DDL](https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl.html) | MySQL 8.4 manual | Online DDL algorithm and locking capabilities vary by operation; verify restrictions and impact. |
| S102 | [MongoDB: Data Modeling](https://www.mongodb.com/docs/manual/data-modeling/) | Living manual; target server version unknown | Choose embedding or referencing based on access patterns, cardinality, growth and consistency. |
| S103 | [MongoDB: Transactions](https://www.mongodb.com/docs/manual/core/transactions/) | Living manual; verify deployment and driver | Multi-document transactions have operational cost and deployment/driver requirements; prefer appropriate single-document atomicity. |
| S104 | [MongoDB: Schema Validation](https://www.mongodb.com/docs/manual/core/schema-validation/) | Living manual; target server version unknown | Enforce selected document shape and type invariants; plan validation changes for existing data. |
| S55 | [OWASP: SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) | Living guidance | Parameterized queries for values, approved mapping for dynamic identifiers. |
