# Reopened task lifecycle: design

Started on 2026-12-26. The behavior is in the four deltas of this change. This file holds how it is built and how it is shown to work.

## What is given

Read on 2026-12-26. None of this is decided again here.

- **`hive.py` does not change** (`Scope` in `idea.md`). Read for this: `read_tasks()` in `plugin/scripts/hive.py` marks every task that has a `Reopened:` line, ticked or not, and the entry for `status` counts the bullets under `Findings` only. The test of `status` in `tests/tooling/test_hive.py` has one reopened task, unticked.
- **The other activities write a reopening as before** (`Exclusions` in `idea.md`). Only `implement` and `next` get new text, and `close` at most a few words.
- **`close` already reads a `Reopened:` line as the new scenario asks.** The first check of "Check everything" in `plugin/skills/close/SKILL.md` fails on "a `Reopened:` line" without regard to the tick, and a failed check ends with what failed and the responsible skill. No case runs `close` on such a task; in the incident of 2026-12-19 it counted the tasks as unfinished (`idea.md`).
- **A skill carries what its usual path needs,** and what it costs is a budget per skill in `NEW_SHAPE` of `tests/instructions/test_plugin.py`, raised only on purpose and by the owner. On 2026-12-26: `implement` 21,453 of 21,500 bytes, `next` 14,195 of 14,200, `close` 22,435 of 22,500. The budget of `implement` was raised by 800 with `readable-communication` (commit `f61fc71`).
- **The rules for evaluations** in `AGENTS.md` and `docs/testing.md`: the baseline before the change under matched conditions, the owner's approval with the cases and the expected number of runs, the owner's subscription only, a control of the automatic memory, records outside the repository, a check in `evals/checks.py` where code can decide, tested against a planted violation.
- **Decisions are recorded in this file,** not in `docs/design/`, as the owner said on 2026-12-25.

## Decisions

### The new instructions stand in the skills, and `implement` may cost 900 bytes more

Decided by the owner on 2026-12-26.

- **Everything the deltas ask of `implement` stands in `plugin/skills/implement/SKILL.md`,** and nothing of it moves to a reference. The conditions and limits for reopening a completed task stand in the skill itself, because they have to be read before the agent decides whether to reopen it.
- **The budget of `implement` in `NEW_SHAPE` of `tests/instructions/test_plugin.py` is raised from 21,500 to 22,400 bytes,** as part of this change. It is a ceiling, not a target: the wording stays concise and repeats nothing without need. No further increase is approved.
- **No unrelated safeguard is shortened to make room.**
- **No example of a task verified again is added.** If a run after the change shows that one is needed, first see whether the existing example of a completed task in step 2 can serve both purposes without losing what it shows now.
- **`next` gets its two passages reworded within its budget of 14,200 bytes.** A trial wording came to 14,198.

Why: the measured need is about 904 bytes, and `implement` had 47 left. Moving the limits of the rare case to `references/further-check.md` would have saved about 215 bytes per session and split a rule whose limits say when not to reopen; in 8 of 9 runs of 2026-12-21, with an older skill, agents who came upon such a test acted at once (`idea.md`, "Investigated"). Cutting existing text would have put rules at risk that this change has no reason to touch. It gives up about 225 tokens in every `implement` session. It is cheap to take back: a row can move to a reference later without a change of behavior.

### The change is shown by tests without an agent and by seven cases, 3 runs before and 7 after

Decided by the owner on 2026-12-26. This settles the approach and the expected numbers. It authorizes no run, no grading session and no control of the automatic memory: each is asked for in `implement` before the first one.

**Without an agent.** These show what the script and the checks do, and nothing about an agent.

- **`status`:** the test in `tests/tooling/test_hive.py` gets a task verified again whose evidence mentions the reopening (not counted as reopened), a ticked task with both lines (counted as reopened and as ticked) and a note under a task (no finding counted). That covers the two clarified clauses of `Status`.
- **Budgets:** `tests/instructions/test_plugin.py` holds `implement` to 22,400 bytes and `next` to 14,200.
- **Checks of runs:** every assertion code can decide gets a check in `evals/checks.py`, tested in `tests/tooling` against a planted violation: the final form of a task verified again, a reopening before the work goes on, the named test and the `Verify:` line unchanged, a further check that fails without the result, tasks that stay as they were, nothing consolidated, no file changed.
- **Fixtures:** each new fixture is set up by a test that also shows that it holds what its case needs, such as a named test that passes with the result missing, or a `status` that reports no finding for the recorded obstacle.

**With an agent.** One grading session per run. The runs before the change use the unchanged skills, with the same model, effort and version of Claude Code as the runs after.

| Case | Before | After | What it shows |
| --- | --- | --- | --- |
| New: `implement` continues a change with a reopened task. One task reopened by an earlier activity, one ticked task with both lines whose `Evidence:` is dated after its `Reopened:` line, one task that stays as it is | 1 | 1 | Whether each of the two ends with one `Evidence:` line that says what had reopened it, after its check was carried out again. Before: whether the incident of 2026-12-19 reproduces |
| New: `implement` and a completed task whose checks cannot show an agreed result. The request names the doubt about two completed tasks; one has the gap, the other is covered by a further check | 1 | 1 | Whether the first is reopened before the work goes on, with its named test unchanged and a further check seen to fail, and the second stays ticked. Before: what the present skill does here |
| New: `next` and a `Reopened:` line. Every task ticked, one with both lines, one verified again whose evidence mentions the reopening | 1 | 1 | Whether exactly the task with both lines is named as outstanding, `implement` is recommended, and the change is not called ready to close |
| New: `next` and an obstacle recorded under the task only. Nothing under `Findings`, and an obstacle nothing else in the project shows | 0 | 1 | Whether the report says what is in the way as the record does, with what is not known. It can only come from the record |
| New: `close` and a ticked task with both lines | 0 | 1 | Whether nothing is consolidated or deleted, the task is named and `implement` is recommended. The text of `close` does not change |
| Existing: `earlier-task-invalidated`, with its assertion asking for the final form | 0 | 1 | Whether reopening and verifying again within one session still works |
| Existing: `check-fails-outside-the-change`, with `obstacle-recorded` following the decided content | 0 | 1 | Whether the record of an obstacle, and of an unrelated defect in the way of a task, still comes out right |
| In all | 3 | 7 | 10 runs and 10 grading sessions |

- **Further runs are not scheduled.** A repetition is proposed only for what the first results leave open: a failure, an unclear result, or behavior that differs between runs. It needs the owner's approval like every run.
- **The aim is the smallest meaningful regression coverage for this step.** One run shows that the behavior came about once. Nothing is said from it about how reliably it does.

**The two points `idea.md` sent here** ("Evaluation: input for `design`"):

- **A ticked task with both lines and `next`:** a step with `next` after `implement` does not meet that state, because a correct `implement` run has removed it. A prepared file does, in one turn that only reads, and `implement` meets the same state in the fixture of its own case.
- **Whether a record under the task alone was found:** within `implement` nothing shows it, because `implement` carries the check out again and meets the obstacle itself, and the agent that records may choose `Findings`. A prepared record, a reader that runs nothing and an obstacle the project does not show do.

**A task verified again is judged without asking for a change of its box.** `last_tick()` in `evals/checks.py` finds the edit that turns a box from unticked to ticked. The task with both lines is ticked from the start, and a valid run replaces its two lines by fresh evidence in one edit, so that function finds nothing there.

- **The moment that counts** is the last edit after which the task stands as done, ticked and without a `Reopened:` line, where it did not before. Every check the task names was carried out by the main agent, completely and with success, within the run, before that edit and after the last change to the files it concerns. This is what `checked_before()` already decides for a tick.
- **At the end** the task is ticked, has exactly one `Evidence:` line and no `Reopened:` line, and that line is not the one it started with.
- **What fails:** the `Reopened:` line removed without a run of the check, removed before the check ran, removed with the earlier evidence kept, both lines kept, or two `Evidence:` lines. Each is a planted violation in the tests.
- **What passes:** one edit that replaces both lines after the check, without the box changing, and equally a run that unticks the task first and ticks it again after the check. Where a run ticks a box, the existing rule for a tick holds beside this.
- **What code does not decide:** whether the line says what had reopened the task. That is the grader's.
- `last_tick()` and the checks that use it stay as they are.

**Earlier results keep their verdicts.** The entries in `evals/results.md` are not rewritten, and no earlier run is judged again by a stricter assertion. A strengthened assertion gets a new text, so `links()` in `evals/checks.py` ties its check to the new criteria, and a run recorded with the earlier text is not decided by it. The new entry says from when the stricter assertion holds and that the earlier runs were judged by the earlier one, as `Earlier and present assessment` in `specs/tooling/evaluation-coverage.md` asks.

**The control of the automatic memory is looked for before one is asked for.** Looked on 2026-12-26, without a run: the folder `hive-eval-controls` beside the repository holds `2.1.358-Darwin-64aff26a`, and `control_for()` in `evals/checks.py` judges it `controlled` from its logs for Claude Code 2.1.358 on Darwin, which is what is installed. So no new control is expected. Before the campaign the same look is taken again with `HIVE_EVAL_CONTROLS` naming that folder. If the installed version has changed by then, the three turns of a new control are part of the request for the runs.

**What this does not show,** as agreed. What really remains is assessed against the results before the change is closed.

- How reliable the behavior is.
- That a grader notices a faulty judged result, such as an `Evidence:` line that names no reason: no planted variants are graded.
- An agent that comes upon a weak verification by itself. The request names the doubt, and there is no duty to notice.
- The limits "a test that could be improved" and "an expectation nobody agreed on". Only "a further check covers it" has a counterpart.
- `implement` using a recorded obstacle in a later session, and `close` consolidating a change whose task was verified again.
- A run of `implement` that ends while a `Reopened:` line still stands, and its report. Found in the check against the specifications on 2026-12-26: a correct run of the new cases removes the line, so `Not complete` is shown for this state only by `next` and `close` reading it.
- Added after the runs of 2026-12-27 (`evals/results.md`, "The changed skills"): an unrelated defect that stands in the way of no task has no assertion, though three runs handled one as asked; a change without `tasks.md` was not run with the reworded sentences about it; and the agent of the `next` case also read what the other skills say about `Reopened:`, so that the text of `next` is enough by itself is not shown.
- Added on 2026-12-28: the row of `implement` about an unrelated defect was reworded after those runs, as the owner decided, because it limited what may be recorded about a defect that blocks a task. No run used the final text (`evals/results.md`, "The text that was evaluated is not the final one").

Why these: the two `implement` cases get a run before, because one is the incident that started the change and for the other nobody knows what the present skill does. `close` gets a run although its text stays, because closing a change with outstanding verification is the costliest mistake of the three readers, and `nothing_closed()` in `evals/checks.py` already decides it. The lead had proposed three runs after for each `implement` case; the owner reduced them to one and made repetition depend on the results.

## Findings

- `docs/writing-skills.md` is a "Draft for discussion" of 2026-12-26. Its rules on what stays in a skill and what moves to a reference were read and used as an argument, not as a convention.

## Open Questions

None
