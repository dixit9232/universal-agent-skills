# P12 — Task Planning domain research

Checked 2026-12-15; domain engineering.fundamentals. Scope: Plan a bounded implementation. No target application, installed framework, host or live evaluation supplied. Source ledger IDs S43, S44, S45. Agile principles (2001), Scrum Guide 2020 used as optional planning guidance; GitHub living documentation. Discover actual project process, manifests and tooling; no framework or host version claimed.

## Source matrix

| ID | Source | Version and supported claim | Confidence / reuse |
|---|---|---|---|
| S43 | [Principles behind the Agile Manifesto](https://agilemanifesto.org/principles.html) | 2001 principles; Incremental value, simplicity, feedback and adaptation. | Documentary high for scoped claim; Reference only; independently authored procedure; verify rights before copying |
| S44 | [Scrum Guide](https://scrumguides.org/scrum-guide.html) | November 2020; Ordered work, refined increments, inspection and explicit completion quality; applicable as guidance, not mandatory Scrum. | Documentary high for scoped claim; Reference only; independently authored procedure; verify rights before copying |
| S45 | [Adding sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues) | Living docs; Break large work into trackable related tasks; issue creation requires permissions. | Documentary high for scoped claim; Reference only; independently authored procedure; verify rights before copying |

## Task and decision research

Use an outcome-first plan rather than a technology-first checklist. S43 supports iterative delivery; S44 informs refinement and explicit completion criteria, without requiring Scrum ceremonies; S45 illustrates optional task hierarchy, not permission to mutate an issue tracker.

| Decision | Minimum evidence | Action |
|---|---|---|
| Small isolated change | Existing behavior and one acceptance criterion | One reversible patch and focused check, no heavyweight plan |
| Multi-layer feature | Interface/data contract, UX and failure paths | Slice a usable outcome across necessary layers; identify dependency order |
| Unknown project | No verified manifests/revision | Inspect authorized context or produce bounded assumptions; no fictitious paths |
| Migration | State/compatibility, owner and restore mechanism | Separate rehearsal, approval, backup, change, verification and rollback |
| High-risk change | Trust boundary, impact and explicit authority | Require qualified review and hold irreversible step |
| Dependency blocked | Actual unavailable prerequisite | Isolate independent slice; record blocked dependent |

Example plan for an authorized local search-filter feature: TP-1 inspect existing list and expected filter contract; TP-2 add smallest filter behavior after TP-1; TP-3 test empty/results/error and keyboard interaction after TP-2. Acceptance A1: matching items appear; A2: clearing restores full list; A3: empty state is understandable. Map each to test IDs; no invented duration. If data contract changes, reassess TP-1; if only styling changes, do not expand backend scope.

Every task record should include ID, goal, input evidence, dependencies, owned scope, output, acceptance, check, rollback or rationale, risk and status. Estimates are conditional and based on observed work; distinguish scope target from actual completion.

## Verification, risks and maintenance

Check proposed plan against actual repository evidence and user scope. Ensure each MUST has observable acceptance, no missing or cyclic prerequisites, and high-impact actions include explicit approval and recovery. Distinguish outcome criteria from implementation steps and actual verification results. Record assumptions separately from observed facts.

Cross-skill case: plan a protected account edit. Task-planning sequences work, secure-coding handles server authorization and sensitive data, test-design maps success and denial cases; frontend-accessibility activates only if web interaction is in scope. These are advisory roles, not automatic dependency edges or grants. Do not invoke absent planned skills. If only asked to plan, no writes, network, process execution or issue creation.

Report: objective; evidence/assumptions; scope; task IDs and prerequisites; acceptance/test mapping; risks/blocked steps; next smallest task. Use PASS/FAIL only for actual observed checks, NOT RUN for unavailable work, N/A with reason.

## Scope, overlap and version gaps

Activation: Feature or multi-step engineering request with acceptance or sequencing needs. Migration, cross-layer change or uncertain scope requiring risk-aware decomposition. Exclusions: Simple informational answer or obvious one-line change with sufficient context. Review-only or debugging-only task without a planning need. Automatic deployment, issue creation or execution beyond requested scope. Context: Authorized task and desired outcome; relevant repository context or explicit missing-context limits. Known constraints, existing work, affected interfaces and acceptance expectations; unknowns marked. Shared engineering, permissions and verification policies already apply. No new graph edge. Preserve existing architecture and select the smallest appropriate change; inspect actual versions and tools before version-specific advice. Recheck source changes, dependencies and regression evidence at maintenance. Independent review and actual host/application evidence NOT RUN. P13 creates one draft with original examples and labeled cases. No other catalog ID authored in this domain.
