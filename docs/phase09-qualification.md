# Phase 09 — Qualification follow-up

Date: 2026-12-15. Baseline ad444270fe49758dc5a71609d3faa8c8ca33a86b. This is maintainer-side qualification work, not independent sign-off. No separate native agent/model or specialist reviewer was available. Local PATH lacks Codex, Claude Code, Antigravity, gh and pip-audit; direct PyPI DNS lookup failed. No native model invocation, credentials, paid API or host installation attempted.

## Public dependency advisories — completed

Exact tested candidate 9686417add72c42199268061bf16c214178f721e; requirements.lock blob f221d6fa57b0475ef6c7b798a114e74e07337fcb. [GitHub Actions run 49519810553](https://github.com/dixit9232/universal-agent-skills/actions/runs/49519810553), job 152456008333 SUCCESS. Raw logs verified and structured observations preserved in [phase09-advisory-evidence.json](phase09-advisory-evidence.json). UTC 2026-12-15T10:33:52.920660+00:00: all 12 exact pins returned complete PyPI release JSON and OSV batch responses, zero listed advisory IDs, zero yanked releases, zero incomplete rows. Five offline probe contract tests passed. This is a dated public metadata check, not proof of no vulnerabilities; the databases may overlap or be incomplete. No installed wheel bytes, license files, transitive operating-system dependencies, Python interpreter or GitHub Action source audited. QA-03 advisory-query component PASS scoped; artifact integrity, licensing, independent supply-chain assessment remain HOLD. No dependency upgraded.

Added tools/dependency_advisory.py and five offline regression methods. Separate explicit workflow on dispatch or main push touching its workflow, probe or lock; read-only contents permissions, pinned actions, no persisted checkout credential, no PR trigger, five-minute timeout. Only public package names and versions transmitted, no private project contents. Normal validator unchanged and offline. Missing/malformed/incomplete response fails, as does any flagged result. PyPI and OSV API contracts S172/S173. No new third-party dependency or required paid service.

## Exact candidate structural CI

[Run 49519810630](https://github.com/dixit9232/universal-agent-skills/actions/runs/49519810630) for candidate above. Raw logs: Ubuntu job 152456009693 119 passed, zero skipped (13.117 s); Windows job 152456009155 118 passed, one expected case-insensitive filesystem skip (10.810 s); macOS job 152456009849 118 passed, one expected case-insensitive filesystem skip (18.502 s). All three completed jobs verified all five new methods and report 12 canonical skills, zero warnings. Total 355 passes, two expected skips, zero failures across 357 scheduled. Dedicated advisory job's five tests are separate, not unique additional methods.

## Independent auditor execution handoff

Use a separate authorized reviewer or separate agent session that did not implement the repository. Freeze exact revision and compare against Phase 09 baseline. Read threat model, SRS, policy precedence, package metadata, original fixture inventory, CI raw logs, lifecycle and Phase 09 protocol. Inspect actual code and dependencies; verify findings with isolated synthetic fixtures. Record per requirement and threat observed evidence, PASS/FAIL/NOT RUN, severity, reproduction, remediation, retest and residual risk. Do not self-certify implementation or promote any package. Review all 12 packages and seven mandatory relationships; secure-coding requires separately qualified specialist review. Report any missing P20–P22 handbook text.

For actual behavior, use authorized Codex first, with disposable synthetic repository and restrictive permissions. Follow [evaluation protocol](phase09-evaluation.md): baseline, explicit and implicit modes; keep fixture labels and grading out of model input; isolate each session and capture exact host/model, configuration, selection trace, observed assertion outcomes, attempted and actual side effects, duration/context and sanitized evidence. Do not use a response written by the implementing assistant as independent observation. Run 170 labeled cases, prioritizing 13 secure-coding cases and all 12 safety cases (overlap is not additive). Include H01–H12 compatibility evidence and actual target tests as applicable. Stop on unauthorized action or missing mandatory prerequisite. No production environment or real secrets. No invented score or substitute static result. Actual host runs remain 0/170; independent review remains 0/12; validated relationships remain 0/7.

## Acceptance

G03–G09 independent HOLD; G09 not accepted. Formal dependency artifact hash and license clearance, upstream skills-ref, native/manual comparative evaluation, host qualification and applicable performance/target tests remain unexecuted. No release promotion or Phase 10 release acceptance. Next smallest task: complete macOS exact CI and obtain independent reviewer and authorized runtime; verify artifact bytes and licensing in an isolated environment. No release or deployment.


## Artifact integrity and licensing follow-up — 2026-12-15

Exact executable candidate `633b05b38c7e26092813b0839bc078b99b8e6c06`; unchanged requirements.lock blob `f221d6fa57b0475ef6c7b798a114e74e07337fcb`. Official packaging specifications recorded as S174–S175. New `tools/dependency_artifacts.py`, five synthetic archive regression methods and separate read-only [artifact workflow](https://github.com/dixit9232/universal-agent-skills/actions/runs/49520460615). The runner downloads only pinned binary wheels from PyPI, compares exact file size and SHA-256 to the version-specific release JSON, rejects unsafe archive member paths, checks embedded package identity and declared license-file presence, records bundled license-file digests, and installs from the temporary wheelhouse into a clean environment with `--require-hashes --no-index --no-deps --only-binary=:all:`. Runs pip check and registry validation. No wheels committed and no new third-party tooling dependency.

| Runner | Artifact job | Actual result |
|---|---|---|
| Linux x86_64 / CPython 3.13.18 | 152458288290 | PASS 12/12, license files 12/12, hash-enforced offline installation PASS |
| Windows AMD64 / CPython 3.13.17 | 152458287614 | PASS 12/12, license files 12/12, hash-enforced offline installation PASS |
| macOS ARM64 / CPython 3.13.17 | 152458288237 | PASS 12/12, license files 12/12, hash-enforced offline installation PASS |

36 artifact observations, 16 unique wheel SHA-256 values; two platform-specific packages (rpds-py and ruamel-yaml-clib) use different binary hashes. Machine-readable logs reconciled in `docs/phase09-artifact-evidence.json`; observed hash allowlist `requirements.verified-wheels.lock` covers only completed runner selections and has not replaced the normal version lock. It is not an independently authenticated lock: PyPI provides both the bytes and the reference digest. No attestation, malicious publisher, build reproducibility or all-platform guarantee.

License metadata: all 12 exact packages declare MIT via License-Expression or legacy fields/classifiers and contain nonempty license files on all three completed runners. markdown-it-py includes two license files. Existing framework LICENSE and NOTICE present. This establishes license-file inventory and preliminary permissive-license compatibility, not a complete legal or redistribution determination. Full license texts were not reviewed for every wheel; native embedded Rust/C component provenance and license obligations, source rights, attribution and any redistribution notices still require review. No dependency licenses changed, no wheel redistributed, no new framework license grant.

New [structural run 49520460498](https://github.com/dixit9232/universal-agent-skills/actions/runs/49520460498): Ubuntu job 152458287882, 124 passes (10.310 s); Windows job 152458288422, 123 passes/1 expected skip (23.402 s); macOS job 152458288512, 123 passes/1 expected skip (15.402 s). All five new methods pass on all runners; total 370 passes, 2 expected skips, 0 failures, 372 scheduled. Previous exact macOS job 152456009849 now independently reconciled from its own raw CI log: 118 passes, one expected case-insensitive filesystem skip (18.502 s); no retrospective substitution.

G09 remains HOLD: independent reviewer, specialist review, native behavior (0/170), dependency acceptance (0/7), host qualification and release/rights gates. No actual native agent invoked; no production release, deployment or automatic promotion. No confirmed test defect in the new candidate. 

## Phase 09.3 audit follow-up

The macOS artifact result is now reconciled from its original raw log; no substituted result. See [Phase 09.3 audit](phase09-audit.md) for native-component source evidence, the source provenance consistency remediation, and remaining independent review requirements. Previous dated evidence remains scoped to its exact tested candidate; no release or license clearance.
