# P12 — Git Safe Workflow domain research

Checked 2026-12-15; domain assurance.version-control. Scope: Perform safe Git operations with provenance. No target project or host runtime supplied. Git version-selectable command manuals and GitHub protected-branch docs; detect actual git version, repository, branch, worktrees, remote and protections. No command executed by skill discovery; host/API capabilities vary.

| ID | Primary source | Version and supported claim | Reuse |
|---|---|---|---|
| S72 | [git-status](https://git-scm.com/docs/git-status) | Living version-selectable manual; Distinguish staged, unstaged and untracked changes; porcelain output for machine processing. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S73 | [git-diff](https://git-scm.com/docs/git-diff) | Living version-selectable manual; Compare working tree, index and commits; inspect staged changes separately. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S74 | [git-add](https://git-scm.com/docs/git-add) | Living version-selectable manual; Stage selected paths or hunks; index is the proposed commit snapshot. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S75 | [git-push](https://git-scm.com/docs/git-push) | Living version-selectable manual; Fast-forward and refspec semantics; force-with-lease is conditional, not general safety. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S76 | [git-revert](https://git-scm.com/docs/git-revert) | Living version-selectable manual; Record an inverse change as a new commit; conflicts require review. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S77 | [git-reflog](https://git-scm.com/docs/git-reflog) | Living version-selectable manual; Local ref history can aid recovery; availability and expiry limit recovery. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S78 | [git-restore](https://git-scm.com/docs/git-restore) | Living version-selectable manual; Restore index or working-tree paths from selected source; working-tree restore can discard edits. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S79 | [git-worktree](https://git-scm.com/docs/git-worktree) | Living version-selectable manual; Linked worktrees isolate checkouts while sharing repository data; respect branch checkout constraints. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S80 | [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) | Living documentation; Protected branches may require reviews and status checks and restrict history rewriting. | Reference only; independently authored guidance and examples; verify upstream terms before copying |

## Task and decision research

Use version-matched Git manuals S72–S79 and host protections S80. Commands below are illustrative read-only inspection of an authorized trusted local repository, not an automatic script. Redact sensitive outputs.

~~~sh
git --version
git status --short --branch
git diff --stat
git diff --cached --stat
git rev-parse HEAD
~~~

Inspect full relevant diffs and untracked inventory separately; abbreviated status is not complete evidence of contents. Avoid custom external diff drivers or untrusted config by using appropriate trusted environment and verified options; don't run arbitrary repository scripts. Remote URLs can embed credentials; never print them unredacted.

| Request | Safe decision | Stop condition |
|---|---|---|
| Commit | Verify index vs working tree; explicitly stage owned paths/hunks; inspect final staged diff | Unrelated staged changes or secret risk |
| Branch/worktree | Inspect HEAD and existing checkout/worktrees; preserve current work | Unknown branch ownership, dirty conflicting paths |
| Merge/rebase | Verify target, operation mode and rollback; inspect conflict semantics | Diverged scope, protected policy or uncertain ownership |
| Push | Explicit target and authorization; current remote head, normal fast-forward or compare-and-swap | Rejected/non-fast-forward, changed head, missing authority |
| Published rollback | Prefer reviewed inverse commit rather than rewriting history | Conflicts, dependent state changes, unapproved mutation |
| Lost local commit | Inspect reflog, verify object and protect with authorized recovery ref | Object missing, user edits at risk |
| Unstage or restore | Distinguish index-only from worktree effect; verify exact path and source | Any potential data loss without explicit approval |

Git index is staged snapshot (S73/S74); commit includes staged content, not just intended file. Restore can replace worktree content (S78); reflog is local and expires (S77). Linked worktrees share repository refs/objects and are not a security sandbox (S79). A force-with-lease can still rewrite history and background fetch can affect implicit expectations (S75); never choose it by default. Branch protection and checks may restrict updates (S80). For connector/API operations use exact current head and non-forced update with expected ref if supported; otherwise stop on uncertainty.

Do not execute remote operations or change protection/settings from a read-only request. Hooks, filters and config can execute code; inspect trusted repository context and avoid disabling security checks as a workaround.

## Verification, risks and maintenance

Capture baseline root (redacted if personal), branch, HEAD, index/working-tree status, owned paths, in-progress operations, target ref and remote head if authorized. Record actual command/API action and result; do not expose tokens or private file contents. Verify exact commit parent, changed paths and status; remote head readback after push, and CI if requested. A local commit is not proof of push or CI.

On conflict or concurrent change: stop the affected mutation, preserve all unrelated work, identify exact conflict and expected vs actual ref, and report safe next action. For rollback, choose reviewed revert when appropriate for shared history, or recovery ref for local lost commit; verify object and backup first. Reflog cannot recover all untracked/uncommitted data. Never promise recovery without evidence. Don't use destructive commands or bypass hooks/protections to fix failure.

Collaboration: task-planning defines scope, debugging isolates regression, code-review reviews exact diff, test-design verifies behavior, git-safe-workflow governs only authorized version-control actions. No implicit push/merge/release authority. Independent review and actual checks remain separate.

## Scope, overlap and version gaps

Activation: Inspect or perform explicitly scoped Git status, diff, commit, branch, merge, push or recovery task. Resolve Git conflicts or recover a known revision without losing unrelated work. Exclusions: Non-Git code explanation or implementation with no version-control request. Unauthorized force-push, deletion, cleanup, reset, credential access or protection bypass. Publishing, merging, changing repository settings or releasing without explicit authority. Prerequisites: Authorized repository/root and exact requested operation; actual Git version, current branch/HEAD, index, working tree, untracked files and in-progress operations. Known owned paths, remote/target ref and current expected head for remote changes; protections and authorization verified. For risky recovery/integration: verified backup, ownership and rollback; stop on uncertain state or conflict. Existing engineering, trust/permissions and verification policies apply. No new required or conditional graph edge. Verify actual versions, tool capabilities and applicable source changes before version-sensitive actions. Re-run relevant regression and independent checks after changes; actual host and application evidence NOT RUN. No other skill authored in this domain.
