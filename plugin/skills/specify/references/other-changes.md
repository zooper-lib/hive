# Other pending changes: overlap, conflict, dependency

Read when another pending change touches the same behavior, or when this change may need what another one brings, also for a technical reason.

A pending change is not established behavior. Its delta says what the software may do one day. Never build on it, and never copy behavior from it, unless a dependency on it is declared.

## What the relation is

Read the other change's deltas, what it depends on as `status` shows it, and the places `related` listed.

| It is | How you know | What you do |
| --- | --- | --- |
| An overlap | Both changes have a delta for the same specification, or name the same behavior, what they say is compatible, and this change does not build on the other | Nothing is written down. Keep it in mind while defining |
| A conflict | What the two changes say cannot both hold. They can concern different specifications: one change lets only the person who booked cancel a booking, another lets an administrator cancel any booking | Record it as an open question in the `idea.md` of both changes, replacing `None` there if need be. The user resolves it. Never let one change silently overrule the other |
| A dependency | What is agreed for this change cannot hold without the other change's behavior | Declare it, see below |

**That two changes are compatible does not yet show that neither builds on the other.** Name the existing requirements and scenarios that would no longer be true with what is agreed: this change has to alter them. Where the other change alters the same one, the new text can start from the specification as it is, or from what the other change makes of it. Judge by "Dependencies" below which holds: building on it follows, or would be the user's decision, or neither change needs the other and the difference is not material. Only the last is an overlap. A requirement added beside the old one does not avoid this: the old one stays in force and says the opposite.

## Dependencies

A dependency is declared in one of two places, and both count alike:

- **At the operation,** wherever one of this change's operations builds on what an operation of the other change introduces or alters. The line stands directly below the heading of the operation, or below `Target` or `Creates` once `assign` has run, and names the other operation by the ID in its heading:

  ```markdown
  #### ADDED Scenario: One date of a series is cancelled
  **Depends on:** DELTA-8J3S7C0VF4PM
  ```

  The change then depends on the other one as a whole, and `idea.md` needs no entry.

- **In `idea.md`,** only where no operation shows the reason, such as a technical preparation. The entry names the other change by its folder name and gives what this change builds on:

  ```markdown
  ## Depends on

  - replace-calendar-storage: a series can only be cancelled in part once each date is stored by itself
  ```

The other change needs its IDs for the first. Where it has none yet, `assign` completes its deltas. That changes nothing they say about behavior; tell the user.

Before declaring one or ruling it out, be clear what it would rest on:

- **It follows from what is agreed.** Without the other change's behavior, what the user agreed for this change cannot exist: without recurring bookings there is no series to cancel a date of. Record the dependency without asking, and tell the user the reason and what it means: this change can be defined and designed now, is built only after the other is built and verified, and is closed only after the other is closed.
- **It would be a new decision.** This change could also be defined against the living specifications as they are, and building on the other change would make a material difference to its behavior, its scope, or when it can be built. That is the user's decision. Until it is made it is an open question, and neither `idea.md` nor a delta takes anything over from the other change.
- **You cannot tell which.** Find out first: can what is agreed be specified on the living specifications alone, and does it hold there?

No dependency follows from two changes touching the same specification, from the other change being finished or already built, or from convenience. A dependency settles nothing else: a conflict or an open question stays what it is.

With a dependency declared, this change's delta may build on what the other's delta adds, changes or renames, and refer to it by ID. `assign <name>` takes its targets and starting points from the specifications with the other change carried out, and `validate <name>` checks against the same. A reference to something only another pending change introduces, without a dependency, is reported and never declared by the script.

**An operation that is named and no longer exists** does not count as fulfilled. Its change was closed or discarded, or the operation was taken out. Read in the living specifications whether they hold what this change builds on. Where they do, remove the line. Where they do not show it, the user decides.

**Cycles.** Where the dependencies lead from change to change back to this one, no change of the cycle could be built first. `status` reports it, over both kinds. Resolve it with the user before going on.
