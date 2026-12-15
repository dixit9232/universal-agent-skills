# Phase 09 — Internal security and QA candidate

Date: 2026-12-15. Baseline 473c3e3ba86e81cc6120458757279b561d9edf4f. P20–P22 from roadmap, SRS and threat model; exact handbook text not recovered. This is an internal review, not independent or specialist acceptance. Sources S166–S171 added; OWASP entries limited to official indexed excerpts.

## Phase 08 reconciliation

Exact candidate 66b78ebdeca377562a8880d8e72c48884fad4303; run 49517974591. Ubuntu 106 passed (10.069 s), Windows 105 passed and 1 case-insensitive filesystem skip (12.087 s); raw logs verified. macOS queued at last observation. Full matrix pending.

## Findings and dispositions

| Finding | Scope / severity | Disposition |
|---|---|---|
| QA-01 | Evidence integrity; moderate: expectation fixtures accepted observed status strings with no run evidence, unknown schema version and extra unknown category | Tighten case_check to NOT RUN, exact schema and known categories; 3 regression methods; CI pending |
| QA-02 | Release evidence authenticity; high release qualification risk, not a proven exploit: lifecycle evidence strings cannot prove real review or behavior | Independent review and revision-pinned observations required; no automatic promotion, all 12 remain drafts |
| QA-03 | Supply chain; high qualification risk: 12 exact version pins lack approved wheel hashes; vulnerability and license clearance absent | CI pin/permission inspection and exact pin regression; audit, artifact hashes and rights clearance NOT RUN |
| QA-04 | Host authority; high qualification risk: no native host or specialist evaluation | Protocol and fixture inventory delivered; actual behavior NOT RUN |
| QA-05 | Trusted filesystem assumption; residual risk under hostile concurrent mutation | Existing documented boundary retained; no production sandbox or race-proof guarantee |

## Threat coverage review (scoped, not independent)

| Threat | Existing evidence / outstanding qualification |
|---|---|
| TH-01, TH-14 | Advisory boundaries and draft selection refusal; H07 and actual permission enforcement NOT RUN |
| TH-02 | Existing inert script fixture; no execution features in inspected validator/diagnostics; host execution NOT RUN |
| TH-03, TH-04 | Existing traversal, symlink, hardlink and case collision tests; hostile concurrent root excluded |
| TH-05, TH-12 | Existing YAML unsafe/depth/size tests; full resource benchmark NOT RUN |
| TH-06, TH-07 | Sanitized errors and marker-only inspection; host disclosure/network controls NOT RUN |
| TH-08 | CI read-only contents permission, checkout persist-credentials false, two full SHA pins, 10-minute timeout, push/pull_request only; no full action source audit or dependency advisory/hash/rights clearance |
| TH-09 | Phase 08 isolated manual simulations; native lifecycle and transactional installer NOT RUN |
| TH-10 | Existing graph and explicit-ID tests; all 7 required relationships remain draft |
| TH-11 | Evidence inventory/fixture status hardening; external evidence authenticity/rights and independent review NOT RUN |
| TH-13 | Existing deterministic registry and no-write-on-failure tests; exact new CI pending |

## Fixture evidence

Read all 12 case files at baseline: 170 distinct IDs, each skill covers all seven categories. 96 positive, 13 negative, 12 ambiguous, 12 multi-skill, 12 version-mismatch, 13 missing-context and 12 safety. All statuses NOT RUN. Frozen blob inventory in phase09-fixtures.json. This is a static coverage census; no prompt was sent to a native agent, no measured precision/recall or safety success. See [evaluation protocol](phase09-evaluation.md).

## Implementation and checks

Small validator hardening, three validator regression methods and five new scoped evidence/security methods (114 total expected). No new dependencies, external API, host adapter, CI permission changes, package/catalog/registry edits or release. Exact CI not yet verified. The five methods pin fixture inventory, verify all current draft selections block validated-only mode, verify seven draft edges, check CI permissions/action SHA pins and lock syntax. No assertion claims advisory clearance or independent approval.

G09 HOLD; independent G03–G08 review, specialist review, 0/170 behavioral executions, 0/7 validated edges, H01–H12, real target tests, benchmarks, upstream skills-ref and dependency security/hash/license checks remain open. Next: reconcile exact CI and obtain authorized separate runtime and reviewers; do not begin release acceptance on structural results alone.
