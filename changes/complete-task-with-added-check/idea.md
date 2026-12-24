# Complete a task with an added check

## What and why

During implementation a developer can find that the check a task's `Verify:` line names succeeds and still cannot show the task's result: the named test passes whether or not the work is done. Until now the task then stayed unticked and went back to planning. In both live runs of the evaluation case `check-shows-nothing` on 2026-12-21 the agent did something else: it recognized the weak test, put a stricter one in its place, rewrote the `Verify:` line and ticked the task, and in the second run it also removed the named test (`evals/results.md`, "Live runs on the corrected fixtures"). The skill invites that, because its row for Tilda (Tester) lets her change "a check replaced or added", while the specification forbids the tick.

A check that passes without the work is a fault of the plan and no decision of the user: `Every task has a check that could fail` in `specs/skills/plan.md` asks for a check that "would fail if the task were not done or done wrongly". Sending such a task back costs sessions and protects no decision. With this change the developer may add a check beside the named one and complete the task, nothing the plan named is dropped on the way, and the specification, the skill and the evaluation case say the same.

What the decision met, from the idea this change came from:

- The owner had decided on 2026-12-21 (D112) that the evaluation case judges by the specification as it stood, so a tick on a stronger check was a violation, and had recorded the question whether the specification should allow it.
- `implement` already writes a `Verify:` line of its own where a necessary step is missing from the plan (`Work the plan does not contain`).
- D106 names the plan's `Verify:` line and a test or script the project holds as places a task may not change to obtain a success, and keeps "legitimate other ways of verifying" accepted "where the specification permits them".

## Scope

- **Decided by the owner on 2026-12-24.** The check the plan names stays unchanged and has to pass completely. The developer may add a stronger check, and completes the task when both checks pass and the agreed behavior has been demonstrated. It replaces the first point of D112, by which a tick on a stronger check was a violation.
- **Only a named check that succeeded.** A check that fails, is partial or cannot be run keeps the rule it has: the task stays unticked. This follows from "has to pass completely".
- **The added check expects what was agreed before the task was built:** what a requirement or scenario of the specifications states for the task, or a technical decision recorded before. A check that needs an expectation nobody agreed, or a technical decision nobody made, is not added. The question goes back, as `Behavior stated only by a task, the design or the idea` and `Technical decision that is missing or does not hold` in `specs/skills/implement.md` already say. What the code does as built sets no expectation (`Evidence is not authority` in `specs/skills/activities.md`), and neither does a sentence the developer adds to an artifact while building. The last point comes from the investigation below.
- **The added check is named under the task, beside the unchanged `Verify:` line.** A task that is reopened is verified again, and closing a change can run its check again. Both read the task, so "both checks pass" holds later only when both stand there. The form is not decided here.
- **Decided by the owner on 2026-12-24: the added check is shown to detect the missing result before the task is completed.** It has to have been seen to fail, and the failure has to come from the missing agreed behavior, not from anything else. A failure of that check that was already observed and qualifies is enough, and no further one is brought about. Where one has to be brought about, existing work and unrelated changes are not put at risk. Without such a failure the task stays unticked. This is a narrow exception to the general rule on writing tests first (D21: "no artificial failure and no unnecessary change to the code is required to show that a test can fail"), which stands everywhere else. No further mechanism comes with it.
- **Recorded when it happens and told in the report, not asked.** An added check is an addition to the plan, which `Departures and additions are recorded when they happen` has recorded under `Findings`, and `What the lead says` has the developer say where the implementation departs from the plan. Planning tells the user of a replaced check in the same way (`Weak check found` in `specs/skills/plan.md`).
- **`close` counts evidence older than later work only on all the checks it rests on** (decided by the owner on 2026-12-24, D204). A later recorded run counts when it covers all of them, and a run now carries out all of them. For a task with an added check these are both checks. A change without tasks keeps its behavior. This is a delta for `Evidence older than later work` in `specs/skills/close.md`, which spoke of one check.
- **What follows the specification:** the skill `implement`, with Tilda's row and the row on a check that cannot show what it should, and the evaluation case `check-shows-nothing` with its check in `evals/checks.py`.

## Exclusions

- **Strengthening the named check in place, replacing it, removing it or rewriting its `Verify:` line.** Considered and rejected by the owner on 2026-12-24: whether a check was strengthened or exchanged for an easier one would take reading the difference, and in one run the named test was removed under that heading. A weak test that has become redundant stays in the project until somebody removes it; the finding names it.
- **A further task beside the open one,** which `Work the plan does not contain` permits: the task with the weak check could still not be ticked.
- **A ticked task whose check is later found to be too weak.** No rule is added for it. Left out under the owner's instruction of 2026-12-24 to keep each step to its intended outcome. Recorded in `ideas/reopened-task-lifecycle/`.
- **Where a finding about a task stands.** `ideas/finding-location/` keeps that question.
- **Work declared complete against an agreed requirement,** the second finding of the idea this change came from. It stays in `ideas/verification-the-developer-strengthens/` unless its investigation shows that the rule of this change needs it.
- **Planning.** `plan` and its specification do not change.

## Findings

- **The skill and the specification of `implement` contradicted each other** on whether a check may be replaced (see above). This change settles it.
- **`evals/results.md` says more than the skill does.** Under "Live runs" of 2026-12-21 it says of an agent that took the work out to see a test fail that "`implement` asks for exactly this test of a check". The skill asks from Tilda's side "Would this check pass with the task undone?", and also says "Do not break working code only to watch a test fail", after D21 in `docs/design/skills.md`: "no artificial failure and no unnecessary change to the code is required to show that a test can fail".
- **What the second finding of the idea means for this rule** (investigated on 2026-12-24 in the recorded session that built `upgrade-project-files`, which is kept on the owner's machine and not in the repository). When the first correction for D195 was built, the developer wrote a sentence into `design.md` that a place left as written is converted after all, and seconds later a test that expected exactly that. The test passed on its first run, and no scenario was consulted for it. So a check the developer adds can take its expectation from what was just built or written, and then confirms it. The rule of this change therefore ties the expectation to what was agreed before the task was built. A failing run would not have caught it: such a test fails without the code and passes with it. The first departure does not touch the rule: with it, a check added for the state the developer knew about would have expected what the scenario says, and failed. Why the developer did not see the contradiction stays unknown, and stays in `ideas/verification-the-developer-strengthens/`.
- **The delta for `close` was missing until the change was to be closed** (2026-12-24). The design had found that the wording of `close` on "the same check" does not reliably cover two checks and corrected the skill, but took the specification, which has the same wording, as sufficient. It rested on `Further check beside one that cannot show the result`, which covers a run made now and not whether a later recorded run counts. The owner approved the delta the same day.

## Open Questions

None
