# A decision that changes what later work rests on

Read when a change comes back to product definition after it was designed, planned or partly built, and a decision made now changes behavior that this later work rests on, or adds behavior it does not cover.

Follow the decision through the change before the definition is called complete.

1. **Find what rests on the changed behavior:** decisions in `design.md`, tasks in `tasks.md`, work already built, verification evidence that was recorded, and the changes that depend on this one.
2. **Deal with each by what the decision requires of it:**

| The decision means | Do this |
| --- | --- |
| Something has to be decided, or decided again, in `design.md` or `tasks.md`, or that file no longer covers what it has to cover, for example a plan without a task for new behavior | Write an open question into that file that says what is missing, replacing `None` there. It holds up what depends on the file |
| Work that was completed has to be redone, or its verification repeated | Untick the task in `tasks.md` and replace its `Evidence:` line by `Reopened: <date>, <what invalidated it>`. In a change without `tasks.md`, replace the entry under `Verification` in `idea.md` the same way, and say what has to be corrected or verified again |
| Nothing | Nothing. Decisions, tasks and evidence the decision does not touch stay exactly as they are |

```markdown
- [ ] 3. Refuse a cancellation after the booking has started
  - Verify: `npm test -- booking`
  - Reopened: 2026-12-11, cancelling is now possible until the booking ends (requirement `Booking cancellation`)
```

- Where the only consequence is rework or renewed verification, no open question is recorded.
- Do not redesign, replan or rebuild here. That is the work of Hive's `design`, `plan` and `implement` skills.
- Tell the user what is affected and what stays valid.

## Other pending changes

The decision can affect another pending change: one that depends on this change, or one that assumes the behavior that changed, rests a technical decision on it, or holds work or evidence obtained against it. Such a change need not have a delta for the same specification, and a delta that still validates does not show that what it assumes still holds.

The look is proportional. It reads the places where a pending change names what was altered, not every pending change in full:

1. **Say what was altered,** in the words the project uses for it: the requirements whose behavior changed, the states, rules and terms involved.
2. **Find where the pending changes name it:** `related <name> --term <word>` lists those places in every other pending change, together with declared dependencies and deltas for the same specification. It searches for the names in the change's deltas by itself. A change for another specification rarely uses those names, so give it the words of the behavior as well, shortened to what their forms have in common: `delet` finds "delete", "deleted" and "deletion". `related <ID>` lists what refers to a requirement by its ID. References are no complete list of what is affected, so the search for words is made as well. Where the script cannot be run, search `changes/` for the same words.
3. **Read those places,** and what is needed around them to understand them, and decide for each change whether it is affected.
4. **A change that names none of it is not examined.** Tell the user which changes were looked at, and which were not because nothing in them names what was altered.

Apply the table above to each change that is affected. Where it now contradicts this change, that is a conflict, handled as [other-changes.md](other-changes.md) describes. Only what is demonstrably affected is reopened; a possible effect that cannot be confirmed is reported to the user and reopens nothing.
