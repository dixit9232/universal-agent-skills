# ADR 0011 — Native/manual compatibility; defer adapters and installer

Date: 2026-12-15. Status: internal decision candidate; independent acceptance pending.

FR-010/011/013/014 require documented evidence, provenance and reversible manual lifecycle. FR-021/022 are optional future features. Native discovery is documented for several target hosts, and GitHub CLI offers existing preview tooling. No actual host installation or behavior baseline has established an adapter/installer gap. Legacy targets require current availability evidence.

Decision: maintain one canonical Markdown package per ID; use native documented project paths only after verifying version, scope, ownership and approval. Keep a manual fallback and explicit evidence matrix. Add contributor-only isolated filesystem regression scenarios, not a production installer. Do not create host-specific duplicate packages, global configurations, symlinks, hooks, automated installation, or release artifacts. Do not distribute unvalidated drafts as accepted skills.

Reconsider only after a measured native/manual or existing-tool shortfall, dependency/rights clearance, approved threat analysis, independent ADR review and actual collision/interruption/recovery fixtures. Any future packaging must preserve canonical identity; any installer must be opt-in, dry-run-first, path-bounded and preserve unowned edits. Current manual steps are not a sandbox or transactional guarantee. No gate waiver.
