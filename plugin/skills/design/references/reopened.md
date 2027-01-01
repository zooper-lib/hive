# Reopen work affected by a design decision

Trace the changed decision or technical delta through the plan, built work, recorded verification and pending changes that depend on this one. Preserve everything that still holds.

## Find dependent changes

Run `related <name>` from the project root using Hive's script. Inspect declared dependencies even if this change has no tasks yet. If the script is unavailable, inspect `Depends on` entries and operation dependencies in `changes/` directly.

Read the affected decisions and evidence. A dependency alone proves no invalidation. Tell the user which changes depend on this one and what is affected.

## Update affected files

Apply every matching row to this change and affected dependents. Replace `None` when recording a question.

| Consequence | Action |
| --- | --- |
| A technical decision or technical delta that depends on it must be revisited | Record the question and the changed premise under `Open Questions` in the `design.md` of the change it belongs to |
| The plan no longer covers the change | Record the gap under `Open Questions` in `tasks.md` |
| Completed work or verification must be repeated | Untick the affected task. Replace its `Evidence:` line with `Reopened: <date>, <what invalidated it>` |
| Same, without `tasks.md` | Replace the affected entry under `Verification` in `idea.md` with the same `Reopened:` form. Say what needs repeating |

```markdown
- [ ] 3. Verify delivery of cancellation notices
  - Verify: Check delivery after a temporary mail outage.
  - Reopened: 2026-12-30, notices now go through the queue
```

A changed technical requirement reaches further than its own text: follow the scenarios and the binding references that lead to it, in both kinds. A change of wording that keeps every obligation reopens nothing.

Rework alone needs no new decision. Report uncertain impact without invalidating unrelated evidence. Leave planning and rebuilding to their respective activities.
