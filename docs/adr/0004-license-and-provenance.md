# ADR 0004 — Apache-2.0 intended project license

Date: 2026-12-15 | Status: accepted design direction; implementation pending

## Context
Official https://www.apache.org/licenses/LICENSE-2.0 and SPDX S06 reviewed. User goal is open-source and Phase 01 proposed Apache-2.0.

## Decision
Select Apache-2.0 for original framework contributions as intended license. Phase 04 must install exact authoritative LICENSE text and document copyright/NOTICE and contribution policy. Public repository alone is not a license grant.

## Alternatives
MIT simpler but differs on express patent terms; copyleft changes redistribution terms; no-license conflicts with open-source objective.

## Consequences
License grant/rights and third-party notices still need actual file and provenance checks. No external content imported. Do not label current package licensed until LICENSE exists; third-party skills retain own terms.

## Reversal criteria
Reconsider only with maintainer rights approval and compatibility/legal review; never relicense third-party content without rights.

Requirements: FR-014,NFR-005,FR-016.
