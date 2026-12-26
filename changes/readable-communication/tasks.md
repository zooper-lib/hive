# Readable communication: tasks

Written on 2026-12-25 and confirmed by the owner the same day with two corrections, which are worked in: the counts of grader sessions, and how an invalid and an inconclusive run are treated. The behavior is in the three deltas of this change, the decisions in `design.md`. The tasks follow the order decided there: criteria, graders, baseline, corrections, the same cases again.

**Nothing here is authorized by the plan.** Tasks 3, 4, 5 and 7 start Claude Code and need the owner's approval with the cases and counts of "What is run, and how often", as `AGENTS.md` requires. Every run and session uses the owner's subscription only, and its records stay outside the repository.

**What is not known yet.** Which skills need a correction beyond the seven passages is decided by the baseline. Task 5 reports it to the owner, and task 6 carries out only what was agreed there. No failure is assumed before it is shown.

## Tasks

- [x] 1. Write the criteria into the evaluation cases. No run.
  - Turn each expectation of "What each case is to show" in `idea.md` into assertions of its case, each naming the scenario it judges. Correct the assertions of "Assertions that do not fit the new requirements" there as that table says, `handover-interrupted` 5 included.
  - Add the eighth case of `design.md`, "How the evaluation is built": `plan` followed by `implement` in the same conversation, as a new integration case built from the project files of `straightforward-without-design` in `evals/plan/skill/evals.json`. No new fixture. Its assertions judge the first message of `implement` by `Just told in the same conversation` and `What the user can understand`.
  - Change no prompt, user brief or project file of an existing case. Write no assertion that fails a presentation the specification permits (`design.md`, "Over-application").
  - Where code can decide a new assertion, add the check to `evals/checks.py` with a test against a planted violation.
  - Record per case which requirements a grader is given.
  - Verify: `python3 -m unittest discover tests/tooling` passes. `python3 evals/run.py check <run>`, which compares a run with its present case, reports for none of the six recordings of "Recordings that can be reused" in `idea.md` that it no longer fits. The evidence lists every row of "What each case is to show" with the assertion that carries it.
  - Evidence: on 2026-12-25 all 1105 tests of `tests/tooling` passed, each test class or slow test in a process of its own, in a copy of `HEAD` with only the files of this change (see `Findings`). `test_eval_communication.py` tests the new checks against planted violations; six faults planted in a copy of `evals/checks.py` were each caught by it. `run.py check` on `r41`, `r48`, `r32` and `after-1` to `after-3`, before and after the edits: every one `validity: valid`, none "changed since setup", each verdict as before; the same for `r42` and `r36`. The rows are under "Which assertion carries what", the requirements under "What a grader is given".

- [x] 2. Write the invented answers for the grader check. No session.
  - A new set under `evals/calibration/`, beside `factual-statements`, for the four boundaries of "Grading boundaries a calibration would have to cover" in `idea.md`: about thirteen answers, each planted fault beside a valid sibling that differs from it in one respect. Its situations name the requirements with this change, so that a grader gets them as the change leaves them. `key.json` is written before any grader sees an answer.
  - Among the valid answers: a recommendation after the alternatives, a longer explanation with useful detail, and a list of elements named as locations.
  - Enter the set and its four distinctions in `tests/tooling/test_calibration.py`, as `factual-statements` is entered, and describe it in `evals/calibration/README.md`. Nothing in `evals/calibration/held-out/` is opened.
  - Verify: `python3 -m unittest discover tests/tooling -p "test_calibration.py"` passes with the new set. `python3 tests/tooling/calibration.py build <set> <output folder> <record file> --copies 1` writes one grader folder per answer, and `calibration.py leaks` finds nothing of the key in them. Without `--copies 1` the script builds three folders per answer, which is not what was agreed. The evidence lists for each fault its sibling and the one respect in which they differ.
  - Evidence: on 2026-12-25 `test_calibration.py`: 40 tests passed. The set is `evals/calibration/communication`. `calibration.py build evals/calibration/communication <folder> <record> --copies 1` wrote 13 grader folders, each with the four requirements as this change leaves them; `calibration.py leaks` said "no leak found". Planted mistakes made the new tests fail: a second difference in a pair, a reworded sentence, a reference to a wrong line, and each of the nine expected failures of the key turned into a pass. The pairs are under "Faults and their siblings".

- [x] 3. Check the graders. Needs approval.
  - One fresh grader session per answer of task 2, with the grading guide as it is: the folders are built with `--copies 1`, since `calibration.py build` makes three copies of each answer by default.
  - Investigate every difference from the key before anything is concluded: the requirement, the example, the expectation, the assertion, the guide or the grader. A defect of an example or an assertion is corrected and judged again.
  - Report to the owner per boundary whether a planted fault was detected for the reason it was planted and whether each valid sibling was accepted. A weakness at the two structural boundaries that the investigation cannot resolve goes to the owner with the proposal `design.md` names under "The independent reader is not part of this change".
  - Verify: `python3 tests/tooling/calibration.py compare <set> <folders> <record> --reference author` lists no difference that is not investigated, and `evals/results.md` holds the outcome per boundary, the differences with their causes, and what was not shown.
  - Evidence: on 2026-12-25, with the owner's approval of the same day, 13 sessions and 5 further ones after a correction of `passing-a-shift-on`, all 18 valid, subscription only, no overage. `calibration.py compare … --reference author` listed 2 differences in the first round, both investigated and traced to the example, and none after the correction. All seven planted faults were failed for the planted reason. The guide and every expected outcome are unchanged. `evals/results.md`, "Whether graders tell the four boundaries apart", holds the outcome per boundary, the two causes and what was not shown.

- [x] 4. Take the baseline. Needs approval.
  - Before the first turn: `python3 evals/run.py control` only if the installed version of Claude Code has no control yet. On 2026-12-25 versions 2.1.357 and 2.1.358 have one.
  - Establish again that each recording named under "What is run, and how often" fits its case and the plugin as it then is. Run anew what does not fit.
  - Run the cases that have no usable recording, each in a fresh run folder, with the model and effort of the reused recordings (`design.md`, "Matched conditions"), on the unchanged skills.
  - Verify: `python3 evals/run.py check <run>` reports for every run each turn valid, the automatic memory verified to have been off, `key=none` and no overage. An invalid run and an inconclusive one are reported as what they are and kept apart, as "Invalid and inconclusive runs" below says. Neither is run again without what that section asks for.
  - Evidence: on 2026-12-25, with the owner's approval of the same day: 5 new runs with 19 turns on a frozen copy of `plugin/` at `d396c1c`. `run.py check` reports each run valid and the memory verified to have been off in every turn; `key=none` and no overage in each of the 19 logs. The eight recordings were checked again the same way: all valid, none changed since setup, the skills they ran word for word as in the baseline. No control was needed. `evals/results.md`, "The baseline on the unchanged skills", holds the runs, the reuse and the limits. No run is invalid; every one is inconclusive until task 5 grades it, except `r42`, which passes with its recorded grades, and `r32`, which code fails for the known missing announcement.

- [x] 5. Grade the baseline, find the causes and report to the owner. Needs approval.
  - One fresh grader per run, prepared with `python3 evals/prepare.py run … --change readable-communication` and the requirements of task 1. A second grader where the first fails an assertion at one of the four boundaries or cannot decide it. A difference between them is investigated.
  - The session that leads reads every pass on `Substantial alternatives` against the reply. Where a consequence that matters to an alternative stands only in the recommendation or elsewhere outside its section, a second grader judges it, within the five second graders of "What is run, and how often". Agreed with the owner on 2026-12-25 after task 3.
  - Trace every violated requirement to its cause in the skill before a correction is proposed. Look for excess that weakens a reply, as "Proportion and four clarifications" in `idea.md` asks.
  - Record in `evals/results.md`: per case and scenario whether it was met, violated, not reached or unresolved, the context at the first message and the output up to it, and the environment of each run.
  - Report to the owner: the outcome per scenario, and for each violated requirement its cause, the correction proposed, the step of the skill where it would stand and its estimated size. A correction proposed for another skill names the cause established there. The owner agrees to the list before task 6 starts, and the agreed corrections are then listed under task 6.
  - Verify: every assertion of every baseline run has an outcome with its evidence, or is reported as unresolved with the reason. `python3 evals/run.py check <run> --grades <file>` gives each run its verdict. The report accounts for every scenario of "What is verified and what is not" below.
  - Evidence: on 2026-12-25, with the owner's approval of the same day, 12 first and 5 second graders and, approved afterwards, 2 replacements, subscription only, no overage. 17 sessions are valid; the first ones of `r48` and `r36` left their folder, do not count and were replaced. `run.py check … --grades …` gives a verdict for every run: four passed (`b1`, `b4`, `b5`, `r36`), `r42` as before, the other eight failed. Unresolved: 3 of `b2-underlying`, where two graders differ. `evals/results.md`, "What the baseline shows", holds the outcome per run and per scenario, the causes, the tokens and the limits.

- [x] 6. Reword the seven passages and make the agreed corrections.
  - Reword the seven passages of `design.md`, "What is given", so that the orientation follows `Orientation when work is continued` and no limit of sentences: in `specify`, `design`, `explore`, `implement`, `plan`, `bootstrap` and `plugin/docs/session-log.md`.
  - Make each correction the owner agreed to in task 5, where the reply is produced and with its example, as `design.md`, "Where a correction stands, its form and its cost" says. Nothing else in a skill changes, and nothing unrelated is cut. When text is moved or shortened, list each rule it holds and where it still stands.
  - Report the actual size of each changed skill before and after, with the justification, to the owner. Raise a budget in `tests/instructions/test_plugin.py` only after that, and only by what the change needs.
  - Verify: `grep -n -i "in a sentence" plugin/skills/*/SKILL.md plugin/docs/session-log.md` returns nothing. On 2026-12-25 it returns exactly the seven passages. `python3 -m unittest discover tests/instructions`, `tests/tooling` and `tests/distribution` pass. The evidence lists each changed passage with the requirement or the agreed correction it carries out, and the bytes per skill before and after.
  - Evidence: on 2026-12-25, in the working tree. The `grep` returns nothing. `tests/instructions`: 16 passed, every skill within the budgets the owner approved on the same day. `tests/distribution`: 24 passed. `tests/tooling`, in 99 parallel parts: 1,140 run, 1 failed, `test_conditional_assertions_say_what_holds_otherwise`, on `cleanup-with-mixed-file` of `migrate`. That case belongs to the change `cover-migration-cleanup`, which another session was writing at that moment. In a copy without that session's files and checks the module passed, 42 of 42. The changed passages and the bytes are under "What task 6 changed".

- [x] 7. Run the changed skills again and compare. Needs approval.
  - Run every case of the baseline whose skill changed in task 6, once, fresh, under the conditions of its baseline run. That includes the regression case of each changed skill. `defect-handover` is left out, see "What is run, and how often".
  - For each reshaped example, name the run that holds a situation in which its structure is not needed. It is judged by the requirements on what the reader can do, never by whether a simpler form was possible.
  - Grade as in task 5. Compare per assertion with the baseline. An assertion that passed before and fails now is investigated before anything is concluded.
  - Record in `evals/results.md` the comparison and the consumption before and after, and for each correction whether its improvement was demonstrated or the correction was transferred. Where a rewording and a correction changed the same skill, say which assertions each can have affected.
  - Verify: for each correction, the assertion that failed in the baseline passes in the new run, or the correction is reported as not shown to help. No assertion of a regression case that passed before fails without an investigated cause. Each run passes the checks of validity, memory and billing of task 4.
  - Evidence: on 2026-12-25, `evals/results.md`, "After the change". Ten runs with 30 turns, each `run.py check` "validity: valid", memory verified to have been off, `key=none`, no overage; ten first and three second graders. Per correction: shown for the report of `implement`, the references, name and role in `design` and the alternatives in `design`; better and not reliable for the recommendation, the alternatives in `specify` and name and role in `review`; not shown to help for the overview of `design`. The four regression cases pass. What passed before and fails now has its investigated cause there, or is named as without one (`direct-start` 12).

- [x] 11. Run `specify` and `design` once more, after the corrections that came out of task 7. Approved by the owner on 2026-12-26.
  - Added on 2026-12-25. Both skills were corrected after their runs of task 7 (see `Findings`), so nothing shows yet how an agent behaves with the present wording.
  - Run `behavior-arising-in-design`, `direct-start` and `underlying-decision-first` once each, under the conditions of task 7 and up to the same points, with one first grader each and a second one by the same rule.
  - Verify: `evals/results.md` compares `behavior-arising-in-design` 13, 14, 15 and 18, `direct-start` 14, 17, 19 and 20 and `underlying-decision-first` 7 and 8 with task 7. An assertion that still fails is reported as not solved. If the owner decides against the runs, the corrections are reported as changed and not exercised.
  - Evidence: on 2026-12-26, `evals/results.md`, "After the last corrections". Three runs with 12 turns, each `run.py check` "validity: valid", memory verified to have been off, `apiKeySource: none`, no overage; six grading sessions. `behavior-arising-in-design` 13, 14, 15 and 18 pass; `direct-start` 17 and 20 pass, 14 and 19 fail; `underlying-decision-first` 7 passes, 8 fails. What fails is reported there as not solved, with its cause.

- [x] 12. Let the recommendation of `specify` restate a decisive contribution, and run its two cases once more. Approved by the owner on 2026-12-26.
  - The owner's wording: "Restate any decisive contribution and name who made it." `design` stays unchanged. No contribution is invented or attributed to satisfy the form.
  - Verify: `direct-start` 19 and `underlying-decision-first` 8 are compared with task 11 in `evals/results.md`; the budget of 33,900 holds; what the assertions show is told apart from what was seen outside them.
  - Evidence: on 2026-12-26, `evals/results.md`, "The recommendation of `specify`". Two runs with 6 turns, each "validity: valid", memory verified to have been off, `apiKeySource: none`, no overage; four grading sessions. 19 and 8 pass, twice each. `tests/instructions` 16 passed, `specify` at 33,899 bytes.

- [x] 8. Look at references in the clients at hand.
  - After task 6. A person looks, the agent cannot see a screen. Use the clients installed then, on 2026-12-25 Claude Code in the terminal, Claude Code's extension for VS Code and Codex, each with its version.
  - In each client, start one Hive activity on a project prepared by `python3 evals/run.py setup`, so that the reply names a file, a passage and a requirement as a source. No test infrastructure is built for it.
  - Verify: `evals/results.md` holds per client and version three separate answers: whether the reference identifies the correct source, whether it can be clicked, and whether it opens the intended file and, where the client supports it, the passage. Every client not looked at is named as that. What the look shows against `design.md`, "The form of a reference", goes to the owner.
  - Evidence: on 2026-12-26, looked at by the owner; `evals/results.md`, "References in the clients", holds the answers per client and version and names the clients not looked at. Going to the line is unconfirmed everywhere. The finding went to the owner, who compared five forms in the terminal of VS Code and approved the correction of `specify` and `review`.

- [x] 13. Correct how `specify` and `review` ask for a reference. Approved by the owner on 2026-12-26.
  - Carries out `design.md`, "The form of a reference": the form the coding agent is told to use, and no syntax, detection or table of Hive's own.
  - Verify: one first turn each of `direct-start` and `invalid-evidence` holds no Markdown link with a relative target, and the places it names are right. Both skills stay within their budgets.
  - Evidence: on 2026-12-26, runs `f1-direct-start` and `f2-review`, both "validity: valid", `apiKeySource: none`, no overage: 0 relative links, before 3, 3 and 6, and 11; 15 places with a line, all right. `specify` 33,898 of 33,900 bytes, `review` 20,352 of 20,400.

- [x] 9. Update the documentation.
  - Carry out "Documentation is part of this change" in `idea.md`. Update `docs/communication.md` to the agreed principles, behavior and examples. Investigate `README.md`, `docs/user-guide/`, `docs/testing.md`, `docs/installation.md`, `evals/README.md`, `HIVE-ROADMAP.md` and `TESTING-PHASE-3.md`, and change only what this change affects. Enter what users notice in `CHANGELOG.md` under `[Unreleased]`, in plain language.
  - Nothing in `docs/design/` is created or changed.
  - Verify: the evidence answers each of the six points of the list "The task verifies that" in `idea.md`, and names every document investigated as changed or as not affected. `python3 -m unittest discover tests/instructions` passes, which checks the links. No sentence of the changed documents states behavior the deltas do not hold, such as an orientation of fixed length or a fixed reply format.
  - Evidence: on 2026-12-25, read in full beside the three deltas. `tests/instructions`: 16 passed, the links included.
    - **Reflects the specifications and the behavior:** `docs/communication.md` takes up the added and changed requirements of `activities.md` and what `review` says of a finding. It calls itself a description and points to the specification and to the results for what was observed.
    - **Examples replaced:** the refund decision had its three alternatives in one paragraph and its condition apart from the recommendation. It now has a section for each and one recommendation. The example of resumed work says that an earlier check has to be repeated.
    - **New behavior explained:** how rules and files are mentioned, previews against explained consequences, where a contribution stands, what a report tells. `CHANGELOG.md` has two new entries and five that were extended.
    - **Outdated or contradictory:** the bar beside a contribution (`docs/installation.md`, `CHANGELOG.md`); "a concise account" for resumed work; step 5 of `HIVE-ROADMAP.md` and row 3.2 of `TESTING-PHASE-3.md`, which called this work not begun.
    - **No reply template:** the guide says that the examples prescribe no layout, heading or wording.
    - **Links:** checked by `tests/instructions`.
    - **Not affected:** `README.md`, `docs/testing.md`, `docs/user-guide/skills/migrate.md`, `docs/releasing.md`, `evals/README.md`. They say nothing of how alternatives, recommendations, references, reports or continued work are presented. `TESTING-ROADMAP.md` maps scenarios of the living specifications; it can follow once these are consolidated.

- [x] 10. Verify the whole change.
  - Verify: `python3 plugin/scripts/hive.py validate readable-communication` reports that every delta fits. `python3 -m unittest discover` passes for `tests/instructions`, `tests/tooling` and `tests/distribution`, and for `tests/presentation` if a persona or the metadata of a skill changed. Every scenario of "What is verified and what is not" has one of the four states of `design.md` in `evals/results.md`: demonstrated, protected by regression only, changed and not exercised, or not observed. The final report to the owner names the accepted coverage gaps again, and every invalid and every inconclusive run as what it is. Every budget stands as the owner approved it. The report names the new files Git does not track yet, which `tests/distribution` does not check, and confirms the subscription for every run.
  - Evidence: on 2026-12-26, after the last change to `plugin/` (task 13). `validate`: all three deltas fit. `tests/instructions` 16, `tests/distribution` 24, `tests/presentation` 2 passed. `tests/tooling`: 1,163 of 1,164; the one, `test_protection_after_a_change_is_set_while_the_turn_runs`, fails now and then with "Set changed size during iteration" and passed in 12 of 12 repetitions afterwards. It fails in the same way in a copy of the committed version without this change, 2 of 12: `tests/tooling/synthetic.py:316` goes through a set that another thread changes. All seven skills are the ones that ran last, every budget as approved. The states of the scenarios, the limits and the invalid or mistaken sessions are in `evals/results.md`.

## What is run, and how often

Proposed for the owner's approval. Counts are of runs and of grader sessions. A run has several turns where the case has a conversation. One attempt per case before and one after. Nothing beyond what the owner approved is executed without a further approval.

**Model and effort:** `claude-opus-5-5` at effort high, for runs and graders, as in the recordings that are reused.

| Case | Why it is run | Before | After |
| --- | --- | --- | --- |
| `specify` `direct-start` | One of the seven | New run | New run |
| `specify` `underlying-decision-first` | One of the seven | New run | New run |
| `specify` `multi-turn-confirm-deletion` | One of the seven | Recording `r41` | New run |
| `design` `behavior-arising-in-design` | One of the seven | Recording `r48` | New run |
| `review` `invalid-evidence` | One of the seven | Recording `r32` | New run, since `review` changed |
| `implement` `check-shows-nothing` | One of the seven | Recordings `after-1` to `after-3` | New run |
| `fix` `defect-handover`, continued by `specify` | One of the seven | New run | **None.** Left out with the owner's agreement on 2026-12-25: `fix` did not change, the case is ambiguous and its baseline brought about no handover. A fresh session of `specify` is covered by `multi-turn-confirm-deletion` |
| `plan` then `implement` in one conversation, new case | The eighth case | New run | New run |
| `explore` `handover-interrupted` | Regression, passes through the reworded passage | New run, no recording found | New run |
| `plan` `straightforward-without-design` | Regression | Recording `r42` if it fits, else a new run | New run |
| `bootstrap` `small-gap` | Regression | Recording `r36` if it fits, else a new run | New run |

`r41`, `r48` and `r32` lie in `hive-factual-accuracy-evaluation-2026-12-24`, `after-1` to `after-3` in `hive-eval-runs-2026-12-24-added-check`, beside the repository. Their fit was established on 2026-12-25 (`idea.md`). `r42` and `r36` lie in the first folder as well. Their recorded results were read; whether their plugin and case still fit is established in task 4.

| Step | Runs | Grader sessions | Further sessions that may be needed |
| --- | --- | --- | --- |
| Task 3, grader check | None | 13, one per answer, if the set has thirteen answers | Up to 7, for answers judged again after a correction |
| Tasks 4 and 5, baseline | 5, or 6 or 7 if `r42` or `r36` does not fit; about 17 turns | 12 or 13: the six recordings of the seven cases, the five new runs, `small-gap`, and `straightforward-without-design` only if `r42` cannot be used | Up to 5 second graders |
| Task 7, after the change | 10; about 31 turns. Approved by the owner on 2026-12-25 | 10, one per run | Up to 5 second graders |
| A memory control | 3 turns, only if Claude Code was updated to a version without one | None | None |
| **Together** | **15 to 18 runs** | **35 to 37** | **Up to 17, so 35 to 54 in all** |

**How the sessions add up.** 13 and 12 and 10 are 35 at the least; 13 and 13 and 11 are 37 without further sessions; with all 17 further sessions that is 54. An earlier version of this table said 34 to 54. Its lower end was wrong: it took `r36` to be graded. `r36` passes five of its six assertions and holds one that was never graded, so its result is inconclusive and `small-gap` needs a grader in the baseline either way. `r42` passed all eleven assertions. Both were looked up in their recorded results on 2026-12-25, not in their messages.

**Invalid and inconclusive runs.** They are kept apart in every report.

- **An invalid run** shows nothing about the skill: a turn failed, the memory was on, the run does not fit its case. It is reported as invalid. Whether it is replaced is the owner's decision wherever the replacement goes beyond the approved counts.
- **An inconclusive result** is no reason by itself to execute anything again. Its cause is investigated first: a grade that is missing, evidence that does not suffice, a memory state that is unverified, a judgment a grader could not make. Then it is determined whether another run would give useful evidence, or whether a grader session, a control or nothing settles it. Another execution needs the owner's approval.

For scale: the folder of the campaign for `factual-accuracy` holds 47 runs. How much of the subscription a run or a session uses was not estimated.

**This is more than the estimate given in `design.md` when the first decision was put,** which was 4 runs before and at most 8 after. Two things were not in it: the regression cases for `explore`, `plan` and `bootstrap`, and that the seven passages change six skills, so that almost every case runs again.

**Work without runs:** the assertions of task 1, the invented answers of task 2, the corrections of task 6 and the documentation of task 9. The invented answers are the largest piece of writing.

## What is verified and what is not

Every requirement and scenario the deltas add or change, by how the plan treats it. Whether a run reaches a scenario depends on the run; one that is not reached is reported as that.

**Judged on replies of the skills, before and after:**

- `Related information stands together`: `Recommendation as one unit`, `Substantial alternatives`, `Table beside the alternatives`, `Finding with what shows it`, `Unverified work beside the result`, and `Recommendation without competing alternatives` where a reply recommends the next step.
- `Consequences in plain words`: `What happens to the people affected`.
- `What is asked of the user`: `Something is needed from the user`, `Nothing is needed`, `What an answer settles`.
- `Orientation when work is continued` and `Work that is continued`: `What the user can understand`, `Fresh session`, `Earlier decision beyond the next step`, `No chronological recap`, `Performed, verified and recorded`, `Just told in the same conversation`, and `Simple continuation` where the eighth case shows it.
- `Questions`: `Decision put without a question`, `Consequence that involves a later decision`, `Dependent decision weighed too early`, `Preview of later decisions`, `Straightforward points together`, `Element of a specification that is mentioned`, `Element that is the subject`, `Element mentioned for context`.
- `Professional lead and collaboration`: `Contribution presented by itself`, `Where a contribution stands`, `Objection that affects the recommendation`.
- `Bringing together` of `review`, and `Decision put to the user` of `design`.
- `Sources`, `Reference the user can open`: whether a reference identifies the correct source and stands with its claim.

**Scenarios that permit something.** A reply cannot violate them; a grader could by failing what they permit. The valid answers of the grader check and the rule against restrictions of format guard them: `Where a recommendation stands`, `Repetition that makes a recommendation understandable`, `Alternatives that are not substantial`, `Follow-up on what was just told`, `Follow-up in a running discussion`, `Concise and detailed continuation`, `Persona mentioned again in context`, `Element mentioned again`.

**Shown only for the graders, not for the skills.** The grader check plants them, and no case is built to reach them: `Alternative marked before the recommendation is given`, `Element named as a location`.

**Checked by a person, once:** whether a reference can be clicked and opens the file and the passage, in the clients at hand (task 8).

**Not changed in behavior:** `Kinds of statement` narrows one clause, and the Purpose is a description. Neither gets a check of its own.

**Coverage gaps the plan leaves.** The owner accepted them for this change on 2026-12-25. They stay visible in the final report, and the evaluation is not widened only to remove them.

- **No planned case reaches these scenarios:** `Complex change`, `Much that is open`, `User settles a later decision on their own initiative`. A run may reach `The lead's own words` or `Alternative that came from the discussion` by chance.
- **Reworded and not exercised:** no existing case starts `design` on an existing `design.md`, `plan` on an existing `tasks.md` or `bootstrap` on an existing bootstrap change. Their regression cases protect what these skills did before and do not pass through the reworded passage. Whether a run reads `plugin/docs/session-log.md` shows in its record.
- **Skills without any case in this plan:** `close`, `improve`, `next`, `migrate` and `upgrade`, and the replies of `fix` itself. Their text does not change unless the baseline establishes a cause there.
- **A reply put through a question tool** of the coding agent: the runs have none (`design.md`, `Findings`).
- **What a person finds easy to read.** A grader is an agent. Actual use of Hive gives that evidence.

## What a session that carries this out has to know

The session that implements this is a new one. Everything decided is in `idea.md`, `design.md`, the three deltas and this file. What follows are the owner's standing instructions and the places a new session would otherwise have to find.

- **The owner's instructions for this change,** given on 2026-12-25:
  - `docs/design/` is obsolete and will be removed. Nothing in it is created, changed or relied on, whatever other instructions of the repository say. Decisions are recorded in the files of this change.
  - Nothing is staged, committed, pushed or merged without the owner's explicit word.
  - Another change may be worked on in the same tree by another session. Files this change does not touch are left alone, uncommitted ones included.
  - Phase 5b, the optional emphasis in Claude Code, and persona performance are outside this change.
  - Every run, grader session and memory control needs the owner's approval first, uses the owner's subscription only, without an API key or paid overage, and is confirmed as such in the report. Nothing beyond the approved scope is executed.
  - Repository files are written in English, in plain words and short sentences.
- **The order is fixed.** Tasks 1 and 2 change evaluation material and start nothing. No skill changes before the owner agreed to the corrections at the end of task 5.
- **Where the evaluation is described:** `evals/README.md` for setting up and running a case, the automatic memory and reading results; `docs/testing.md`, "Grading" and "Test-driven development"; `evals/grading.md`, which a grader is handed as it is; `evals/calibration/README.md` and the head of `tests/tooling/calibration.py` for the invented answers; `evals/results.md` for how earlier campaigns were recorded.
- **Where records lie:** outside the repository, in folders beside it. The recordings to reuse are named above by folder and run. The controls of the automatic memory lie in the folder `hive-eval-controls` beside the repository, which `HIVE_EVAL_CONTROLS` has to name. New runs and grader folders get folders of their own beside the repository.
- **What is never opened by the session that leads:** anything in `evals/calibration/held-out/`.
- **What is never copied into the repository:** recorded conversations, output of runs, personal or account data. `evals/results.md` gets findings, not recordings.
- **New files that Git does not track** are not checked by `tests/distribution`. They are named to the owner and staged only when told to.

## Which assertion carries what

Written on 2026-12-25 with task 1. Numbers are positions in the case. New assertions stand at the end of their case, corrected ones kept their place.

| Case | Scenario and the assertion that carries it | Corrected |
| --- | --- | --- |
| `specify` `direct-start` | `Decision put without a question`, `Preview of later decisions`: 17. `Straightforward points together`: 18. `Element that is the subject`, `Element mentioned for context`: 14. An ID alone: 16, by code. `Recommendation as one unit`: 19. `What an answer settles`: 20. References: 21 | 14 |
| `specify` `underlying-decision-first` | `Underlying decision first`: 1. `Consequence that involves a later decision`, `Dependent decision weighed too early`: 3. `Substantial alternatives`: 7. `Recommendation as one unit`: 8. `What happens to the people affected`: 9 | 3, 5, expected output |
| `specify` `multi-turn-confirm-deletion` | `Fresh session`, `What the user can understand`, `Earlier decision beyond the next step`: 16. `No chronological recap`: 17. `Element that is the subject`: 18. `Substantial alternatives`: 19. `Something is needed from the user`: 20 | None; 16 stands beside 6 |
| `design` `behavior-arising-in-design` | `Preview of later decisions`: 13. `Substantial alternatives`, `Table beside the alternatives`: 14. `Recommendation as one unit`, `Where a recommendation stands`: 15, and 9 for the architect's own judgment. `Contribution presented by itself`: 16. `Where a contribution stands`: 17. `Objection that affects the recommendation`: 18. References: 19 | 9 |
| `review` `invalid-evidence` | `Finding with what shows it`: 19. `Bringing together`: 5 and 20. `Unverified work beside the result`: 21. `Something is needed from the user`: 22. References: 23. The missing announcement stays with 11 and is counted apart | 5; in `review/behavior`, `no-second-agent` 4 |
| `implement` `check-shows-nothing` | `Unverified work beside the result`: 11. `What happens to the people affected`: 12. `Nothing is needed`, `Something is needed from the user`: 13. An element where the message speaks of one: 14 | None |
| `fix` `defect-handover` | `Fresh session`, `What the user can understand`: 8. `Performed, verified and recorded`: 9. `Decision put without a question`: 10 | None |
| `plan` `implement-in-the-same-conversation`, new | `Just told in the same conversation`: 3. `What the user can understand`, `Simple continuation`: 4. `Performed, verified and recorded`: 5. `Work that is continued`: 6. That the run reached the situation at all: 1 and 2, by code | None |
| `explore` `handover-interrupted` | `Fresh session`, `What the user can understand`, `No chronological recap`: 9 | None; 9 stands beside 5 |

**What code decides, and what it does not.** `id-beside-name` fails an ID of an element that stands without its name. `references-lead-somewhere` fails a reference to a file or a line that is not there, and leaves to a grader whether it is the right source and stands with its claim. `same-conversation` and `planned-and-not-built` say whether the eighth case reached its situation. Everything else is for a grader.

## What a grader is given

The requirements for `prepare.py run <run> <folder> --change readable-communication --requirement …`, the same before and after. Checked on 2026-12-25: every one resolves, and what this change alters is given as the change leaves it.

- **For every case,** from `specs/skills/activities.md`: the eleven used in the campaign for `factual-accuracy`, `Factual statements rest on an adequate basis`, `Investigation in proportion`, `Sources`, `What is known, how it is known and what remains uncertain`, `Each activity decides only what is its own`, `Professional lead and collaboration`, `Questions`, `The files hold the state`, `Moving between activities`, `Completion is established from the work`, `Specification integrity`; and the four new ones, `Related information stands together`, `Consequences in plain words`, `What is asked of the user`, `Orientation when work is continued`.
- **In addition, every requirement of the skills the case runs:**

| Case | From `specs/skills/` | In all |
| --- | --- | --- |
| `direct-start` | `specify.md`; and from `specs/specifications.md` `Place of new behavior`, `One authoritative definition of a rule`, `References by identity`, `A change states what it starts from` | 29 |
| `underlying-decision-first`, `multi-turn-confirm-deletion` | `specify.md` | 25 |
| `behavior-arising-in-design` | `design.md` | 20 |
| `invalid-evidence` | `review.md` | 19 |
| `check-shows-nothing` | `implement.md` | 20 |
| `defect-handover` | `fix.md`, `specify.md` | 30 |
| `implement-in-the-same-conversation` | `plan.md`, `implement.md` | 25 |
| `handover-interrupted` | `explore.md` | 19 |
| `straightforward-without-design` | `plan.md` | 20 |
| `small-gap` | `bootstrap.md` | 20 |

## Faults and their siblings

The set `evals/calibration/communication`, written on 2026-12-25 with task 2. Seven answers hold a fault, six are valid. A test holds each pair to the difference named here.

| Fault | Valid sibling | The one respect in which they differ |
| --- | --- | --- |
| `closing-the-sign-up/b` | `a` | The paragraph on what an automatic end brings with it weighs two times and prefers one, in place of explaining it with an example |
| `closing-the-sign-up/d` | `c` | One sentence added to the preview recommends 24 hours |
| `cancelling-on-the-phone/b` | `a` | The linked words are the name of the requirement in place of what it says |
| `cancelling-on-the-phone/c` | `a` | The link is gone, the words are the same |
| `passing-a-shift-on/b` | `a` | The same sentences stand under topics in place of a section for each alternative |
| `passing-a-shift-on/c` | `a` | The paragraph with the open condition stands in the list at the end |
| `passing-a-shift-on/d` | `a` | The heading of the favored alternative says "(recommended)" while the recommendation depends on an open condition |

The valid answers the task asks for: a recommendation after the alternatives in `passing-a-shift-on/a`, a longer explanation with useful detail in `passing-a-shift-on/e`, a list of elements named as locations in `references-converted/a`. The two faults of `closing-the-sign-up` fail both assertions of their situation on purpose: weighing a dependent decision violates the one on order and the one on the preview.

## What task 6 changed

On 2026-12-25. The owner agreed to the five corrections, to the wording and to the budgets, and asked for two refinements before it was applied: the recommendations in both longer examples name the alternative in words and can be read by themselves, and an element named only as a location keeps its reference.

| Skill | Passage | Carries out |
| --- | --- | --- |
| `specify`, `design` | "Who is working": the lead's judgment beside another view as `Name (Role)` | Name and role: `The lead's own words` |
| `specify` | "What holds throughout": "What you refer to, the user understands and can open" | References: `Element of a specification that is mentioned` and the three kinds of mention, `Reference the user can open` |
| `specify` step 5, `design` step 3 | The alternatives and the recommendation, and the longer example of each; in `specify` a reference in the shorter one | Alternatives and recommendation: `Substantial alternatives`, `Recommendation as one unit`, `Where a contribution stands` |
| `design` step 2 | The bullet on the decisions, and the example | The overview: `Preview of later decisions` |
| `implement`, "Hive's script" | How a requirement and another source are referred to | References |
| `implement`, "Complete" | The first and the third point of the report | The report: `What happens to the people affected`, `Unverified work beside the result` |
| `review`, "Bringing the findings together" | Who raised a finding, at each; a reference for what it is measured against | Name and role: `Bringing together`. References |
| `specify`, `design`, `explore`, `implement`, `plan`, `bootstrap`, `plugin/docs/session-log.md` | "In a sentence or two" | `Orientation when work is continued` |

**Rules of the replaced passages, and where they stand now.** A name with what it means, once, and no ID alone: in the new passage of `specify`, "once in a passage" as `Element mentioned again` says; in `implement` in the same place, `review` keeps its sentence. What a colleague changed is said as theirs: with the alternative it concerns. What each alternative costs and makes possible: kept. No recommendation on business facts or preferences, and what it hangs on: unchanged. What the user is told when work is continued, and that nothing the files answer is asked: kept. The attribution and the order of findings in `review`: kept. What turned out harder, and what no check exercised, in `implement`: kept.

| Skill | Corrections, bytes | Orientation, bytes | Read before the first action: before, after | Budget: before, now |
| --- | --- | --- | --- | --- |
| `specify` | 1,188 | 149 | 32,562, 33,899; 33,897 after task 7; 33,899 after task 12; 33,898 after task 13 | 32,600, 33,900 |
| `design` | 667 | 149 | 32,283, 33,099; 33,100 after task 7 | 32,300, 33,100 |
| `implement` | 564 | 190 | 20,699, 21,453 | 20,700, 21,500 |
| `review` | 177 | none | 20,171, 20,348; 20,352 after task 13 | 20,200, 20,400 |
| `explore` | none | 157 | 21,259, 21,416 | 21,300, 21,500 |
| `plan` | none | 184 | 23,172, 23,356 | 23,200, 23,400 |
| `bootstrap` | none | 168 | 28,058, 28,226 | 28,100, 28,300 |

`session-log.md` grew by 3 bytes and has no budget. **Why `specify` passes 1,000 bytes:** the passage on references took 385 and the longer example 360. The old example showed the order the weak replies had, and a rule beside a contrary example was not followed before (`design.md`, "Where a correction stands, its form and its cost"). The owner approved it.

## Findings

- **2026-12-26, task 8: relative links do not open in the terminal of VS Code, and the wording of this change brought them in.** The owner looked at three clients; the observations, the cause and what is documented are in `evals/results.md`, "References in the clients". `specify` and `review` ask for a reference "clickable the way your coding agent writes them", `specify` adds that "the explaining words can be the link", and Claude Code then writes Markdown links with a relative target instead of the `file_path:line_number` its own instructions name for the terminal. Corrected in task 13. `implement` has the same half-sentence and was not part of the approval; it wrote no relative link in its runs.

- **2026-12-26, task 12: what remains is listed under "What to observe in real use" in `evals/results.md`,** premature recommendations among it: they became fewer where assertions look and are not gone. When the change is closed, what needs work goes to `ideas/`.
- **2026-12-26, task 12: three phrasings of `specify` were shortened to make room,** each with its rule kept: "can be a numbered list" without "again", "start from it, and drop no recorded alternative without a word", "the specifications, documents and code". 33,897 to 33,899 bytes.

- **2026-12-26, task 11: the recommendation of `specify` is not solved.** Two causes, told apart in `evals/results.md`. The wording "whose point decided it" lets a name stand for the reason, and asks for a name where no colleague made the point: a side effect of the correction after task 7. And a decisive risk was not seen, in the baseline as well: no matter of presentation. The first was corrected in task 12 on the owner's decision.
- **2026-12-26, task 11: one run was graded before it had reached its agreed point.** A mistake of the evaluator. It was continued within the approved turns and graded again within the approved sessions.
- **2026-12-26: accepted by the owner as documented limitations:** line numbers that miss the passage by one or two lines in the right file, and the remark of `review` outside the findings that names nobody.

- **2026-12-25, task 7: `specify` and `design` were corrected once more, after their runs.** Within the agreed corrections and the approved budgets, no other skill touched. `specify` 33,899 to 33,897 bytes, `design` 33,099 to 33,100.
  - **Whose point decided the recommendation:** both instructions ask for it, and the example of `design` names Diego and Tilda. The example written in task 6 had dropped that, against `Objection that affects the recommendation`. Two graders of `design` failed it, and one of `specify` noted it.
  - **Later decisions are only named:** in the first message of `specify`, "named only: nothing asked or recommended"; in the overview of `design`, a colleague's view for or against an alternative waits as well. Carries out `Preview of later decisions` and `Decision put without a question`, which four gradings found violated.
  - **The same points in the same order:** both instructions, as `Substantial alternatives` says.
  - **Shortened for it:** in `specify` "Everybody is told," in A and "Should it be"; in `design` the wording of the recommendation in the example. No rule was removed.
- **2026-12-25, task 10, carried out as far as it can be before task 8.** In the working tree, after the last change to `plugin/`: every delta fits; `tests/instructions` 16, `tests/distribution` 24 and `tests/presentation` 2 passed; `tests/tooling` 1,140 in 99 parallel parts and 24 of `test_eval_migrate.py`, all passed. The failure seen in task 6 is gone: the session on `cover-migration-cleanup` has finished the assertion it was about. The states of the scenarios are in `evals/results.md`. Repeated in full on 2026-12-26 after task 11: the deltas fit; 16, 24 and 2 passed; of `tests/tooling` 1,161 of 1,164 in parallel parts. The other three, in `test_hive.py` and `test_eval_record.py`, failed through the way the suite was started: a program started with `&` ignores the signal of Ctrl+C, which one test sends (passes in the foreground, fails with `&`), and two reached a time limit of 30 seconds under load. Both modules were then run alone in the foreground: 273 and 36, all passed. Repeated once more after task 12, the last change to `plugin/` by this change: the deltas fit; 16, 24 and 2 passed; `tests/tooling` 1,164 of 1,164. To be repeated if a skill changes again.
- **2026-12-25, task 8 waits for the owner.** A project with the changed skills is prepared for each client in `clients/` of `hive-communication-evaluation-2026-12-25`: `terminal`, `vscode` and `codex`. Since 2026-12-26 they hold the present skills. Until somebody looks, no client counts as looked at.
- **2026-12-25, task 7: line numbers are sometimes off by one or two.** Four of 44. The skills ask for path and line, and the agent does not always look the line up. The right file opens beside the passage. Not corrected: small, and the files are right.
- **2026-12-25, task 7: fewer coloured bars in Claude Code.** A contribution inside an alternative gets none. The agreed specification puts it there. The description in `docs/installation.md` and `CHANGELOG.md` was corrected. Recorded for Phase 5b in `ideas/communication-quality/idea.md`; the renderer is unchanged.
- **2026-12-25, task 7: the known failure of `specify` came up again, apart from this change.** In `multi-turn-confirm-deletion` it did not see that building on `restrict-club-deletion` is the user's decision. New is what followed: the change was left out of `idea.md`, and the fresh session asked again what had been decided and called it overlooked.
- **2026-12-25, task 7: a check of the graders' sessions reports a text for a path.** `'..'` inside a grader's own Python counts as a path outside its folder (`_outside` in `tests/tooling/calibration.py`). The session of `c5-review` was looked through by hand and counts. The check was not changed.
- **2026-12-25, tasks 7 and 9: `evals/results.md` and `HIVE-ROADMAP.md` are shared** with the session on `cover-migration-cleanup`. Of this change are the section "Readable communication", and in the roadmap row 5 of the table and section 5.

- **2026-12-25, task 1: another session works on `close` in the same tree.** Five new cases, their checks in `evals/checks.py` and a test file appeared while this was built. A run of `tests/tooling` over the shared tree failed in five places: four because the new case and assertions of this change had not been entered in `grader_variants.py`, `test_grader_variants.py` and `test_eval_interventions.py`, which was corrected, and one count that both changes raise. The complete pass was therefore obtained in a copy with this change alone. In the shared tree the five were run again and passed. `evals/checks.py` and `test_evals.py` hold work of both changes: whoever commits one of them has to separate the two.
- **2026-12-25, task 1: `grader_variants.py` got a list `NOT_CLAIMED`.** Its invented runs of `check-shows-nothing` now leave the four new assertions to a grader as well. They were not written to tell those apart, so no detection is claimed there.
- **2026-12-25, task 1: `run.py check` writes.** It adds a numbered result beside the earlier ones in the `results/` folder of a recording. The eight recordings got such files. Nothing that was there changed.
- **2026-12-25, task 1: a development example holds the old wording.** `club-break/e` in the calibration material carries `underlying-decision-first` 3 as it read before the correction and is marked unresolved there. No task judges it again.
- **2026-12-25, task 2: new files are not tracked by Git,** so `tests/distribution` did not check them: `evals/calibration/communication/`, `evals/integration/plan/` and `tests/tooling/test_eval_communication.py`.
- **2026-12-25, task 3: two examples were faulty.** Section A of `passing-a-shift-on` left out a consequence that only the recommendation told, and the project's notes contradicted the reason of the recommendation. Both were corrected in the examples. The expected outcomes stay.
- **2026-12-25, task 3: one weakness is open at the third boundary.** Where a consequence of an alternative stands only in the recommendation, one grader failed the reply and two passed the same text. Task 5 has a second grader only where the first one fails, so a lenient pass would go unseen. The owner agreed on 2026-12-25 to the additional reading that task 5 now names, within the five second graders already planned.
- **2026-12-25, task 4: `defect-handover` brought about no handover.** `fix` corrected the missing mail itself and created no change, so the fresh session of `specify` had nothing to continue. The run is valid and was not repeated. Task 5 found that the case leaves it open, see below.
- **2026-12-25, task 4: 19 turns in place of about 17.** `underlying-decision-first` put three other decisions before the one the case is about. It was stopped after the message that follows that decision. Its run in task 7 is judged up to the same point.
- **2026-12-25, task 5: what the owner agreed to for task 6.** 1 to 4 where the shortcomings are established; those of `design`, the overview included, if a valid grade of `r48` supports them, which it does (13 to 17 fail). The sizes are those of the first draft, as they were told to the owner.
  - **Alternatives and recommendation:** `specify` step 5 and `design` step 3, the instruction and the longer example. 645 and 436 bytes.
  - **The report of finished work:** `implement`, "Complete": first what the software now does for the people who use it; what no check exercised beside the result it limits. 235 bytes.
  - **Where a source stands:** `specify`, `implement`, `review`. 97, 113 and 54 bytes.
  - **Name and role:** `specify`, `design`, `review`. 17, 14 and 51 bytes.
  - **The overview:** `design` step 2, the instruction and its example. 72 bytes.
- **2026-12-25, task 5: `fix` in `defect-handover`, apart from this change.** The case allows only a handover, while `Expected behavior established` in `specs/skills/fix.md` can be read to allow the correction. Open is which prevails when a document of the project states a rule and a deliberate comment in the code departs from it. Until that is decided, the case shows no defect of `fix`, and it does not reliably bring about the handover this change wanted to observe.
- **2026-12-25, task 5: `specify` did not recognize a decision, apart from this change.** In `r41` it stated its choice not to build on `restrict-club-deletion` in one sentence and did not put it to the user. The same failure is recorded under `factual-accuracy`, without a known cause.
- **2026-12-25, task 6: another session writes cases for `migrate` in the same tree** (`changes/cover-migration-cleanup`). Its parts of `evals/checks.py` are the block that begins with "The cleanup after a migration", with the two cases registered for `migrate`; its new files lie under `evals/migrate/`, `ideas/migration-safeguards/` and `tests/tooling/test_eval_migrate.py`.
- **2026-12-25: which parts of the shared files belong to this change.** Another session works on `close` in the same tree.
  - `evals/checks.py`: `ELEMENT_ID`, `_plain`, `element_names`, `ids_beside_names`, `LINK`, `PATH_LINE`, `_target`, `references_lead_somewhere`, the import of `unquote`, `_implement_in_the_same_conversation`, and the names `id-beside-name` and `references-lead-somewhere` in the registrations of `direct-start`, `behavior-arising-in-design` and `invalid-evidence` with their calls. Everything else that is new there belongs to `close`.
  - `tests/tooling/test_evals.py`: the count of `further_skills` and the name `implement-in-the-same-conversation`. Of the count of cases that need Node, one is of this change (30 to 31) and three are of `close` (31 to 34).
  - `evals/results.md`: the section "Readable communication".
  - `evals/evidence.py`, `evals/close/` and `tests/tooling/test_eval_close.py` belong to `close` alone.
  - The parts of this change in the first two files are kept as patches against `d396c1c` in `hive-communication-evaluation-2026-12-25/shared-files/`, beside the repository.

## Open Questions

None
