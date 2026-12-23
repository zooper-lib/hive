# A staging directory that is already there

Read when `changes/.<name>.hive-migrate/` exists as a migration is taken up, when `status` reports a migration unit that stands only in part, or when what was just written cannot be cleaned up as the skill says.

Something was interrupted, or changed since. Establish what, tell the user, and change nothing before they decided. Nothing here is repaired or discarded on your own.

## 1. Establish the state

Read three things, and take none of them for another:

- **The log,** `changes/<name>.hive-migrate.log.md`: the directory it names, the unit, the path of every specification of the unit, and whether an entry says that the unit was written.
- **The directory:** which files it holds. They have to be the deltas at the listed paths and nothing else. Name a file that is not on the list to the user. It is never removed with the rest, and the directory stays while it is there.
- **The script:** `python3 <path to hive.py> validate .<name>.hive-migrate` says for each specification of the unit whether it stands in `specs/` exactly as staged, differs, or is missing.

| Stands in `specs/` | The log says the unit was written | It is |
| --- | --- | --- |
| Nothing | No | [An unfinished conversion](#an-unfinished-conversion) |
| All of it, exactly | Either | [A cleanup that is outstanding](#a-cleanup-that-is-outstanding) |
| A part, exactly, the rest is missing | No | [A unit written only in part](#a-unit-written-only-in-part) |
| A part or nothing, the rest is missing | Yes | [A unit that has lost a specification since](#a-unit-that-has-lost-a-specification-since) |
| Something that differs | Either | [A difference](#a-difference), before anything else |

- **A missing entry shows nothing.** The session can have ended before it was written. Do not tell the user that the unit was never written completely.
- **Where the log or what is staged is lost or damaged,** the state cannot be established. Say so. Everything stays, and the user decides.
- While a part stands, changes that target or refer to the unit wait. Every other change goes on.

## An unfinished conversion

Nothing was written. Compare what is staged with the source again in full, as if it had been converted now: the source or the staged text can have changed. Then go on at the step of the skill where it stopped. No other unit is staged before this one is settled.

**Giving the unit up** is the user's explicit decision, after you told them what the directory holds and that the staged conversion is discarded with it. It is possible only while nothing of the unit stands in `specs/`. It covers the staged deltas in the directory the log names. Then remove the directory, report the unit as unmigrated with the reason, and go on with the next one.

## A cleanup that is outstanding

The unit is written. Remove the directory without asking when the three conditions of the skill hold: the name is the one in the log, the directory holds nothing but the listed deltas, and the script reports every specification as standing exactly as staged. No new comparison with the source is needed, and neither is the entry in the log. The unit is not consolidated again, and it cannot be taken back: withdrawing is only for an interrupted unit.

## A unit written only in part

The writing was cut off, by a killed process or a failure of the machine. Tell the user which specifications stand and which are missing, and put the two ways to them. Recommend finishing where what is staged can still be verified against the source. Begin neither without their explicit decision; without one everything stays as it is.

- **Finish.** After the decision, in this order:
  1. **Read the source and every staged specification again, in full,** as they are now, and compare them statement by statement. What you read before the decision does not replace it, and neither does the user's word or Git showing no change.
  2. Only when all of it agrees, run `consolidate .<name>.hive-migrate`, as a call of its own. It checks the unit as a whole, writes the missing specifications and leaves the others untouched. Nothing is withdrawn first.
  3. Go on as after any writing: entry in the log, cleanup.

  Where the comparison cannot be completed, or it or the check does not hold, nothing more is written. Tell the user what was compared, what was not and what differs.

  **The log and the user are told of a comparison only when it was carried out,** and of no more than was read for it.
- **Withdraw.** First establish what the script cannot know: the directory is the one the log names, it holds exactly the listed deltas, and the log holds no entry that the unit was written. Then run `withdraw .<name>.hive-migrate`. It removes from `specs/` only what stands there byte for byte as staged, and refuses otherwise. The unit is then unmigrated as before. What is staged and the log stay for a later attempt. Giving the unit up is a decision of its own, afterwards.

Never delete a file in `specs/` yourself.

## A unit that has lost a specification since

It was written completely, and a specification is missing now. It may have been removed on purpose. Tell the user that, and which ones are missing. Do not offer to withdraw.

- **Put it back,** on their explicit decision: read and compare as for finishing, then run `consolidate .<name>.hive-migrate`, which writes only what is missing.
- **It was removed on purpose:** it stays removed. The user, told what is missing and what is discarded, can decide to discard the staged conversion, with the limits of giving a unit up.

Until one of the two is done, changes that touch the unit wait.

## A difference

A specification stands in `specs/` and is not what is staged. Somebody may have corrected it, an editor may have changed line endings or spaces, or the file was damaged. Which of these it is, the files do not say.

1. Show the user the difference as the script reports it. One that cannot be seen is named with its kind and place.
2. Say what is established and what is only a possible cause, which ways there are, and which you recommend where there are grounds for it.
3. Change neither text. Do not merge them, do not put one in the place of the other, and never take text from `specs/` into what is staged: withdrawing could then remove work that did not come from the migration.

The unit is neither finished nor withdrawn while the difference remains. Once the user has resolved it, run `validate` again and start from its report.

- **The difference is a correction they want to keep, and the unit stands only in part.** Recommend this order: they keep their version aside and put the staged text back into `specs/` themselves; the unit is finished and verified; the correction is then made as an ordinary change with Hive's `specify` skill. Say that this costs them doing the correction twice. Do not put the text back for them.
- **The unit was written completely:** the log holds the entry, every specification stands with the IDs of the unit, and one differs. The living specifications stay as they are. The user, having seen the differences, can decide to discard the staged conversion, with the limits of giving a unit up. Without the entry the difference stays unresolved, also when every file is there.
