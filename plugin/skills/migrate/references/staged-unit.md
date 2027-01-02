# Recover a staged migration unit

Use on resuming with `changes/.<name>.hive-migrate/` present, a partial unit in `status` or failed cleanup. Establish and report the state first. Never repair or discard work on your own. Never delete files in `specs/` yourself.

## Establish the state

Check all three sources independently.

1. **Log** (`changes/<name>.hive-migrate.log.md`). Identify directory, unit, each specification path and any entry recording a completed write.
2. **Directory**. Expect exactly the listed deltas at those paths. Name every extra file to the user. Never remove it with the unit. Keep the directory while it remains.
3. **Script**. Run `python3 <path to hive.py> validate .<name>.hive-migrate`. For each specification of the unit it says `stands exactly as staged`, `stands there and differs` or `is missing`. Where the unit adds to an existing specification, the line begins with `what the unit adds to it` and concerns only the added requirements and the changed `Purpose`. Nothing else in that specification counts. `cannot be said (…)` gives the reason why no state is established.

If log or staged work is lost or damaged, report that state cannot be established. Keep everything and await the user’s decision. A missing write entry alone proves nothing. The session may have ended before logging. Never claim the unit was never fully written.

While a unit stands only in part, pause changes targeting or referring to it. Continue all others. Use the first matching row.

| In `specs/` | Write entry | Follow |
| --- | --- | --- |
| `cannot be said` of any | Either | [No state established](#no-state-established) |
| Any difference | Either | [Difference](#difference) |
| All exact | Either | [Cleanup](#cleanup) |
| Any missing | Yes | [Missing after a completed write](#missing-after-a-completed-write) |
| Some exact, rest missing | No | [Partial write](#partial-write) |
| None | No | [Unfinished conversion](#unfinished-conversion) |

## No state established

Neither finish nor withdraw while this lasts, even if the script would carry out a command. Tell the user what stands where and the reason the script gives.

- **`no specification holds` the one a delta adds to.** Somebody removed or damaged that specification. The unit stays as it is until the specification is there again, or the user takes what was written of the unit out of `specs/` themselves. Do neither for them. Then run `validate` again and reassess.
- **The delta isn't completed, is malformed or changes text that stands.** If nothing of the unit stands and no write entry exists, correct it as part of [Unfinished conversion](#unfinished-conversion). Otherwise keep everything and await the user's decision.

## Unfinished conversion

Stage no other unit until this one is settled.

- **Resume.** Compare all staged work with the source again in full. Either may have changed. Resume at the interrupted step.
- **Give up.** Only when none of this unit stands in `specs/`, explain the directory contents and loss of staged work. On explicit user decision, remove the directory, report the unit unmigrated with reason and continue to the next unit.

Any decision to discard staged work covers only the listed deltas in the logged directory. Never discard other files.

## Cleanup

Remove the directory without asking only if its name matches the log, it holds exactly the listed deltas and the script confirms every specification exactly as staged. No new source comparison or write entry needed. Never consolidate again or withdraw a completed unit. If the log holds outstanding passages, change them now as [mixed-source.md](mixed-source.md) says, and keep the log until they are settled.

## Partial write

An interrupted process or machine failure can leave a partial write. Name what stands and what is missing. Change no passage of a source while the unit stands only in part: it can still be withdrawn, and the rule would then be defined nowhere. Offer both paths. Recommend finishing if staged content is still verifiable against the source. Until an explicit choice, leave everything unchanged.

### Finish

After the explicit decision to finish, follow this order.

1. Reread the current source and every staged specification in full. Compare statement by statement. Earlier reads, user assurances and clean Git diffs cannot substitute.
2. Only on full agreement run `consolidate .<name>.hive-migrate` as a separate call. Never withdraw first. The script checks the whole unit and writes only what is missing: new specifications, and in an existing one what its delta adds. What stands stays untouched.
3. Immediately log a successful write with date, unit and the files created or added to. Then follow cleanup.

On incomplete comparison, mismatch or failed check, write nothing further. Report what was compared, omitted and different. In both log and reply, claim only the comparisons and coverage actually achieved.

### Withdraw

After explicit user choice, verify all three prerequisites the script cannot establish.

- [ ] Directory matches log.
- [ ] Contents match exactly the logged delta paths.
- [ ] No completed write entry.

Then run `withdraw .<name>.hive-migrate`. It removes only what stands exactly as staged and otherwise refuses. From an existing specification it takes out the added requirements, puts its `Purpose` back and leaves everything else as it is. On success the unit is unmigrated. Keep staging and log for retry. Giving up needs a separate later decision.

## Missing after a completed write

Tell the user the unit was written completely, which specifications or added requirements are now missing and that removal may be intentional. Never offer withdrawal. Pause changes touching the unit until resolved.

- **Restore** only on explicit user choice. Follow “Finish”, including fresh comparison and consolidation of what is missing only.
- **Intentional removal.** Leave it removed. After explaining what's missing and what would be discarded, the user may explicitly discard staging under the same file limits as giving up.

## Difference

Show the script's difference. For invisible differences, identify kind and location. Separate facts from possible causes (a correction, spaces, line endings, damage). Explain options and recommend where justified.

Change neither text. Never merge, replace one with the other or copy living text into staging. A forced match could let withdrawal erase unrelated work. Until resolved, neither finish nor withdraw. After the user resolves it, rerun `validate .<name>.hive-migrate` and reassess from its report.

- **Wanted correction in a partial unit.** Recommend that users set their version aside and restore the staged text in `specs/` themselves. Recommend finishing and verifying the unit before reapplying the correction as an ordinary change through `specify`. Explain the cost of making the correction twice. Never restore text for them.
- **Completed write with a difference.** Require both a write entry and every specification and added requirement present with the unit's IDs. Preserve living files. After seeing differences, the user may explicitly discard staging under the same file limits as giving up. Without the entry, even a full set of files leaves the difference unresolved.
