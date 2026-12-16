# Phase 12 — Continuity, recovery and production stabilization

P27–P28 scope derived from roadmap; exact handbook text unavailable. Current version 0.0.1-dev. No accepted public release.

## Recover the development tree

Read [project state](project-state.md), [master instruction](master-instruction.md), [test ledger](phase12-test-ledger.md), [release checklist](release-checklist.md) and [Batch A handoff](phase09-batch-a.md). Start from a fresh trusted checkout of the exact recorded commit, not a live working tree. Verify remote identity and revision; preserve local uncommitted work separately. Use a full-history checkout, reviewed Linux wheelhouse and observed hash lock. The temporary drill ran Git bundle create/verify, restored a separate checkout, ran git fsck, compared Git blob identities, exact file bytes and SHA-256, and executed the restored test suite.

```sh
python -m tools.recovery_check
```

The command requires a clean full-history disposable Linux checkout and previously installed pinned dependencies. No remote mutation or upload. The drill deletes temporary artifacts; its manifest is evidence, not a backup file. Use a separately approved durable local or offsite storage target for real backups; independently verify restoration and retention. Untracked/ignored files, external accounts, credentials, GitHub settings and unrelated refs are not backed up by this drill.

[Historical exact recovery manifest](phase12-recovery-manifest.json) records 227 tracked files, 1,405,389 bytes, commit 40d764bf70c0024e326d5c0fdef8ae32dd6db5ca, tree 9ce97d5e9d11a64e5e22ac489b11e797e9929d2f. Recovery from the bundle and all 132 tests passed. Manifest is historical; do not pretend it describes later commits.

## Qualification and next work

The upstream reference tool is a separate optional CI check, pinned to source revision 83021e2be457a9b6679148719c1f6074f0ad975e. Its three optional dependencies are exact-version pinned but not independently hash/rights cleared; never distribute them as production runtime. No new mandatory dependency. No native host/model execution. Reference PASS is only format compliance.

The 12 canonical main instructions previously linked to evaluation fixtures; those links were removed to prevent dangling links and rubric exposure in subject-only projection. Keep source fixtures untouched in the controller checkout. The new isolation test copies only SKILL.md and references, checks relative links and verifies grading files are absent. It does not sandbox a host. No release packaging or skill maturity change.

NFR-007 calibration: run `python -m tools.qualification_benchmark` against the 12 actual drafts and generated 100/1000 educational-fixture copies. Capture runner, all samples, nearest-rank p95 and provisional 100-skill 5-second target; do not confuse validator runtime with agent latency or context efficiency.

## Handoff

Current next task: R02 technical review, then R03 assisted scenario analyses and actual applicable target checks under the [R01 protocol](r01-qualification.md); native Batch A/B retained only for optional host claims. Independent grading/security specialist review and mandatory relationship validation remain required. Independent review and license/redistribution clearance are still required. Maintain draft maturity; no release unless G09/G10 accepted with nonempty approved scope and explicit publication authority. Remaining 62 planned skills are post-MVP, not accepted content. Do not add optional routing, execution engine or installer without demonstrated need and approved decision. All work remains local-first with no mandatory paid spending.

Final recovery repeat: [232-file manifest](phase12-final-recovery-manifest.json), exact commit 2ebcc29e98a0478afcc53b3e331a45e54b8ef100, 1,478,709 bytes, 134 tests PASS. See [test ledger](phase12-test-ledger.md) for actual benchmark results and exact runner logs. Temporary drill is not permanent backup; no release archive.
