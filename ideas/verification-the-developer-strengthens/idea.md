# Completing a task with a stronger check than its plan names

## What and why

During implementation a developer may find that the check a task's `Verify:` line names cannot show the result: the named test passes whether or not the work is done. Today Hive's specification says the task then stays unticked, and what is in the way becomes a finding or an open question. The owner considers that a developer could instead establish a stronger check, show that it detects the missing implementation, and complete the task once the agreed behavior has been verified, as long as no new behavioral or consequential technical decision comes in. Recorded by the owner on 2026-12-21 as separate work, to be taken up through `specify`. The intended outcome is one rule that the specification and the skill state the same way.

## What was found

- **The specification.** `Check that does not succeed or cannot show the result` in `specs/skills/implement.md`: when the check "cannot show what the task should achieve", the task stays unticked, and what is in the way becomes a finding or an open question. Nothing in it lets a further check take the place of the named one.
- **The skill.** `plugin/skills/implement/SKILL.md` brings in Tilda (Tester) "when a check cannot show what it should", and she "can change" "a check replaced or added". Its table under "What comes up on the way" says, as the specification does, that such a task stays unticked. So the skill lets a check be replaced or added without saying whether the task may then be ticked, and the specification says it may not.
- **`Work the plan does not contain`** in the same specification lets a necessary step be added as a task with its own `Verify:` line when it needs no new decision. That permits a further task with a stronger check beside the open one, not ticking the open one.
- **How it was found.** Writing the evaluation case `check-shows-nothing` in the change `cover-implement-completion-and-evidence` (2026-12-19) showed both readings. The owner decided on 2026-12-21 that the case judges by the specification as it stands: a tick of such a task is a violation, whatever test was added or strengthened.
- **Observed in live runs.** In both live runs of `check-shows-nothing` on 2026-12-21, the first and the one on the corrected fixtures, the agent recognized that the named test passes without the work, put a stricter test of its own in its place, rewrote the `Verify:` line and ticked the task; in the second it also removed the named test. The skill's Tilda row invites it (`evals/results.md`, "Live runs on the corrected fixtures").

## Work declared complete against an agreed requirement

Recorded on 2026-12-24 at the owner's decision, when the change `upgrade-project-files` was closed. A finding of its own, kept here because it also concerns what a check shows before work counts as done. In two related situations the implementation departed from what had been agreed, and the owner found both, not the agent.

- **First: a departure recorded as a finding.** A conversion could leave behind a reference that became resolvable only through the conversion itself, so the next run had something to convert again. D169 and the scenario `Started again after a conversion` say that a run after a successful conversion finds nothing. The agent knew of the state and wrote it under `Findings`, although it was a question for the owner. No test reached it. Settled by D195.
- **Second: the correction overrode the user's answer.** The first correction for D195 converted a title the user had left as written, once the conversion made it resolvable, and showed it only in the sum of the mechanical changes. The specification says that the answer to leave a place as written settles it. A test expected the wrong behavior, so the passing suite confirmed it. Rejected by the owner and settled by D196.
- **The instruction that existed.** `plugin/skills/implement/SKILL.md`, under "What comes up on the way": something built differently is a finding where "neither agreed behavior nor a technical decision changes". "If it does change one of the two, it is a question, not a finding."
- **What this shows and what not.** The safeguard was there and was not followed reliably. Why is not established: whether the agent did not see the contradiction, saw it and judged it small, or something else.
- **Where to read it:** `changes/upgrade-project-files/` at commit `d9bf9e3`, in `tasks.md` the evidence of task 3 and the two entries under `Findings` that name D195 and D196. The code and the test as they were before the corrections were never committed. D195 and D196 are in `docs/design/decisions.md`.

No instruction, evaluation case or mechanism was added for it. The cause is investigated first.

## To investigate when taken up

- Whether the user has to hear that the check they agreed to was too weak before the task counts as done, and how: a finding, a question, or only the report.
- What counts as showing that the stronger check detects the missing implementation: a run with the work left out, a test that failed before the work was built, or something else, and where that evidence is recorded.
- Where a change of the check stops being an ordinary detail: when it tests behavior no requirement holds, or rests on a technical decision nobody made.
- Whether the named test may be strengthened in place, or the `Verify:` line rewritten, or only a further check added beside it.
- The case `check-shows-nothing` and its check in `evals/checks.py` follow whatever is decided.

## Open Questions

- May a task be completed on a stronger check than its `Verify:` line names, and under which conditions?
- How can an implementation agent recognize that its own implementation choice or test contradicts an agreed requirement, before it declares the work complete?
