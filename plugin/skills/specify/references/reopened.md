# Reopen affected work

Before completing a revised definition, trace changed or added behavior through design decisions, tasks, implementation, verification and dependent changes.

Apply every matching row to this change and any affected changes below.

| Impact | Action |
| --- | --- |
| New or reopened design or planning decision, or missing coverage such as an unplanned task | In the affected `design.md` or `tasks.md`, record what's missing under `Open Questions`. Replace `None`. It holds up what depends on that file |
| Completed work or verification must be repeated | Untick the task. Replace `Evidence:` with `Reopened: <date>, <what invalidated it>` |
| Same, without `tasks.md` | Replace the affected `Verification` entry in `idea.md` with the same `Reopened:` form. Say what needs correction or verification |
| No demonstrated impact | Preserve decisions, tasks and evidence exactly. Report any unconfirmed risk |

```markdown
- [ ] 3. Refuse a cancellation after the booking has started
  - Verify: `npm test -- booking`
  - Reopened: 2026-12-11, cancellation now allowed until the booking ends (requirement `Booking cancellation`)
```

Rework alone needs no open question. Leave redesign, replanning and rebuilding to `design`, `plan` and `implement`. Tell the user what changed and what remains valid.

## Other pending changes

A valid delta, even for another specification, can rely on invalidated assumptions, decisions, work or evidence.

1. Describe the affected requirements, rules and states in project terms.
2. Run `related <name> --term <word>` with behavior stems, e.g. `delet` finds “delete”, “deleted” and “deletion”. It also searches delta names and reports dependencies and shared targets. Without the script, search `changes/` for the same terms.
3. When available, also run `related <ID>` for requirement references. IDs alone miss unnamed dependencies.
4. Read matches in context. Skip changes with no mention. Tell the user which you examined and which you skipped for lack of matches.

Apply the table only to demonstrated effects. A contradiction is a conflict: handle it as [other-changes.md](other-changes.md) describes, recording it in both changes for the user.
