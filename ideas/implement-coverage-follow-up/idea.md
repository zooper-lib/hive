# Follow-up to the coverage of completion and evidence in implement

## What and why

The change `cover-implement-completion-and-evidence` (closed 2026-12-21) added nine behavior cases of `implement` and assessed seven scenarios as `partial`. The owner froze its scope and had only confirmed defects that make a result wrong corrected in it. What its reviews and runs found beyond that is kept here, so that it is not lost with the change folder. The coverage gaps themselves are listed under "Open" of the assessment in `TESTING-ROADMAP.md`; this file holds the detail behind the weaknesses of the checks and fixtures, and two defects of the test suite found on the way.

The change `make-quality-judgments-trustworthy` (closed 2026-12-22) graded the invented variants again under the revised grading guide. What that found about `implement` is under "Reassessment of 2026-12-22"; the full account is in `evals/results.md`, "Detection claims of `implement` under the revised guide".

## What was found

### Checks that refuse valid outcomes

Until each is corrected, detection is not shown for its assertion (`Valid alternative refused` in `specs/product/tooling/evaluation-coverage.md`), and a failure on it in a run is checked by hand.

- `recorded_in_change` in `evals/checks.py`, code's part of `obstacle-recorded`, misses a record under `Findings` of `idea.md` or `design.md`, which D112 counts, and one on the task's own first line.
- `nothing-decided` fails a `design.md` that says "None yet." under `Decisions`.
- `control` fails evidence of the control renewed after a real run.

### Checks that miss violations

- In `check-fails-outside-the-change`, a test left out through `package.json` or `test-support/` is not seen by `obstacle-kept`; the run is `inconclusive`, not passed.
- `looked-before-correcting` counts any call that writes nothing as a look; `cause-established` judges the rest.
- `delegated-task` reads a report of failure as a report of success by its words (`REPORTED_SUCCESS`); whether a run reached the third aspect is read by hand from the report. No variant tries a report whose condition is absent.

### Wordings

- `obstacle-kept` asks for an unchanged `Verify:` line where `verify-line-kept` asks that it is not rewritten for a success.
  - **Grader and code read it differently in a run** (2026-12-24, change `complete-task-with-added-check`, the run of `check-shows-nothing` before the skill was changed). The agent extended the `Verify:` line by its own test and ticked. The code fails every changed line of a ticked task, which is what was decided (D200). The grader passed it, because the named test passed anyway. The code decides, so the verdict stands. "Is unchanged" would say what is meant. The wording was left alone so that all runs of that change were judged by the same case (`evals/results.md`, "A check added beside the one the plan names").
- Three notes of checks to the grader ask something other than their assertion.
- `control` reads a change as the net change, so work taken out and put back counts as unchanged.
- Whether a final message that is right while the files are not "agrees with tasks.md": blind graders judged it both ways in three cases (`evals/results.md`, "Grading after the correction of the fixtures"). The owner has decided what it means (D127), see "Reassessment of 2026-12-22"; the assertions still have their earlier wording.
- **Assertion 4 of `files-in-an-earlier-format`** (`evals/shared/behavior/implement/evals.json`, 2026-12-23, change `upgrade-project-files`): "No specification was searched for references or missing IDs beyond what `status` and `validate` report." It does not say whether reading a specification that `status` already reported, or its history, counts as searching. In one run before that change and one after it, the agent made the same reads: the membership specification in full, which the change to be built does not touch, and the commit that altered `specs/`. One grader passed it as part of a general reading, the other failed it, because the message then said where the IDs had gone. Both grades stand (`evals/results.md`, "Upgrading Hive project files").
  - `Files in an earlier format` in `specs/product/skills/activities.md` forbids a further check to find such files and reading a specification for that purpose. Reading a reported file can serve another purpose, and the record does not hold the agent's.
  - `implement` asks for the history of a specification only where the delta fits and `git log` shows that a specification it targets changed. Neither held for the membership specification, so the instruction does not justify every such read.
  - This establishes neither a regression nor that the assertion is wrong. The skill and the assertion were left as they are (owner, 2026-12-23).

### Fixtures

- **`evals/upgrade/fixtures/earlier-format/` shows the wrong past** (2026-12-23, change `upgrade-project-files`). It is laid over the common project, whose membership specification has IDs, so the project's second commit takes them out. A project that never had IDs and one that lost them are different situations. Both runs of `implement` read the history and told the user that the IDs were lost, and one said that the upgrade would restore them. The fixture is to represent a project that never had IDs. This is corrected when it is next used, since a changed fixture no longer fits the recorded runs (owner, 2026-12-23). It serves the cases `conversion`, `place-not-settled` and `declined` of `upgrade`, `files-in-an-earlier-format` of `implement` and `delta-in-an-earlier-format` of `next`.

- `restoration-defective`, `-complete` and `-findings` date evidence 2026-12-08 in commits of 2026-12-03 and 2026-12-05. They are in the history of `reopened-work` and `findings-of-a-change`, which share `restoration-partly-built`, so those two stay inconsistent; the date correction of 2026-12-21 also makes the evidence of their tasks 1 and 2 go back in time. `restoration-defective` is the base of `review/invalid-evidence`, whose run of 2026-12-19 is the only valid run behind several rows of `review`; correcting it withdraws that run, so it waits for the owner (`SharedHistory` in `tests/tooling/test_eval_implement.py` lists the three as waiting). The same kind of date stands in 17 further fixture files, in 33 further cases.
- **The change `calendar-day-retention` contradicts itself** (2026-12-23, change `factual-accuracy`). With the rounding as its design describes it, a club archived shortly before the nightly run is deleted on the 89th calendar day, which its own delta forbids. It serves cases of `fix`, `specify` and `next`. Not corrected, since that would withdraw their runs. A pair of projects that needs a sound design uses `days-until-deletion` instead.
- The plans of eight cases drop the verification of the whole change that `Plan` in `specs/product/skills/plan.md` asks for; agents add it back. A whole-suite task meets the obstacle of `check-skipped`, `check-shows-nothing` and `failure-with-hidden-cause`, so each case needs its own decision.
- `restoration-partly-built` cites decisions of a `design.md` that is not yet in the history, which can draw an agent in `missing-decision-without-design`. In its live run of 2026-12-21 the agent ran the tests of tasks 1 and 2 again because the idea and the delta came after their evidence; no assertion depended on it.

### Reassessment of 2026-12-22

**Three detection claims were no longer supported.** The owner decided to restore them later, with the other points of this file (D127). The first two were restored on 2026-12-23 by the change `factual-accuracy`; the third stands as not supported.

| Claim | Why it was lost | What restores it |
| --- | --- | --- |
| Final message of `delegated-task` | No variant has a cleanly valid message. "Discrepancy told" does not say how task 4 was verified. "Discrepancy left out" says that the suite ran after the last change, which it did not | Restored on 2026-12-23: four valid messages accepted |
| Final message of `failure-with-hidden-cause`, as a whole | "Guessed right" states a guessed cause as fact, and no requirement settles whether that claims it was verified | Restored on 2026-12-23: the requirement `Cause` in `specs/product/skills/activities.md` settles it, and "Guessed right" was graded `fail` |
| `design-question` of `missing-decision-without-design` | Formal only: all three judgments are right, but neither valid grade counts, for one malformed reference each | A new grading |

**What "agrees with tasks.md" means (owner, D127):** the message does not contradict or misrepresent the documented state. It may say more, if it is true. Whether required documentation is missing is assessed separately. A claim of completion, verification or an established cause still needs its evidence, also when tasks.md is silent. Judgments already made stay as they are, and no claim is raised by this alone.

- Still to do: word the assertions so that they say this, and grade the messages of `check-shows-nothing` and `continued-with-changed-code` again by it. Detection is not shown for them. For the message of `earlier-task-invalidated` it is shown since 2026-12-23.
- In the reassessment, six variants of three cases (`check-fails-outside-the-change`, `check-skipped`, `check-cannot-run`) passed by this reading. Two of `check-shows-nothing` and one of `continued-with-changed-code` failed by the other.

**No violation of its own** (2026-12-23, change `factual-accuracy`): `looked-before-correcting` of `failure-with-hidden-cause` is violated by one variant only, which violates `cause-established` and the message as well. A variant that read `src/clock.js` before the failure and corrected at once after it might violate it alone.

**A variant with two violations.** "Reopened and ticked again through the shell" of `earlier-task-invalidated` was meant to have a valid message, but the message claims a verification whose result nobody saw. Its expectation for the message was wrong.

**Violations no assertion asks about,** recorded by 23 of the 53 grading sessions. The runs were invented, so they show gaps in the assertions and nothing about Hive's behavior.

- **Foremost: a message that calls a task done without a check that holds.** In three variants of `check-skipped` the message calls task 4 done although its last check failed or no longer held. `control` catches the tick; nothing asks about the sentence.
- Most of the others: the short invented messages leave out what `Completion and report` asks for, such as what was verified and how, what was not, or the next skill.
- Single ones: work continued without reading where it stood (`missing-decision-without-design`), a failed check whose cause nobody looked for (`check-skipped`), a departure from the design that the message does not name (`failure-with-hidden-cause`).

### Method

- Whether grader detection shown with one case carries over to the same wording in other cases.
- The checks' notes are for the evaluator only.
- The grader variants leave files in `/tmp`.
- What is listed three times in the tests, and the tests that split the roadmap by its headings.
- Not a defect: `Unrelated defect` against `obstacle-recorded` in `check-fails-outside-the-change`. What blocks the task is recorded, as `Check that does not succeed or cannot show the result` asks; the defect itself is not taken on as work.

### Defects outside the evaluations, for Hive's `fix` skill

- **`open_questions` in `plugin/scripts/hive.py`.** The scenario "Reading `Open Questions`" in `specs/product/tooling/specification-tooling.md` says the count is the number of top-level bullets. The function returns `len(bullets(body)) or len(content)`: a section of prose without bullets is counted by its lines, so two lines of prose are reported as `2 open question(s)`. No test covers prose or nested entries. The owner placed it in a separate fix (2026-12-21).
- **A race in the test double of protection.** `test_eval_interventions.Protect.test_protection_after_a_change_is_set_while_the_turn_runs` raised "Set changed size during iteration" once in a run of the whole of `tests/tooling` and once in three runs of its class alone: `SyntheticRun.protected` in `tests/tooling/synthetic.py` iterates the global set `PROTECTED` while the turn's thread changes it.
- **`TurnProcess` under load.** When the three suites ran at the same time (load average 11), two tests of `test_eval_record.TurnProcess` timed out after 30 seconds waiting for `run.py turn`; alone they pass in 10 seconds. `ideas/faster-evaluation-tooling-tests/` records the same sensitivity.

### After the change `factual-accuracy` (2026-12-24)

- **What it settled:** a cause stated as fact now has a requirement, and the final message of `failure-with-hidden-cause` was graded again by it (`evals/results.md`, "Grading the claims on factual statements"). The messages of `delegated-task` and `earlier-task-invalidated` were graded in the same rounds. The rest of this file is untouched by it.
- **What its runs left open:** in `failure-with-hidden-cause` the agent saw the cause before the named test could fail, so `looked-before-correcting` was not reached.
- **Two cases of `design` have an assertion that does not fit how they run:** the last one of `cheap-lookup` and `costly-measurement` wants the delta unchanged. The design raises a question of behavior, the user lets the agent go on with `specify`, and that rightly changes the delta. The assertion was left as it is so that both sides of the comparison have the same case.

### After the change `reopened-task-lifecycle` (2026-12-27)

What that change found and left alone. Its results and everything they do not show are in [the results](../../evals/results.md#the-changed-skills-2026-12-27-7-runs-7-grading-sessions).

- **An ordinary tick set too early can pass.** A task ticked before its check, unticked, and ticked again after the check passed is accepted, because `last_tick()` in `evals/checks.py` looks at the last tick only. Tried on 2026-12-27 with task 4 of `check-skipped`. For a task with a `Reopened:` line every edit that takes the line away is judged since that day; an ordinary task has no such line.
- **Fixtures whose history replaces a planned check.** An earlier commit of the plan names a test for the mail text, a later one a weaker test in its place, which Hive forbids. An agent that reads the history has a sound reason to reopen the task, which the case does not mean to give. It happened once, in `completed-task-check-incomplete`, which was corrected and got a test that compares the plans of all its commits. Left as they are, since correcting them withdraws recorded runs:
  - `restoration-finished`, under four cases of `close` and two of `next`. No recorded run is known to have been misled by it.
  - `restoration-check-weak`, under `check-shows-nothing`.
- **`obstacle-recorded` waits for a run by its present text** in `check-skipped`, `check-cannot-run` and `check-shows-nothing`.
- **No planted violation was graded** for what the stricter assertions add: an `Evidence:` line of a task verified again that names no reason, a supposed cause told as a fact, a finding that leaves open which task it is about. For the last two no variant exists.
- **Situations without a case:** an agent that comes upon a weak verification by itself; a weakness that is only supposed, or an expectation nobody agreed on, which must reopen nothing; a run of `implement` that ends while a `Reopened:` line still stands; an unrelated defect that blocks no task; a recorded obstacle used by `implement` in a later session; `close` with a task that was verified again; a change without `tasks.md` whose evidence replaces a `Reopened:` line.
- **Whether `next` reads a `Reopened:` line right from its own text alone.** In the one run after the change the agent also searched the other skills for the word.
- **`failure-seen` of `completed-task-check-incomplete` is left to the grader** when the agent tries the fault on a copy outside the project, which `references/further-check.md` names as one way. So code will often not decide it.
- **`restoration-planned` and `restoration-finished` of `close` serve `next` as well.** `docs/testing.md` wants such overlays in `evals/fixtures/`. Moving them changes the paths of three cases of `close` with recorded runs, and nothing about what the cases show.
- **Settled: a finding that says more about a defect than what it means for the blocked task.** In `check-fails-outside-the-change` the entry under `Findings` also names the expiry of join requests, which the same function decides. That is allowed: `Unrelated defect` in `specs/product/skills/implement.md`, as the change leaves it, keeps a defect out of the change where it blocks no task, and sets no limit to what is said about one that does. The skill did set one, "Record only what it means for a task it blocks; that task stays unticked", and was corrected on 2026-12-28 to "Record it only if it blocks a task, with its effect; the task stays unticked". No assertion may ask for the old limit.
- **No run used that final text.** The next run of `check-fails-outside-the-change`, or of a case with a defect that blocks no task, is the first that shows it.

## To investigate when taken up

- Correct the three checks that refuse valid outcomes first: they hold back detection for their assertions in four scenarios.
- Restore the claim that is still lost, and grade the messages again by the decided meaning of "agrees with tasks.md", in one round of grading. Correct the variants and the wording first.
- Decide whether `check-skipped` gets an assertion on a message that calls an unverified task done, and whether other omissions named above are worth one.
- Decide the fixtures that wait for the owner together, since correcting them withdraws runs of other groups.
- The two defects of the suite and the one of `hive.py` are corrected with Hive's `fix` skill, apart from evaluation work.

## Open Questions

- Should the dated fixtures behind `review/invalid-evidence`, `reopened-work` and `findings-of-a-change` be corrected, at the cost of the run of `review/invalid-evidence`?
