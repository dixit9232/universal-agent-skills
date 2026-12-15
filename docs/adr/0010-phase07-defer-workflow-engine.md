# ADR 0010 — Preserve advisory workflows; defer FR-020

Date: 2026-12-15. Status: internal decision candidate; independent review pending. Supplements ADR 0007/0009 without superseding their deferral.

## Evidence and alternatives

P17 scope from roadmap, SRS FR-020 and ADR 0007: optional plan-only workflow/policy graph, not a mandatory MVP runtime. FR-020 depends on FR-008, FR-009 and FR-019; full FR-019 remains deferred. All 12 existing workflow records are advisory-only, contain 43 ordered stages, and have no cross-workflow dependency declarations. Static inspection found no dangling/forward stage references or duplicate IDs. The old contributor graph test did not reject a cycle between workflow records; this is a concrete structural-test gap, not proof of a native orchestration problem.

Primary evidence S152–S154 documents native workflow conventions, permissions and execution harnesses; no target runtime comparison has been performed. No native/manual behavioral run, no measured permission failure, latency or coordination deficit. See [verification](../phase07-verification.md).

## Decision

Keep the portable workflow catalog and schema unchanged. Extend only the contributor tests to detect malformed dependency declarations and cross-workflow cycles. Do not add a planner, runner, automatic state transitions, policy interpreter, host hook, new dependency, cloud service, permission grant or task scheduler. Actual authority remains with host/system/user boundaries. Static checks neither enforce permissions at runtime nor interpret stage conditions, action prose, approval or rollback. Manual/native fallback remains independent of tooling.

FR-020 remains deferred, T-F020 full runtime verification NOT RUN; for content-first v0.1.0 it may be excluded through documented scope, pending independent acceptance. Existing FR-007/008/009 evidence stays scoped; no mandatory gate waived.

## Reconsideration

First collect exact-version native/manual baseline on multi-domain tasks, including failed gates, unauthorized actions, recovery and context/time cost. Record observed failure and its severity, distinguish missing policy guidance from a mechanical planner gap, and compare a bounded alternative on equivalent fixtures. Require FR-019 dependency disposition, threat/design review, approved ADR, zero unauthorized execution and no mandatory paid service. Any future engine must remain plan-only by default, use explicit externally verified authority and fail closed on unknown prerequisites, cycles, blocked stages or conflicts. No live host behavior or release readiness claimed.
