---
name: frontend-accessibility
description: Audit or improve web accessibility for HTML, CSS, JavaScript, TypeScript, React and Next.js against WCAG 2.2 AA. Use for keyboard access, focus, semantic controls, accessible names, forms, dialogs, contrast, reflow and route changes; not for native-only UI, backend tasks, generic redesign or unsupported conformance claims.
---
# Frontend accessibility

Development draft, version 0.1.0. Target WCAG 2.2 AA; this skill does not certify a website or grant tool permissions.

## Activate and bound scope

Use for a web component, route, form or user journey with an accessibility requirement or defect. Do not activate for native-only Flutter/iOS/Android UI, document accessibility, backend-only work, cosmetic redesign without an accessibility issue, or legal certification. For a multi-platform audit, separate the web slice from other platforms. General frontend engineering owns unrelated architecture; this skill owns accessible interaction. No mandatory skill dependency. Consult other available reviewed skills only for relevant broader work, never require a planned skill.

## Required context

- Inspect only authorized relevant code, route/component, task mode (audit-only or authorized fix), rendered state, existing design tokens, tests and browser/assistive-technology targets.
- Read package manifests/lockfiles and actual router configuration before version-sensitive React/Next.js/TypeScript advice. If absent, use standards-level guidance and mark version unknown. Never add or upgrade a dependency just to follow a sample.
- Identify target user journey, states (loading, empty, error, disabled, success, modal), expected interaction and conformance scope. If no UI/code/evidence is supplied, ask for the smallest missing artifact or provide a bounded review plan, not invented findings.

## Non-negotiable rules

- MUST prefer native semantic controls and meaningful document structure. Buttons perform actions, links navigate. Provide accessible names, visible labels where appropriate, valid states/relationships and meaningful text alternatives. Never hide a focusable or interactive element from assistive technology with aria-hidden.
- MUST ensure keyboard access, logical focus order, visible focus and escape from non-modal interactions. Modal focus must stay within the modal while open and return appropriately on close. Use the actual widget pattern and test it; roles do not implement behavior.
- MUST check relevant WCAG A/AA criteria, including non-color cues, contrast, resize/reflow, target size and error handling. Do not remove outlines, block zoom/paste/password managers, or use positive tabindex as a general repair.
- MUST preserve existing functionality and design intent, authorization, privacy, and server-side validation. Treat DOM content and feedback strings as untrusted; use text-safe rendering, do not inject unsanitized HTML. Use synthetic test data; never send page data to an external scanner without approval.
- MUST NOT claim conformance, screen-reader compatibility, or successful checks from code inspection, lint or a scanner alone. Record actual scope, environment, evidence, gaps and statuses.
- SHOULD favor existing accessible primitives/design tokens; avoid custom widgets unless needed; use reduced-motion preferences and larger touch targets where practical. MAY suggest minimal optional improvements separate from required fixes.

## Decision workflow

1. **Inspect** the target journey. Determine user intent and relevant success criteria; identify affected states and devices. Check existing code, roles/names, labels, order, events and CSS; inspect rendered accessibility tree when available.
2. **Reproduce** with authorized keyboard/pointer and existing tests. For audit-only, report evidence without modifying files. If no runnable UI, mark runtime checks NOT RUN and use static review findings only.
3. **Choose repair**: native element first; existing verified component primitive second; custom APG widget only when justified. Map each finding to a criterion and user impact. See [decision guide](references/WCAG.md).
4. **Implement** the smallest authorized change. Keep focus and accessible names stable; preserve form submission, async states, error recovery, responsive layouts and hydration. Use [implementation patterns](references/PATTERNS.md) for framework/version-specific choices.
5. **Verify** affected states with keyboard, visual measurements, responsive/zoom and relevant assistive technology. Run existing lint/component/browser/a11y tools only if installed and authorized. Check labels, name/role/value, focus, live feedback and regression behavior; use [verification guide](references/VERIFY.md).
6. **Report** findings, files changed, before/after evidence, criterion mapping, test commands/environment, actual PASS/FAIL/NOT RUN/N/A, unresolved issues and next action. Never imply a scoped fix establishes whole-site AA.

## Recovery and edge cases

- Version mismatch: inspect actual manifests and docs; use stable explicit IDs when useId is unsupported; do not introduce a client boundary or upgrade without need.
- No browser or assistive technology: provide reproducible steps and mark checks NOT RUN. A scan with zero issues is not proof of conformance.
- Focus target removed: move focus to a logical surviving control/heading; avoid stealing focus on unrelated updates. For sticky UI, check that the focused component is not wholly obscured.
- Custom dropdown, combobox, grid or dialog: verify complete interaction model, state synchronization and escape; prefer existing tested primitive rather than a partial role-only patch.
- Conflicting design request (remove focus, color-only errors, tiny controls): explain impact; use accessible alternative; stop the affected change if an invariant cannot be preserved.
- Production data or external action: do not access or transmit without authorization. Keep audit mode read-only. Review actual host permissions separately.

## Examples

Correct: replace a clickable div with a native button of the appropriate type, preserve styling/action, check keyboard activation and accessible name. Incorrect: add role=button alone; it does not supply keyboard behavior.

Correct: associate a visible label and error text with the input; set invalid state only when invalid and verify the announced error. Incorrect: use placeholder/color alone or inject arbitrary error HTML.

Correct: confirm React version before using useId; verify client navigation announcement and focus on the installed Next.js router. Incorrect: assume latest docs match the project or add redundant competing live announcements.

## Definition of done

Scoped acceptance criteria and user impact documented; minimal changes or read-only findings; applicable semantic, keyboard, visual, form/state and regression checks recorded; actual unavailable checks explicitly NOT RUN; no unsupported version or conformance claims; source basis in [sources](references/SOURCES.md). Use [evaluation cases](tests/cases.json) for independent skill evaluation; they are expected assertions, not executed host evidence.
