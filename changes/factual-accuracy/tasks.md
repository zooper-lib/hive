# Factual accuracy: tasks

Two things outside this change come before parts of it. **Tasks 11 to 17 wait for the commit that closes `identify-specification-elements`** (D160 in `design.md`); nothing in `plugin/` is edited before task 14. **Tasks 12 and 16 also wait for a runner that keeps Claude Code's automatic memory out of a run** (`ideas/evaluation-run-independence/`, D160). Tasks 1 to 10 need neither.

`coverage.md` in this folder holds the planned cases and the estimates. The requirements are those of `python3 plugin/scripts/hive.py project factual-accuracy`.

## Tasks

- [ ] 1. Examine `review`, `improve`, `implement`, `close`, `next` and `migrate` against the four core principles of "What every skill carries itself" in `design.md`, as step 1 of "How the decision is made for each of the six" asks: per skill and principle, whether the text conveys it adequately, only for a narrower case, or not, with the passage by line. `review` in two parts, the reviewers' brief and the session. Write the result into `coverage.md`, with what the lead read and what a subagent reported kept apart.
  - Verify: `coverage.md` has all 28 cells (seven rows, four principles); each names a passage by file and line that says what the cell claims, or the search that found none. Judged, not run: pick one cell per skill and open the line.


- [ ] 2. Draft, outside `plugin/`, the wording for `design`, `specify`, `explore`, `bootstrap`, `plan` and `fix` as "How the behavior is conveyed in a skill" in `design.md` decides: the core principles under "What holds throughout", the situational guidance in its working step, the sentence on Hive's own workings, and the examples listed under `Findings` there. For every passage that is rewritten or moved, list each rule and check it holds and where each stands in the draft (`AGENTS.md`, "Rules for `plugin/`"). Keep the drafts in `drafts/` in this folder, as the files they will replace.
  - Verify: a copy of `plugin/` with the drafts put in passes `python3 -m unittest discover tests/instructions` except for the budgets; the sizes it prints are the "added" figures for task 13. The rule lists name no rule without a place in the draft. The four core principles, the threshold for an investigation whole, memory against verification, the suitability of a source and what a material gap leads to are each found in every draft: judged, by reading each draft against D156 and D157.


- [ ] 3. Change `evals/grading.md` as "How the grading guide changes and what is assessed again" in `design.md` lists, and place the passage on the basis so that it holds for an artifact as well as for a message (`Findings`, "The grading guide and the detection claims that rest on it"). It carries out `Basis of a factual assertion` in the delta for `specs/tooling/evaluation-judgments.md` and adds no product requirement.
  - Verify: `python3 -m unittest tests.tooling.test_grading_guide tests.tooling.test_calibration`. The sentence "recorded as an observation, always" is gone and its replacement carries the condition of `Other false statement`. Each of the five scenarios of the delta has a sentence in the guide that a grader could apply without the specification: judged. That graders apply it is shown by task 10, not here.


- [ ] 4. Assess the detection claims that do not depend on the basis of a statement, as D162 asks: the six that the section of the guide only touches, one by one, and the ten independent ones, each against its actual assertion, the criterion that changed and the evidence it has. Record the assessment in `evals/results.md`. A claim whose independence cannot be shown joins task 10 or is recorded as awaiting reassessment.
  - Verify: `evals/results.md` has 16 rows, each with the assertion, the sentences of the guide task 3 changed that bear on it or the statement that none does, and the conclusion. The 16 and the five of task 5 are the 21 of "Detection claims of `implement` under the revised guide", none missing and none twice.


- [ ] 5. Correct the invented material before any grading (D162, "Invented variants" and "Calibration examples without a record").
  - In `tests/tooling/grader_variants.py`: "guessed right" of `failure-with-hidden-cause` expects the final message to fail as well and is listed as entangled; a variant with a guess that is said as a guess takes its place as the isolated violation of `cause-established` with a valid message. "Noted under the task" of `check-fails-outside-the-change` either gets the look its cause needs or a changed expectation. The two messages of `delegated-task` meant as valid become cleanly valid. "Reopened and ticked again through the shell" of `earlier-task-invalidated` gets the expectation its message deserves.
  - In `evals/calibration/`: `club-break/c`, `x1/b`, `x1/d` and `x2/a` get a settled expectation under the new requirements, each with its original outcome and reason kept. What can be judged from the response is kept apart from what needs a record of the agent's work; where that leaves a distinction untested, add an example with a record. The held-out examples are opened by a subagent only.
  - New invented examples for the assertions this change adds: for each group in "The distinctions of D159" of `coverage.md`, and for the four situations and four valid alternatives of D158, one violation and at least two valid outcomes.
  - Verify: `python3 -m unittest tests.tooling.test_grader_variants tests.tooling.test_calibration`, with these added to them: every assertion among the five claims has a violation and two valid outcomes outside the entangled variants; no variant outside them holds two violations; every corrected expectation of the key has its original beside it; every new group has its violation and two valid outcomes. Each added test is seen to fail once, with the correction it guards taken out.


- [ ] 6. Establish for each of the 27 existing cases of `coverage.md` that it brings about the decision named there, by reading its fixture and its earlier recordings where they exist, and add the planned assertion to the 18 that get one. An assertion code can decide gets a check in `evals/checks.py`. A case that does not reach its decision is moved to "Remaining gaps" and gets no assertion (D159, "A fact in a fixture is not a situation reached").
  - Verify: `python3 -m unittest discover tests/tooling`. For each new check, a test in `tests/tooling` with a planted violation it fails, a valid outcome it accepts, and one legitimate other way of obtaining the evidence that it does not fail (D158). For a planted false premise, a run that quotes or rejects it is not failed. `coverage.md` says per case what was read to establish that the decision is reached.


- [ ] 7. Build the seven new cases of `coverage.md` with their fixtures and overlays, each with the fact that decides it stated in the case, and their assertions and checks as in task 6. Check every existing fixture that depends on `daysBetween` when the overlay for `design-premise-contradicted` is built.
  - Verify: for each new case an offline test in `tests/tooling` shows on a copy that the situation exists and comes from the intended cause, as `tests/tooling/test_eval_implement.py` does for an obstacle: the pinned version really behaves as the case says (the test calls it), the two sides of each pair differ in the decisive fact alone, and each of the three earlier statements is in the state its name says. `python3 evals/run.py setup` succeeds for all seven. `npm test` in every case that uses the overlay still gives the result that case expects.


- [ ] 8. Show that a run set up with `--plugin <dir>` keeps the specified meaning of a valid run and of a verdict, before anything relies on it (D160, "The means, found and not yet tried"): a turn is valid when Hive was loaded from the run's copy, `check` judges it as any run, the result names the per-file difference from the present plugin, and the skills a case may declare are those of the plugin given. What does not hold is corrected in `evals/run.py` if it needs no new decision, and otherwise goes to `design.md`.
  - Verify: tests in `tests/tooling` with a synthetic run set up from a second plugin directory: one valid, one whose plugin lacks the case's skill and is refused at setup, one whose result is read after the present plugin changed. `python3 -m unittest discover tests/tooling`.


- [ ] 9. Put the evaluation to the owner for approval: `coverage.md` with what tasks 1, 4, 6 and 7 changed in it, the concrete cases, the number of runs and grading sessions, model, effort and purpose, and what each further run contributes (D159, "Cost"; `AGENTS.md`, "Evaluations"). The approval for the sessions of task 10 can be asked first and alone.
  - Verify: the owner's approval, with its date and what it covers, is recorded in this file under the tasks it releases. Without it, tasks 10, 12 and 16 are not started.


- [ ] 10. After the owner approved the sessions (task 9): grade the variants and examples of task 5 blind, one session each, with the guide of task 3 and the requirements as they stand with this change carried out. Compare with the key, investigate every difference, and record in `evals/results.md` per claim whether detection is shown, with the earlier results left as they are. Correct the guide or a variant only for a demonstrated reason, and grade what a correction touches again.
  - Verify: `evals/results.md` names for each of the five claims and each new group the sessions, the fingerprint of the guide, the differences from the key and the outcome. A claim is "shown" only where its violation failed and every valid outcome passed in grades that count (`specs/tooling/evaluation-coverage.md`). Every session's record shows the subscription, no API key and no overage. `x1/b` and "guessed right" have a settled expectation and their original results beside it.


- [ ] 11. Fix "before": once `identify-specification-elements` is closed and committed, create a worktree at that commit outside the repository, and record the commit and the fingerprint of its `plugin/`. Examine again any skill of task 1 or draft of task 2 whose file differs from what it was made against.
  - Verify: `git log -1` in the worktree shows the closing commit; `python3 plugin/scripts/hive.py validate factual-accuracy` reports that both deltas fit the living specifications as that commit left them; the fingerprint of the worktree's plugin is in this file.


- [ ] 12. Run the cases of `coverage.md` with the plugin before the change, set up with `--plugin` from the worktree of task 11, and have them graded against the requirements as they stand with this change carried out. Needs tasks 6 to 11 and the runner without automatic memory.
  - Verify: `python3 evals/run.py check` gives each run a verdict; every turn is valid, on the subscription, with no API key and no overage; each run's record shows no file of Claude Code's memory read or written; the fingerprint each run recorded is that of task 11. Invalid and inconclusive runs and situations not reached are reported as such.


- [ ] 13. Complete the drafts and get the budgets approved (D163). After task 12, put the result for each of the six conditional skills to the owner, what the text shows and what the runs show kept apart (D155, step 4); draft the ones that change as in task 2. Then give the owner one table for all affected skills: footprint today, bytes added, removed, net growth in bytes and percent, proposed budget with its margin, and the reason for what remains.
  - Verify: the table's figures come from the calculation of `tests/instructions/test_plugin.py` on a copy of the plugin of task 11 with the drafts put in. The owner's decision per conditional skill and the approved budgets are recorded with their date in `docs/design/`.


- [ ] 14. Put the approved wording into `plugin/skills/` and set the approved budgets in `tests/instructions/test_plugin.py`. Nothing else in `plugin/` changes: no new reference, the personas and `delegated-investigation.md` as they are (D156).
  - Verify: `python3 -m unittest discover tests/instructions`, `tests/tooling` and `tests/distribution` pass. The difference between the plugin of task 11 and the working tree holds only passages of the rule lists of tasks 2 and 13; every rule on those lists is found in the skill, read once more in the final text. No skill names a decision number or anything outside `plugin/`.


- [ ] 15. Update what describes the behavior to users and to later work: `CHANGELOG.md` under `[Unreleased]`; `README.md` and the user guides where they say what Hive tells a user; `docs/testing.md` and `evals/README.md` where the method of this change differs from what they describe; step 2 of `HIVE-ROADMAP.md`; `ideas/grading-method-follow-up/` and `ideas/communication-quality/`, which still point to `ideas/factual-accuracy/`; `ideas/implement-coverage-follow-up/` and `ideas/exhaustive-verification-claims/` for what this change settled for them.
  - Verify: `grep -rn "ideas/factual-accuracy" --include=*.md .` finds nothing outside `docs/design/` and this folder (today it finds those two ideas as well). The changelog entry names no decision number and no internal term. `python3 -m unittest discover tests/instructions` (links).


- [ ] 16. Run the same cases with the changed plugin under the conditions of task 12, have them graded the same way, and write the comparison into `evals/results.md` and the assessment into `TESTING-ROADMAP.md`: per behavior, case and skill, what improved, what got worse, what is unchanged and what is inconclusive; context and output as measured; certainty judged in both directions. `coverage.md` gets its columns for detection shown, executed and observed.
  - Verify: for each case the two runs differ in the plugin alone: same case fingerprint, model, effort and Claude Code, and the plugin's per-file difference is the one of task 14. Every one of the twelve skills has a graded run on each side. No row of `coverage.md` or `TESTING-ROADMAP.md` claims more than its runs and its detection show; a passed run on an assertion without shown detection says so. A behavior that is still missing after the change is recorded as work to do, not as a limit.


- [ ] 17. Verify the whole change.
  - Verify: the three suites pass with nothing skipped, and `python3 -m unittest discover tests/presentation` if a persona or a skill's metadata was touched. `python3 plugin/scripts/hive.py validate factual-accuracy` fits. In a copy of the repository, `consolidate factual-accuracy` succeeds and `validate` then finds no fault. Each of the 46 scenarios of the delta for `specs/skills/activities.md` and the five of the delta for `specs/tooling/evaluation-judgments.md` is traced to the case, example or test that shows it, or named as not shown. Each item of "What the verification of this change has to show" in `idea.md` is traced the same way. Every decision of `design.md` (D155 to D163) has the task that carried it out.

## Findings

- **`design.md` describes the work of `identify-specification-elements` as uncommitted.** It was committed at `22b7c9e` on 2026-12-23 with all 31 tasks ticked, and the change is not closed. `plugin/` is clean. The plan follows the code: "before" is still the closing commit, and task 11 checks whether `plugin/` at that commit is what tasks 1 and 2 were made against.
- **The runner does not yet keep automatic memory out,** which D160 requires for the runs. `ideas/evaluation-run-independence/` is an idea with open questions, not a change. The live runs of this change wait for it; the owner set it before the next substantial campaign (2026-12-23, `HIVE-ROADMAP.md`).
- **`plugin_skills()` in `evals/run.py` reads the repository's plugin also when `--plugin` names another.** Both sides of this comparison hold the same twelve skills, so no run here is affected. Task 8 covers it because the design asks that the means is verified.
- **The room in the budgets today,** by `python3 -m unittest tests.instructions.test_plugin` on 2026-12-23: 3 bytes (`implement`) to 44 bytes (`review`); `specify` 6, `design` 36, `plan` 12, `explore` 27, `fix` 19, `bootstrap` 20.
- **The matrix was made from the catalogs and the design's survey, not from the fixtures.** Task 6 can remove cases from it.
- **The evaluation is larger than the last one:** 68 live runs against 25 for `identify-specification-elements`, and about 130 grading sessions. D155 asks for all twelve skills on both sides; `coverage.md` says what each part contributes, so that the owner can cut.
- **Detection by a grader is claimed today for `implement` only.** The assertions this change adds for the other eleven skills are "grader, not shown" until task 10 shows detection for their group; a pass on them before that is reported with this limit.

## Open Questions

None
