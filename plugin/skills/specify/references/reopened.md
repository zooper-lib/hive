# A decision that changes what later work rests on

Read when a change comes back to product definition after it was designed, planned or partly built, and a decision made now changes behavior that this later work rests on.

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
- For other pending changes that the decision may affect, also ones for another capability, use the method in "When an artifact changes after work was built on it" of [artifacts.md](../../../docs/artifacts.md).
