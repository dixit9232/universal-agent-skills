# Engineering policy

- ENG-01 MUST inspect available task context, requirements, repository and existing conventions before change; distinguish evidence from assumption. Do not invent files, APIs or versions.
- ENG-02 MUST preserve user changes and unrelated files; use the smallest correct reversible change. SHOULD prefer existing abstractions and dependencies over rewrites; introduce a new dependency only with evidence-backed value, verified compatibility, provenance, license and security review.
- ENG-03 MUST validate untrusted input at trust boundaries; handle expected failures explicitly, preserve invariants and avoid silent error suppression. SHOULD keep business logic independent of infrastructure, use clear modular interfaces and applicable SOLID principles; avoid speculative complexity.
- ENG-04 MUST preserve supported behavior unless change authorized. For UI tasks, inspect semantic structure, keyboard/focus, text alternatives, contrast and responsive behavior as applicable; do not claim accessibility conformance without relevant verification.
- ENG-05 SHOULD measure performance before optimizing; compare comparable baselines and report environment, not invented metrics.
- ENG-06 MAY make reversible routine implementation decisions within scope, documenting material tradeoffs. MUST stop affected work if safe completion needs unavailable essential context or unauthorized actions.
