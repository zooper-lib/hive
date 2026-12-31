# Migrate pending changes

Run commands from the project root as `python3 <path to hive.py> <command>`. Preserve source meaning and progress. Never decide behavior here.

1. Map **all** pending changes in scope and their baselines. Include targeted living specifications and prerequisite changes, including undeclared dependencies on behavior introduced by another change.
2. Migrate living specifications first, then prerequisite changes before dependents. If a prerequisite is missing or unmigrated, or a dependency can't be preserved or mapped, either leave the change unmigrated and explain why, or record the gap in its `idea.md` under `Open Questions`. Never call a change with an incomplete baseline ready.
3. For an existing same-named change, report it as already represented only with established identity and equivalent content. Otherwise report a collision. Never overwrite or merge.

## Convert each change

Convert source artifacts under `changes/<name>/` as applicable. Include `Findings` and `Open Questions` in each of `idea.md`, `design.md` and `tasks.md`.

| Source | Destination |
| --- | --- |
| Proposal | `idea.md` with `What and why`, `Scope`, `Exclusions` |
| Changes to specifications | Draft Hive operations under `specs/` at each living path. Use requirement and scenario names from the migrated baseline or declared prerequisite. Complete with `assign <name>` |
| Technical decisions | `design.md` under `Decisions`, one `###` per decision with its reason |
| Tasks and progress | `tasks.md` under `Tasks`, as below |
| Dependencies | Declare at the dependent operation. If no operation shows one, add `- <migrated folder name of the change>: <what is needed from it>` under `Depends on` in `idea.md`. Omit empty section |
| Recorded verification | `Evidence:` lines or, without `tasks.md`, `Verification` in `idea.md` |
| Unresolved questions | Responsible artifact's `Open Questions` |

Preserve explicit removals. Never infer removal from an unclear omission. For example, if a replacement silently omits a scenario and intent is unclear, record the question in `idea.md`.

## Progress

Preserve established progress. Check the converted artifact without repeating the activity or seeking new approval. Write `None` under `Open Questions` only if all hold.

- [ ] Source activity demonstrably complete. A completion marker supports this but cannot prove it alone.
- [ ] All relevant information and meaning preserved.
- [ ] Artifact serves its purpose, covers scope and includes every recorded decision.
- [ ] Consistent internally and with other change artifacts and migrated specifications.
- [ ] Every material assumption confirmed or recorded. No invalidated assumption or unresolved question.

Otherwise list missing or uncertain points under `Open Questions` for the responsible activity. Report pre-existing tensions with other project knowledge that the source never raised. They don't reopen completed artifacts.

## Tasks

- Give every task, done or pending, a `Verify:` line with the method established by the source. If unavailable, record the gap under `Open Questions` in `tasks.md`. The plan remains incomplete for `plan`.
- Keep a tick only with recorded source evidence or a check performed during migration. For every completed task add `Evidence:` naming that basis, what was checked, how, what was observed and when.
- If completion isn't reliably established for a ticked task, untick it. Replace evidence with `Reopened: <date>, <why>`.
- Invent neither verification methods nor evidence.

## Verify the change

Compare every requirement, scenario and constraint with the source. Verify unchanged meaning and check for unsupported additions. Note anything unrepresentable. Also require all of these.

- [ ] `validate <name>` passes for every delta against migrated living specifications with declared prerequisites applied.
- [ ] Operations have the same effect as in the source.
- [ ] Dependencies and references keep their targets.

Never report a change with unresolved mapping as verified.
