# Git operation decisions

Use version-matched Git manuals S72–S79 and host protections S80. Commands below are illustrative read-only inspection of an authorized trusted local repository, not an automatic script. Redact sensitive outputs.

~~~sh
git --version
git status --short --branch
git diff --no-ext-diff --no-textconv --stat
git diff --cached --no-ext-diff --no-textconv --stat
git rev-parse HEAD
~~~

Inspect full relevant diffs and untracked inventory separately; abbreviated status is not complete evidence of contents. Avoid custom external diff drivers or untrusted config by using appropriate trusted environment and verified options; don't run arbitrary repository scripts. These diff flags suppress external diff helpers and text conversion, not all Git configuration, filters or filesystem effects; do not inspect an untrusted repository using a privileged environment. Remote URLs can embed credentials; never print them unredacted.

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
