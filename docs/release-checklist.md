# P23/P24 — Release checklist

Decision: **NO-GO**. Current 0.0.1-dev; target v0.1.0. Phase 10 preparation may proceed without waiving Phase 09. No release candidate archive, tag, registry publication or deployment is authorized. The [Phase 10 snapshot](phase10-release-readiness.json) is historical. The [R01 readiness](r01-release-readiness.json) is the current manual-first maintainer snapshot, not independent certification or permission enforcement. [ADR 0012](adr/0012-manual-first-qualification.md) changes claim scope, not review gates.

| Gate | Requirement | State | Evidence |
|---|---|---|---|
| G03-G08 | Independent architecture, structural, skill and manual lifecycle review; host review if claimed | HOLD | [Record](phase09-audit.md) |
| G09 | Independent security and applicable specialist review; R05 scoped tests only | HOLD | [Record](r05-verification.md) |
| FR-012 | 170 assisted responses; R04 20 scoped synthetic, 6 partial, 9 unavailable follow-ups; actual applicable target and independent acceptance incomplete | HOLD | [Record](r04-verification.md) |
| FR-004 | Mandatory dependency acceptance (0/7) | HOLD | [Record](project-state.md) |
| FR-013 | Manual fallback and compatibility records | HOLD | [Record](r01-qualification.md) |
| Native optional | Native host qualification (0 certified; 0/483 sessions), only required for a claimed integration | NOT RUN | [Record](phase08-compatibility.md) |
| FR-014 | Validated release skill scope (0/12) and reviewed source rights | HOLD | [Record](project-state.md) |
| NFR-005-A | Fresh public advisory queries and hash-enforced observed wheel inventory | SCOPED PASS | [Record](r05-verification.md) |
| NFR-005-B | Independent authenticity, native notices and redistribution clearance | HOLD | [Record](phase09-audit.md) |
| FR-015 | Documentation and clean checkout verification | PENDING | [Record](phase10-verification.md) |
| FR-016 | Mandatory requirement traceability and final independent release decision | HOLD | [Record](phase09-audit.md) |
| PKG | Reviewed nonempty package allowlist, archive and recovery verification | NOT RUN | [Record](phase10-release-plan.md) |
| PUB | Explicit authorization for actual publication | HOLD | [Record](phase10-release-plan.md) |

Before a release decision: reconcile every applicable mandatory requirement and unresolved high/critical finding against the exact revision; require independently reviewed evidence, scope, reviewer and outcome. Missing evidence or zero eligible skills blocks release. A scoped pass does not satisfy an entire requirement. Only a separate approved scope change may alter applicable requirements; no implicit exception from this checklist. Record decision, date, reviewer and exact candidate. See [release plan](phase10-release-plan.md).
