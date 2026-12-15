# P12 — Frontend domain research

Date checked: 2026-12-15. Scope: reference skill frontend-accessibility in applications.frontend. Documentary evidence only; no project application manifest, browser, assistive technology or agent runtime supplied. See research/sources.yaml S26–S42 for exact URLs, versions, dates, claims, confidence and reuse caveats. WCAG 2.2 Recommendation dated 2024-12-12 is normative; APG and WAI tutorials informative; HTML Living Standard; framework/browser docs version-dependent. All examples are independently authored.

## Context and supported version evidence

| Technology | Evidence and boundary |
|---|---|
| HTML | WHATWG Living Standard updated 2026-12-14; native semantics and forms; browser support verified per target. |
| CSS/JavaScript | Standards-oriented semantic DOM, focus/resize/reflow, media preference and safe text rendering; no blanket browser-version compatibility claim. Feature detect and consult target docs. |
| TypeScript | Official JSX handbook; compiler/types version from project manifest; no exact target compiler available. Static typing does not prove accessibility. |
| React | Current docs show 19.3; useId introduced in 18. React 17 requires stable caller-provided IDs. Actual project version and rendering mode unknown; no upgrade implied. |
| Next.js | Official accessibility page shows 16.5.1 docs banner, page updated 2024-11-06; route announcer behavior documented. Verify installed version, App/Pages router, title metadata and lint configuration. No installed version or test verified. |
| WCAG | WCAG 2.2 A/AA target; actual conformance requires applicable criteria, complete pages and processes, accessibility support and evaluation. Do not infer legal compliance. |

## Real tasks, decision boundaries and maintenance

- Audit or fix accessible names, controls, form errors, keyboard/focus, dialogs, contrast, reflow, motion and routes. Choose native semantics first, existing verified accessible primitives next, custom APG pattern only when justified. Avoid role-only fixes, positive tabindex, hidden focusable elements and color-only error signals. Keep existing architecture/state and design tokens unless change is necessary.
- Inspect affected user journey, actual states, browser targets and source version. Preserve server-side validation, authorization and privacy; use plain-text feedback sinks, no external scanner or production credentials. Security and general engineering policies already cover permissions, source provenance, scope and rollback.
- Test semantic tree and interaction, keyboard, focus, responsive zoom/contrast and relevant assistive technology; existing automation assists but cannot prove whole-site conformance. Check loading/error/success, route transitions, SSR/hydration, repeated controls, custom widgets and unavailable context.
- Performance: avoid noisy announcements and focus loss during re-render; measure impact before optimization. Maintenance: rerun accessibility and behavioral checks when component libraries, routes, design tokens or browser support change; preserve documented exceptions and actual evidence.
- Research gaps: target browser/AT combinations, project package versions, installed linter/scanner, manual conformance scope, specialist review, live agent effectiveness. NOT RUN; no benchmark or supported-version guarantee.

## Catalog and P14 expansion

Reference first: frontend-accessibility (no mandatory dependencies), draft only. Frontend-engineering is a planned MVP and requires test-design; its conditional dependency is frontend-accessibility. Web-performance is future and requires performance-profiling; do not pull future scope into MVP. Cross-platform accessibility-audit and document-accessibility are distinct domains. No hard conflict or new graph edge proposed. Use existing stable IDs.

P14 batch readiness: after independent review and applicable checks, prioritize dependency-ready task-planning, test-design and secure-coding (research their individual domains first); then debugging, code-review and git-safe-workflow; frontend-engineering/API/database batch only once required dependencies qualify. Cross-skill scenario FA-06 checks web scope and avoids overactivation; other skills remain planned. Do not create additional frontend packages while required dependencies and formal foundation/skill gates remain open. Phase 05 overall remains in progress; P14 plan only for this reference-skill delivery.

## Batch A follow-up

Task-planning, test-design and secure-coding are authored drafts under user-authorized P14 candidate work. Test-design is not accepted; frontend-engineering remains planned. No change to frontend reference package or its formal gates.
