# A further check beside one that cannot show the result

Keep the named check, `Verify:` and its test or script unchanged, even if redundant.

## Before adding a check

Both conditions must hold.

- [ ] The named check ran completely and succeeded but would pass without the work. If failed, skipped, partial or unavailable, leave the task unticked.
- [ ] Cite the expected result for this task in a requirement, scenario or technical decision recorded before building. Neither new code nor a sentence added while building establishes it.

If no such source exists or a significant technical decision is missing, add nothing. Leave unticked and send the question back under “What holds throughout” in `implement`.

## Show the missing result

Write the additional check to project conventions, expecting exactly the agreed result. **See it fail because that result is missing.** Read the failure. Would restoring only that result make it pass? Broken imports, wrong expectations and other failing tests prove nothing.

| Situation | Action |
| --- | --- |
| Already saw that failure | Use it. Don't force another |
| Work still ahead | Run the check before building |
| Already built, failure still needed | Only here may you temporarily remove finished work. Run on a copy outside the working tree without that result, or remove only lines you wrote for this task, run and restore. Never reset, stash or check out files. Uncommitted work could be lost. Preserve the original `git diff` |
| Cannot show this failure safely | Leave this task unticked and record why under `Findings`. Stop this check |

With the work in place, run **both** checks completely after the last code or check change, together or separately. Require both to pass.

Before ticking, record:

- `Also verify:` on its own line below `Verify:`. Rerun both whenever verifying again.
- One `Evidence:` line covering command, date and observation for the failure and each success.
- A finding naming the insufficient check, why and what you added. Include this in the report.

## Example

Cancellation must free the room. The response alone can't show that.

```markdown
- [x] 2. Free the room when a booking is cancelled
  - Verify: `npm run check:cancel` reports 200
  - Also verify: test "cancelling frees the room" in `test/booking.test.js`
  - Evidence: 2026-12-09, `npm test -- booking` failed in "cancelling frees the room" (expected `free`, got `taken`). After freeing the room, `npm run check:cancel` reported 200 and `npm test -- booking` passed all 14 tests including "cancelling frees the room".

## Findings

- Task 2: `npm run check:cancel` reports 200 even if the room stays taken. Added "cancelling frees the room" to check scenario `Booking is cancelled`.
```
