---
name: database-design
description: "Design relational and document database schemas, integrity constraints, indexes, transaction boundaries and safe migration plans for PostgreSQL, MySQL and MongoDB. Use for schema/model and data consistency changes; not UI-only work, unauthorized data access or production migration execution."
---
# Database Design

Development draft v0.1.0. Advisory guidance; no independent acceptance, runtime certification or permission grant.

## Scope and dependency contract

Own schema, constraints, data consistency, transaction and migration design. Application/API contract changes belong to their own scopes. Required dependency test-design for integrity, migration and regression tests; presently draft, not validated. If absent, record blocker. No live database connection, production query, migration, data export or external action under default skill scope.

## Context and rules

Inspect actual engine/version, topology/storage engine, current schema, ORM/migration history, read/write patterns, cardinality, growth, sensitive fields and business invariants. Identify transaction isolation, compatibility and restore requirements. Use least privilege, synthetic local data, parameterized queries and approved identifiers. Do not invent data volume or query timings, assume all engines support same DDL/transactions, or treat backups as verified without restore evidence.

## Decision workflow

1. Model entities/documents and relationships from access patterns and consistency needs. Relational: choose keys, normalization and appropriate constraints; document: choose bounded embedding vs references based on ownership, growth and access. Document invariants and tenant isolation.
2. Choose types, nullability, defaults, uniqueness and referential/delete behavior. Use precise monetary representation where relevant, explicit time semantics and validated ranges. Avoid application-only enforcement for invariants database can reliably enforce.
3. Define transaction boundary and concurrency strategy. Inspect actual isolation and locks; prevent lost updates, check/act race and partial changes with atomic conditions or appropriate transaction/constraint. Retry only bounded whole transactions for recognized transient failures, with external side effects isolated.
4. Design indexes for observed query predicates/order/cardinality; account for write/storage cost and engine behavior. Use plan inspection and safe measured tests; EXPLAIN ANALYZE can execute statements. See [modeling and engine guide](references/GUIDE.md).
5. Plan migration separately from execution: compatibility/expand-contract, preflight existing invalid data, bounded backfill, validate constraints, reconcile counts/invariants, cutover/rollback. Assess locks, replication, storage and restore. MySQL DDL may implicitly commit; PostgreSQL concurrent index and MongoDB changes have specific restrictions. Do not run against production. See [migration guide](references/MIGRATION.md).
6. Apply test-design to actual disposable engine/version where available; verify constraints, transactions, concurrency, migration forward/recovery, query plans and compatibility. Never use production data. See [verification guide](references/VERIFY.md).
7. Report model/migration diff, engine assumptions, scope and actual checks. Formal acceptance remains HOLD until required dependency and independent review qualify.

## Recovery and examples

If engine unknown, provide design-level options rather than executable SQL. If existing rows violate a proposed constraint, stop and plan data remediation with explicit rules; never silently delete. For partial migration, inspect actual state, preserve evidence and use reviewed resume or recovery; no blind rollback. For slow query, measure with comparable synthetic workload and examine plans before adding index.

Correct: enforce uniqueness for tenant-scoped business key and test two concurrent inserts. Incorrect: rely on a pre-insert existence check. Correct: rehearse migration on disposable database with restore verification; incorrect: assume transaction rollback undoes all MySQL DDL.

## Definition of done

Explicit invariants, model and query rationale, version-aware transaction/index/migration plan, authorized local evidence or NOT RUN, safe recovery and dependency qualification limits. No production migration or performance claim.

Source basis: [sources](references/SOURCES.md). Labeled [evaluation cases](tests/cases.json) are expected assertions, not executed results.
