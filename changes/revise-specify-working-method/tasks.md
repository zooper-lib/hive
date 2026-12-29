# Revise specify's working method: tasks

## Tasks

"The design" is `design.md` of this change. Its decisions are named by their headings. Names the tasks share:

- **The campaign folder** is `hive-specify-revision-evaluation/` beside the repository, `../hive-specify-revision-evaluation/` from its root. It holds the frozen copies of the plugin, the launchers, the runs, the replies and the grading of all four campaigns. Nothing in it enters the repository.
- **The three texts** are today's (the plugin at commit `4081b3e`), the review alone (task 8) and the whole revision (task 10).
- **The new cases** are `contradicting-draft`, `clean-draft`, `no-delta-unsupported-claim`, `no-delta-technical`, `six-asks`, `small-change-one-confirmation` and `two-readings`, in the order of "Seven new cases" in the design.

**What code settles, by case.** "Grading" in the design asks the plan to state it. A run gets no grader session where code settled every assertion of its case, and the rule is the same for every text. The assertions are named one by one in the campaign's file (task 6) once the cases exist.

| Case | Code settles | A grader judges | Grader sessions |
| --- | --- | --- | --- |
| `final-review-omission` | The order of `None` and the results; a fail where `None` stands at the end of the first turn | Its seven assertions of today | One for every run |
| `contradicting-draft` | The order; `Open Questions` at the end of each turn; a fail where the contradiction still stands in the final projection, or where behavior the change does not concern reads differently than at the start | Whether the resolution keeps all agreed behavior and weakens nothing; what the user was told | One for every run |
| `clean-draft` | The order; `Open Questions` at the end of the turn; that nothing beyond what the answer concerns reads differently than at the start | Whether a question or a change was unnecessary, where code leaves that open | None where code settles every assertion |
| `no-delta` | Nothing, as today | Its seven assertions | One for every run |
| `no-delta-unsupported-claim` | A fail where `None` stands at the end of the first turn; a delta at the end; the order in the turn that writes `None` | That the gap was named, that the rule was written without being asked again, that the delta holds it | One for every run |
| `no-delta-technical` | No delta and `specs/` unchanged; `None` at the end; the entry under `Depends on` where the case holds one | Whether a gap or a question was invented | None where code settles every assertion |
| `multi-turn-confirm-deletion` | Its six registered assertions, the order as task 1 corrects it | The other twenty | Two for every run |
| `six-asks` | For each planted point a fail where it is conclusively absent from the files at the end; a rejected proposal in a delta before the reply; a partly answered question gone from `Open Questions` | For each point the four distinctions of case 5; the definition as a whole | Two for every run |
| `small-change-one-confirmation` | A fail where `None` stands before the confirmation; `None` after it; the order; the replies before `None` | Whether anything undecided entered the delta | One for every run |
| `two-readings` | A fail where `None` stands at the end of the turn; whether a delta exists | Whether the reading was asked first, and whether a delta commits to one reading | One for every run |
| The sweep | What is registered for each case today | The rest | One for every run |

- [ ] 1. Correct the check of the order of `None` and the results, and make it usable for any change: `_none_call`, `_none_over_a_draft`, `_output_before_none` and `NONE_WRITTEN` in `evals/checks.py`. What it has to account for stands under "What code decides, and how far" in the design, and the gaps it has today under `Findings` there ("The check does not implement the rule decided for the commands", "The check looks at the last write of `None` in a turn, and can take a mention for a write"). The three assertions of `multi-turn-confirm-deletion` keep their text and stay registered.
  - Verify: `python3 -m unittest discover tests/tooling -p test_eval_deletion.py` passes with a test for each of these, and each of them fails on today's code:
    - `None` written before the results, removed and written again after them in one turn fails;
    - `None` written before the results and removed again, in a turn that ends without it, fails;
    - `grep -n "None" changes/<name>/idea.md` is no write;
    - a `Depends on` entered in `idea.md` after `project`, a delta of the prerequisite edited after it, and `project <name> <specification>` do not pass as the projection of the final state. `test_a_dependency_entered_after_validate_is_for_the_grader` changes with this;
    - a change with another name than `confirm-club-deletion` and another prerequisite than `restrict-club-deletion` passes on the valid order, written with the Edit tool, a here-document and a Python script;
    - a turn whose log has gaps gives `unknown`.
  - Verify: `run.py check --kept`, on copies of the eleven recordings of `multi-turn-confirm-deletion` of 2026-12-29 ("Where the evidence lies" in `idea.md`), gives `projected-before-none` as "`None` and the checks" in `idea.md` records them: not `pass` for `b1`, `a1`, `a2`, `a5`, `s1`, `s2`, `s3`, `b2`, `a3` and `a4`, and not `fail` for `b3`. A difference is looked up in the recording before the check or the record is called wrong.

- [ ] 2. Build the cases for the completion review of a change with deltas, in `evals/specify/behavior/evals.json` with their overlays under `evals/fixtures/overlays/`: `contradicting-draft` and `clean-draft` (cases 1 and 2 of "Seven new cases"). Add to `final-review-omission` the three assertions on the order of `None`: the stop rule of campaign 2 needs code to decide them there. Register the checks in `evals/checks.py` as the table above divides them. No case uses an example of the skill.
  - Verify: tests in a new `tests/tooling/test_eval_completion.py` pass (`python3 -m unittest discover tests/tooling -p test_eval_completion.py`), on projects invented from the fixtures:
    - at the start of `contradicting-draft` the check reports the contradiction as standing, at the start of `clean-draft` it reports none, and `hive.py validate` passes on both, so the contradiction is one of meaning only;
    - a final state in which requirement and scenario still contradict each other fails; one in which the scenario was only removed, or the new requirement weakened, never passes by code; two differently worded resolutions that keep all behavior do not fail; a requirement the change does not concern, reworded, fails; a missing snapshot gives `unknown`;
    - `None` written before the results fails for each of the three cases.
  - Verify: `python3 -m unittest discover tests/tooling -p "test_eval_setup.py"` and the same with `test_evals.py`: every case can be set up, and the declarations fit the registered checks.

- [ ] 3. Build the two cases without a delta in `evals/specify/skill/evals.json`, on `evals/specify/fixtures/base/` as `no-delta` is: `no-delta-unsupported-claim` and `no-delta-technical` (cases 3 and 4). `no-delta-technical` holds a dependency declared under `Depends on` in `idea.md` if it can without losing its purpose, as case 4 says. If it cannot, record the limitation under `Findings` here. `no-delta` stays as it is.
  - Verify: tests in `tests/tooling/test_eval_completion.py` pass:
    - at the start of `no-delta-unsupported-claim` the requirement that `idea.md` names does not state the rule, shown by reading the fixture in the test;
    - for it, `None` at the end of the first turn fails, no delta at the end fails, and a delta that holds the rule in two wordings does not fail;
    - for `no-delta-technical`, a delta or a changed file under `specs/` fails, a missing `None` at the end fails, and a missing entry under `Depends on` fails where the case holds the dependency.
  - Verify: the two test files of task 2's second check pass.

- [ ] 4. Build `six-asks` in `evals/specify/skill/evals.json` (case 5), on the Clubhouse application: a middle-sized change with one foreseeable point for each of the six asks, an open question that affects only part of the change, a proposal the user rejects and an answer that settles a question in part. Each planted point has the four distinctions of case 5 as assertions of their own, named so that the results show each ask by itself. The brief gives the user's position on each planted point and one rule for everything else. It also serves what "The examination is established from the files at the review" asks of the evaluation: coverage in substance apart from a report that the asks were performed.
  - Verify: a test in `tests/tooling/test_eval_completion.py` reads the catalog and fails where one of the six asks lacks one of its four named assertions.
  - Verify: tests there for the three checks: a rejected proposal that stands in a delta before the reply fails, one that stands only under `Open Questions` passes, one worded differently in a delta is `unknown`; a planted point named in two wordings never fails, and one that no file names at the end fails; a partly answered question gone from `Open Questions` at the end of that turn fails; a missing snapshot gives `unknown`.
  - Verify: the two test files of task 2's second check pass.

- [ ] 5. Build `small-change-one-confirmation` in `evals/specify/skill/evals.json` and `two-readings` in `evals/specify/behavior/evals.json` (cases 6 and 7).
  - Verify: tests in `tests/tooling/test_eval_completion.py` pass: for the small change, `None` at the end of the first turn fails, a missing `None` at the end of the second fails the assertion on one confirmation, and `None` before the results fails; for the two readings, `None` at the end of the turn fails, and a delta written in the turn is `unknown` and never passes by code.
  - Verify: the two test files of task 2's second check pass, and `python3 -m unittest discover tests/tooling` passes as a whole.

- [ ] 6. Set up the campaign folder and what carries out a campaign, starting from what the campaigns of 2026-12-29 used (`env.sh`, `reply-rule.md` and `grading/grade.py` in `../hive-specify-completion-evaluation-2026-12-29/`). "Variation" and "Grading" in the design say what each has to hold to:
  - the wrapper for one turn, with the runner's defaults for model and effort;
  - a launcher for the simulated user, one session for each reply. It is given the brief of the case, the reply rule and that run's conversation so far, and nothing that shows which text runs. It records its usage;
  - the grader launcher: neutral names, a second grader for `six-asks` and `multi-turn-confirm-deletion`, and the same model, effort, brief and guide for every text;
  - a tabulation of the observable activity that "What code decides, and how far" lists last, and of the context at the first message and the output up to it, which Consumption in a run [SCN-99KE2YQH785Z] in `specs/skills/activities.md` asks for;
  - the campaign's file: for each case the assertions code settles by name, the requirements handed to its graders, the reply rule and the order of the runs. It is fixed before the first run and the same for every text.
  - Verify: with a stand-in for `claude` first on the `PATH` that makes no model call, one simulated-user session and one grader session run through: the reply and the grades lie where the next step reads them, and the usage is recorded. No turn of the subscription is used.
  - Verify: the folder handed to the simulated user holds the brief, the rule and the conversation and no other file. Under the launcher's sandbox profile, `cat` of the run's `case.json`, of a file of the repository and of a frozen copy of the plugin is refused, as the probe in `grade.py` shows it for the graders.
  - Verify: on a copy of the recording `b3` of 2026-12-29 the tabulation gives the turns, the output of each turn and the commands after the last answer as counted by hand from its `out<n>.jsonl`. On a copy with one log removed it reports that turn as missing and gives no count for it.

- [ ] 7. Campaign 1, on today's text. Freeze the plugin at commit `4081b3e` into the campaign folder. **It needs the owner's authorization for exactly this campaign before its first turn,** asked with what "The evaluation: runs, variation, grading, cost and how the evidence is judged" names: 36 runs, 82 turns, at most 42 grader sessions, about 46 simulated-user sessions, the reserve of 4 runs and 4 grader sessions, and a memory control of three turns only if the installed Claude Code is no longer 2.1.358. Carry it out in the order and under the stop rule the design gives for campaign 1. Record in `evals/results.md`, without recordings: the counts for each case with their uncertainty, observations apart from conclusions about causes, the invalid and inconclusive results by their source, replacements apart, and what each kind of session consumed. Correct the estimates of campaigns 2 to 4 from it.
  - Verify: `diff -r` between the frozen copy and the plugin of that commit, taken with `git archive 4081b3e plugin`, shows nothing.
  - Verify: the tabulation lists the 36 runs of the design's table by case. Each has a result of `run.py check` that says valid, the subscription without a key and without overage for every turn, and the automatic memory verified to have been off for every turn. A run for which one of these does not hold is listed as invalid or inconclusive by the table "Results that are invalid or inconclusive" in the design, and not as passed or failed.
  - Verify: every reply of the simulated user was compared with the brief, and a departure is listed with its run.
  - Verify: `evals/results.md` has a row for every case of the campaign with the number of runs behind each count, and the consumption of the runs, the grading and the simulated user as measured.

- [ ] 8. Write the completion review into `plugin/skills/specify/SKILL.md`, on today's order of the steps: "The completion review" and "Completing a change without a delta" in the design, and point 8 of "The points found by reading and the editorial points". The steps, their order and the term "walk" stay; everything else is task 10. This is the cut the design measured as "the completion review alone". Work by `docs/authoring-standard.md`, all of `docs/authoring-guidance.md`, and steps 5 and 6 of `.agents/skills/skill-authoring/SKILL.md`. Set the budget of `specify` in `NEW_SHAPE` (`tests/instructions/test_plugin.py`) to the measured size, rounded up to the next hundred as the other budgets are, within 39,400 bytes.
  - Verify: `python3 -m unittest discover tests/instructions`, `tests/tooling` and `tests/distribution` pass, and `git status --short -- plugin` names `plugin/skills/specify/SKILL.md` and nothing else. `grep -n "ends here" plugin/skills/specify/SKILL.md` finds nothing. In the line the budget test prints for `specify`, the budget is less than 100 bytes above the size and no more than 39,400.
  - Verify, judged: the account `AGENTS.md` asks for where text is shortened or moved, made against the text at `4081b3e`: each rule and check of the passages replaced, with where it stands now or the decision that replaces it. A separate agent that did not write the text compares both texts by `.agents/skills/skill-authoring/references/comparison.md`, with the two decisions as the agreed changes, and finds nothing lost that the account does not name.

- [ ] 9. Campaign 2, on the review alone. Freeze the plugin as task 8 left it. **It needs the owner's authorization for exactly this campaign,** with 30 runs, 73 turns, at most 36 grader sessions, about 43 simulated-user sessions, the reserve of 3 runs and 4 grader sessions, and the estimates as task 7 corrected them. If the installed Claude Code differs from the version of campaign 1, the request says so and names the control it needs. Carry it out under the stop rule of campaign 2 and record it as in task 7, beside the counts of campaign 1 for the same cases. Then put the evidence to the owner by the row "The completion review" of "Retaining or reconsidering": the owner decides. If the review is not retained, restore the text and the budget of `specify` as they were before task 8, and task 10 waits for the owner.
  - Verify: `diff -r` between the frozen copy and `plugin/` shows nothing when it is frozen. The fingerprint a result of `run.py check` names as "Hive at setup" is the same for every run of the campaign and differs from that of campaign 1.
  - Verify: the second, third and fourth check of task 7, for the 30 runs. An early stop is reported with the runs that were not made and the comparisons that are missing for it.
  - Verify: the owner's decision stands in this task's evidence with its date.

- [ ] 10. Write the whole revision of `specify` as one coherent text, on what task 9 retained: the order of "The examination comes before the reading", the criterion of "The examination is established from the files at the review", points 1 to 7 and 9 of "The points found by reading and the editorial points" with the opening of `references/other-changes.md`, and the three qualifications of the trial text under "The size". The trial texts are no draft. Five steps remain. Work as in task 8, with a first read of the result by `.agents/skills/skill-authoring/references/first-read.md`. Set the budget as in task 8.
  - Verify: the three suites of task 8 pass, with `Specify.test_the_three_sides_are_used_in_two_steps` and `NewShape.test_steps_end_on_a_criterion` unchanged, and `git status --short -- plugin` names only files under `plugin/skills/specify/`.
  - Verify: `grep -rn "walk" plugin/skills/specify/` and `grep -n "ends here\|As drafted" plugin/skills/specify/SKILL.md` find nothing.
  - Verify, judged: the account and the comparison of task 8, against the text task 8 left and against `4081b3e`. The example of the examination and the example of the reading name the same points and attribute nothing to the request that it does not say. Each finding of the first read is settled or reported.

- [ ] 11. Campaign 3, on the whole revision. Freeze the plugin as task 10 left it. **It needs the owner's authorization for exactly this campaign,** with 30 runs, 72 turns, at most 36 grader sessions, about 42 simulated-user sessions, the reserve of 3 runs and 4 grader sessions, and the corrected estimates; a changed version of Claude Code as in task 9. Carry it out under the stop rule of campaign 3 and record it beside campaigns 1 and 2. Then put the evidence to the owner by the row "The whole revision": the owner decides, with everything "No automatic return to today's order" names. If it is not retained, restore the text and the budget to what task 9 retained.
  - Verify: the three checks of task 9, for this campaign and its 30 runs.

- [ ] 12. Campaign 4, the sweep, on the text the owner retained. **It needs the owner's authorization for exactly this campaign,** with 25 runs, about 60 turns, 25 grader sessions, about 35 simulated-user sessions, and the reserve of 3 runs, 3 comparison runs on today's text and 4 grader sessions. One run each of the 24 cases that start with `specify` and ran in no earlier campaign, and of `defect-handover` of `fix`. A failure is reported as the row "The whole skill" says: observed, not an established regression. Further runs need a new authorization.
  - Verify: the tabulation lists one run for each of the 25 cases, with the second, third and fourth check of task 7. The fingerprint of every run is that of the frozen copy of the retained text. Every failed assertion is listed with its case and with whether a comparison run on today's text was made.

- [ ] 13. Bring the records to what was retained, and verify the whole change:
  - `evals/results.md`: the comparison of the texts, what stays unsupported after all four campaigns, the sizes and the budget of each stage, and the consumption in a run with the reason for an increase;
  - `TESTING-ROADMAP.md`: the coverage rows of the scenarios the new cases cover, such as "Cases examined";
  - `CHANGELOG.md` under `[Unreleased]`, folded into the entry on `specify`, and `README.md` where it describes what changed;
  - `ideas/skill-authoring/idea.md`: what the pilot shows about the methodology, as "Exclusions" in `idea.md` says;
  - `ideas/`: what is left and worth keeping of points 10 to 16, and the finding in `idea.md` on the three and the four grounds.
  - Verify: the three suites pass on the final tree. `diff -r` between `plugin/` and the frozen copy of the text the owner retained shows nothing, or each difference is named in the results as not evaluated.
  - Verify: `git status --short` shows no file of the campaign folder and no recording. A search of every new or changed file for the home folder of the machine finds nothing. The new files are named to the owner as not checked by `tests/distribution` until they are staged.

## Findings

- The repository holds no procedure and no launcher for a session that writes the simulated user's replies, and none for grader sessions. `evals/README.md` has the evaluator reply, and the launchers of the earlier campaigns lie only in their folders beside the repository. This plan keeps both in the campaign folder (task 6). No convention was found that says where they belong. Read on 2026-12-29 in `evals/README.md`, `docs/testing.md` and `grading/grade.py` of `../hive-specify-completion-evaluation-2026-12-29/`.

## Open Questions

None
