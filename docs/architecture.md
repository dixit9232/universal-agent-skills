# P07 — System architecture

**Status:** Phase 03 architecture baseline; Phase 04 candidate implemented local tools in tools/uas.py using Python per superseding ADR 0008. The proposed TypeScript src/ paths below are historical design, not actual repository paths. Source basis: [standards](../research/standards.md), [SRS](srs.md), [ADR index](adr/README.md).

## Architecture options

| Option | Cost | Portability | Trust/maintenance | Decision |
|---|---|---|---|---|
| Content-only | Minimal | Best manual fallback | Review content; host owns activation | Required baseline |
| Content + local validator/registry | Low, free tools | Portable content unaffected | Bounded parsing/filesystem and pinned deps | Select for v0.1.0 |
| Orchestration runtime | Higher | Host integration varies | Expanded execution/permission risks | Defer FR-018–022 until evidence |

One canonical source; no service/database/MCP requirement. Native host consumes standard files, not internal schema. Optional modules depend on stable contracts and never become prerequisites for manual use.

## Logical layout and dependency direction

```mermaid
flowchart TD
  C["Canonical skills and sources"] --> V["Local validator"]
  K["Approved catalog and taxonomy"] --> V
  S["Schemas and shared policies"] --> V
  V --> R["Deterministic generated registry"]
  C --> H["Native host or manual reader"]
  C --> E["Evaluation harness"]
  R -. future .-> D["Read-only context detector and router"]
  D -. future .-> P["Policy and plan-only workflow"]
  C -. future .-> A["Adapter and installer"]
  A -. approved copy .-> H
  H -. actual evidence .-> E
```

Text equivalent: canonical content/catalog/schema are inputs to validator; validated records produce generated registry. Native/manual users read canonical content; evaluation observes real evidence. Future context/router/planner consume registry/contracts; adapter derives host artifacts from canonical content. Canonical content has no reverse dependency on tools or hosts.

Layers: content/data; contracts (schemas/types/diagnostics); pure domain validation and graph logic; filesystem adapter (trusted root and safe reads/writes); thin local CLI; optional host adapters/evals. No imports from core into optional modules. Pure validation functions accept data, return issues, never perform I/O. Filesystem boundary resolves and opens bounded regular files, rejects escapes, snapshots and rechecks before writing; symlink/race caveats in threat model.

## Proposed repository tree

```text
docs/                      charter, requirements, ADRs, user/contributor docs
research/                  source ledger and domain research
registry/                  taxonomy.yaml, skill-catalog.yaml, generated registry.json
schemas/                   skill.schema.json; later catalog/registry contracts
templates/skill/           complete educational authoring example; never discovered
skills/<stable-id>/        canonical SKILL.md, skill.yaml, references/, tests/
core/policies/             shared guidance, no execution
workflows/                 portable human-readable plans
src/contracts/             types and errors (Phase 04)
src/validation/            pure schema/frontmatter/graph checks (Phase 04)
src/registry/              deterministic generation (Phase 04)
src/fs/                    path boundary and bounded reader (Phase 04)
src/cli/                   validate and generate commands (Phase 04)
tests/fixtures/             isolated valid/invalid examples; not discovery roots
tests/phase03/              design verification only
adapters/                  deferred
```

Catalog records are planning artifacts and may reference absent skill directories; only actual canonical skills enter generated installed/available registry. A release manifest explicitly chooses validated IDs and mandatory closure. Test/template trees excluded from production roots; fixture mode explicit only. Root-scoped portable policy references documented via metadata IDs; any installed package must be usable without escaping its root; mandatory safety instructions embedded succinctly rather than assuming shared repo paths exist.

## Modes and enforcement

| Mode | Selection | Permission/enforcement | Failure fallback |
|---|---|---|---|
| Native | Host's discovery and activation | Host controls tools, permissions, sandbox and precedence; our local checks only validate artifacts | Explicit manual use if host supports it, otherwise read portable content |
| Manual | Human/agent selects one or more from catalog | No interception; instructions advisory; user/host decides actions | Ask for essential evidence or stop unsafe work |
| Enhanced (future) | Local deterministic resolver consumes intent/context | Resolver can refuse a plan; no host interception or execution guarantee | Safe abstention/manual selection; report unknowns |

Validator enforces format, identity, safe reads and graph/registry checks **only when invoked**. Policy text does not sandbox host execution. Never pass untrusted content as system instructions or grant permissions through metadata. Trust boundaries: repository files/source data → parser; local tool → user filesystem; optional adapter → host config; host → tools/network; evaluation → sanitized logs.

## Prompt to selection (native and future)

```mermaid
sequenceDiagram
  actor U as User
  participant H as Host
  participant C as Canonical library
  U->>H: Authorized task
  H->>C: Discover metadata/select by host
  C-->>H: Scoped guidance and needed references
  H->>H: Check actual context and host/user permissions
  H-->>U: Result, checks and limitations
  Note over H,C: Optional future resolver proposes IDs only; unknown/conflict means abstain
```
Text equivalent: user task goes to host, host selects and reads scoped guidance, then executes only within actual authority; optional resolver proposes IDs without control over host.

## Manual installation

```mermaid
sequenceDiagram
  actor U as User
  participant D as Reviewed source
  participant T as Target scope
  U->>D: Verify revision and reviewed skill
  U->>T: Inspect paths and existing files
  T-->>U: Inventory and collision report
  U->>U: Approve scope, back up owned files
  U->>T: Copy approved content
  U->>T: Verify exact files and host discovery if available
```
Text equivalent: verify source, inspect target, back up and authorize, copy, verify. If native path unknown, stop and use manual read. No custom installer in MVP.

## Update and recovery

```mermaid
sequenceDiagram
  actor U as User
  participant O as Owned snapshot
  participant T as Target
  U->>T: Compare current hashes and new revision
  alt collision or unsafe path
    T-->>U: Block and preserve existing files
  else approved update
    U->>O: Create verified backup and manifest
    U->>T: Apply staged changes
    alt validation fails or interrupted
      U->>O: Restore only owned files if unchanged since attempt
      U->>T: Verify restored hashes; report unresolved conflict
    else success
      T-->>U: Record revision and verification
    end
  end
```
Text equivalent: compare, block collision, back up, apply, validate and restore owned files if safe. Future installer implements journal/atomic replacement where supported; MVP documents steps only. Uninstall follows same ownership/hash verification, never removes unknown files.

## Migration and constraints

Phase 04 builds bounded validator, registry and policies; Phase 05 authors skills, measures actual usefulness; Phase 06–07 optional only after baseline/ADR; Phase 08 native/manual compatibility and optional packaging; Phase 09–10 security/release. Contracts in [interface map](interface-map.md) are designs. No package installs, CI, host adapters or production skills in P07.

## Phase 06 disposition (ADR 0009)

FR-018/019 full context/routing remain deferred. Optional contributor-only tools/context_probe.py observes fixed markers without content access; tools/selection_plan.py preflights explicitly chosen skill IDs, not automatic activation. No reverse dependency from canonical content or native hosts. See [diagnostics](phase06-diagnostics.md) and [ADR 0009](adr/0009-phase06-diagnostics.md).

## Local installer preview (ADR 0013)

`tools/installer.py` and `installer/agents.json` add a local Python preview installer for nine agent adapters. It copies only `SKILL.md` and `references/`, records per-file ownership in `.uas/install-state.json`, supports dependency closure, dry-run, conflict checks and rollback, and requires explicit draft opt-in while all skills remain draft. No network, package publishing, host configuration edit or native compatibility claim is added. Release and independent gates remain HOLD.

## R01 — Manual-first qualification (ADR 0012)

Manual reader and explicit composition are the required use path; native host is an optional integration boundary. The maintainer-assisted scenario controller consumes frozen case data outside any subject workspace, records actual outputs and rubric-aware assessments; runnable synthetic target tests execute separately under restricted CI/local permissions. Neither component grants tool authority or constitutes an independent reviewer. Keep tests, rubrics and controller records outside agent-facing projection. Independent review gates and validated lifecycle remain. No new runtime, service, adapter, dependencies or automatic evaluation engine introduced. See [ADR 0012](adr/0012-manual-first-qualification.md) and [qualification protocol](r01-qualification.md).
