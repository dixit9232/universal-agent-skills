# Frontend verification

Map acceptance to observable outcomes and use the test-design guidance. Check render states, loading/empty/error/success, retry and stale response ordering, invalid payload, rapid submission, navigation/unmount, responsive layout and relevant keyboard/focus/labels. Use existing authorized unit/component/browser runner with synthetic data, exact installed version and appropriate network isolation. Verify build and type checks when available, SSR/hydration and actual router behavior; measure performance only with comparable baseline.

For accessibility-relevant changes use frontend-accessibility guidance; record actual applicable criteria and manual checks; unavailable browser/AT checks NOT RUN. Use role/name assertions where relevant. Security: no secret in client bundle/output, no unsafe rendering, no cache leakage; actual authorization is server-owned. Do not claim that a frontend test proves server access control.

Report scope, files, target versions, acceptance IDs, command/environment, actual PASS/FAIL/NOT RUN/N/A, risk and next smallest action. Required test-design draft does not satisfy validated dependency closure. Independent review and applicable target behavior remain required. Native host tests are required only for a claimed native integration; manual guidance does not imply host compatibility.
