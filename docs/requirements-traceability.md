# P06 — Requirements traceability matrix

Design baseline. All implementation tests are NOT RUN. Future MAY rows are deferred/N/A for v0.1.0. IDs are stable; each row has one primary verification ID, with additional threat/host tests in P07/P08.

| Requirement | Priority | Target | Component | Verification ID | Observable check | Status |
|---|---|---|---|---|---|---|
| FR-001 | MUST | v0.1.0 | Content | T-F001 | Inspect standard frontmatter, directory names and metadata identity. | NOT RUN |
| FR-002 | MUST | v0.1.0 | Registry | T-F002 | Two unchanged runs produce identical bytes; duplicate ID fails. | NOT RUN |
| FR-003 | MUST | v0.1.0 | Validator | T-F003 | Valid fixture passes; malformed, missing and unknown field fixtures fail. | NOT RUN |
| FR-004 | MUST | v0.1.0 | Graph | T-F004 | Missing target, self-edge, cycle and incomplete release closure fail. | NOT RUN |
| FR-005 | MUST | v0.1.0 | Content | T-F005 | Review six labeled scenario categories and at least two non-activation examples. | NOT RUN |
| FR-006 | MUST | v0.1.0 | Content | T-F006 | Unknown stack/version and missing prerequisite fixtures return bounded guidance or blocked status. | NOT RUN |
| FR-007 | MUST | v0.1.0 | Graph | T-F007 | Conflicting skills scenario documents conflict, safe fallback and no automatic execution. | NOT RUN |
| FR-008 | MUST | v0.1.0 | Policy | T-F008 | Review hostile instructions and unauthorized write/network cases; validator cannot grant permissions. | NOT RUN |
| FR-009 | MUST | v0.1.0 | Content | T-F009 | Walkthrough: small fix, feature, migration, failed gate; no dependent action after failure. | NOT RUN |
| FR-010 | MUST | v0.1.0 | Docs | T-F010 | Clean local copy walkthrough and no-native-host fallback. | NOT RUN |
| FR-011 | MUST | v0.1.0 | Docs | T-F011 | Simulated conflicting file, failed update and restore; unrelated files unchanged. | NOT RUN |
| FR-012 | MUST | v0.1.0 | Eval | T-F012 | Fixture set covers all six categories, measurable expected outputs and safety failures. | NOT RUN |
| FR-013 | MUST | v0.1.0 | Docs | T-F013 | Matrix review verifies status labels and claims against H01–H12 where available. | NOT RUN |
| FR-014 | MUST | v0.1.0 | Content | T-F014 | Source references resolve, approved reuse status, lifecycle transition evidence and no planned skill in release. | NOT RUN |
| FR-015 | MUST | v0.1.0 | Docs | T-F015 | Link and command checks from clean checkout, readable examples and contributor workflow. | NOT RUN |
| FR-016 | MUST | v0.1.0 | Eval | T-F016 | Release checklist rejects failing/missing applicable evidence and unsupported compatibility claims. | NOT RUN |
| FR-017 | SHOULD | v0.1.0 | Validator | T-F017 | Run both commands on good and bad inputs, observe exit status; offline test. | NOT RUN |
| FR-018 | MAY | future | Context | T-F018 | Empty, mixed-stack, unsafe-path and secret-bearing fixtures. | DEFERRED |
| FR-019 | MAY | future | Router | T-F019 | Labeled dataset, precision/recall and false activation comparison against baseline. | DEFERRED |
| FR-020 | MAY | future | Planner | T-F020 | Graph cycles, failed stages and unauthorized actions rejected or blocked. | DEFERRED |
| FR-021 | MAY | future | Adapter | T-F021 | Round-trip canonical identity/hash, H01–H12 relevant checks. | DEFERRED |
| FR-022 | MAY | future | Installer | T-F022 | Collision, interruption, edited file, symlink, rollback and idempotent uninstall fixtures. | DEFERRED |
| NFR-001 | MUST | v0.1.0 | All | T-N001 | Inspect dependency/data flow; run offline with preinstalled dependencies. | NOT RUN |
| NFR-002 | MUST | v0.1.0 | Validator | T-N002 | Adversarial filesystem fixtures on supported platforms; outside sentinel untouched. | NOT RUN |
| NFR-003 | MUST | v0.1.0 | Validator | T-N003 | Duplicate/tag/alias/multi-doc/oversize/deep fixtures rejected without executing or hanging. | NOT RUN |
| NFR-004 | MUST | v0.1.0 | All | T-N004 | Inspect network code/permissions and secret-sentinel logging; no transmission. | NOT RUN |
| NFR-005 | MUST | v0.1.0 | All | T-N005 | Dependency/license ledger review, frozen install, CI workflow inspection, malicious script fixture. | NOT RUN |
| NFR-006 | MUST | v0.1.0 | Registry | T-N006 | Compare generated hashes across reruns and supported platforms. | NOT RUN |
| NFR-007 | SHOULD | v0.1.0 | Validator | T-N007 | Benchmark cold/warm repeated runs, report machine, p50/p95 and peak RSS; no claim without measured data. | NOT RUN |
| NFR-008 | SHOULD | v0.1.0 | Content | T-N008 | Count lines/bytes; report actual tokenizer/model if measured; no estimates as actual. | NOT RUN |
| NFR-009 | MUST | v0.1.0 | Docs | T-N009 | Review rendered and raw Markdown; no missing text equivalents. | NOT RUN |
| NFR-010 | MUST | v0.1.0 | All | T-N010 | Unsupported schema and migrated sample; old snapshot remains readable; explicit migration report. | NOT RUN |
| NFR-011 | MUST | v0.1.0 | Validator | T-N011 | Malformed and I/O failure fixture; stable code/exit, output unchanged. | NOT RUN |
| NFR-012 | MUST | v0.1.0 | All | T-N012 | Review dependency direction, import boundaries and repository layout. | NOT RUN |
| NFR-013 | MUST | v0.1.0 | All | T-N013 | Platform/path/case-collision fixtures; verify actual environments separately. | NOT RUN |
| NFR-014 | MUST | v0.1.0 | Eval | T-N014 | Review ledger and adversarial evals; claims match executed evidence. | NOT RUN |

## Gate mapping

- G03: inspect SRS/PRD alignment; all IDs unique, dependencies resolve and test mappings exist; schema/fixture design verification.
- G04: FR-001–004, FR-008–009, FR-017, NFR-001–006, NFR-011–013 as applicable to tooling/policies; no claim of behavior from structural tests.
- G05: FR-005–007, FR-012, FR-014, NFR-008, NFR-014; actual skill-level evidence.
- G08/G09: FR-010–013, FR-016, NFR-004–005, NFR-007, NFR-010, NFR-014; applicable host tests H01–H12 only with real access.
- G10: all v0.1.0 MUST, documented SHOULD exceptions, FR-015/NFR-009, licensing and release go/no-go.

## Verification status convention

PASS = executed and evidence meets criteria; FAIL = executed and evidence fails; NOT RUN = no execution; N/A = justified out of scope. DEFERRED indicates future requirement, not test pass. If independent reviewer unavailable, G03 formal review remains pending.

## R01 scope overlay — 2026-12-16

The table above is the original design baseline, not current run status. See [R01 qualification](r01-qualification.md), [current traceability overlay](r01-traceability.json) and [Phase 12 test ledger](phase12-test-ledger.md). All original requirement and verification IDs remain unchanged. Scoped evidence is not final PASS. FR-012 includes 170 assisted case analyses plus actual applicable target checks; FR-013 requires manual fallback and honest host records, with native execution required only for specific claims. FR-016 and NFR-014 retain independent review and actual evidence requirements. H01–H12 remain NOT RUN for unclaimed hosts, not reclassified as passes. No scope waiver for safety, rights, dependency closure or independent review.
