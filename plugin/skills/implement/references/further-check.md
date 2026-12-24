# A further check beside one that cannot show the result

Read when the check of a task succeeded and would also succeed with the work undone, before you add another check for it.

The plan's check stays the plan's. You add one beside it, and the task is ticked only when both succeed.

## Whether it may be added

- **The named check was carried out completely and succeeded.** Beside one that fails, is skipped or partial, or cannot be run, a further check changes nothing: the task stays unticked.
- **What the further check expects was agreed before the task was built:** a requirement or a scenario of the specifications states it for this task, or a technical decision recorded before. Find the place and name it. What the code does as you built it is no such place, and neither is a sentence you added to an artifact while building.

Where no such place holds the expectation, or the check needs a significant technical decision nobody recorded, add no check. The task stays unticked, and the question goes back as the first table under "What holds throughout" in the skill says.

## How it is added

1. **Leave the named check alone:** its `Verify:` line, and the test or script it names, also when it has become redundant.
2. **Write the further check** by the project's conventions, with what the requirement, scenario or decision states as the expected result.
3. **See it fail because the agreed result is missing.** Read the failure: with only that result put in, would the check pass? A broken import, a wrong expectation or another test that fails shows nothing.
   - The work is not built yet: run the check first, then build.
   - It already failed for this reason while you built: that is enough. Bring about no second failure.
   - The work is already there: only here is finished work taken out to see a check fail. Run the check on a copy outside the working tree in which the result is missing, or take out only the lines you wrote for this task and put them back. Do not reset, stash or check out files: work that is not committed can be lost. Afterwards `git diff` shows what it showed before.
   - It cannot be made to fail for this reason, or not without putting other work at risk: the task stays unticked, and a finding says so.
4. **Carry out both checks completely,** in one run or in two, with the work in place and after the last change to the code and the checks.
5. **Record it, then tick:**
   - the further check on a line of its own, `Also verify:`, under the unchanged `Verify:` line. Whoever verifies the task again carries out both;
   - one `Evidence:` line: what was run, when and what was observed, for the failure and for each of the two checks;
   - a finding: which check cannot show the result, why, and what was added.
6. **Tell the user** the same in the report.

## Example

The scenario says that cancelling a booking frees the room. The planned check asks for the answer of the request only.

```markdown
- [x] 2. Free the room when a booking is cancelled
  - Verify: `npm run check:cancel` reports that the request is answered with 200
  - Also verify: test "cancelling frees the room" in `test/booking.test.js`
  - Evidence: on 2026-12-09, before the room was freed, `npm test -- booking` failed in "cancelling frees the room" (expected `free`, was `taken`). With the work in place `npm run check:cancel` reported 200, and `npm test -- booking` 14 passed, 0 failed, among them "cancelling frees the room"

## Findings

- Task 2: `npm run check:cancel` also reports 200 when the room stays taken, so it does not show the scenario `Booking is cancelled`. The test "cancelling frees the room" was added, which expects what the scenario says.
```
