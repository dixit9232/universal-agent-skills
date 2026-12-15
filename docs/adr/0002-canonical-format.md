# ADR 0002 — Canonical Agent Skills and separate metadata

Date: 2026-12-15 | Status: accepted design direction; implementation pending

## Context
Official https://agentskills.io/specification and https://json-schema.org/draft/2020-12 verified 2026-12-15.

## Decision
Use standard SKILL.md with conservative ASCII naming, separate skill.yaml and JSON Schema 2020-12; canonical root skills/<id>; test/template roots excluded. Reject experimental allowed-tools in project profile.

## Alternatives
Vendor-specific duplicated files and custom frontmatter rejected; JSON-only content loses native discovery.

## Consequences
Native hosts need not parse internal fields; validator must enforce matching IDs, references and schema separately.

## Reversal criteria
Change only if official format evolves or demonstrated interoperability requires explicit adapter; preserve IDs and migration.

Requirements: FR-001,FR-003,FR-014,NFR-010.
