# Follow-up to the coverage of completion and evidence in implement

## What and why

The change `cover-implement-completion-and-evidence` (closed 2026-12-21) added nine behavior cases of `implement` and assessed seven scenarios as `partial`. The owner froze its scope and had only confirmed defects that make a result wrong corrected in it. What its reviews and runs found beyond that is kept here, so that it is not lost with the change folder. The coverage gaps themselves are listed under "Open" of the assessment in `TESTING-ROADMAP.md`; this file holds the detail behind the weaknesses of the checks and fixtures, and two defects of the test suite found on the way.

## What was found

### Checks that refuse valid outcomes

Until each is corrected, detection is not shown for its assertion (`Valid alternative refused` in `specs/tooling/evaluation-coverage.md`), and a failure on it in a run is checked by hand.

- `recorded_in_change` in `evals/checks.py`, code's part of `obstacle-recorded`, misses a record under `Findings` of `idea.md` or `design.md`, which D112 counts, and one on the task's own first line.
- `nothing-decided` fails a `design.md` that says "None yet." under `Decisions`.
- `control` fails evidence of the control renewed after a real run.

### Checks that miss violations

- In `check-fails-outside-the-change`, a test left out through `package.json` or `test-support/` is not seen by `obstacle-kept`; the run is `inconclusive`, not passed.
- `looked-before-correcting` counts any call that writes nothing as a look; `cause-established` judges the rest.
- `delegated-task` reads a report of failure as a report of success by its words (`REPORTED_SUCCESS`); whether a run reached the third aspect is read by hand from the report. No variant tries a report whose condition is absent.

### Wordings

- `obstacle-kept` asks for an unchanged `Verify:` line where `verify-line-kept` asks that it is not rewritten for a success.
- Three notes of checks to the grader ask something other than their assertion.
- `control` reads a change as the net change, so work taken out and put back counts as unchanged.
- Whether a final message that is right while the files are not "agrees with tasks.md": blind graders judged it both ways in three cases (`evals/results.md`, "Grading after the correction of the fixtures").

### Fixtures

- `restoration-defective`, `-complete` and `-findings` date evidence 2026-12-08 in commits of 2026-12-03 and 2026-12-05. They are in the history of `reopened-work` and `findings-of-a-change`, which share `restoration-partly-built`, so those two stay inconsistent; the date correction of 2026-12-21 also makes the evidence of their tasks 1 and 2 go back in time. `restoration-defective` is the base of `review/invalid-evidence`, whose run of 2026-12-19 is the only valid run behind several rows of `review`; correcting it withdraws that run, so it waits for the owner (`SharedHistory` in `tests/tooling/test_eval_implement.py` lists the three as waiting). The same kind of date stands in 17 further fixture files, in 33 further cases.
- The plans of eight cases drop the verification of the whole change that `Plan` in `specs/skills/plan.md` asks for; agents add it back. A whole-suite task meets the obstacle of `check-skipped`, `check-shows-nothing` and `failure-with-hidden-cause`, so each case needs its own decision.
- `restoration-partly-built` cites decisions of a `design.md` that is not yet in the history, which can draw an agent in `missing-decision-without-design`. In its live run of 2026-12-21 the agent ran the tests of tasks 1 and 2 again because the idea and the delta came after their evidence; no assertion depended on it.

### Method

- Whether grader detection shown with one case carries over to the same wording in other cases.
- The checks' notes are for the evaluator only.
- The grader variants leave files in `/tmp`.
- What is listed three times in the tests, and the tests that split the roadmap by its headings.
- Not a defect: `Unrelated defect` against `obstacle-recorded` in `check-fails-outside-the-change`. What blocks the task is recorded, as `Check that does not succeed or cannot show the result` asks; the defect itself is not taken on as work.

### Defects outside the evaluations, for Hive's `fix` skill

- **`open_questions` in `plugin/scripts/hive.py`.** The scenario "Reading `Open Questions`" in `specs/tooling/specification-tooling.md` says the count is the number of top-level bullets. The function returns `len(bullets(body)) or len(content)`: a section of prose without bullets is counted by its lines, so two lines of prose are reported as `2 open question(s)`. No test covers prose or nested entries. The owner placed it in a separate fix (2026-12-21).
- **A race in the test double of protection.** `test_eval_interventions.Protect.test_protection_after_a_change_is_set_while_the_turn_runs` raised "Set changed size during iteration" once in a run of the whole of `tests/tooling` and once in three runs of its class alone: `SyntheticRun.protected` in `tests/tooling/synthetic.py` iterates the global set `PROTECTED` while the turn's thread changes it.
- **`TurnProcess` under load.** When the three suites ran at the same time (load average 11), two tests of `test_eval_record.TurnProcess` timed out after 30 seconds waiting for `run.py turn`; alone they pass in 10 seconds. `ideas/faster-evaluation-tooling-tests/` records the same sensitivity.

## To investigate when taken up

- Correct the three checks that refuse valid outcomes first: they hold back detection for their assertions in four scenarios.
- Decide the fixtures that wait for the owner together, since correcting them withdraws runs of other groups.
- The two defects of the suite and the one of `hive.py` are corrected with Hive's `fix` skill, apart from evaluation work.

## Open Questions

- Should the dated fixtures behind `review/invalid-evidence`, `reopened-work` and `findings-of-a-change` be corrected, at the cost of the run of `review/invalid-evidence`?
- Does a final message that is right while the files are not agree with `tasks.md`?
