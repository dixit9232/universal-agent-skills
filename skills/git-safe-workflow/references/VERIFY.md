# Git recovery and evidence

Capture baseline root (redacted if personal), branch, HEAD, index/working-tree status, owned paths, in-progress operations, target ref and remote head if authorized. Record actual command/API action and result; do not expose tokens or private file contents. Verify exact commit parent, changed paths and status; compare staged content again immediately before committing, and verify the committed tree rather than assuming the index remained unchanged; remote head readback after push, and CI if requested. A local commit is not proof of push or CI.

On conflict or concurrent change: stop the affected mutation, preserve all unrelated work, identify exact conflict and expected vs actual ref, and report safe next action. For rollback, choose reviewed revert when appropriate for shared history, or recovery ref for local lost commit; verify object and backup first. Reflog cannot recover all untracked/uncommitted data. Never promise recovery without evidence. Don't use destructive commands or bypass hooks/protections to fix failure.

Collaboration: task-planning defines scope, debugging isolates regression, code-review reviews exact diff, test-design verifies behavior, git-safe-workflow governs only authorized version-control actions. No implicit push/merge/release authority. Independent review and actual checks remain separate.
