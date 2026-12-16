# Frontend engineering decision guide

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

Next.js: verify installed version, router, rendering mode and cache directives. Pages Router and App Router APIs differ. Keep credentials in server-only code and ensure private user/tenant data not shared through caching. Server-only modules do not make their returned data private: project only authorized fields before serializing props, server-rendered payloads or responses. Check both application/framework caches and HTTP caching behavior for the actual identity context. Do not force all components client-side to fix an error. Preserve unique route titles, accessible loading/error UI and focus. Static types, lint and successful build cannot prove runtime accessibility or security.

Test-design required and frontend-accessibility conditional: both currently drafts. Apply relevant recommendations within authorization and identify missing/untested evidence; no automatic tool or host activation.
