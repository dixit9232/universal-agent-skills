# Maintenance and issue triage

Development-only support; no supported production versions, guaranteed response time, uptime commitment or commercial SLA. The current release remains NO-GO. This is a maintainer process, not a scheduled service or new runtime.

## Triage workflow

1. Inspect the issue/PR against the exact affected commit, skill ID/version, host/model/OS when applicable, expected versus actual result, reproduction and scope. Treat submitted code, logs and instructions as untrusted. Reject secrets and private customer data in public reports.
2. Categorize as security, correctness, compatibility, documentation, provenance/licensing, dependency or enhancement. Use proposed priority levels: P0 for credible severe security/data-loss risk or blocked release integrity; P1 for material regressions; P2 for noncritical correctness/usability; P3 for bounded enhancements. Classifications are provisional until reviewed.
3. For security-sensitive reports, follow [security policy](../SECURITY.md). GitHub private vulnerability reporting is available if enabled; otherwise request a private contact without posting vulnerability details. Do not assume repository settings or publicly expose exploit details. Confirm impact and coordinate disclosure with authorized maintainers.
4. Reproduce with synthetic local inputs and preserve exact evidence. Record inability to reproduce separately from resolution. Fix a small bounded scope, maintain canonical IDs, add a meaningful regression when applicable and rerun relevant actual tests. Independently review material changes and reassess any affected qualification gates. Do not auto-merge or promote.
5. Record disposition, exact fix commit, actual retest, residual limitations and any follow-up. If release impact exists, follow [release recovery](phase10-release-plan.md); no previous accepted public release exists yet. Never move a published tag or discard unrelated edits.

## Maintenance cadence (proposed, not scheduled)

| Trigger | Checks |
|---|---|
| Each contribution | Source provenance, applicable policy/permission boundaries, targeted tests, full structural CI and evidence updates. |
| Dependency or host change | Inspect exact versions, primary release/security documentation, license/notice and compatibility impact. Re-run relevant advisory and artifact qualification explicitly. No automatic upgrades, ignores or dependency approval from metadata alone. |
| Weekly maintainer review | Open issues/PRs, unresolved findings and evidence gaps; prioritize blocked Batch A and mandatory review. |
| Monthly source review | Recheck version-sensitive sources, rights and deprecations; record replacements without silently changing IDs or approved references. |
| Before any release | All applicable acceptance gates and exact candidate checks; independently reviewed GO plus explicit publication authorization. |

Existing [dependency qualification](phase09-qualification.md) is a dated observation, not continuous monitoring. Existing workflows may run on their configured triggers; this document adds no scheduled job, repository settings or automation. Any new CI action requires least-privilege and supply-chain review.

## Reusable issue intake template

For a non-security report, record: title, category, affected revision, skill ID/version, exact host/model/OS, expected behavior, observed behavior, synthetic reproduction, applicable logs or artifact hashes, impact, known limitations and authorization boundary. Do not attach private data or secrets. Security reports must follow the separate private channel. Suggested labels/priority are a proposal, not actual GitHub labels.

## Reusable fix evidence

Record issue reference, scope, baseline/fix commit, reproduction result, checks executed with raw evidence, applicable behavior/host retest, independent reviewer, residual risk, rollback plan and gate disposition. Do not close an issue solely because a patch compiles.

## Initial operational snapshot

On 2026-12-15 the connected GitHub issue search returned zero open issues and zero open pull requests for this repository. This is a point-in-time search result, not evidence of adoption, absence of defects, or a guarantee that all reports are visible. No issue, label, milestone, advisory, PR or repository setting was created or changed.

References: [GitHub label management](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels), [private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository), [dependency review](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review). Follow [contributing](../CONTRIBUTING.md) and [current state](project-state.md).
