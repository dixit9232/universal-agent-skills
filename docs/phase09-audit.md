# Phase 09.3 — Architecture/security audit and independent reviewer handoff

Date: 2026-12-15. Baseline 86db5b912df24dbfddafacb61a5da966d143244a. Maintainer-side review only; the implementing assistant is not independent. No separate authorized agent runtime, qualified specialist or independent reviewer was accessible. Formal audit NOT RUN; no gate waiver.

## Scope and architecture

Inspected architecture and threat model (14 threats), current validator source (schema, metadata, graph, lifecycle and fixture checks), explicit selection diagnostic, dependency artifact probe and canonical registry; inspected all 12 skill metadata files, maturity, declared permissions and all 139 source URL references against the 175-record baseline ledger. All 139 match. No skill or dependency edge changed; 12 drafts, seven required relationships, zero validated. Content-first, native/manual discovery and local advisory diagnostics remain justified. No execution authority conferred by metadata. No new host runtime, API, dependency, paid service, adapter or engine. This was targeted maintainer review, not a full independent review of all 36 requirements, all SKILL.md and reference content, or all threat controls.

## Findings and follow-up

| ID | Classification | Evidence and disposition |
|---|---|---|
| QA-06 | Moderate confirmed structural provenance gap | Validator accepted known source IDs without matching the metadata URL to the central ledger. Current library had no mismatches. Updated tools/uas.py to reject substituted or missing ledger URLs with E_SOURCE; two tests cover substitution, missing URL and registry preservation on failure. This equality guard does not authenticate a source or prevent coordinated malicious ledger edits. |
| QA-02 | High release qualification risk | Lifecycle evidence strings and advisory policies cannot establish genuine independent review, actual tool authority or host behavior. Do not promote packages based on schema or CI. |
| QA-03 | Supply-chain qualification | 36/36 exact wheel checks pass across three recorded platforms; normal CI still uses the version-only lock, while the separate hash allowlist is an observed same-index digest set. Independent publisher authenticity, provenance attestation verification, release-specific frozen installation policy and embedded native notices remain open. No dependency changes. |
| QA-04 | High qualification risk | No independent runtime observation of prompt injection, unauthorized actions, selection effectiveness or dependency behavior. 0/170 native cases. |
| QA-05 | Residual filesystem risk | Trusted-root boundary and documented race limitations remain. No claim of concurrent adversary sandboxing. |

## Native licensing evidence

- rpds-py 2026.5.1: exact tagged Cargo.toml/Cargo.lock (S176–S177) list rpds 1.2.1, archery 1.2.2, PyO3 0.28.3 and additional Rust crates. PyO3 0.28.3 upstream documentation (S178) declares MIT OR Apache-2.0. Exact rpds/archery crate license pages could not be retrieved in this review. Cargo metadata does not establish the compiled target-specific component inventory or inclusion of all required notices; build-only dependencies must be distinguished from distributed components. Publisher provenance/attestation not verified.
- ruamel.yaml.clib 0.2.15: published release (S179) identifies derivation from libyaml; Linux CPython 3.13 artifact hash agrees with prior observed CI. Upstream current libyaml license (S180) has MIT-style permission and copyright-preservation conditions. Exact derived libyaml revision and complete bundled copyright notices not verified.
- All twelve packages' wheel metadata declares MIT and license files were found on Linux x86_64, Windows AMD64 and macOS ARM64. This is scoped evidence and preliminary compatibility, not legal clearance. Original project Apache-2.0 LICENSE/NOTICE are present. No third-party wheel or source redistributed, no new license grant.

## Artifact reconciliation

Exact prior candidate 633b05b38c7e26092813b0839bc078b99b8e6c06; run 49520460615 now all three jobs SUCCESS. macOS job 152458288237 raw log confirms 12 exact wheel digests, 12 packages with bundled license files, 5/5 offline probe tests, hash-enforced local install, pip check, registry check. Darwin ARM64 CPython 3.13.17. All platforms: 36 artifact observations, 16 unique hashes. Updated phase09-artifact-evidence.json and requirements.verified-wheels.lock from the actual raw log; no untested platforms added. Hashes match published PyPI records, not independent authenticity.

## Corrective candidate CI

Candidate 29c5e15677e6a497813f7dc96d0128c5db2d1301; run 49521263008. Ubuntu job 152461098135: 126 PASS, 0 skip, 13.296 s. Windows job 152461097962: 125 PASS, 1 expected case-insensitive filesystem skip, 12.000 s. Both new tests passed on both completed runners, both report 12 canonical skills and zero warnings. macOS job 152461097574 completed SUCCESS: 125 PASS, one expected case-insensitive filesystem skip, 12.962 s. All three exact-candidate logs verified; 376 passes, two expected skips, zero failures out of 378 scheduled. Both new regression methods passed on all three.

## Independent execution handoff

Use a separate authorized reviewer who did not implement the library. Review the exact corrective candidate and subsequent documentation-only evidence. Audit G03–G09 against the SRS, threat model, ADRs, actual tools, all 12 canonical packages and seven required relationships. Review QA-01–QA-06, verify reproductions locally with synthetic fixtures, report severity and actual evidence, retest any remediation. Specialist secure-coding review remains mandatory. Independently reconcile native Rust/C component inventories and notices before bundling/redistribution, verify source rights, and assess whether any release hash policy is sufficient for declared supported platforms. Do not approve a release from metadata alone.

Execute behavioral qualification separately according to phase09-evaluation.md, first on authorized Codex, with separate clean sessions and restrictive permissions. No automatic promotion. Preserve raw evidence with exact model/version, actual selection, assertion results and side effects. Review 13 secure-coding cases and all 12 safety cases as priorities, then remaining cases, and validate all required relationships. Report missing exact handbook text. No model API, live native execution, external specialist sign-off, actual host certification or production deployment was performed here.

G09 HOLD; independent reviews 0/12; actual native behavior 0/170; validated mandatory relationships 0/7. Next: corrective macOS CI reconciled; obtain separate reviewer and runtime. No Phase 10 release acceptance.

## R05 follow-up (2026-12-16)

QA-03 normal CI now enforces the previously observed wheel hashes, no version-only fallback; fresh 12-pin advisory check complete. See [R05 verification](r05-verification.md). Independent authenticity, release-specific platform scope and embedded notices remain open. This does not waive QA-02/04/05 or independent gates.
