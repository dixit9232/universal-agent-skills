---
name: git-safe-workflow
description: "Perform scoped Git inspection, staging, commits, branching, integration and recovery while preserving user work and history. Use for Git operations, conflicts, safe pushes and rollback planning; not for unrelated code explanations, unauthorized history rewrites or destructive cleanup."
---
# Git Safe Workflow

Development draft v0.1.0. No independent acceptance or host evaluation. Advisory instructions do not grant permissions.

## Activate and scope

Use for requested Git operations and recovery. A skill cannot authorize a commit, push, merge or history rewrite. Separate local inspection, local changes and remote effects. Never expose credentials in remote URLs or logs. Respect repository/branch protection and actual user/host permissions.

## Required context

Inspect actual repository root, Git version, current HEAD/branch, staged/unstaged/untracked changes, in-progress merge/rebase/cherry-pick/bisect and worktrees. Identify owned paths and preserve unrelated user edits. For remote operations verify remote identity, target branch, current expected head, permissions and protections; unknown or concurrently changed state means stop affected operation.

## Rules and decision workflow

1. Read current state and relevant diffs (including staged changes). Record baseline HEAD and ownership; do not assume a clean tree. Do not traverse unrelated repositories.
2. Choose smallest reversible operation. For commit, stage only authorized paths/hunks, inspect staged diff and sensitive data indicators; if unrelated pre-staged changes exist, do not commit them. Avoid broad staging or automatic stash/reset. See [operation guide](references/GUIDE.md).
3. Execute only explicitly authorized local action; use installed-version commands, explicit paths and arguments, no unreviewed hooks/scripts or credential disclosure. If protection, hook or policy fails, report blocker; do not bypass it.
4. For integration or conflicts, inspect exact base/ours/theirs and affected behavior, preserve user edits, resolve only owned scope, rerun checks. Stop if ownership/intent unclear. No automatic abort/reset that could discard work.
5. For push, require explicit external authorization and known target. Recheck current remote head; prefer normal fast-forward push or non-forced compare-and-swap API where supported. If head changed or push rejected, fetch/inspect only with authority and report divergence; never force to make it pass.
6. Verify new commit/ref, exact changed paths, status, remote readback if authorized and relevant checks. Record before/after IDs and actual result. See [recovery and evidence](references/VERIFY.md).

## Recovery and examples

Prefer a reviewed revert commit for published changes when authorized; inspect conflict and dependent effects. Reflog may identify local prior refs, not a guaranteed backup; preserve found commits with approved recovery ref before risky work. Restore/index operations can discard changes depending on flags; require explicit scope and verified backup. Do not automatically run reset --hard, clean, forced push, branch deletion, broad restore or destructive checkout. Even force-with-lease rewrites history and is not a default safety measure.

Correct: inspect staged and unstaged changes, stage only owned patch, verify staged diff before authorized commit, check remote head before explicit push. Incorrect: stage everything, overwrite user edits and force-push after rejection. For detached HEAD or in-progress operation, report state and preserve work; choose recovery only with explicit scope.

## Definition of done

Record operation and authority, repo/branch, before/after IDs, owned paths, verification and rollback/remaining risks. No claim of successful remote mutation without remote evidence. Never treat this skill as permission to publish.

Source basis: [sources](references/SOURCES.md). Labeled [evaluation cases](tests/cases.json) contain expected assertions, not executed results.
