# Other pending changes: overlap, conflict, dependency

Read when the look or the walk shows that another pending change touches the same behavior.

A pending change is not established behavior. Its delta says what the software may do one day. Never build on it, and never copy behavior from it, unless a dependency on it is declared.

## What the relation is

Read the other change's deltas and its `Depends on` section, and the places `related` listed.

| It is | How you know | What you do |
| --- | --- | --- |
| An overlap | Both changes have a delta for the same specification, or name the same behavior, and what they say is compatible | Nothing is written down. Keep it in mind while defining |
| A conflict | What the two changes say cannot both hold. They can concern different specifications: one change lets only the person who booked cancel a booking, another lets an administrator cancel any booking | Record it as an open question in the `idea.md` of both changes, replacing `None` there if need be. The user resolves it. Never let one change silently overrule the other |
| A dependency | What is agreed for this change cannot hold without the other change's behavior | Declare it, see below |

## Dependencies

```markdown
## Depends on

- add-recurring-bookings: cancelling one date of a series needs the series it introduces
```

Each entry names the other change by its folder name and gives the behavior this change builds on. Before declaring one, be clear what it rests on:

- **It follows from what is agreed.** Without the other change's behavior, what the user agreed for this change cannot exist: without recurring bookings there is no series to cancel a date of. Record the dependency without asking, and tell the user the reason and what it means: this change can be defined and designed now, is built only after the other is built and verified, and is closed only after the other is closed.
- **It would be a new decision.** This change could also be defined against the living specifications as they are, and building on the other change would make a material difference to its behavior, its scope, or when it can be built. That is the user's decision. Until it is made it is an open question, and neither `idea.md` nor a delta takes anything over from the other change.
- **You cannot tell which.** Find out first: can what is agreed be specified on the living specifications alone, and does it hold there?

No dependency follows from two changes touching the same specification, from the other change being finished or already built, or from convenience. A dependency settles nothing else: a conflict or an open question stays what it is.

With a dependency declared, this change's delta may build on what the other's delta adds, changes or renames. `validate <name>` then checks it against the specification with the other change carried out.

**Cycles.** Follow the `Depends on` sections from change to change. If they lead back to this change, no change of the cycle could be built first. `status` reports it. Resolve it with the user before going on.
