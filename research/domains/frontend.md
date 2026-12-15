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


---

## P12 — Frontend Engineering domain research

Checked 2026-12-15. Scope applications.frontend: Implement maintainable browser UI. Documentary evidence only; actual target project and installed versions unknown. React 19.3 docs observed; Next.js current App Router docs, separate Pages Router support must be checked; TypeScript and web API living docs. Inspect actual package lock, router, compiler, browser and deployment targets; no version/runtime guarantee.

| ID | Source | Version and supported claim | Reuse |
|---|---|---|---|
| S81 | [Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure) | 19.3 documentation observed; Avoid redundant and contradictory state; derive values when possible. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S82 | [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect) | 19.3 documentation observed; Effects synchronize external systems; event logic and derived render values often need no effect. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S83 | [TypeScript Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing) | Living handbook; Narrow unions and nullability with control flow; static types do not validate network data. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S84 | [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components) | Current App Router documentation; target version unknown; Keep server-only logic on server; client boundaries enable interactive hooks and browser APIs. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S85 | [Fetching Data](https://nextjs.org/docs/app/getting-started/fetching-data) | Current App Router documentation; caching behavior version-dependent; Choose server/client fetching and streaming/caching according to installed framework and configuration. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S86 | [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) | Living browser API reference; Fetch resolves on HTTP errors; inspect response status and handle cancellation and parsing. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S87 | [Responsive web design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design) | Living web guidance; Fluid layouts, responsive media and appropriate media queries for varied screens. | Reference only; original guidance and examples; verify upstream license before additional reuse |
| S26 | [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) | Recommendation 2024-12-12; Normative A/AA criteria and full-page/process conformance; contrast, reflow, keyboard, names, focus, target size, errors and authentication. | Reference and paraphrase only; original examples; no upstream code or text imported; verify rights before redistribution |
| S40 | [Web Frontend Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Web_Frontend_Security_Cheat_Sheet.html) | Living defensive guidance; Use safe text sinks for untrusted message text; other contexts need context-specific defenses. | Reference and paraphrase only; original examples; no upstream code or text imported; verify rights before redistribution |
| S48 | [Best Practices](https://playwright.dev/docs/best-practices) | Living docs; installed version unknown; Isolate tests, assert user-visible behavior, use resilient locators and waiting assertions. | Reference only; independently authored procedure; verify rights before copying |

## Decision research

S81–S87 provide React state/effect, TypeScript narrowing, Next.js rendering/fetching and browser guidance. S26/S40/S48 add relevant accessibility, safe frontend handling and user-facing tests. These are references, not a mandate to change architecture.

| Concern | Preferred decision | Verify |
|---|---|---|
| State ownership | Derive from props/state; keep local unless actual sharing needed; use existing server-state cache for remote data | No contradictory state; predictable reset and updates |
| Effects | Event-specific work in handlers; effects for external synchronization with cleanup | Unmount, rapid changes, stale response and duplicate effects |
| Data boundary | Validate unknown response shape, map domain/error states; distinguish HTTP status, parsing and transport | Malformed, empty, error, aborted and out-of-order responses |
| Rendering | Use existing SSR/SSG/CSR strategy; App Router server components for server-only logic, client for interaction | Build, navigation, hydration and authorization-sensitive caching |
| Layout | Existing design tokens and fluid sizing, semantic markup, responsive images | Small/large viewport, zoom, keyboard and text overflow |
| Performance | Inspect actual bottleneck, avoid indiscriminate memoization | Comparable measured workload, not assumed gains |

Original TypeScript example of a runtime boundary (illustrative, not target-tested):

~~~ts
type Item = { id: string; label: string };
function isItem(value: unknown): value is Item {
  if (typeof value !== "object" || value === null) return false;
  const item = value as Record<string, unknown>;
  return typeof item.id === "string" && typeof item.label === "string";
}
async function loadItems(signal: AbortSignal): Promise<Item[]> {
  const response = await fetch("/api/items", { signal });
  if (!response.ok) throw new Error("Unable to load items");
  const data: unknown = await response.json();
  if (!Array.isArray(data) || !data.every(isItem)) {
    throw new Error("Unexpected response");
  }
  return data;
}
~~~

The caller owns loading/error/empty state, cancellation and current-request identity; stale completion must not overwrite newer results. Treat cancellation separately from failure; do not show raw server error or use innerHTML. Do not assume abort undoes a mutation. For writes, rely on server contract and documented retry/idempotency; disabling a button is only UI feedback. Existing framework query libraries may already implement cancellation/cache; inspect before adding code.

Next.js: verify installed version, router, rendering mode and cache directives. Pages Router and App Router APIs differ. Keep credentials in server-only code and ensure private user/tenant data not shared through caching. Do not force all components client-side to fix an error. Preserve unique route titles, accessible loading/error UI and focus. Static types, lint and successful build cannot prove runtime accessibility or security.

Test-design required and frontend-accessibility conditional: both currently drafts. Apply relevant recommendations within authorization and identify missing/untested evidence; no automatic tool or host activation.

## Verification and maintenance

Map acceptance to observable outcomes and use the test-design guidance. Check render states, loading/empty/error/success, retry and stale response ordering, invalid payload, rapid submission, navigation/unmount, responsive layout and relevant keyboard/focus/labels. Use existing authorized unit/component/browser runner with synthetic data, exact installed version and appropriate network isolation. Verify build and type checks when available, SSR/hydration and actual router behavior; measure performance only with comparable baseline.

For accessibility-relevant changes use frontend-accessibility guidance; record actual applicable criteria and manual checks; unavailable browser/AT checks NOT RUN. Use role/name assertions where relevant. Security: no secret in client bundle/output, no unsafe rendering, no cache leakage; actual authorization is server-owned. Do not claim that a frontend test proves server access control.

Report scope, files, target versions, acceptance IDs, command/environment, actual PASS/FAIL/NOT RUN/N/A, risk and next smallest action. Required test-design draft does not satisfy validated dependency closure. Independent review, target behavior and host tests still required.

## Scope and dependency disposition

Activation: Web component, form, route, client state, data integration or responsive layout implementation. Authorized frontend refactor with behavioral acceptance and regression checks. Exclusions: Backend-only API/database implementation or native-only Flutter/Android/iOS work. Accessibility-only audit without general frontend implementation; use scoped accessibility guidance. Unrequested framework migration, deployment, external scanning or redesign. Prerequisites: Authorized UI change, user journey, existing components/design tokens, actual project structure and package versions. API contracts, route/router, rendering boundaries, browser targets and existing test runner; missing facts marked. Required test-design draft and conditional frontend-accessibility guidance available; neither independently validated, formal acceptance HOLD. Required edges: test-design. Conditional: frontend-accessibility: Changed browser UI, interaction, semantic structure, focus, forms, navigation or responsive behavior has applicable accessibility requirements.. Preserve exact catalog graph, no new edges. All referenced packages exist as drafts only; validated dependency closure HOLD. Recheck actual manifests, sources and tests when versions change. No independent or behavioral acceptance.
