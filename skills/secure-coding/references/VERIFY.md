# Security verification and specialist review

Use authorized local/synthetic fixtures only. Confirm actor and scope before tests; no secret retrieval, real credentials, third-party scans or destructive changes. Test permitted action, denial, invalid/missing/expired identity, wrong tenant/object, invalid input, safe output/error and unchanged state on rejection as applicable. For session or dependency changes, verify actual supported versions and configuration before running any test.

Record issue ID, affected boundary, evidence locator (redacted), impact/severity and rationale, actual authorized patch or recommendation, exact check/environment/result and remaining risk. Avoid severity inflation or claims of exploitation from a static pattern. If actual secret exposed, recommend revocation/rotation and incident handling; never reproduce secret. For production migration, hold execution until explicit approval and verified rollback; qualified reviewer must approve high-risk acceptance.

Cross-skill example: account-edit feature planning defines owner-only acceptance; secure-coding supplies server authorization invariant, test-design covers synthetic owner/other-user cases, accessibility checks the web form only if in scope. No skill overrides user/host authority. Independent reviewer evaluates exact source, requirements and actual tests; no certification from structural pass.
