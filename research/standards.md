# P03 — Standards and interoperability research

Checked 2026-12-15. Source ledger: [sources.yaml](sources.yaml). Evidence is documentation-level, not runtime certification. Living documents are snapshots; pin upstream commits/releases before implementing version-sensitive adapters.

## Standards decisions

| Source | What is established | Framework decision | Boundary |
|---|---|---|---|
| S01 Agent Skills | Each skill is a folder containing SKILL.md with YAML frontmatter and Markdown instructions. Required fields are name and description. Name matches folder, uses lowercase alphanumeric/hyphen, 1–64 chars, no leading/trailing or consecutive hyphens. Description 1–1024 chars. | Adopt canonical format; verify with upstream reference validator and project fixtures. | Metadata discovery and actual activation depend on host. |
| S01 optional fields/resources | license, compatibility, string-map metadata and experimental allowed-tools are optional; scripts, references, assets and other files may be present. | Keep structured dependency/risk/source fields in separate skill.yaml; avoid allowed-tools by default. | Metadata does not grant authorization; scripts are untrusted. |
| S01 progressive disclosure | Recommended short instruction body (<5,000 tokens and under 500 lines) and focused relative references. | Prefer <=250 lines / <=3,000 tokens as proposed internal budget, not standard requirement. Keep references one level deep. | Token counts model-dependent; enforce size budget separately. |
| S02 AGENTS.md | Project instructions complement README. | Root guidance describes contributor workflow and tests; not a registry or authorization mechanism. | Verify nesting/precedence per host. |
| S03 MCP | Dated protocol revision 2026-07-28 defines external integration protocol. | Optional only; no server or paid API in core. | Tool calls require host trust, permission and security controls. |
| S04 JSON Schema | Draft 2020-12 provides explicit dialect and validation. | Use for separate metadata/catalog/workflow schemas. | Cross-file uniqueness, cycles and filesystem safety require additional checks. |
| S05 SemVer | Version changes relate to defined public API; major/minor/patch describe incompatible changes, features and compatible fixes. | Declare stable skill IDs and contracts; v0.1.0 initial pre-1.0 release; schema version independent of package version. | No guarantees implied before versioned contract exists. |
| S06 SPDX | Standard license identifiers, including Apache-2.0. | Record SPDX expressions and source provenance; proposed Apache-2.0 for original framework only. | License identifier does not grant rights or resolve dependencies. |
| S07/S08 | SWEBOK 4 and SFIA 9 are complementary software/digital competency references. | Use to cross-check independently authored taxonomy; do not replicate copyrighted descriptors. | Coverage is a project design, not accredited equivalence. |

## Required versus proposed

Required by selected external format: valid SKILL.md metadata and name/directory relationship. Optional external conventions: resources and optional metadata. Project-specific proposed rules: canonical skill.yaml, stable catalog IDs, typed risk/dependencies/conflicts, source records, maturity, evaluation fixtures and release gate. Do not put arbitrary structured fields into standard frontmatter or assert any host enforces custom metadata.

## Architecture alternatives

1. Native discovery plus portable skills: preferred for v0.1.0. No framework runtime required.
2. Minimal local validation: justified by graph/schema/path integrity not covered by frontmatter alone; use upstream validator when compatible. Phase 03 chooses implementation and pins dependencies.
3. Installer: existing gh skill install and Vercel skills cover common installation flows (S21/S23). Document safe native/manual paths first; add custom tooling only for measurable gaps.
4. Router/context engine: defer until labeled multi-skill tests show native discovery limitations; compare precision, recall, latency, context use and failure behavior. Advisory route is not execution.
5. Workflow engine/MCP: defer until explicit requirements; plan-only default. Never grant privileges from a skill.

## Security baseline to carry into P06/P07

Reject path traversal, symlink escape, duplicate/ambiguous IDs, YAML duplicate keys and cyclic mandatory dependencies; limit parsing depth/size; no executable discovery, no automatic external transmissions, no secrets in metadata or test fixtures. Require explicit user authorization for destructive/external actions. Document host limitations and keep local rollback. These are proposed requirements, not implemented controls.

## Cost and licensing

S24 documents free standard hosted runners on public repositories and self-hosted runners. Use local checks as primary fallback; avoid large runners, paid storage/services and mandatory model use. No free host inference; GitHub Copilot cloud agent is documented as paid-plan only (S13). Verify actual plan/quota before running any paid feature. No third-party skill copied; licenses and exact dependency revisions must be checked before import/distribution. Framework Apache-2.0 remains a proposal pending Phase 03.

## P03 gate

PASS for scoped documentary research: six named standards researched; source ledger, host/alternative matrix and unresolved evidence recorded. No execution, package install, compatibility certification, third-party license clearance or independent review. Runtime and licensing gaps are carried forward, not silently accepted as verified.
