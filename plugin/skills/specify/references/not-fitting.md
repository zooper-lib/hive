# What the script reports and only the user can settle

Read when `assign`, `validate` or `status` reports a starting point that no longer matches, a damaged ID, a delta in the earlier format, a migration unit that stands only in part, or living specifications without IDs.

None of these is corrected on the way, also not when the correction looks obvious.

## The starting point no longer matches

The specification no longer holds what `Before` says: somebody changed it after the operation was written. This change was agreed for a text that is gone.

1. Read the whole requirement as it stands now, and where the project keeps it, what changed it.
2. Tell the user three things in plain words: what this change expected, what holds now, and what it wants. Say it also when both changes seem to hold together: "The cutoff for cancelling a booking was the day before when this was agreed. It is now two hours. This change wants to let administrators cancel at any time. Is that still meant?"
3. Settle with them what is to hold, like any other question. Until then it stands under `Open Questions`.
4. Revise `After` so that it keeps what was changed since and is to stay. Then run `assign <name> --renew <DELTA-…>` for that one operation. It writes the present text into `Before` and shows both.

`--renew` is never the way to make a report disappear. A difference that cannot be seen, such as spaces at the end of a line that an editor removed, is reported with its kind and place. It is put to the user as well, in one sentence.

## A damaged ID

The ID in a heading is malformed or of the wrong kind. Tell the user which element it is and what stands there. It is neither replaced nor guessed, because the original can be referred to elsewhere; the history of the file can show what it was. It holds up this change only where an operation or a reference uses it.

A name that ends in brackets with exactly 12 characters of the kind an ID has is reported the same way. If it is a name, it has to be written differently.

## A delta in the earlier format

It was written before elements had IDs, and nothing in it says what its author started from. Do not rewrite it in the present format, and give it no `Before` from what the specification says today: an outdated delta would look current. Tell the user. What it is meant to change is defined again with them, from what holds now.

A colon outside the bold, as in `**Reason**:`, in a draft of this session is a slip. Correct it.

## A migration unit that stands only in part

A migration was cut off while it wrote, and only some of its specifications are in `specs/`. Tell the user. They can be read and investigated, but nothing is built on the unit being complete. A change that targets or refers to one of them, or takes a path of one that is missing, waits until Hive's `migrate` skill has settled it with them. Every other change goes on.

## Living specifications without IDs

One format is in use at a time, so a change to specifications waits as a whole, also when it concerns none of those that lack IDs. Reading, discussing and drafting go on. Tell the user that Hive's `upgrade` skill adds the missing IDs and converts the references that were written without them, and changes nothing else. They start it; it is not run on the way.
