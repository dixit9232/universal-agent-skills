# P12 — Code Review domain research

Checked 2026-12-15; domain assurance.review. Scope: Review changes for correctness and risks. No target project or host runtime supplied. Google Engineering Practices and GitHub living review documentation; inspect exact revision, target manifests, project policies and test evidence. No platform or independent reviewer certification.

| ID | Primary source | Version and supported claim | Reuse |
|---|---|---|---|
| S68 | [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for) | Living practice guide; Review design, correctness, complexity, tests, edge cases and specialist areas. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S69 | [The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html) | Living practice guide; Improve code health rather than enforce subjective perfection; resolve disputes with evidence. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S70 | [How to write code review comments](https://google.github.io/eng-practices/review/reviewer/comments.html) | Living practice guide; Explain rationale and distinguish required changes from optional suggestions. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S71 | [Reviewing pull requests quickstart](https://docs.github.com/en/pull-requests/get-started/reviewing-pull-requests-quickstart) | Living documentation; Inspect PR context and changes; commenting, approving and requesting changes are separate actions. | Reference only; independently authored guidance and examples; verify upstream terms before copying |

## Task and decision research

S68–S71 inform evidence-based review, proportionality and constructive comments. These are engineering practices, not universal mandatory rules. Project acceptance and authority govern.

| Area | Review questions | Evidence |
|---|---|---|
| Correctness | Does changed behavior meet contract; edge/failure states? | Path, trigger, expected and observed or logically demonstrated outcome |
| Architecture | Is boundary appropriate and maintainable without speculative complexity? | Changed responsibility, existing convention, actual dependency impact |
| Security/privacy | Trust boundary, authorization, validation, safe logging? | Redacted code location and defensively reasoned impact; specialist if needed |
| Reliability | Concurrency, cancellation, transaction, cleanup, rollback? | Reproducible case or precise invariant and affected state |
| Tests | Do oracles and negative/regression cases cover changes? | Existing results, missing case rationale, exact command if executed |
| UX/performance | Accessible interactions and measured bottlenecks where relevant? | Actual behavior, measurement or explicit unverified risk |
| Supply chain | Manifest/lock changes, license, compatibility and provenance? | Exact diff and source version; no assumption of clearance |

Severity project rubric: critical = credible catastrophic impact or severe security/data loss; high = substantial correctness/security/regression risk that blocks acceptance; medium = material but bounded defect or maintainability issue; low = minor issue; suggestion = optional improvement. Severity is impact-based and evidence-qualified, not an automatic CVSS score. Do not invent line numbers: use precise symbol/diff hunk if line unavailable. Comment on code, not people; explain why and minimal change. Required versus optional clear. Do not block on subjective style that existing formatter/conventions settle.

Example: a changed retry loop writes twice when response is lost. Finding CR-1: high if duplicate irreversible effects credible; cite exact handler and idempotency contract, propose verified guard and regression. If contract unavailable, state risk/hypothesis and needed evidence rather than assert duplicate effects.

## Verification, risks and maintenance

Report reviewed base/head, changed scope and context, findings (ID, severity, location, evidence, trigger, impact, recommendation), actual checks with status, unreviewed areas and verdict. Verdict: changes required for unresolved critical/high or failed mandatory checks; conditional/blocked for missing required evidence; no material findings within scope when appropriate. No unconditional release/security/compatibility claim. Do not submit actual approval or request-changes remotely under this skill.

If reviewing own change, label internal self-review. Independent review requires separate qualified reviewer, exact revision, documented findings and resolution/retest. Security specialist needed for high-risk security acceptance. A new commit invalidates affected evidence until rechecked. Existing automated checks cannot substitute for behavior or independent audit.

Cross-skill example: review a protected profile-edit diff; secure-coding supplies trust-boundary guidance, test-design covers synthetic denial cases, debugging investigates actual failing check if authorized. Review stays read-only, no automatic handoff execution.

## Scope, overlap and version gaps

Activation: Review a diff, pull request, exact change or implementation candidate. Assess correctness, regression risk, design or test evidence before acceptance. Exclusions: New implementation request alone or simple factual explanation. Automatic patching, posting approval, merge or release without separate scope. Unqualified certification or independent-review claims for one's own work. Prerequisites: Exact base/head or supplied diff, requested scope, requirements and relevant project context. Read-only authorized access to relevant files and existing verification evidence; note incomplete diff/context. Qualified independent or specialist reviewer when required; self-review explicitly labeled. Existing engineering, trust/permissions and verification policies apply. No new required or conditional graph edge. Verify actual versions, tool capabilities and applicable source changes before version-sensitive actions. Re-run relevant regression and independent checks after changes; actual host and application evidence NOT RUN. No other skill authored in this domain.
