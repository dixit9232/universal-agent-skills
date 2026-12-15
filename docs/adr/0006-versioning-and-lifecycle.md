# ADR 0006 — Versioned stable contracts and reversible lifecycle

Date: 2026-12-15 | Status: accepted design direction; implementation pending

## Context
Stable IDs and SemVer/metadata migration; native paths vary.

## Decision
Keep schema version independent of skill version and framework release. Planned/draft/reviewed/validated/deprecated states with evidence; deprecated replacement optional but reason required. No automatic destructive migration; document manual install/update/uninstall and rollback.

## Alternatives
Implicit migration or copying vendor-specific variants rejected.

## Consequences
Release manifest selects only validated scope; unknown schema rejected; old snapshots retained with matching validator.

## Reversal criteria
Breaking changes require version/migration ADR and tests; no silent user file changes.

Requirements: FR-011,FR-014,NFR-010.
