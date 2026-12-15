# Review evidence contract

Report reviewed base/head, changed scope and context, findings (ID, severity, location, evidence, trigger, impact, recommendation), actual checks with status, unreviewed areas and verdict. Verdict: changes required for unresolved critical/high or failed mandatory checks; conditional/blocked for missing required evidence; no material findings within scope when appropriate. No unconditional release/security/compatibility claim. Do not submit actual approval or request-changes remotely under this skill.

If reviewing own change, label internal self-review. Independent review requires separate qualified reviewer, exact revision, documented findings and resolution/retest. Security specialist needed for high-risk security acceptance. A new commit invalidates affected evidence until rechecked. Existing automated checks cannot substitute for behavior or independent audit.

Cross-skill example: review a protected profile-edit diff; secure-coding supplies trust-boundary guidance, test-design covers synthetic denial cases, debugging investigates actual failing check if authorized. Review stays read-only, no automatic handoff execution.

Local check execution must not modify the reviewed workspace. If a runner generates files, changes state or needs external services, use a separately authorized isolated execution scope or record NOT RUN.
