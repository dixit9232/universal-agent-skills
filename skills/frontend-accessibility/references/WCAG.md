# WCAG decision guide

Normative baseline: S26, WCAG 2.2 Recommendation dated 2024-12-12. S27 is informative interpretation. Apply all relevant A and AA criteria for the chosen scope; this is a triage guide, not an exhaustive checklist or certification.

| Area | Criteria | Decision and evidence |
|---|---|---|
| Semantics and alternatives | 1.1.1 A; 1.3.1 A; 1.3.2 A; 4.1.2 A | Name controls and meaningful images; decorative images can have empty alt; preserve reading order and programmatic state. Inspect DOM/tree and meaningful context. |
| Color and contrast | 1.4.1 A; 1.4.3 AA; 1.4.11 AA | Text ratio 4.5:1 normally, 3:1 for large text (at least 18pt regular or 14pt bold); relevant non-text controls/states 3:1 against adjacent colors. Consider exceptions (inactive controls, incidental/logotypes, unmodified UA appearance as applicable); measure actual computed colors/states, not token names. Do not rely on color alone. |
| Resizing and reflow | 1.4.4 AA; 1.4.10 AA; 1.4.12 AA | 200% text resizing; vertical content at 320 CSS px, horizontal content at 256 CSS px; permit necessary two-dimensional content, not blanket page overflow. Test user text spacing without clipping. |
| Keyboard and focus | 2.1.1 A; 2.1.2 A; 2.4.3 A; 2.4.7 AA; 2.4.11 AA | All applicable actions keyboard-operable, no trap, meaningful order, visible focus; focused control not entirely hidden by author content. Full unobscured focus is a stronger goal. |
| Navigation and labels | 2.4.1 A; 2.4.2 A; 2.4.4 A; 2.4.6 AA; 2.5.3 A | Skip repeated blocks where needed; unique descriptive titles; meaningful links/headings; accessible name includes visible label. |
| Pointer and touch | 2.5.7 AA; 2.5.8 AA | Single-pointer alternative to non-essential drag; 24 by 24 CSS px minimum target or documented permitted exception (spacing, equivalent, inline, UA, essential). Aim for 44px where practical; 44px is not the AA minimum. |
| Forms and authentication | 3.3.1 A; 3.3.2 A; 3.3.3 AA; 3.3.7 A; 3.3.8 AA | Identify errors, clear labels/instructions, suggestions where known and safe, avoid unnecessary repeat entry (exceptions apply), accessible authentication without an unsupported cognitive-function test. Allow password manager/paste; assess exact alternatives/exceptions. |
| Dynamic feedback | 4.1.3 AA; 3.2.1 A; 3.2.2 A | Make relevant status changes programmatically determinable without unnecessary focus change; no unexpected context changes on focus/input. |
| Media and motion | 1.2 series; 2.2.2 A; 2.3.1 A | Apply relevant captions/audio description/transcripts per media type, pause moving content where required, flashing limits. Respect reduced motion as good practice; animation from interaction criterion 2.3.3 is AAA, not a blanket AA requirement. |

Use full normative text for applicability and exceptions. Distinguish severity (task impact) from WCAG level and report exact criterion. Do not round contrast ratios upward to pass. For gradients, transparency, images and hover/focus/disabled states measure rendered worst relevant case. For whole-page/process conformance, evaluate complete pages/processes and accessibility-supported technology, not just isolated controls (S26/S42).
