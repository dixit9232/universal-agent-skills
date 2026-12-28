# Phase 01 — Decision log

Decisions below are planning baselines, not completed architecture ADRs. Revisit provisional choices with Phase 02 evidence and Phase 03 requirements.

| ID | Decision | Rationale | Status / revisit condition |
| --- | --- | --- | --- |
| D001 | Working name Universal Agent Skills; proposed slug `universal-agent-skills` | Consistent with handbook and vendor-neutral scope | Adopted for planning; remote availability not checked |
| D002 | Zero additional mandatory cash expenditure | Maintainer constraint; portable/local-first adoption | Adopted; no spending authorized |
| D003 | Content-first portable library | Lowest complexity and runtime exposure; manual fallback | Adopted; revisit only for evidenced requirement |
| D004 | Twelve MVP candidates, maximum three new skills per batch | Bounded review workload and iterative quality | Adopted planning target; Phase 02 may justify changes |
| D005 | First reference skill `frontend-accessibility` | Clear bounded task, practical web examples, evaluable outcomes | Adopted; verify standards, versions and taxonomy in Phase 02 |
| D006 | v0.1.0 first public target; 0.0.1-dev planning baseline | Separates initial development from evidence-backed release | Adopted target; actual repository version unknown |
| D007 | TypeScript, Node.js LTS, pnpm and JSON Schema for justified local tooling | Typed interfaces and validation hypothesis | Proposed; Phase 03 ADR after research |
| D008 | Apache-2.0 framework license | Proposed permissive approach with explicit terms | Proposed; verify license text and third-party obligations before adoption |
| D009 | Native discovery/manual invocation before custom routing | Avoid duplicate runtime and unsupported host assumptions | Adopted design direction; verify each host |
| D010 | Optional intelligence, workflow engine, installer only on evidence | Prevent overengineering and preserve content-only use | Adopted; require documented need and gates |
| D011 | Independent review and actual verification before skill acceptance | Reduce self-review bias and unsupported claims | Adopted; reviewer/tool access not yet verified |
| D012 | Routine reversible decisions delegated; destructive/external actions separately authorized | Preserve user assets, security and control | Adopted operating boundary |
| D013 | No fabricated versions, remote URLs or test outcomes | Accuracy and reproducibility | Adopted; unknown values discovered at execution, never hand-filled placeholders |

## Open evidence checks for Phase 02

- Current standard requirements, licensing and official sources.
- Actual repository path, remote, installed development tools and host versions, if accessible.
- Free-tier constraints and native host skill discovery/activation documentation.
- Existing ecosystem alternatives and justified differentiators.
- Exact MVP taxonomy and dependency ordering.

## R01 decision — 2026-12-16

D014: owner authorized manual-first qualification without mandatory external native agents. ADR 0012 records exact scope and rationale. D002 zero-cost, D011 independent review, D012 authority and D013 evidence honesty unchanged. No release or native compatibility claims; 483-session native plan preserved as optional integration backlog.

## Installer preview decision — 2026-12-19

D015: owner requested a universal multi-agent installation system. ADR 0013 records a local Python installer preview with adapter metadata, per-file ownership, rollback, dependency closure and explicit draft opt-in. No new runtime, publication, skill promotion or native compatibility claim. Release remains NO-GO.
