# ADR 0003 — Minimal TypeScript validation toolchain

Date: 2026-12-15 | Status: accepted design direction; implementation pending

## Context
P03 proposed typed local tooling; official https://nodejs.org/en/about/previous-releases lists Node 24 and 26 as LTS as checked 2026-12-15. https://pnpm.io/installation describes pnpm 12; https://ajv.js.org/json-schema.html supports Draft 2020-12 and https://eemeli.org/yaml/ documents YAML 1.2.

## Decision
Choose Node.js 24 LTS as conservative initial toolchain baseline, TypeScript, pnpm 12 subject to package compatibility, Ajv 2020-12 validator and yaml parser candidate. Pin exact compatible versions/lockfile at Phase 04, use safe parser options and local node:test where suitable; no mandatory Python for released content.

## Alternatives
Python alternative is viable but changes proposed stack; hand-written schema validator increases correctness burden; npm alternative if pnpm incompatibility.

## Consequences
No exact package patch selected or installed yet. Verify actual Node/pnpm versions, license, transitive deps, security and supported platforms before bootstrap. No unsafe remote shell installation or disabled checks.

## Reversal criteria
If packages unsupported, vulnerable or incompatible with required platforms, record ADR and select minimal verified alternative; retain schema contract.

Requirements: FR-003,FR-017,NFR-003,NFR-005,NFR-013.
