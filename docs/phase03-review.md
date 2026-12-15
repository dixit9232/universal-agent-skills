# Phase 03 design review

Review type: implementer/internal re-review, NOT independent. Baseline 705d1b5cfad45ab2681c3504c75d587f942b0e5d. Independent Antigravity/Codex reviewer is unavailable in this session. Formal G03 remains HOLD; Phase 04 is a candidate under the user's explicit instruction to proceed, not a release gate waiver.

| ID | Severity | Finding | Disposition |
|---|---|---|---|
| DR-01 | High (execution blocker) | Proposed Node 24/pnpm/Ajv cannot be installed or qualified in the offline environment | Superseding ADR 0008, pinned available Python toolchain; contract unchanged |
| DR-02 | High | Schema shape alone cannot verify source IDs, identity, graph, permission truth, safe paths or actual maturity evidence | Phase 04 adds cross-file structural checks, denies unsafe reads; host/rights evidence remains review-controlled |
| DR-03 | High | YAML merge keys, aliases, tags, nesting and duplicate keys require explicit fail-closed parser rules | Safe YAML 1.2 parser, event preflight, bounded inputs and negative fixtures |
| DR-04 | High | Path and symlink checks cannot guarantee safety under concurrent hostile filesystem mutation | Best-effort lstat/open/fstat/root rechecks, regular single-link files; trusted workspace only, no sandbox claim |
| DR-05 | Medium | Planned catalog entries must not become a registry of available skills | Scan only canonical skills/ and keep planned entries separate; educational fixtures excluded |
| DR-06 | Medium | Legacy agent lifecycle and live behavior remain unverified | No host certification; Phase 08/09 evidence gates remain |
| DR-07 | Medium | Package version/format checking and licensing require exact dependencies and evidence | Pinned local versions, explicit format checker, original license text, clearance pending |

Review sources: P06–P08 artifacts and official Agent Skills specification https://agentskills.io/specification; no independent signature. Remaining critical/high implementation risks must be resolved and independently reviewed before release. Do not equate tests of structure with agent behavior.
