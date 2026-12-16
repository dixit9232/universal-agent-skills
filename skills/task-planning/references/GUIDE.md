# Planning contract

Use an outcome-first plan rather than a technology-first checklist. S43 supports iterative delivery; S44 informs refinement and explicit completion criteria, without requiring Scrum ceremonies; S45 illustrates optional task hierarchy, not permission to mutate an issue tracker.

| Decision | Minimum evidence | Action |
|---|---|---|
| Small isolated change | Existing behavior and one acceptance criterion | Propose one reversible patch and focused check; do not execute under planning-only authority |
| Multi-layer feature | Interface/data contract, UX and failure paths | Slice a usable outcome across necessary layers; identify dependency order |
| Unknown project | No verified manifests/revision | Inspect authorized context or produce bounded assumptions; no fictitious paths |
| Migration | State/compatibility, owner and restore mechanism | Separate rehearsal, approval, backup, change, verification and rollback |
| High-risk change | Trust boundary, impact and explicit authority | Require qualified review and hold irreversible step |
| Dependency blocked | Actual unavailable prerequisite | Isolate independent slice; record blocked dependent |

Example plan for an authorized local search-filter feature: TP-1 inspect existing list and expected filter contract; TP-2 add smallest filter behavior after TP-1; TP-3 test empty/results/error and keyboard interaction after TP-2. Acceptance A1: matching items appear; A2: clearing restores full list; A3: empty state is understandable. Map each to test IDs; no invented duration. If data contract changes, reassess TP-1; if only styling changes, do not expand backend scope.

Every task record should include ID, goal, input evidence, dependencies, owned scope, output, acceptance, check, rollback or rationale, risk and status. Estimates are conditional and based on observed work; distinguish scope target from actual completion.
