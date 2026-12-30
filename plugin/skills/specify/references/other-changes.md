# Other pending changes

Read the other change's deltas, dependencies from `status` and matches from `related`. Include technical prerequisites and work across specifications.

**Pending behavior is unconfirmed.** Never copy or build on it without a declared dependency.

## Classify the relationship

Identify every existing requirement and scenario the agreement makes false. Amend each. Adding a rule alongside an incompatible scenario leaves both in force.

If both changes alter the same element, compare starting from the living version with starting from the other change's result. Even compatible edits may depend on each other.

| Situation | Action |
| --- | --- |
| Both cannot hold | Record the conflict under `Open Questions` in both `idea.md` files, replacing `None` where present. The user resolves it |
| Agreed behavior requires the other change | Declare the dependency without asking. Explain why and what waits |
| Either basis works but the choice materially affects behavior, scope or timing | Ask the user. Keep it open. Adopt nothing from the other change in either artifact until decided |
| Compatible overlap only, no dependency or material choice | Keep it in mind. Record nothing |
| Unclear | Check whether the agreement can hold on the living specifications alone before deciding |

A dependency settles no conflict or open question. Shared files, convenience and the other's progress, even completion, never suffice.

> **Conflict:** Only bookers may cancel vs. administrators may cancel anyone's booking.
>
> **Necessary dependency:** Cancelling one date of a recurring booking requires recurring bookings.
>
> **Choice:** If both changes revise cancellation, should this one also assume the proposed shorter cutoff? That choice affects users.

## Declare a dependency

Tell the user the consequences. Definition and design can proceed. Building waits for the prerequisite to be built and verified. Closing waits for it to close.

**At each dependent operation**, name the other operation's heading ID directly below the heading or below `Target` or `Creates`. If the prerequisite lacks IDs, run `assign` on it and tell the user. This completes its deltas without changing behavior.

```markdown
#### ADDED Scenario: One date of a series is cancelled
**Depends on:** DELTA-8J3S7C0VF4PM
```

This binds the entire change. No duplicate entry in `idea.md`.

**In `idea.md` only when no operation expresses the reason**, use the folder name and what this change needs.

```markdown
## Depends on

- replace-calendar-storage: cancelling individual dates requires separate storage for each date
```

Both forms count equally. Once declared, deltas can build on added, modified or renamed elements and cite their IDs. `assign <name>` and `validate <name>` use the prerequisite's result. The script flags undeclared references but never declares dependencies.

## Broken dependencies

- **Missing operation:** Closure, discard or removal alone proves nothing. Remove the dependency line only if living specifications now provide what was needed. Otherwise the user decides.
- **Cycle:** `status` checks both forms. No member can go first. Resolve with the user before continuing.
