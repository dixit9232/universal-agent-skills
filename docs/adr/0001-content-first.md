# ADR 0001 — Content-first local architecture

Date: 2026-12-15 | Status: accepted design direction; implementation pending

## Context
Phase 01 budget and P03 native discovery evidence; graph integrity requires local checks.

## Decision
Canonical portable skill library plus minimal local validation/registry. No server, database, mandatory API or paid dependency.

## Alternatives
Content-only without validator is simpler but cannot enforce graph/schema checks; orchestration increases risk and maintenance.

## Consequences
Manual content remains independent of Node; validator is a contributor tool, not agent runtime.

## Reversal criteria
Revisit only if measured task/maintenance benefit justifies optional modules and security review.

Requirements: FR-001–004, NFR-001, NFR-012.
