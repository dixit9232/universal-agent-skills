# Troubleshooting

| Symptom | Action |
|---|---|
| Python module or dependency unavailable | Check interpreter and virtual environment; use the exact lock and reviewed wheelhouse. Do not silently install a different version. |
| E_SCHEMA or E_FRONTMATTER | Check the supported schema version and [skill specification](skill-specification.md). Preserve the draft status and original evidence. |
| E_SOURCE | Compare exact source ID and URL with the central ledger; review changes instead of bypassing validation. |
| E_PATH, E_SYMLINK or E_RESOURCE | Stop; inspect path and ownership within a trusted root. Do not follow links or relax path checks. |
| E_DEPENDENCY or E_CYCLE | Review catalog and mandatory closure; do not promote drafts to make checks pass. |
| Stale registry | Review canonical changes, then explicitly generate and inspect the diff. No write is needed for diagnosis. |
| Host cannot discover skill | Verify installed version, scope, duplicates and official discovery docs; use manual reading if native support is unknown. |
| Behavior fixture has no execution evidence | Leave NOT RUN; follow the independent evaluation protocol. |
| Hash-locked installation fails | Do not remove hash enforcement; verify selected wheel, platform and index provenance. |
| Update/rollback conflicts with existing edits | Stop and preserve all copies; follow manual lifecycle ownership checks. |

See [developer checks](developer-checks.md), [manual lifecycle](phase08-lifecycle.md), [security policy](../SECURITY.md) and [project state](project-state.md). Report sanitized exact-revision evidence; no secrets, private customer data or unapproved external actions.
