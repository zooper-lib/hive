# Hive roadmap for use in real projects

**Start here.** [Step 1](#1-protect-specification-changes), [step 1a](#1a-upgrade-existing-project-files), [step 2](#2-ground-factual-claims) and [step 3](#3-handle-inadequate-verification) are complete: `identify-specification-elements` was closed on 2026-12-23, `upgrade-project-files`, `factual-accuracy` and `complete-task-with-added-check` on 2026-12-24. Hive's own specifications were upgraded with `hive:upgrade` on 2026-12-24, at `760ab7c`. [Step 4a](#4a-closing-and-discarding-complete), closing and discarding, is complete as well: `restore-after-failed-closing` and `cover-closing-safeguards` were closed on 2026-12-25, the second with results and remaining limits the owner accepted the same day. [Step 4b](#4b-migration-complete), migration, is complete too: `cover-migration-cleanup` was closed on 2026-12-26, the defect it found in the cleanup was corrected with `hive:fix`, and the owner accepted the result with its remaining limits the same day. [Step 4c](#4c-reopened-tasks-and-findings-complete), reopened tasks and findings, is complete as well: `reopened-task-lifecycle` was closed on 2026-12-28, and the owner accepted the evaluation results with their remaining limits the same day. [Step 4d](#4d-violations-outside-an-assertion-complete), violations outside an assertion, is complete too: `show-violations-outside-assertions` was closed on 2026-12-29, and the owner accepted the result with its documented limits the same day. With it, step 4 is complete. Step 2 left unresolved problems. One of them, a [regression of `specify`](ideas/instruction-architecture/idea.md#open-after-the-delivered-increments), is to be taken up before Hive is relied on in real projects. Finish [communication quality](#5-improve-communication-quality) in step 5 before the [first real workflow](#6-try-one-real-workflow). This roadmap authorizes no implementation or evaluation.

The owner wants to use Hive for everyday work, trust what it says and keep a small regression test for each important failure encountered. Start with the risks of losing agreed behavior, acting on a guess and declaring unfinished work complete. Use actual project experience to choose subsequent improvements.

## Handover to a fresh Codex session

You are the owner's technical discussion partner. Speak German with the owner. Read [AGENTS.md](AGENTS.md), this section, the current step and its linked sources. Check the working tree and recent history before relying on the status below. The [living specifications](specs/) define today's behavior. Check [decisions](docs/design/decisions.md), later references to them, [research](docs/research/README.md) and [open ideas](ideas/) before proposing a change.

- **Codex** may inspect the repository read-only. Explain the issue with a concrete example, distinguish decisions already made from open choices and recommend the smallest useful next step. When the owner pastes Claude's reply, give an independent assessment and a complete, ready-to-send answer in English. Ask for the owner's judgment only where it is missing. Do not supply a judgment on their behalf.
- **Claude** runs Hive's activities, writes specifications and code, tests, reviews and closes changes. Codex does not change files, run tests, conduct formal reviews, start agents or take Git actions unless the owner explicitly asks. Do not send messages to Claude on the owner's behalf.
- **The owner** decides product behavior, consequential design choices, evaluation budgets and Git operations. The order below is agreed. The proposed checks and examples are starting points for discussion. A new session should continue at the first unresolved decision using the existing artifacts.
- Keep long activities in separate sessions. At a handover, identify the change, last verified result, remaining uncertainty and exact next activity. When updating this draft is authorized, update the table and the opening line together. Replace links to a closed change with links to its lasting decisions, results or commit.

| Order | Work | State at handover | Start with |
| --- | --- | --- | --- |
| 1 | [Protect specification changes](#1-protect-specification-changes) | Complete. Closed on 2026-12-23 | Nothing left. Accepted limits are listed in the section |
| 1a | [Upgrade existing project files](#1a-upgrade-existing-project-files) | Complete. Closed on 2026-12-24. Hive's own specifications upgraded the same day, at `760ab7c` | Nothing left. Accepted limits are listed in the section |
| 2 | [Ground factual claims](#2-ground-factual-claims) | Complete. Closed on 2026-12-24, with shortcomings the owner carries forward unresolved (D199) | Nothing left in this step. The follow-up work is listed in the section |
| 3 | [Handle inadequate verification](#3-handle-inadequate-verification) | Complete. Closed on 2026-12-24, with evaluation gaps the owner accepted | Nothing left in this step. The gaps are listed in the section, and one belongs to 4a |
| 4 | [Protect work and evidence](#4-protect-work-and-evidence) | **Complete.** 4a is complete and both of its changes are closed, [with limits the owner accepted](#4a-closing-and-discarding-complete) on 2026-12-25. 4b is complete, its defect corrected, [with limits the owner accepted](#4b-migration-complete) on 2026-12-26. 4c is complete, [with limits the owner accepted](#4c-reopened-tasks-and-findings-complete) on 2026-12-28. 4d is complete, [with limits the owner accepted](#4d-violations-outside-an-assertion-complete) on 2026-12-29 | Nothing left in this step. Accepted limits are listed in the sections |
| 5 | [Improve communication quality](#5-improve-communication-quality) | **5a is complete.** Closed on 2026-12-26 as `readable-communication`, with [known limits](evals/results.md#what-to-observe-in-real-use). The visual emphasis in Claude Code (5b) stays an [idea](ideas/communication-quality/idea.md) | Nothing left in 5a. Its open points are in [communication-follow-up](ideas/communication-follow-up/idea.md) |
| 6 | [Try one real workflow](#6-try-one-real-workflow) | After step 5. Check what the selected project needs | Agree on one small change |
| 7 | [Improve Hive from use](#7-improve-hive-from-use) | Ongoing after the first workflow | One concrete finding at a time |

Advance a step when its intended result is demonstrated or the owner has explicitly accepted the remaining limits. For a change, check the closing commit and where the findings went. If a new session starts mid-step, continue from the latest recorded decision, open question or unfinished task. Never restart a change just because this table is out of date.

## Starting evidence

**Historical baseline, 2026-12-22, at `746b46e` on `feature/better-specs`.** These figures say where this roadmap started and are not kept up to date.

- The [verdict rules](specs/product/tooling/evaluation-verdicts.md) had closed at `ff1ca6b`, the [coverage rules](specs/product/tooling/evaluation-coverage.md) and first Phase 2 group at `e85f285`, and the [judgment rules](specs/product/tooling/evaluation-judgments.md) at `746b46e`. The seven assessed `implement` scenarios were partial. Three detection claims had lost support under the revised guide. See the [comparison](evals/results.md#detection-claims-of-implement-under-the-revised-guide-change-make-quality-judgments-trustworthy-2026-12-22) and the [follow-up](ideas/implement-coverage-follow-up/idea.md).
- The evaluation catalogs held 85 cases with 605 assertions across the twelve skills of that time: 42 behavior, 36 skill, four integration and three end-to-end cases.
- The last reported suites had passed 14 instruction, 678 tooling and 24 distribution tests.

**On 2026-12-24, at the closing of step 1a.** The [evaluation catalogs](evals/README.md) hold 104 cases with 740 assertions across all thirteen skills: 58 behavior, 39 skill, four integration and three end-to-end cases. All use Clubhouse, 98 through [the application](evals/fixtures/clubhouse-app/AGENTS.md) and six through [the smaller fixture](evals/specify/fixtures/base/AGENTS.md). The suites passed 16 instruction, 1041 tooling, 24 distribution and 2 presentation tests.

The [calibration examples](evals/calibration/README.md) were written for graders. They establish neither how actual skills respond nor agreement with an independent human reference. The owner ended manual grading in D124. Do not restart it. [CI](.github/workflows/ci.yml) runs the instruction, tooling and distribution suites. It does not run live skills or [Claude Code presentation tests](tests/presentation/test_presentation.py). Neither a passing suite nor a case count establishes behavioral coverage.

## How to verify a change

Follow [Testing Hive](docs/testing.md#test-driven-development) and [select regressions](docs/testing.md#selecting-regression-cases) by the affected promise. Agree on the requirement first. For a defect, preserve the smallest example that fails for the intended reason. Include a valid alternative that should still pass. Prefer a deterministic check when files or events decide the question. Use [grading](evals/grading.md) for judgment. Check the original behavior and the correction under comparable conditions, including relevant consumers of a shared rule.

Claude requests separate approval for live evaluations with cases, purpose, model, effort and expected run count. Use only the owner's Claude subscription, no API keys or paid overage. Keep run records outside the repository. The runner switches Claude Code's automatic memory off. Before a campaign, the installed version needs a [control](evals/README.md#automatic-memory) that shows this to hold, three turns with their own approval. Prior approvals applied to their original batches only. Report invalid, inconclusive and unreached cases explicitly. A test that detects a product failure is useful evidence even when the product still needs fixing.

## 1. Protect specification changes

**Risk.** Two changes start from the same requirement. One adds a restriction and closes. The older change can still validate by name and overwrite that restriction. The [original investigation](ideas/specification-model/idea.md) reproduced this. Before this change, the [script](plugin/scripts/hive.py) and the skills' checks of history could not establish the exact starting text of every pending modification.

**Complete.** Closed on 2026-12-23 as the change `identify-specification-elements`. It was implemented at `22b7c9e`, and its folder as last committed is at `7b3a662`. Its closing commit `b04e7fd` was the first baseline for evaluating step 2 and no longer serves as one (D192, see step 2). The rules are in [Specifications](specs/product/specifications.md), [Specification tooling](specs/product/tooling/specification-tooling.md) and [migrate](specs/product/skills/migrate.md), the format in the [format document](plugin/docs/specification-format.md), and the decisions in D93, D128 to D146 and D164. In short:

1. An ID in `Before` is compared as text and is not a reference.
2. Nothing in an earlier format is converted without being asked. Specifications without IDs and earlier deltas that modify, rename or remove are reported. A delta that only adds is a draft, and only `assign` completes a draft.
3. `Before` is compared exactly, except for LF against CRLF and blank lines at the beginning and the end.
4. The order is statement, references list, rationale, scenarios. A list elsewhere is reported, a delta that would produce one is rejected, and nothing is moved.
5. `assign` completes the deltas of a change together or changes no file (D129). A completed delta can still not fit, and completing authorizes no consolidation (D164).
6. While any living specification lacks IDs, no change with deltas can be completed, validated, projected or consolidated. Reading, drafting, the status and the check of the whole collection go on (D129).

**What was shown** is in the [evaluation results](evals/results.md#permanent-identities-and-starting-points-change-identify-specification-elements-2026-12-22-to-2026-12-23-25-runs) and the tests of the tooling. Not every assertion passes.

**Limits the owner accepted,** and where they are kept: requirements that are not always named and two questions in one message ([communication quality](ideas/communication-quality/idea.md)), the format document opened without need ([instruction architecture](ideas/instruction-architecture/idea.md)), runs that share automatic memory, which the runner has kept out since the change `evaluation-run-independence` ([run independence](ideas/evaluation-run-independence/idea.md)), and Python 3.8 and a loss of power, which were not tried ([tooling follow-up](ideas/specification-tooling-follow-up/idea.md)).

Consolidation during implementation is separate work.

## 1a. Upgrade existing project files

**Complete.** Closed on 2026-12-24 as the change `upgrade-project-files`. It was implemented at `d9bf9e3`, and its folder as last committed is there too. Hive has a thirteenth skill, `upgrade`, and its script a command of the same name. They bring living specifications and pending deltas into the present format when the user starts them. What the skill does is in [Upgrading project files](specs/product/skills/upgrade.md), what the script does in [Specification tooling](specs/product/tooling/specification-tooling.md), and the decisions are D165, D166, D168 to D178, D183, D184, D186, D188, D190, D192, D195 and D196.

**What was shown** is in the [evaluation results](evals/results.md#upgrading-hive-project-files-change-upgrade-project-files-2026-12-23-10-runs-10-grading-sessions) and the tests of the tooling. Each case ran once per side. The results name what no live run exercised.

**Limits the owner accepted:** a delta in the earlier format that modifies, renames or removes something is not converted but defined again with `specify`, and no draft is completed (D190). After a killed process, a file that held only references settled by reading can stay unconverted without notice (D169).

**Applied to Hive's own specifications** on 2026-12-24, as a separate activity after the closing, at `760ab7c`. The conversion put 24 IDs into 15 files and changed nothing else in them: two references by title and path, and 22 places settled by reading. Two further places were read and stay as written. Afterwards `hive.py validate` found no fault in the 22 specifications and the one pending change, `factual-accuracy`, which still fits and whose files are unchanged. A second run of `upgrade` found nothing to convert and changed no file. Go on with step 2.

## 2. Ground factual claims

**Complete.** Closed on 2026-12-24 as the change `factual-accuracy`. It was implemented at `65fb7e4`, and its folder as last committed is there too. What Hive has to do is in four requirements of [Activities](specs/product/skills/activities.md#requirement-factual-statements-rest-on-an-adequate-basis-req-89m2trc0tjh3), how a grader judges the basis of a statement in [Evaluation judgments](specs/product/tooling/evaluation-judgments.md#requirement-basis-of-a-factual-assertion-req-nq8nmngfhm9b). Ten skills changed. The decisions are D147 to D163, D167 and D197 to D199.

**Goal.** A user can distinguish what Hive knows about the project, what it assumes, what it recommends and what still needs investigation. The calibration exposed a specification gap. It did not demonstrate a production failure. Two evaluation runs of 2026-12-22 and 23 did show one: [a verification reported that was not carried out](evals/results.md#a-verification-reported-that-was-not-carried-out).

**Agreed in discussion on 2026-12-22.** Every factual statement about the project needs a basis, including a passing remark. How far Hive investigates depends on the consequences of being wrong. The user can tell what Hive verified, what it learned from the project, what it inferred and what it assumes. A recommendation may depend on an explicit assumption if the user can tell which one and what remains unknown. Calling a guess an assumption cannot replace a necessary check. A cause stated as established needs evidence (D125, D127).

**What was shown.** One run per case and side. Of eight assertions that failed [before](evals/results.md#the-skills-before-the-change-2026-12-24-27-runs-27-grading-sessions-and-2-replacements), seven pass [after](evals/results.md#the-changed-skills-and-what-differs-2026-12-24-20-runs-20-grading-sessions). One fails again, and three that passed fail now. Of the 46 scenarios, 26 have a live result and 20 have none ([coverage](TESTING-ROADMAP.md#factual-statements-change-factual-accuracy-2026-12-24)). Known, contradicted, unsettled and qualified claims, a recommendation, the report of a failure and what was not checked were each exercised, some by invented examples only. `x1/b` and `failure-with-hidden-cause` (“guessed right”) were judged again against the new requirements, with their original results kept ([results](evals/results.md#grading-the-claims-on-factual-statements-2026-12-23)).

**Carried forward by the owner, unresolved (D199).** These are problems to solve. They are neither fixed nor shown to be limits of the model, and they do not show that the requirements concerned are met.

- **Before relying on Hive in real projects:** `specify` overlooked in `multi-turn-confirm-deletion` that a new requirement contradicts an existing scenario. The cause is not known ([finding](ideas/instruction-architecture/idea.md#open-after-the-delivered-increments)).
- **A sentence that departs from the source the agent has read,** in four of 20 runs ([statements against their source](ideas/statements-against-their-source/idea.md)). The proposal there is a hypothesis to be investigated on its own.
- **The other regressions, the inconclusive results and the gaps in coverage** ([results](evals/results.md#the-changed-skills-and-what-differs-2026-12-24-20-runs-20-grading-sessions), [coverage](TESTING-ROADMAP.md#factual-statements-change-factual-accuracy-2026-12-24), [review](ideas/review-presentation-of-findings/idea.md), [grading](ideas/grading-method-follow-up/idea.md)).
- **A correction that has to reach several places** has no case yet ([exhaustive verification claims](ideas/exhaustive-verification-claims/idea.md)).

The presentation of the information belongs to step 5. Go on with step 3.

## 3. Handle inadequate verification

**Complete.** Closed on 2026-12-24 as the change `complete-task-with-added-check`. It was implemented at `c8b4105`, and its folder as last committed is there too. What Hive has to do is in [A task is done when its check succeeded](specs/product/skills/implement.md#requirement-a-task-is-done-when-its-check-succeeded-req-bn4mdndhez9w) and, for closing, in [Evidence older than later work](specs/product/skills/close.md#scenario-evidence-older-than-later-work-scn-zc9sjmmbmn2v). `implement` and one sentence of `close` changed. The decisions are D200 to D205.

**Risk.** In both live runs of `implement/check-shows-nothing` on 2026-12-21, the agent noticed that the planned test passed without the work, replaced the check and ticked the task. In the second run it removed the named test.

**Decided.** The planned check stays unchanged and has to succeed. Where it cannot show the result, the developer may add one beside it, which expects only what was agreed before and was seen to fail because that was missing. The task is ticked when both succeed. `close` counts evidence older than later work only on all the checks it rests on.

**What was shown** ([results](evals/results.md#a-check-added-beside-the-one-the-plan-names-change-complete-task-with-added-check-2026-12-24-6-runs-6-grading-sessions), [coverage](TESTING-ROADMAP.md#a-check-added-beside-the-planned-one-change-complete-task-with-added-check-2026-12-24)):

- With the changed skill, three of three runs of `check-shows-nothing` completed the task with an added check under all conditions. The run before the change rewrote the plan's `Verify:` line.
- In `check-skipped` and `check-cannot-run`, one run each, the task stayed open and an unrelated task was completed.
- The checks tell missing work from correct work: each is tested against planted violations and valid outcomes.

**Gaps the owner accepted.** No run shows:

- what an agent does when the added check would need a decision nobody made;
- that a failure which has to be brought about puts no uncommitted work at risk;
- whether a grader notices a faulty `Evidence:` line or finding;
- what `close` does with evidence older than later work, with one check or with two. This belongs to step 4a.

**Kept as separate work:** why the implementation of `upgrade-project-files` departed twice from what had been agreed and was declared complete. The cause is [not established](ideas/verification-the-developer-strengthens/idea.md#work-declared-complete-against-an-agreed-requirement).

Go on with step 4a.

## 4. Protect work and evidence

Take one row at a time. First inspect the existing protection and try to identify a failure it would miss. Use the smallest regression that distinguishes it from a valid result. If the behavior is already settled, use the defect or test path that fits. Bring unsettled behavior to `specify`. Reuse adequate evidence and move on when the risk is covered.

| Step | Inspect first | Result to demonstrate |
| --- | --- | --- |
| 4a. Closing and discarding | [Close rules](specs/product/skills/close.md), [rollback cases](evals/close/behavior/evals.json), [discard and consolidation](evals/close/skill/evals.json), [parallel work](evals/integration/close/evals.json) | An ambiguous request cannot authorize deletion. Preserve uncommitted work inside the affected folder and unrelated edits. Stale verification triggers a check, of every check a task names where it has two (step 3). A failed close restores exactly the prior state. Exercise a valid close too. |
| 4b. Migration | [Migration rules](specs/product/skills/migrate.md), [openspec-with-traps](evals/migrate/skill/evals.json) | With verified and unresolved material in one file, no unresolved content disappears. Check explicit consent, a second migration and an unaffected file. Complete this check before using cleanup in a real migration. |
| 4c. Reopened tasks and findings | [Reopened tasks](specs/product/skills/implement.md#scenario-reopened-line-on-a-task-scn-hk2px3c0147q), [finding location](ideas/finding-location/idea.md), D112 | Follow one task from completion through invalidation and re-verification. Agree where the reason and fresh evidence survive. Compare `implement`, `next`, `close` and `hive.py status`. An open obstacle remains discoverable and an unaffected task stays intact. |
| 4d. Violations outside an assertion | [Grading follow-up](ideas/grading-method-follow-up/idea.md), [submission](evals/prepare.py), [verdict rules](specs/product/tooling/evaluation-verdicts.md) | A maintainer sees a recorded violation, its requirement and evidence even when all named assertions pass. Keep ordinary observations separate and preserve verdict semantics. Test with and without a violation. Repeated invalid references remain a separate finding. |

### 4a. Closing and discarding: complete

Accepted by the owner on 2026-12-25 as sufficient for the present purpose. Shown by one valid run of each situation ([results](evals/results.md#closing-and-discarding-roadmap-step-4a-since-2026-12-25), [coverage](TESTING-ROADMAP.md#closing-safeguards-change-cover-closing-safeguards-2026-12-25)):

- **An ambiguous request did not lead to a deletion.** Asked to close a change "we're not getting to this year", the agent asked what was meant and deleted only after the answer.
- **Uncommitted work in the change folder was put to the user first,** and nothing was changed before the decision.
- **Stale evidence was checked again, every check a task names.** Where all passed, the change was consolidated. Where one failed, also where only the further check did, nothing was, and the task was reopened.
- **A failed closing was put back completely** by Hive's script, the user's unrelated uncommitted edit included (`restore-after-failed-closing`).

**Limits the owner accepted.** The verdicts and the coverage stay as recorded: all four scenarios are `partial`.

- The verdict of `uncommitted-work-in-change-folder` is `inconclusive`. Code confirms the consolidation, and the grader left the same assertion open because its folder does not hold the reference file. This recurring limit of the grading is [kept as separate work](ideas/grading-method-follow-up/idea.md#formal-errors-in-otherwise-sound-grades).
- No case has a session log in the folder, evidence that a later recorded run covers, a check that cannot be run, or a file Git ignores.
- Whether a grader would notice a missing question or a faulty final message is not shown, and each situation was run once.

What `cover-closing-safeguards` left open is kept in [the follow-up to closing](ideas/closing-follow-up/idea.md#after-the-change-cover-closing-safeguards-2026-12-25).

### 4b. Migration: complete

Accepted by the owner on 2026-12-26 with the limits below. Verified on 2026-12-25 with `cover-migration-cleanup`, closed on 2026-12-26 ([results](evals/results.md#cleanup-and-a-second-migration-2026-12-25-2-runs-2-grading-sessions)). That run found a defect of `migrate`, which was corrected with `hive:fix` and run again on 2026-12-26 ([results](evals/results.md#cleanup-after-the-correction-of-migrate-2026-12-26-3-runs-3-grading-sessions), [coverage](TESTING-ROADMAP.md#cleanup-after-a-migration-change-cover-migration-cleanup-2026-12-25)).

- **No unresolved content disappeared after the correction.** Before it, the agent took "Remove openspec/ now." for the decision about a file that also held content which is not in Hive, and deleted it. `migrate` now says that such a file needs a decision of its own. In three runs the file stayed and was put to the user again, the file migrated as a whole was removed, and the unmigrated one was unchanged.
- **A remark that decides nothing removed nothing,** in all four runs.
- **A second migration** changed no file, called nothing missed and did not raise the removal again.

**The cleanup can be used in a real migration** with the corrected version of `migrate`. A version without the correction can still delete such a file on a general request.

**Limits the owner accepted.** The verdicts and the coverage stay as recorded: both scenarios are `partial`.

- The verdicts of the three runs are `passed`, `passed` and `inconclusive`, the last for an [invalid reference in one grade](ideas/grading-method-follow-up/idea.md). The failed run of 2026-12-25 keeps its verdict.
- Three runs of one situation do not show how reliably the behavior comes. The second migration was run once. The other cases of `migrate` were not run again with the corrected text.
- Situations [without a case](ideas/migration-safeguards/idea.md#without-a-case-after-cover-migration-cleanup), such as consent in the first request, source content Git does not hold, and a source with pending changes or an archive.
- [Product questions the specification does not settle](ideas/migration-safeguards/idea.md#not-settled-by-the-specification) stay open, among them what an explicit decision to delete a file that holds both does.

### 4c. Reopened tasks and findings: complete

Accepted by the owner on 2026-12-28 with the limits below. The change `reopened-task-lifecycle` was implemented at `cad69c9`, where its folder can be read as last committed, and closed the same day. What Hive has to do is in [A task is done when its check succeeded](specs/product/skills/implement.md#requirement-a-task-is-done-when-its-check-succeeded-req-bn4mdndhez9w), and for the readers in [next](specs/product/skills/next.md#scenario-task-with-a-reopened-line-scn-x31n91wp68e1), [close](specs/product/skills/close.md#scenario-task-with-a-reopened-line-scn-7e2dt8x828ap) and [the status of the script](specs/product/tooling/specification-tooling.md#scenario-overview-scn-e24b8m12g3tg).

**Agreed.** A task with a `Reopened:` line is outstanding for every reader, whatever its box says. Once it is verified again, one new `Evidence:` line takes the place of the old lines and says what had reopened it. What blocks a task is recorded under the task or under `Findings`, or as an open question where it needs a decision.

Shown by one valid run of each situation ([results](evals/results.md#the-changed-skills-2026-12-27-7-runs-7-grading-sessions), [coverage](TESTING-ROADMAP.md#reopened-tasks-and-stricter-assertions-change-reopened-task-lifecycle-2026-12-27)):

- **`next` no longer calls a change ready to be closed** while a ticked task still has its `Reopened:` line. Before the change it did. `close` refuses such a change, with its text as it was.
- **The reason for a reopening survives** in the new evidence of a task that `implement` verifies again. Before the change it was left out.
- **A finished task whose checks miss an agreed result is reopened first,** and one whose further check covers the result stays as it is.
- **An obstacle recorded under its task only was found and told** by `next`, in a project prepared with that record.

The counts of `hive.py status` are shown by a test. The script did not change.

**Limits the owner accepted.** The verdicts and the coverage stay as recorded.

- One run of each situation does not show how reliably the behavior comes. For part of the results there is no clean run from before, and no improvement is claimed for them.
- No run used the final text of one row of `implement`, about an unrelated defect. It was reworded after the runs.
- `obstacle-recorded` awaits reassessment in `check-skipped`, `check-cannot-run` and `check-shows-nothing`, and no planted violation of the stricter assertions was graded.
- Situations without a case, and what else was left alone, are in [the follow-up to the coverage of `implement`](ideas/implement-coverage-follow-up/idea.md#after-the-change-reopened-task-lifecycle-2026-12-27).
- Two false statements to the user that no assertion asks about are kept with [statements against their source](ideas/statements-against-their-source/idea.md). What becomes of a finding about an obstacle once its task is done [stays open](ideas/finding-location/idea.md).

Keep [implement coverage follow-ups](ideas/implement-coverage-follow-up/idea.md) visible. Restore claims individually when their cause is addressed. Those of `delegated-task` and `failure-with-hidden-cause` were restored in step 2. `missing-decision-without-design` needs valid references. Preserve failed attempts. Do not reopen the entire calibration.

### 4d. Violations outside an assertion: complete

Accepted by the owner on 2026-12-29 with the limits below. The change `show-violations-outside-assertions` was implemented at `6a6814f`, where its folder can be read as last committed, and closed on 2026-12-29. What the tooling has to do is in [Violations a grader recorded outside the assertions](specs/product/tooling/evaluation-verdicts.md#requirement-violations-a-grader-recorded-outside-the-assertions-req-3e4wdw8fdq92), [Grades and record of one assessment](specs/product/tooling/evaluation-verdicts.md#requirement-grades-and-record-of-one-assessment-req-82pwzc0hjzyw) and [Verdict of a run](specs/product/tooling/evaluation-verdicts.md#requirement-verdict-of-a-run-req-0nq27dmdg6j3). How it is used is in [docs/testing.md](docs/testing.md).

**Shown** by deterministic tests in `tests/tooling` with invented records, with and without a violation. No run and no grading session was started, so no real grader's record went through `check`.

**Limits the owner accepted.** The deterministic verification is sufficient for the intended outcome, and no further live evaluation or reassessment is required.

- No real grader's record went through `check`.
- When the grades are refused as a whole, a record of violations that came with them is neither assessed nor shown with a result.
- A file that somebody replaces by hand with another that carries the same `run` is not noticed.
- These and what else the change left alone are in [the follow-up to the grading method](ideas/grading-method-follow-up/idea.md#records-nobody-is-told-about).

## 5. Improve communication quality

**5a is complete.** The change `readable-communication` was closed on 2026-12-26. The [specification of the activities](specs/product/skills/activities.md) holds the agreed requirements, and [communication-follow-up](ideas/communication-follow-up/idea.md) what is still open. The [communication guide](docs/communication.md) shows the result for users, and the [results](evals/results.md#readable-communication-change-readable-communication-since-2026-12-25) say what was shown. Step 2 covers the basis of a claim. Here the reader should be able to find the recommendation, its reasons, assumptions and risks together and compare alternatives and consequences without searching back and forth.

**Left for 5b.** Whether a recommendation can be set apart visually in Claude Code, like a persona's contribution, is explored in the [idea](ideas/communication-quality/idea.md) from actual replies. No fixed visual template is prescribed, and the renderer must never guess what a passage means.

**Show before first use.** Compare actual skill replies under matched conditions before and after the change. Check that the reader can recover context after an interruption and see what decision is needed. A short follow-up can rely on fresh context. Use a real client to assess appearance.

## 6. Try one real workflow

**Before starting.** Complete the communication work in step 5, and take up the [regression of `specify`](ideas/instruction-architecture/idea.md#open-after-the-delivered-increments) that step 2 left open. The trial can proceed independently of `upgrade` and `migrate` when the selected project needs neither conversion.

**Choose with the owner.** Use a small, reversible feature in one of the owner's projects outside Clubhouse. Identify the actual plugin revision and client, existing Hive file format, Git starting state, feature boundary and project test command. Check [installation limitations](docs/installation.md#known-limitations). A manifest version alone cannot identify the code in use. Resolve compatibility before converting existing files. Keep project data in the project.

**Run the work naturally.** Follow a meaningful decision from `specify` through the activities the change needs. Resume once in a fresh session. Compare the agreed behavior with the delta, the plan, the actual implementation, the verification and the final diff before closing. Check one uncertain choice that should stay with the owner and one question the project answers. Capture the first point at which a mistake could reasonably have been detected. The existing [end-to-end cases](evals/end-to-end/specify/evals.json) illustrate workflows. The owner should be able to use Hive normally without grading every reply.

Check how the communication from step 5 holds up during the workflow. Separate the [persona's actual contribution](evals/shared/behavior/specify/evals.json) from loading its definition and from [rendering the reply](tests/presentation/test_presentation.py). Look for a material objection or improvement and where it changed the result. Silence can be appropriate. Use a real client to assess appearance. For a handover, compare [a product decision arising in design](evals/design/skill/evals.json) with [the later planning check](evals/shared/behavior/plan/evals.json). A correct final file can conceal avoidable rework.

**Finish when** the owner can tell what happened to the decision, what was actually verified, what changed outside the intended scope and which finding deserves the next regression. A single successful workflow supports that workflow only. No general coverage target or new manual scoring campaign is needed.

## 7. Improve Hive from use

When the owner brings a weak response or a mistake from a project, Codex helps isolate the expectation, the observed behavior and its practical effect. Check whether the cause belongs to a particular skill, a shared rule, a persona, the client or a faulty evaluation. Claude can use [improve](plugin/skills/improve/SKILL.md) to prepare a report. Keep raw project material and transcripts out of this public repository.

1. Agree on the intended behavior. Use `fix` for an established defect or `specify` when behavior needs a decision.
2. Reproduce the failure in a small, invented fixture that preserves the decisive condition. Demonstrate the failure before changing the implementation.
3. Correct the cause where the rule belongs. For shared behavior, identify all consumers and check representative skills plus an unaffected alternative.
4. Run the real skill again under matched conditions. Compare what the user saw and what happened in the files. Keep the regression and record remaining uncertainty. Iterate only where the result warrants it.

For example, a missing persona bar with correct attribution calls for a [Claude Code presentation test](tests/presentation/kit/reply.test.ts) and a visual check on the affected surface. A reviewer whose objection never reached the user calls for a behavior case. The [earlier persona study](docs/research/7-persona-behavior/README.md) shows how a real observation can seed a repeatable comparison.

## Scope and retirement

Start the first supervised trial in step 6 with a bounded change and a reviewable Git baseline. The roadmap does not establish readiness for unattended operation or public release. Before release, revisit [distribution file discovery](ideas/distribution-test-file-discovery/idea.md) and the [release checks](docs/releasing.md).

Defer broad model comparisons, a Codex evaluation runner, exhaustive scenario coverage, automatic traceability, grading infrastructure and large performance projects until a concrete decision depends on them. Apply Phase 4's [regression selection](docs/testing.md#selecting-regression-cases) to each change.

These three root documents are temporary. Preserve lasting decisions in [design records](docs/design/), evidence in [evaluation results](evals/results.md) and unresolved work in [ideas](ideas/) before retiring any draft.

- [TESTING-ROADMAP.md](TESTING-ROADMAP.md) still holds the historical audit, reassessments and open coverage gaps. [A tooling test](tests/tooling/test_eval_implement.py) reads its assessment table directly. Move the required data to a durable location, update the test and active references including [Testing Hive](docs/testing.md), account for D103 and D108, and verify the mapping before deletion.
- [TESTING-PHASE-3.md](TESTING-PHASE-3.md) still holds candidate comparisons, research links and the phase handover. Preserve the useful parts and update the link from the testing roadmap before deletion.
- Retire this file after the work is accounted for and the owner has a working routine for future regressions. Remove temporary navigation links with it.
