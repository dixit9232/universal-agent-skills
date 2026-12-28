# Phase 08 — Host compatibility evidence

Checked 2026-12-15. Baseline `981c37c8bdbd15a0e9473d45df17a6d76ef1654d`. Roadmap P18/P19 and SRS FR-010/011/013/014/021/022 reviewed; exact handbook text not recovered from available files or guessed repository path. No claim of full handbook coverage. See [machine-readable evidence](phase08-hosts.json), [manual lifecycle](phase08-lifecycle.md), [source ledger](../research/sources.yaml).

| Target | Documentation | Installation | Behavior |
|---|---|---|---|
| OpenAI Codex | documented; S155 | NOT RUN | NOT RUN |
| Claude Code | documented; S156 | NOT RUN | NOT RUN |
| Google Antigravity | partial; S157 | NOT RUN | NOT RUN |
| GitHub Copilot CLI | documented; S158 | NOT RUN | NOT RUN |
| Cursor | partial; S159, S164 | NOT RUN | NOT RUN |
| Gemini CLI | legacy; S161, S162 | NOT RUN | NOT RUN |
| Windsurf | unverified; S16 | NOT RUN | NOT RUN |
| Cline | partial; S160, S164 | NOT RUN | NOT RUN |
| Roo Code | legacy; S163 | NOT RUN | NOT RUN |

Codex first: the current official guide describes ancestor repository and personal discovery, duplicate names not merged. Claude Code has separate project and personal locations and scope precedence. Copilot CLI documents multiple aliases. Antigravity official indexed evidence is limited; full page was inaccessible. Cursor historical release evidence and GitHub CLI mappings are not proof of current native paths. Cline documents activation but exact installed native path remains unknown. Gemini CLI individual-account transition on June 18, 2026 and Roo Code May 15, 2026 sunset announcement make these legacy candidates. Windsurf current native support remains unverified; do not conflate it with Devin.

Existing `gh skill` preview offers scoped/pinned installation and updating (S164/S165); its safety/rollback has not been tested. At Phase 08 no evidence justified a bespoke adapter or installer; FR-021/022 remained deferred under ADR 0011. ADR 0013 later adds a local preview installer; native claims and release gates are unchanged. No host runtime commands located in the current Linux execution PATH (codex, claude, antigravity, agy, cursor, copilot, gemini, windsurf, cline, roo, gh); Git and Python 3.13.5 present. This does not inventory the user's device or prove binaries absent elsewhere. No host installation, model API calls, account setup or new dependency. Native H01–H12 NOT RUN; no certified host.

Contributor tests use a disposable filesystem copy of the existing educational fixture and synthetic update/rollback/conflict scenarios. They do not execute or implement a host installer. Structural CI triggered for exact candidate `66b78ebdeca377562a8880d8e72c48884fad4303`: [run 49517974591](https://github.com/dixit9232/universal-agent-skills/actions/runs/49517974591), Ubuntu job 152449576397 completed SUCCESS; raw log confirms 106/106 methods passed in 10.069 s, including all seven Phase 08 methods, 12 canonical skills and zero warnings. Windows job 152449576042 completed SUCCESS; raw log confirms 105 passes, one expected case-insensitive filesystem skip out of 106 methods in 12.087 s, including all seven new methods. macOS job 152449576426 completed SUCCESS; raw log confirms 105 passes, one expected case-insensitive filesystem skip out of 106 methods in 15.573 s, including all seven new methods. All three exact-candidate jobs passed: 316 passes, 2 expected skips, zero failures out of 318 scheduled. The isolated conflict scenarios demonstrate hash mismatch and preservation by withholding the operation, not automated rejection by an installer. All 12 skill drafts, catalog, registry, production tooling, workflows, requirements and dependency graph unchanged. G08 HOLD, prior independent gates, 0/170 live behavioral cases and 0/7 validated dependency relationships remain. No release, publication, deployment or paid service.
