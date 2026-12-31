# What becomes of a finding about an obstacle once the task is done

## What and why

When a task cannot be completed, `implement` records what is in the way. Where that record stands, and what it has to say, was this idea until 2026-12-26. The owner then decided it, and took it up with the idea `reopened-task-lifecycle` as one change, closed on 2026-12-28. What was decided is in [Check that does not succeed or cannot show the result](../../specs/product/skills/implement.md#scenario-check-that-does-not-succeed-or-cannot-show-the-result-scn-d3mwtjbrfa3m). What was found on the way is in the folder of the change, which can be read at commit `cad69c9`.

What stays here is one observation the owner left open on purpose on 2026-12-26: nothing says what becomes of an entry under `Findings` that names an obstacle, once the obstacle is gone and the task is done. The entry then still says that something is in the way. No rule is added for it, because no run and no use of Hive on itself shows that it misled anybody.

## What bears on it

- A record under the task itself gives way when the task is done and gets its evidence. Only an entry under `Findings` stays until the closing of the change.
- `improve` moves a finding that shows outstanding work to the task or to an open question before it removes it, and rewrites a finding of which only part is still needed.
- `close` puts the findings to the user, and says that this choice settles nothing about outstanding work a finding shows.

## Open Questions

- Is a rule needed for an entry under `Findings` that names an obstacle which is gone, and if so, who rewrites or removes it?
