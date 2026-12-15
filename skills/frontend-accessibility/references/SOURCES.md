# Source matrix

Checked 2026-12-15. All records are documentary; no target runtime or host verified. Original guidance and examples, reference only; no upstream code or verbatim instructional content imported. Review licenses before reuse beyond citation. Normative WCAG/HTML differ from informative APG/tutorials/MDN/framework guidance.

| ID | Source | Version/date | Supported claim |
|---|---|---|---|
| S26 | [W3C: WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) | Recommendation 2024-12-12 | Normative A/AA criteria and full-page/process conformance; contrast, reflow, keyboard, names, focus, target size, errors and authentication. |
| S27 | [W3C WAI: Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/) | Living informative guidance | Interpret criteria and exceptions; technique examples are not uniquely required solutions. |
| S28 | [W3C WAI: APG: Read Me First](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/) | Living informative APG | Prefer native behavior; ARIA semantics do not implement keyboard interactions. |
| S29 | [W3C WAI: APG: Modal Dialog Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) | Living informative APG | Modal focus entry, contained navigation, Escape, accessible name, focus return and inert background. |
| S30 | [WHATWG: HTML forms](https://html.spec.whatwg.org/multipage/forms.html) | Living Standard updated 2026-12-14 | Native labels, form semantics and validation; server-side processing remains necessary. |
| S31 | [W3C WAI: Labeling Controls](https://www.w3.org/WAI/tutorials/forms/labels/) | Living tutorial | Visible labels and programmatic association. |
| S32 | [W3C WAI: User Notification](https://www.w3.org/WAI/tutorials/forms/notifications/) | Living tutorial | Identify field errors, offer correction and associate messages with controls. |
| S33 | [React: useId](https://react.dev/reference/react/useId) | Current React 19.3 documentation; introduced in React 18 per S34 | Stable accessibility relationships with useId when supported; not a list key; SSR tree consistency matters. |
| S34 | [React: React v18.0](https://react.dev/blog/2022/03/29/react-v18) | 2022-03-29, React 18 | useId introduced in React 18; React 17 projects need stable explicit IDs instead. |
| S35 | [React: React Versions](https://react.dev/versions) | 19.3 observed 2026-12-15; archived 18/17 | Choose documentation matching installed version; latest page is not evidence of installed runtime. |
| S36 | [Vercel: Next.js Accessibility](https://nextjs.org/docs/architecture/accessibility) | Docs banner 16.5.1; page updated 2024-11-06 | Documented route announcement title then heading then pathname; accessibility lint support; confirm actual router/config and transition. |
| S37 | [Microsoft: TypeScript JSX](https://www.typescriptlang.org/docs/handbook/jsx.html) | Living handbook; exact project compiler unverified | JSX type checking supports implementation; types alone cannot establish accessible behavior. |
| S38 | [MDN: prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/prefers-reduced-motion) | Living CSS reference | Respect motion preference, preserve necessary functionality; verify browser target. |
| S39 | [W3C WAI: Evaluating Web Accessibility Overview](https://www.w3.org/WAI/test-evaluate/) | Living evaluation guidance | Automation alone cannot establish conformance; combine human evaluation and relevant assistive technology. |
| S40 | [OWASP: Web Frontend Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Web_Frontend_Security_Cheat_Sheet.html) | Living defensive guidance | Use safe text sinks for untrusted message text; other contexts need context-specific defenses. |
| S41 | [MDN: HTMLDialogElement.showModal](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal) | Living web API reference | Native modal makes same-document background inert; check target browser support and focus behavior. |
| S42 | [W3C WAI: WCAG-EM overview](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/) | Living overview | Define evaluation scope, representative sample, complete processes, findings and reporting. |
