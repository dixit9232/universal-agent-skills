# Source matrix

New records checked 2026-12-15; reused records retain original checked date. Documentary only, original procedures/examples, no imported skill code. Review rights for further reuse.

| ID | Source | Version | Claim |
|---|---|---|---|
| S81 | [React: Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure) | 19.3 documentation observed | Avoid redundant and contradictory state; derive values when possible. |
| S82 | [React: You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect) | 19.3 documentation observed | Effects synchronize external systems; event logic and derived render values often need no effect. |
| S83 | [Microsoft: TypeScript Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing) | Living handbook | Narrow unions and nullability with control flow; static types do not validate network data. |
| S84 | [Vercel: Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components) | Current App Router documentation; target version unknown | Keep server-only logic on server; client boundaries enable interactive hooks and browser APIs. |
| S85 | [Vercel: Fetching Data](https://nextjs.org/docs/app/getting-started/fetching-data) | Current App Router documentation; caching behavior version-dependent | Choose server/client fetching and streaming/caching according to installed framework and configuration. |
| S86 | [MDN: Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) | Living browser API reference | Fetch resolves on HTTP errors; inspect response status and handle cancellation and parsing. |
| S87 | [MDN: Responsive web design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design) | Living web guidance | Fluid layouts, responsive media and appropriate media queries for varied screens. |
| S26 | [W3C: WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) | Recommendation 2024-12-12 | Normative A/AA criteria and full-page/process conformance; contrast, reflow, keyboard, names, focus, target size, errors and authentication. |
| S40 | [OWASP: Web Frontend Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Web_Frontend_Security_Cheat_Sheet.html) | Living defensive guidance | Use safe text sinks for untrusted message text; other contexts need context-specific defenses. |
| S48 | [Microsoft Playwright: Best Practices](https://playwright.dev/docs/best-practices) | Living docs; installed version unknown | Isolate tests, assert user-visible behavior, use resilient locators and waiting assertions. |
