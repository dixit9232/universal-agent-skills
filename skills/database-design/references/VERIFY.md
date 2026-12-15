# Database verification

Use required test-design for mapped positive/negative integrity checks and disposable engine integration. Verify actual engine/version, schema, key/constraint/nullability behavior, referential/delete semantics, invalid input, concurrent duplicate/write attempts, rollback of data transaction, timeout/deadlock/serialization handling, isolation-dependent invariants, migration forward/partial recovery and backward compatibility. Test query plans and performance only on representative authorized workload; report distribution and environment.

For MongoDB, test document validation, uniqueness and bounded growth assumptions, atomic update and multi-document transaction only where applicable. For PostgreSQL/MySQL, distinguish DML transaction rollback from DDL behavior; confirm locks/algorithm and recovery. Mocks or ORM schema generation alone do not prove actual database constraints. Preserve state on rejected operation; never mutate production.

Record revision, exact engine/driver/tool, command, synthetic fixtures, expected/actual, PASS/FAIL/NOT RUN/N/A, cleanup and limitations. No actual database or host run supplied; all labeled behavior cases remain NOT RUN. Required test-design draft means acceptance HOLD.
