# What happens to a reopened task once it is verified again

## What and why

Hive's sources disagree about the `Reopened:` line of a task in `tasks.md` once the task is done and verified again. In the change `make-eval-verdicts-trustworthy`, five tasks were verified again and ticked, with the `Reopened:` line kept beside the new `Evidence:` line. `close` then counted them as unfinished, and `hive.py status` reported "5 reopened" for a change whose tasks were all ticked. Recorded by the owner on 2026-12-19 as separate work. The intended outcome is one task lifecycle that every source describes the same way, without ambiguity.

## What was found

- **`implement`, skill and specification.** A task whose evidence becomes doubtful is unticked, with `Reopened: <date>, <by what>` in place of its `Evidence:` line, and verified again (`specs/skills/implement.md`, scenario at line 77). The skill says what happens to the line only for a change without `tasks.md`: under `Verification` in `idea.md`, it "is replaced by the new evidence once its work is done and verified" (specification line 85). For a task in `tasks.md` it says only "tick the box and add the evidence", nothing about the `Reopened:` line.
- **`improve`** records outstanding work as "a task that is unticked, with `Reopened: <date>, <by what>` in place of its `Evidence:` line", the same form as `implement`.
- **`close`** lists "a `Reopened:` line" among the prerequisites that fail, beside an unticked task and missing evidence, without regard to the tick.
- **`next`** counts unticked tasks, "with or without a `Reopened:` line", as outstanding. It treats a change as built and verified when "every task is ticked", and looks for a `Reopened:` line only under `Verification` in `idea.md`. So a ticked task that keeps its `Reopened:` line counts as done for `next`, but as unfinished for `close`.
- **`hive.py status`** counts every task with a `Reopened:` line as reopened, ticked or not.
- **What gets lost.** Replacing the line with the new evidence drops the reason the task was reopened. In that change, the owner asked to keep that reason, so it went into the new `Evidence:` line.

## To investigate when taken up

The specifications of `implement`, `close`, `next` and `improve`, the artifact format of `tasks.md` and `idea.md` as the skills describe it, the skills themselves, and `hive.py status`:

- Which states a task can be in (open, done, reopened, done again), and which form in the file marks each.
- Whether the reason for a reopening is kept once the task is done again, and where.
- That `close`, `next` and the status tooling read each state the same way.
- **A ticked task whose check is found to be too weak** (2026-12-24, left out of the change `complete-task-with-added-check`). In 8 of the 9 runs of the first round of 2026-12-21 the agent found that the test behind the evidence of ticked task 1 did not check one clause of its scenario, and reopened or strengthened the task (`evals/results.md`, "Live runs", the first flaw of the fixtures). `Earlier work invalidated` in `specs/skills/implement.md` names a correction or a later task as what makes evidence doubtful, not a weak check that is found. Whether it should, and whether such a task is reopened before a check is added to it, is not decided.

## Open Questions

- What is the lifecycle of a task, and which form in `tasks.md` marks each of its states?
