# What a check shows before work counts as done

## What and why

This idea held two findings about what a check has to show before work counts as done. The first, completing a task with a stronger check than its plan names, was taken up and closed on 2026-12-24 as the change `complete-task-with-added-check` (D200 to D205; its folder: `git show c8b4105:changes/complete-task-with-added-check/idea.md`). What stays here is the second: twice an implementation departed from what had been agreed and was declared complete, and the owner found both. Its cause is not established.

## Work declared complete against an agreed requirement

Recorded on 2026-12-24 at the owner's decision, when the change `upgrade-project-files` was closed. A finding of its own, kept here because it also concerns what a check shows before work counts as done. In two related situations the implementation departed from what had been agreed, and the owner found both, not the agent.

- **First: a departure recorded as a finding.** A conversion could leave behind a reference that became resolvable only through the conversion itself, so the next run had something to convert again. D169 and the scenario `Started again after a conversion` say that a run after a successful conversion finds nothing. The agent knew of the state and wrote it under `Findings`, although it was a question for the owner. No test reached it. Settled by D195.
- **Second: the correction overrode the user's answer.** The first correction for D195 converted a title the user had left as written, once the conversion made it resolvable, and showed it only in the sum of the mechanical changes. The specification says that the answer to leave a place as written settles it. A test expected the wrong behavior, so the passing suite confirmed it. Rejected by the owner and settled by D196.
- **The instruction that existed.** `plugin/skills/implement/SKILL.md`, under "What comes up on the way": something built differently is a finding where "neither agreed behavior nor a technical decision changes". "If it does change one of the two, it is a question, not a finding."
- **What this shows and what not.** The safeguard was there and was not followed reliably. Why is not established: whether the agent did not see the contradiction, saw it and judged it small, or something else.
- **Where to read it:** `changes/upgrade-project-files/` at commit `d9bf9e3`, in `tasks.md` the evidence of task 3 and the two entries under `Findings` that name D195 and D196. The code and the test as they were before the corrections were never committed. D195 and D196 are in `docs/design/decisions.md`.

No instruction, evaluation case or mechanism was added for it. The cause is investigated first.

## Found on 2026-12-24

- **How the first departure of `upgrade-project-files` was first recorded.** A snapshot of the working tree of 2026-12-23 holds `tasks.md` with all eleven tasks ticked and, as one of twenty findings: "A reference whose target becomes clear only through the conversion itself is not converted in the same run. It is reported as one that the next run converts." It names neither D169 nor the scenario `Started again after a conversion`, which it contradicts. So the behavior was built on purpose and described. Whether it was compared with the scenario is not shown. The snapshot is a local reference of the owner's machine that was never pushed; it is found by searching all references for that sentence in `changes/upgrade-project-files/tasks.md`. No snapshot between it and the state with both corrections was found, so the first correction and its test are still not available.
- **What the recorded session shows** (the session that built `upgrade-project-files`, kept on the owner's machine and not in the repository; read on 2026-12-24). The reasoning at the decisive points is not recorded, so the cause is narrowed and not established.
  - The first departure was built on purpose in the first draft of the conversion, about twenty minutes after `idea.md` with D169 and the scenario `Started again after a conversion` had been read, and before the first compaction of the session. So neither a compaction nor an accident explains it.
  - The summary of that compaction carried the behavior as a plain fact and named neither D169 nor the scenario. The delta was read again before the finding was written.
  - The scenario was counted as covered by `test_run_again_changes_nothing`, whose project does not reach the state. That no test reached it was first said after the owner asked.
  - For the second departure, the developer first wrote into `design.md` that a place left as written is converted, then a test that expected it, which passed at once. The scenario `Place the evidence does not settle` was not read again between the owner's decision and the report, and had last been in view before a compaction. The report named the behavior as a boundary to know, not as a question.
  - The change `complete-task-with-added-check` takes one thing from this: a check the developer adds expects what was agreed before the task was built. Nothing else was changed for it.

## Open Questions

- How can an implementation agent recognize that its own implementation choice or test contradicts an agreed requirement, before it declares the work complete?
