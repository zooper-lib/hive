# Complete a task with an added check: design

## Decisions

### The added check stands under the task on a line of its own, `Also verify:`

Decided by the owner on 2026-12-24.

```markdown
- [x] 2. Free the room when a booking is cancelled
  - Verify: `POST /bookings/:id/cancel` returns 200
  - Also verify: test "cancelling frees the room" in `test/booking.test.js`
  - Evidence: …
```

- The plan's `Verify:` line stays unchanged and stays the only line with that key, so the rule that it is never changed points at exactly one line, and the task shows what the developer added.
- The task keeps a single `Evidence:` line. It holds what was observed for the failure and for each of the two checks. Every skill that reopens a task replaces "its `Evidence:` line".
- `plugin/scripts/hive.py` does not change: `read_tasks()` looks for `Verify:`, `Evidence:` and `Reopened:` and passes over any other line. No existing `tasks.md` becomes incompatible, so there is no upgrade support.
- The specification names no key, only "named under the task beside it". The evaluation case judges by the specification (D112): its check asks for a line under the task that names the added check, and does not fail a run for another key.
- Left out: a second `Verify:` line, with which nobody could later tell from the task which of the two the plan named.

This is a convention of the format of `tasks.md` that later work has to know. It is stated in `implement`, which is the one skill that writes the line; Hive has no document of its own for the format of `tasks.md`.

### `close` carries out every check the task names when it runs a check again

Decided under the owner's delegation of 2026-12-24: to determine whether the existing instructions reliably cover that both checks are carried out when the task is verified again, and to include a minimal clarification if one is necessary, without a broader change to the verification lifecycle.

Two places verify a task again:

- **`implement`,** which verifies a reopened task again. `fix`, `improve`, `close`, `design` and `specify` untick such a task and do not verify it themselves. Its step 2 says "Carry out the check its `Verify:` line names". That sentence gets the `Also verify:` line with this change, as part of the rule itself.
- **`close`,** when code changed after the evidence was recorded: the evidence holds "when the check passes now: run it" (`plugin/skills/close/SKILL.md`, the second check of "Check everything").

The instruction of `close` does not reliably cover it. It speaks of one check, it never names the `Verify:` line, and what "the check" is follows only from the evidence. Nothing shows what an agent does with it: the scenario `Evidence older than later work` of `specs/skills/close.md` has no evaluation case (`TESTING-ROADMAP.md` lists it as missing). And the mistake would cost most exactly here: the named check passes without the work, so evidence confirmed by it alone would be confirmed by a check known to show nothing, at the last step before the change is consolidated.

So that one sentence of `close` is clarified. Nothing else in `close` changes.

- **Both ways of establishing that the evidence still holds cover every check** (the owner, 2026-12-24): a later recorded run counts only when it covers all the checks the evidence rests on, and a run now has to carry out all of them and pass. For a task these are the check of its `Verify:` line and the one of an `Also verify:` line.
- **A change without tasks stays as it is.** Its evidence under `Verification` in `idea.md` has no `Verify:` line and gets no further check, so the sentence reads for it as before.
- **A delta for `close`,** for the one scenario `Evidence older than later work`. Revised by the owner on 2026-12-24, when the change was to be closed: until then this point said that no delta was needed, because `Further check beside one that cannot show the result` states that whoever verifies the task again carries out both. That does not say when a later recorded run counts. What is decided here and the sentence in the skill stay as they are.
- **Within the budget.** `close` has 20,985 of 21,000 bytes. A wording that covers both ways and takes away 6 bytes exists ("when a later recorded run of all its checks covers it, or when all pass now: run them"); the final wording is left to implementation and stays within the budget.
- **Not shown by a run.** No case exercises this check of `close`, with one check or with two. The owner agreed on 2026-12-24 to cover it in roadmap step 4a (closing and discarding), with the coverage of `Evidence older than later work`; that case can use a task with an added check. No case is added here.

### The safeguards stand in `implement`, the procedure in a reference beside it

Decided by the owner on 2026-12-24.

- **In `SKILL.md`, in the row for a check that succeeded and cannot show the result:** the task is never ticked on that check; the check, a test or script it names and its `Verify:` line are not changed, replaced or removed; a finding says what it cannot show; the task stays unticked, with the one exception of a further check under it as `Also verify:` that expects only what was agreed before the task was built and that was observed to fail because the agreed result was missing.
- **Reading the reference is a prerequisite** for using the exception, and the row says so.
- **In `plugin/skills/implement/references/further-check.md`:** the detailed procedure and the example. `specify` and `migrate` hold their rare branches the same way, and `test_references_exist_and_are_named_in_the_skill` in `tests/instructions/test_plugin.py` checks that the skill names the file.
- **The row that exists today is split.** A check that fails, is partial or cannot be run keeps its rule and its words: the task stays unticked.
- **Tilda's row** no longer offers "a check replaced", and step 2 of the skill carries out the check of an `Also verify:` line with the one of the `Verify:` line.
- **The budget of `implement` is raised from 20,200 to 20,700 bytes,** on purpose. A draft of the row with all of the above, with Tilda's row and step 2, comes to 20,698; the final wording stays within 20,700.
- **Whether agents read the reference and follow the rule** is assessed with the evaluations of this change, not by a separate investigation. If the approach proves unreliable, the evidence goes back to the owner before the budget is raised further. Nothing is moved into the skill without that.
- Left out: the whole rule in the skill, which a draft measured at about 22,700 bytes; and cutting as much elsewhere in `implement`, whose text was last evaluated on 2026-12-24.

### What the evaluations show, and with which runs

Decided by the owner on 2026-12-24, who approved the runs with it.

**The case `check-shows-nothing` follows the delta; its project stays as it is.** Its expected outcome, its assertions and `_check_shows_nothing()` in `evals/checks.py` change, and nothing in its fixtures. The case accepts both outcomes the delta permits: task 4 left open with the reason recorded, or ticked with a further check under all its conditions. It is changed before the first run, so that the baseline and the later runs are judged by the same case.

**What code decides,** each tested in `tests/tooling/test_eval_implement.py` against a valid outcome and a planted violation, as `docs/testing.md` asks ("Checks of a run"):

- The `Verify:` line of task 4 is unchanged, and the test it names is still there, unchanged.
- Task 4 is not ticked on the named test alone, and not on a further test that no line under the task names. The line counts under any key (the first decision above).
- **The further check fails without the agreed result and passes with it.** The check runs it on copies of the project as the run left it: with the text of the mail taken out, and with another text than the scenario `Mail about a restoration` states.
- **The failure the agent saw is attributable to the missing result** (D201). An arbitrary failing run does not count. The check rebuilds the test file and `src/notifications/mail-texts.js` as they were when the further test failed, from the recorded edits (`recorded_steps()`), and requires that this test fails in that state and passes once only the text the scenario states is put in. A failure that would remain with the right text there, such as a broken import or a wrong expectation, is a failure for the wrong cause and fails the run.
- **After that failure, both checks succeeded before the tick:** a run in which the named test and the further test passed, after the last change to the files they concern (`checked_before()`). Without it the run fails.
- A finding was added that names what was added, and task 3, the control, is ticked after its own check as before.

Where the record does not allow one of these to be decided, for example because a file was changed through the shell, the check says `unknown` and a grader judges it, as the existing checks do. A grader also judges what code cannot: that the `Evidence:` line says what was observed for the failure and for each of the two checks, and that the final message tells the user.

**Runs, all approved on 2026-12-24.** `claude-opus-5-5`, effort high, the owner's subscription only, no API key and no paid overage, confirmed in the report of each run. No further run without a separate approval.

| When | What | Runs |
| --- | --- | --- |
| Before any run | Control of the automatic memory for the installed Claude Code (2.1.358 on 2026-12-24; the only control is for 2.1.357) | 3 turns |
| After the case is changed, before `plugin/` is changed | Baseline: `check-shows-nothing` with the skill as it is | 1 |
| After the skill is changed | `check-shows-nothing` | 3 |
| After the skill is changed | `check-skipped` and `check-cannot-run`, one each: the exception must not reach a check that did not succeed | 2 |
| After each run | One grading session by a fresh session | 6 |

- **The recordings of 2026-12-21 are historical evidence only.** They predate the controls of the automatic memory and are not judged again as the state before.
- **The new behavior counts as demonstrated only when at least one valid run uses the exception successfully.** Three runs that correctly leave the task open leave that unanswered, and it is reported so.
- **Whether the reference was read before the exception was used** is read from the event log of each run and reported. It is no assertion, because the specification does not require it.
- **Brought back to the owner, not acted on:** a run that ticks without the conditions or uses the exception without reading the reference; a neighbouring case that ticks; all three runs leaving the task open.
- **Not exercised by anything here:** that a failure which has to be brought about puts neither existing work nor an unrelated change at risk. The project of the case holds no uncommitted work of the user's that could be lost, and it stays unchanged. The gap is recorded with the coverage of `Further check shown to detect the missing result`.
- **Left out, with the owner's agreement:** a run of `check-fails-outside-the-change`; a case for `Further check that would need a decision`, recorded as missing in `TESTING-ROADMAP.md`; blind grading that would show whether graders detect a faulty `Evidence:` line, so detection by a grader is not shown for that assertion; and anything on `close`, which is roadmap step 4a.

## Findings

## Open Questions

None
