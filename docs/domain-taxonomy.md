# P04 — Domain taxonomy

Original project taxonomy cross-checked at a high level against SWEBOK 4 and SFIA 9 (S07/S08 in research/sources.yaml). It is not a reproduction, official equivalence or assertion of complete professional coverage. See registry/taxonomy.yaml for stable hierarchical IDs and representative tasks. All 54 child domains are planned; none is validated.

## Lifecycle and artifact boundaries

Map each domain across discovery, planning, design, implementation, verification, release, operation, maintenance and retirement as applicable. Not every skill applies to every stage; specify actual activation in P12/P13. Skill = bounded procedure; reference = supporting facts/examples; policy = shared constraints; workflow = ordered coordination; adapter = host-specific packaging. Technology variants require materially different guidance. A language or framework name alone is not a skill.

## Software engineering

Maintainable software design and delivery.

| Domain ID | Scope | Review expertise |
|---|---|---|
| engineering.fundamentals | Task decomposition and maintainable implementation | Software engineer |
| engineering.languages | Language-specific correctness, runtime and idioms | Language specialist |
| engineering.architecture | Component boundaries, ADRs and trade-offs | Software architect |
| engineering.legacy | Incremental migrations and deprecation | Modernization engineer |
| engineering.developer-experience | Local tooling and onboarding | Developer tooling engineer |

## Application development

User-facing and service applications.

| Domain ID | Scope | Review expertise |
|---|---|---|
| applications.frontend | Browser UI, state and rendering | Frontend engineer |
| applications.backend | Business rules, services and persistence boundaries | Backend engineer |
| applications.api | Interfaces, validation and evolution | API engineer |
| applications.fullstack | Coordinate end-to-end feature slices | Full-stack engineer |
| applications.mobile | Native and cross-platform application delivery | Mobile engineer |
| applications.desktop | Desktop UI, native filesystem and packaging | Desktop engineer |
| applications.game | Gameplay, rendering and game systems | Game engineer |
| applications.embedded | Device constraints, firmware and telemetry | Embedded engineer |
| applications.realtime | Timing, concurrency and deadline constraints | Real-time systems specialist |
| applications.scientific | Numerical correctness and reproducibility | Scientific computing specialist |

## Experience and content

Usability, design, content and discoverability.

| Domain ID | Scope | Review expertise |
|---|---|---|
| experience.ux | Interaction design and usability | UX designer |
| experience.visual-design | Composition, typography and visual communication | Visual designer |
| experience.design-systems | Tokens, components and consistency | Design systems specialist |
| experience.accessibility | Inclusive cross-platform product experience | Accessibility specialist |
| experience.seo | Search discoverability and technical SEO | SEO specialist |
| experience.localization | Internationalization, formats and translation readiness | Localization specialist |

## Data and AI

Data systems, analysis and machine intelligence.

| Domain ID | Scope | Review expertise |
|---|---|---|
| data.databases | Schema design, constraints and transactional correctness | Database engineer |
| data.data-engineering | Pipelines, quality and lineage | Data engineer |
| data.analytics | Metric definitions and reliable interpretation | Analytics engineer |
| data.ai-ml | Model design, data quality and evaluation | ML engineer |
| data.agents | Prompt systems, tools, retrieval and agent evaluations | AI engineer |
| data.mlops | Deployment, monitoring and model lifecycle | MLOps engineer |

## Infrastructure and operations

Delivery, resilience and system operation.

| Domain ID | Scope | Review expertise |
|---|---|---|
| operations.devops | Repeatable builds and deployment pipelines | DevOps engineer |
| operations.cloud | Cloud architecture and resource configuration | Cloud engineer |
| operations.networking | Connectivity, DNS and transport reliability | Network engineer |
| operations.infrastructure | Repeatable provisioning and state safety | Infrastructure engineer |
| operations.platform | Internal developer platforms and self-service | Platform engineer |
| operations.sre | Reliability targets, incidents and recovery | SRE |
| operations.observability | Logs, metrics, traces and alerting | Observability engineer |
| operations.systems | Operating system and service maintenance | Systems administrator |
| operations.continuity | Backup recovery and resilience planning | Continuity specialist |
| operations.finops | Cost attribution and resource efficiency | FinOps specialist |
| operations.sustainability | Resource and energy efficiency | Efficiency specialist |

## Security, verification and governance

Cross-cutting quality and trust.

| Domain ID | Scope | Review expertise |
|---|---|---|
| assurance.security | Authorized defensive engineering | Security engineer |
| assurance.devsecops | Build integrity and dependency risk | Supply-chain security engineer |
| assurance.privacy | Data minimization, retention and access | Privacy specialist |
| assurance.testing | Verification strategy and regressions | QA engineer |
| assurance.debugging | Root cause and smallest verified fix | Software engineer |
| assurance.review | Independent correctness review | Senior reviewer |
| assurance.performance | Measurement and bottleneck isolation | Performance engineer |
| assurance.version-control | Safe Git workflow and history | Software engineer |
| assurance.governance | Controls, policies and audit evidence | Governance specialist |
| assurance.licensing | Provenance and dependency obligations | License specialist |
| assurance.itsm | Service requests, change and problem management | ITSM specialist |

## Product, enterprise and communication

Planning, stakeholder outcomes and knowledge transfer.

| Domain ID | Scope | Review expertise |
|---|---|---|
| delivery.product | Problem definition and acceptance | Product manager |
| delivery.project | Dependency and delivery planning | Project manager |
| delivery.documentation | Accurate documentation and handoff | Technical writer |
| delivery.enterprise | Business integrations and enterprise architecture | Enterprise engineer |
| delivery.go-to-market | Evidence-based launch and community support | Developer advocate |

## Coverage and overlap

Frontend-accessibility handles web-specific fixes; cross-platform accessibility handles broader audit scope. Fullstack-feature composes domain skills rather than duplicating API/UI/database procedures. Security, privacy, testing, review and performance activate only when relevant. Enterprise/compliance/security guidance requires qualified domain review for high-risk contexts. Preserve IDs; add child domains rather than renaming existing ones without migration.
