# Verification and delivery

- VER-01 MUST derive acceptance from requirements; execute applicable checks when tools exist, record command/environment/artifact/expected/actual/status. PASS only actual evidence; FAIL when observed mismatch; NOT RUN for unavailable checks; N/A with scope rationale.
- VER-02 MUST reproduce a defect where possible, distinguish confirmed root cause from hypothesis, add regression coverage and rerun affected checks. Do not hide failing tests or alter unrelated logic.
- VER-03 SHOULD choose proportionate verification: focused tests for small fix; unit/integration/security/accessibility as applicable for feature; rollback and integrity for stateful migration. Independent review is required for skill acceptance and release; self-review cannot substitute.
- VER-04 MUST report risks, incomplete checks, changed files, material assumptions, recovery and next smallest task; update project state. Do not promise future execution or unsupported compatibility.
- VER-05 SHOULD keep docs accurate, accessible and linked to verified commands. Communicate concise outcomes first, then evidence and limits. Use no fillable prompt placeholders; discover known context, mark unknown rather than invent it.
