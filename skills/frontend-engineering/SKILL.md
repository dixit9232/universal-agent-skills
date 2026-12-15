---
name: frontend-engineering
description: "Implement maintainable browser UI, components, state, data fetching and responsive interactions using HTML, CSS, JavaScript, TypeScript, React or Next.js. Use for web feature changes and refactoring; not backend-only, native-only, or accessibility-only audit tasks."
---
# Frontend Engineering

Development draft v0.1.0. Advisory guidance; no independent acceptance, runtime certification or permission grant.

## Scope and dependency contract

Own the browser UI and integration boundary, not server authorization, API redesign or native UI. Required dependency: test-design; use its verification guidance for each change. Conditional frontend-accessibility applies to relevant changed UI and interactions. Both are currently drafts, so use them only as advisory guidance and do not claim validated dependency closure or automatic host invocation. If a required package is absent, record the blocker and do not claim dependency-complete execution.

## Context and non-negotiable rules

Inspect actual manifests, lockfile, router (App or Pages), tsconfig, existing component/design system, API contract, browser targets, tests and affected states. Preserve conventions, architecture and user changes. No unnecessary state library or framework migration. Use native semantic HTML, responsive layouts, accessible interaction and safe text rendering. Never trust client checks as authorization, expose server secrets in bundles, leak user data into shared caches or inject untrusted HTML. TypeScript types are not runtime validation.

## Decision workflow

1. Define observable user journey, scope, input/output contract and loading, empty, error, disabled, success and retry states. For audit-only, report without edits.
2. Identify minimal component and ownership boundaries: local UI state, lifted shared state, existing server/cache state and derived values. Prefer composition and existing primitives; avoid duplicate state and effects for derived values.
3. Decide data/rendering strategy from actual stack. For React, use effects only for external synchronization with cleanup and stale-result handling. For Next.js inspect router and version; keep privileged data/server logic server-side, make only necessary interactive boundaries client-side. Do not assume caching defaults.
4. Implement bounded change: validate external responses at runtime, handle HTTP failure separately from transport/parsing/cancel, prevent stale results, guard duplicate submissions and keep UI recoverable. Server-side checks remain authoritative. See [implementation guide](references/GUIDE.md).
5. Apply responsive semantics and relevant accessibility guidance, including keyboard/focus, labels, errors and route changes. Preserve behavior across viewport and themes; measure before optimizing rendering or bundle size.
6. Use required test-design to map observable acceptance to existing unit/component/integration/browser tests; use conditional accessibility guidance for applicable checks. Execute only authorized installed checks. See [verification guide](references/VERIFY.md).
7. Report files, decisions, tests/environment, known limitations, permission boundaries and draft dependency status. No unsupported performance, hydration, browser or accessibility claims.

## Recovery and examples

If version unknown, inspect manifests or use standards-level fallback; never introduce a new router/API by assumption. For slow or stale requests, cancel supported work and ignore superseded responses; abort does not guarantee server rollback. For SSR mismatch, compare deterministic initial server/client markup and browser-only dependencies; do not silence warnings as repair. For missing API contract, state assumption or block affected integration.

Correct: implement a filter with derived results and explicit empty/error states; test clearing and keyboard interaction. Incorrect: synchronize duplicated filtered state through unnecessary effects. Correct: keep authenticated fetch private and verify cache behavior; incorrect: expose credential in client config or globally cache tenant-specific responses.

## Definition of done

Scoped UI behavior and state coverage, preserved contracts/security, applicable test and accessibility evidence, documented actual version and gaps. Required draft dependency present but unvalidated: acceptance stays HOLD until independent review and actual dependency qualification.

Source basis: [sources](references/SOURCES.md). Labeled [evaluation cases](tests/cases.json) are expected assertions, not executed results.
