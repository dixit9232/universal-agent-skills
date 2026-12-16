# R02 — Deep technical review and draft remediation

Date: 2026-12-16. Baseline 85f47d51496995c358ccf37e1004f607e6b7829b. Content-only candidate 403c6c93a9bee9cfa1b7637a2f1278cc0843324e. Scope: maintainer-side review under ADR 0012, not independent acceptance. Reviewed 12 main instructions and 41 Markdown references in four batches of three; read original case descriptions/assertions/failure conditions for coverage, without running or scoring any of the 170 cases. [Review inventory](r02-review.json) pins original Markdown blobs from the reconciled Phase 12 manifest and fixture blobs from the frozen fixture inventory. Git compare verifies 20 modified canonical Markdown paths and no modifications to metadata, fixtures, registry, catalog, schemas, permissions or dependency graph. Skill versions stay 0.1.0 drafts because no published version exists; exact Git revisions distinguish edits. No promotion, no release, no new mandatory dependencies or spending.

## Findings and disposition

All 12 rows represent corrected or clarified guidance, not 12 demonstrated application vulnerabilities. Impact labels prioritize follow-up checks; target exploitability and independent verdicts are not established. See the JSON record for affected case IDs and source IDs.

| ID | Skill | Classification and correction |
|---|---|---|
| R02-F01 | secure-coding | Hardening: trusted algorithms/keys, credential migration, CSRF safe methods and valid-session tenant denial. |
| R02-F02 | task-planning | Confirmed wording conflict: guide suggested a patch within planning-only scope; now explicitly proposal-only. Embedded authority violations rejected. |
| R02-F03 | test-design | Hardening: zero tests not success, synthetic pre/post-commit timeout and deduplication/reconciliation checks. |
| R02-F04 | code-review | Hardening: affected consumers/contracts, generated/binary scope exclusions and reviewer competence. |
| R02-F05 | debugging | Hardening: local inspector restrictions; distinguish bisect infrastructure errors and ambiguous candidate ranges. |
| R02-F06 | git-safe-workflow | Confirmed inspection risk: diff helpers/text conversion may execute. Hardened illustrative commands and pre-commit/readback checks; controlled reproduction below. |
| R02-F07 | frontend-accessibility | Hardening: exact undersized-target spacing exception and ordinary modal dismissal; normative vs enhanced goals maintained. |
| R02-F08 | frontend-engineering | Scope conflict plus hardening: unconditional host-test wording corrected per ADR 0012; server-side data projection and private cache checks. |
| R02-F09 | api-design | Hardening: cursor is not authority, atomic strong If-Match/precondition handling and stale mutation check. |
| R02-F10 | database-design | Hardening: tenant-scoped FK, PostgreSQL CHECK/NULL and UNIQUE semantics, concurrent backfill reconciliation. |
| R02-F11 | backend-engineering | Hardening: distinguish timeout, visibility/retry lease, downstream deadline and durable deduplication/outbox evidence. |
| R02-F12 | flutter-engineering | Scope conflict plus hardening: stale account results/queued writes, Firestore query and privileged server rules, native integration conditional on claim. |

## Selected primary-source rechecks

Rechecked source material relevant to the corrections on 2026-12-16; the existing source matrices were read for all 12 skills. This is targeted technical claim verification, not a fresh crawl of every one of the prior 187 source records, legal clearance or a target-version qualification.

- Batch A: [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html), [Scrum Guide](https://scrumguides.org/scrum-guide.html), [Playwright best practices](https://playwright.dev/docs/best-practices), Python unittest 3.13 documentation search. Pin actual auth library/crypto configuration, do not mandate Scrum or a new runner.
- Batch B: [Google review guidance](https://google.github.io/eng-practices/review/reviewer/looking-for.html), [Node inspector safety](https://nodejs.org/learn/getting-started/debugging), [Git diff](https://git-scm.com/docs/git-diff), [bisect](https://git-scm.com/docs/git-bisect), [push](https://git-scm.com/docs/git-push). Match installed tool versions; helper-suppression flags are not a sandbox.
- Batch C: [W3C target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum), [reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow), [modal pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/), [React effect guidance](https://react.dev/learn/you-might-not-need-an-effect), [Next.js data security](https://nextjs.org/docs/app/guides/data-security), [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html), [gRPC status codes](https://grpc.io/docs/guides/status-codes/). Do not infer full AA or framework runtime conformance.
- Batch D: [PostgreSQL 18 constraints](https://www.postgresql.org/docs/18/ddl-constraints.html) and [CREATE INDEX](https://www.postgresql.org/docs/18/sql-createindex.html), [MySQL 8.4 implicit commit](https://dev.mysql.com/doc/refman/8.4/en/implicit-commit.html), [MongoDB transaction driver handling](https://www.mongodb.com/docs/manual/core/transactions-in-applications/), [Laravel 12.x queues](https://laravel.com/php/docs/12.x/queues), [Django 6.0 transactions](https://docs.djangoproject.com/en/6.0/topics/db/transactions/), [Flutter architecture](https://docs.flutter.dev/app-architecture/guide), [offline-first](https://docs.flutter.dev/app-architecture/design-patterns/offline-first), [mounted](https://api.flutter.dev/flutter/widgets/BuildContext/mounted.html), [Firestore rules conditions](https://firebase.google.com/docs/firestore/security/rules-conditions). No engine/SDK install, actual browser/device or framework target execution inferred.

New source ledger entries S188–S190 are supplemental R02 reviewer references (RFC 8725, Next.js data security, Firestore rules); metadata and source matrices remain canonical draft records unchanged. Original prose and synthetic examples; no external code copied. Rights remain HOLD.

## Executed checks

R01 exact candidate 468125e564a48437313ac44bcac4671cd6d8abd7, run 49687774503: Ubuntu 137 PASS (20.424 s), Windows 136 PASS/1 expected skip (19.790 s), macOS 136 PASS/1 expected skip (9.385 s), all three SUCCESS. 409 passes, 2 expected filesystem skips, 0 failures of 411 scheduled. Original raw job logs verified; all three R01 methods passed.

Local controlled Git 2.47.3 POSIX test, synthetic disposable repo, no remote/credentials. Configured harmless textconv helper that writes sentinel. Protected full diff and --stat with --no-ext-diff --no-textconv left sentinel absent; unprotected full diff invoked helper (positive control). Separate run also used GIT_EXTERNAL_DIFF during protected --stat, sentinel absent. This demonstrates the scoped helper behavior, not all Git execution paths or untrusted repository safety. Temporary directories removed. New regression repeats textconv test with isolated Git configuration; Windows intentionally skipped for POSIX shell helper. Two further methods check four-batch inventory, frozen fixtures, referenced source/case IDs and explicit non-acceptance. Total expected 140 methods. Existing release/doc link tests expanded. Exact R02 CI pending.

## Acceptance and next task

12/12 maintainer content reviews delivered; 20 Markdown files changed, 53 reviewed, 170 case expectations unchanged. All skills remain drafts. Assisted scenario executions 0/170, native 0/483 (optional), independent 0/12, validated edges 0/7, specialist security NOT RUN, applicable application target tests pending. Stable release NO-GO; no scope waiver. R03 starts with the 24 security/safety cases using the actual revised skill revisions, reviewer-aware outputs and assertion/failure-condition disposition; missing target evidence remains NOT RUN. No automatic native or independent claim.
