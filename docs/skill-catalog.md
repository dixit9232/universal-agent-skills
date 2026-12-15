# P05 — Master skill catalog

Canonical machine-readable planning registry: registry/skill-catalog.yaml. 74 candidate records across 54 child domains. 62 planned, all twelve MVP drafts (frontend-accessibility, task-planning, test-design, secure-coding, debugging, code-review, git-safe-workflow, frontend-engineering, api-design, database-design, backend-engineering, flutter-engineering); zero reviewed or validated. Initial target: v0.1.0, twelve candidates, author at most three per batch.

## Ranking method

Prioritize first reference skill and foundational reusable tasks, then practical full-stack/mobile coverage. Ordinal ranking reflects expected value, frequency, portability, dependency readiness and manageable evidence/review effort; riskier skills require review rather than inflated numerical confidence. No measured usage data yet. Frontend-accessibility is deliberately authored first in P13 even though task-planning is cross-cutting. Candidate IDs are baseline planning decisions; changes need rationale and migration after release.

| Rank | Skill ID | Scope | Mandatory dependencies |
|---|---|---|---|
| 1 | task-planning | Plan a bounded implementation | None |
| 2 | frontend-accessibility | Audit and improve web accessibility | None |
| 3 | code-review | Review changes for correctness and risks | None |
| 4 | debugging | Reproduce and diagnose a defect | None |
| 5 | test-design | Design tests for expected and adverse behavior | None |
| 6 | secure-coding | Identify and prevent common application security defects | None |
| 7 | git-safe-workflow | Perform safe Git operations with provenance | None |
| 8 | frontend-engineering | Implement maintainable browser UI | test-design |
| 9 | api-design | Design or change API contracts | secure-coding, test-design |
| 10 | backend-engineering | Implement backend business logic and boundaries | api-design, test-design |
| 11 | database-design | Design relational or document schema safely | test-design |
| 12 | flutter-engineering | Implement maintainable Flutter and Dart features | test-design |

## Authoring sequence (dependency-aware)

Reference: frontend-accessibility alone; research frontend and accessibility standards first. Batch A: task-planning, test-design, secure-coding. Batch B: debugging, code-review, git-safe-workflow. Batch C: frontend-engineering, api-design, database-design. Batch D: backend-engineering, flutter-engineering. Use P12 for each domain before authoring, P13/P14 and P22/P21 for validation. Any failed gate blocks promotion; reorder only for verified dependency or source constraints.

## Ambiguous requests

- “Fix login” → debugging first if broken; secure-coding if auth boundary involved; frontend-engineering or backend-engineering only when evidence localizes the change.
- “Improve page accessibility” → frontend-accessibility for web UI; accessibility-audit for broader multi-platform scope.
- “Add checkout” → task-planning and full-stack feature coordination; include API/UI/database skills only when actual scope requires them; security conditional on payment/auth boundary.
- “Review this diff” → code-review; do not auto-apply a fix without requested implementation.
- “What is Flutter?” → informational response, no engineering skill required.

## Future candidates by domain

- engineering.fundamentals: task-planning (MVP), code-quality
- engineering.languages: language-selection, language-migration
- engineering.architecture: architecture-design, distributed-design
- engineering.legacy: legacy-modernization
- engineering.developer-experience: developer-onboarding, monorepo-management
- applications.frontend: frontend-accessibility (MVP), frontend-engineering (MVP), web-performance
- applications.backend: backend-engineering (MVP), background-jobs
- applications.api: api-design (MVP), api-integration
- applications.fullstack: fullstack-feature
- applications.mobile: flutter-engineering (MVP), native-mobile, mobile-offline
- applications.desktop: desktop-engineering
- applications.game: gameplay-engineering, game-performance
- applications.embedded: embedded-firmware, iot-integration
- applications.realtime: realtime-design
- applications.scientific: numerical-computing
- experience.ux: ux-flow-review, interaction-design
- experience.visual-design: visual-design-review
- experience.design-systems: design-system
- experience.accessibility: accessibility-audit, document-accessibility
- experience.seo: technical-seo
- experience.localization: internationalization
- data.databases: database-design (MVP), database-performance
- data.data-engineering: data-pipeline
- data.analytics: analytics-metrics
- data.ai-ml: ml-evaluation, ml-pipeline
- data.agents: agent-design, llm-evaluation
- data.mlops: model-operations
- operations.devops: ci-pipeline
- operations.cloud: cloud-architecture
- operations.networking: network-troubleshooting
- operations.infrastructure: infrastructure-as-code
- operations.platform: platform-design
- operations.sre: reliability-design, incident-response
- operations.observability: observability-design
- operations.systems: system-administration
- operations.continuity: disaster-recovery
- operations.finops: cloud-cost-review
- operations.sustainability: resource-efficiency
- assurance.security: secure-coding (MVP), security-threat-model
- assurance.devsecops: supply-chain-review
- assurance.privacy: privacy-review
- assurance.testing: test-design (MVP), test-automation
- assurance.debugging: debugging (MVP)
- assurance.review: code-review (MVP)
- assurance.performance: performance-profiling
- assurance.version-control: git-safe-workflow (MVP)
- assurance.governance: compliance-mapping
- assurance.licensing: license-review
- assurance.itsm: change-management
- delivery.product: product-requirements
- delivery.project: delivery-planning
- delivery.documentation: technical-documentation
- delivery.enterprise: enterprise-integration
- delivery.go-to-market: open-source-launch

## Validation performed

PASS: unique taxonomy IDs and skill IDs; valid parent/domain references; Agent Skills-compatible candidate names; all declared dependencies exist; mandatory graph acyclic; MVP exactly 12 and mandatory dependency closure contained in MVP. These are in-session JavaScript assertions on generated planning records, not schema/runtime/behavioral tests. No hard conflicts known; conflicts require P12 review. P08 will formalize schema and P11 durable validator. Domain sources and versions remain unverified until research.
