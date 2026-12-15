# Verification guide

Use the smallest applicable checks; never mark an unexecuted check as passed. W3C S39/S42 explain why automated checks are not sufficient for conformance.

| Check | Procedure | Evidence |
|---|---|---|
| Semantic inspection | Inspect actual rendered DOM/accessibility tree; check role, name, state, label/description association, duplicate IDs, landmarks/headings and decorative/meaningful images. | Element/state, observed name and role, expected result. |
| Keyboard | Start at page entry; Tab/Shift+Tab, Enter/Space for native buttons, arrow keys for applicable composite patterns, Escape for modal. Check visible focus, order, no unintended traps, modal focus return, sticky obstruction. | Steps, focused element/state, expected vs actual. |
| Visual | Measure foreground/background at actual rendered states; zoom/text resize and reflow at equivalent sizes; test text spacing, themes, non-color cues, target sizing/spacing and drag alternative where applicable. | Ratio, viewport/zoom, measured CSS pixels, exceptions with rationale. |
| Forms and async | Submit empty/invalid/valid synthetic inputs; check labels/errors, focus/announcement, retry, loading, success, server rejection, no duplicate submission. Verify password manager/paste if authentication in scope. | Error associations, observed behavior and status. |
| Assistive technology | Use available relevant screen reader/browser/OS pair (e.g. NVDA + Firefox/Chrome or VoiceOver + Safari), record exact versions. Verify names, states, reading order, modal and route/status announcements in actual task. | Actual environment, task steps and observed output; NOT RUN if unavailable. |
| Existing automated checks | Run installed lint, unit/component, browser and accessibility tools only within authorized scope. Prefer role/name-based assertions and real keyboard events; inspect reported violations and false positives. | Exact command, tool version, output, affected scope. |
| Regression | Preserve existing functionality, responsiveness, hydration and relevant tests. Re-run changed states and compare baseline. | Before/after, failures, limitations. |

Report format: scope and target criteria; findings with location/user impact/criterion/severity; patch or audit-only recommendation; check/environment/evidence/status; remaining risks and next step. Status PASS only for observed matching outcome, FAIL for observed mismatch, NOT RUN if unavailable, N/A with rationale. Do not promote draft skill from static package tests. No target application, browser, screen reader, or host evaluation is supplied for this reference package; test labels are unexecuted. For a conformance assessment define complete pages/processes, sample and exclusions and use expert evaluation.
