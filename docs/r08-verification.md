# R08 — Follow-up defect review and affected checks

Date: 2026-12-19. Baseline 10c32db63b292897a2c78b085a481cd722f019c8. ADR 0012 manual-first scope. Maintainer-side review and local checks only. No independent review, native behavior, skill promotion or release acceptance is claimed.

## Reviewed findings and disposition

[r08-review.json](r08-review.json) records the follow-up review of 24 existing findings: R02-F01–R02-F12, R03-F01–R03-F02, R05-F01–R05-F04 and QA-01–QA-06. It also records the single new defect found during the affected-check rerun.

- R02 findings were already corrected in draft guidance; no new canonical defect was confirmed. The Git helper and structural regressions were rerun.
- R03 findings were already corrected; historical response records and dispositions are unchanged.
- R04 still has six partial and nine unavailable assertions. These are evidence gaps, not confirmed canonical defects, and carry forward.
- R05 findings F01–F04 were already corrected. The strict JSON, redirect, reserved-name, validator and hash-lock checks were rerun.
- QA-01 and QA-06 were already corrected. QA-02–QA-05 remain independent qualification or supply-chain gates, not confirmed code defects.
- The connected GitHub issues endpoint returned zero open items on 2026-12-19. This is a point-in-time snapshot, not proof that no defects exist.

## Confirmed defect corrected

**R08-F01 — synthetic HTTP test harness closed with an unread POST body.** A targeted rerun of the affected modules produced 75 tests with one error. `test_strict_input_and_recovery` raised `ConnectionResetError` while reading the expected 415 response for an unsupported content type. The synthetic server in `tests/phase04/test_r05_security.py` returned early authorization, path, media-type and size errors before reading the request body. Closing the socket with unread client data reset the connection.

The handler now validates and reads a bounded body before any early rejection. A new regression method sends repeated 401, 403 and 415 rejections, an oversized 413 request and a valid recovery request. It confirms expected statuses, unchanged denied state and no connection reset. This is a test harness fix only. No skill markdown, skill ID, metadata, registry entry, catalog edge or frozen case changed.

## Preservation

All 12 canonical skill IDs, 7 required edges, 1 conditional edge, 170 frozen case records and their `NOT RUN` status are unchanged. R07 skill file SHA-256 values match current files. No skill package or evaluation fixture was modified.

## Executed checks

Local checks used an isolated Python 3.12.3 environment with exact `requirements.lock` versions. This is not the declared Python 3.13 contributor runtime and not the hash-qualified cross-platform wheel set. Exact-candidate CI for R08 is **NOT RUN**.

Final local results: affected modules (R02, R04, R05, advisory, validator, Phase 09 integrity and R08) 79 tests PASS in 21.669s; full suite 176 tests PASS in 34.371s; style 34 Python files PASS; compile PASS; validate 12 skills with 0 warnings PASS; registry check 12 skills with 0 warnings PASS; `git diff --check` PASS. The initial affected rerun gave 75 tests with one error before the R08-F01 correction; the corrected rerun passed. These results are also recorded in [the consolidated ledger](phase12-test-ledger.md). Independent review remains **NOT RUN** and the release decision remains **NO-GO**. R09 is next.
