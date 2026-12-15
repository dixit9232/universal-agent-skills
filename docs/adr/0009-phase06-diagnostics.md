# ADR 0009 — Optional explicit-selection diagnostics, no autonomous router

Date: 2026-12-15. Status: internal candidate; independent review pending. ADR 0007 remains authoritative for enhanced automation.

Evidence: Phase 05 has twelve drafts, seven required edges, one conditional edge, zero validated targets, and no host behavioral evidence. Full-library validator has no selected-subset explanation/order. Native discovery is documented; relative performance not measured. P15–P16 require demonstrated need.

Decision: implement only contributor diagnostics: explicitly named project-directory marker presence (no content, scan, version inference or Git execution), and explicit-ID selected-subset preflight using freshly validated canonical registry. No mandatory runtime, no user task ingestion, lexical/embedding scoring, automatic activation, scripts, host hooks, network, dependencies or file writes. These diagnostics do not close FR-018/019. FR-017 extension; typed output contracts and controlled fixtures. Draft-review opt-in cannot grant authority; default validated-only. Unknown or blocked state means empty plan. Manual/native fallback retained.

Rejected: recursive scanner/automatic manifest parser (unmeasured benefit, privacy and filesystem risk), intent router (no baseline), policy enforcement/installer (out of scope). No full project-context or host comparison metrics fabricated. Reconsider only after actual native baseline, independent threat/design review and measured value. Cooperative limits on scope count/depth and metadata calls; not a sandbox against concurrent mutation or OS-level blocking. No execution authorization.
