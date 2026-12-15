# ADR 0005 — Data trust and permission boundary

Date: 2026-12-15 | Status: accepted design direction; implementation pending

## Context
Skill content can contain hostile instructions; native hosts differ.

## Decision
Fail closed on unsafe/unknown paths or malformed data; no scripts, network, privilege escalation or automatic execution in local validation. Strict metadata requests are advisory and never grant host permission. Host/user authorization required for side effects.

## Alternatives
Trusting skill metadata or executing discovery scripts rejected; custom sandbox beyond scope.

## Consequences
No host interception claims. Explicit limits, sanitized diagnostics, real filesystem tests and documented race limitations.

## Reversal criteria
Revisit only with verified enforcement interface, threat model and independent testing.

Requirements: FR-008,NFR-002–005,NFR-014.
