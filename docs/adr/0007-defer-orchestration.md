# ADR 0007 — Defer enhanced routing, orchestration and installer

Date: 2026-12-15 | Status: accepted design direction; implementation pending

## Context
Existing host discovery and install tools in P03; no live benchmark proving need.

## Decision
Defer FR-018–022; design typed extension boundaries only. Plan-only default if later adopted. Use native/manual fallback; optional MCP only if real tool integration requirement.

## Alternatives
Mandatory router, policy execution engine, MCP service and custom installer rejected for MVP.

## Consequences
No automatic universal activation promise. Evaluation must compare native and proposed approaches on labeled tasks.

## Reversal criteria
Require measured gaps, baseline outcome/context/safety metrics, explicit ADR and review before implementing.

Requirements: FR-018–022, NFR-001,NFR-014.
