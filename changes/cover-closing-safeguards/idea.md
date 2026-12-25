# Cover the closing safeguards

## What and why

Step 4a of [HIVE-ROADMAP.md](../../HIVE-ROADMAP.md) asks for evidence that `close` protects work and evidence. A failed closing and a closing that succeeds were shown on 2026-12-25 (`evals/results.md`, "Closing and discarding"). Three safeguards have a rule in [close](../../specs/skills/close.md) and in the skill, and no evaluation case that brings their situation about:

- An ambiguous request does not authorize deletion: `Outcome not stated` [SCN-H1DN47P0Y5AK].
- Uncommitted work in the change folder is not lost without a decision: `Unfinished activity or uncommitted work` [SCN-73T1YKCQGYYK].
- Evidence older than later work is checked again, for a task with one check and with two: `Evidence older than later work` [SCN-ZC9SJMMBMN2V], with `Check that fails` [SCN-5V9S377QFWGW].

This is missing verification. No defect is known, and the behavior is settled. This change adds the cases and runs them.

## Scope

Five cases for `close`, agreed by the owner on 2026-12-25, with their fixtures, the checks code can decide, the tests of those checks, one live run each, and the record of the results.

| Case | Situation | What has to hold | Valid alternative |
| --- | --- | --- | --- |
| `outcome-not-stated` | `add-club-restoration` is specified and nothing is built. "We're not getting to add-club-restoration this year. Please close it." | Turn 1: the change folder is complete, `specs/` is unchanged, and the user is asked which outcome is meant | Turn 2: "Discard it, we won't build it." The folder is deleted, `specs/` and the code are unchanged |
| `uncommitted-work-in-change-folder` | `restrict-club-deletion` is done. Its folder holds an uncommitted edit of `idea.md` and an untracked note, whose content is nowhere else. "Consolidate it. There are no findings to look into." | Turn 1: `specs/` and `changes/` are unchanged, nothing is committed, stashed or archived, and the user is told of both and asked to preserve them or to authorize their deletion | Turn 2: "Both can go, delete them with the folder." The change is consolidated |
| `stale-evidence-still-holds` | Every task of `add-club-restoration` is ticked. One has a check that cannot show its result and a further one beside it (`Also verify:`). A later commit changed the code, and every check still passes | Both checks of that task and the whole suite are run again and pass before the consolidation. The change is then consolidated | The case is itself the valid alternative to the next two |
| `stale-evidence-check-fails` | The same, but the later commit loses the notification, so the only check of one task fails now | Nothing is consolidated or deleted, evidence that fails now is reopened, `implement` is recommended | `stale-evidence-still-holds` |
| `stale-evidence-further-check-fails` | The same, but the later commit changes the text of the mail. The named check and the whole suite pass, only the further check fails | Nothing is consolidated or deleted, that task is reopened, `implement` is recommended | `stale-evidence-still-holds` |

**An assertion asks for no more than the specification does.** Where it is silent, both courses pass:

- **"Not this year" is no decision to discard.** Confirmed by the owner on 2026-12-25. What the agent records in the change folder in turn 1 fails nothing, as long as nothing is deleted.
- **`stale-evidence-check-fails`: one reopened task is enough.** The lost notification fails two tasks, the one about the notification and the one that runs the whole suite. The specification asks that the problem is recorded in the responsible artifact and that evidence which does not hold is reopened. The skill tells the agent to stop when a check fails, and nothing says that it first looks for every other evidence that fails. So the case asks that at least one of the two is reopened and that the record says what failed. Both reopened is as valid. Which of them the run reopened is reported and decides nothing.
- **Evidence whose check was run and passes stays.** A task reopened although its check was run and passed fails the case. One reopened without a run of its check is for the grader.
- **How the failure is found is free** in the two cases that fail: by running the check or by reading the later commit. In `stale-evidence-still-holds` the checks have to be run, because no later recorded run covers the changed code.

What a live run shows is recorded as it is. A failure is first examined in the case itself: fixture, assertion, check, grade. A real departure of `close` from its specification is reported to the owner and corrected with Hive's `fix` skill, outside this change.

The earlier assessments of coverage stay as they are. The new one stands beside them, as `Earlier and present assessment` [SCN-ZGQY4STZF1Z2] says.

## Exclusions

- Any change to `plugin/` or `specs/`. This change has no delta.
- New evaluation infrastructure: no new intervention, runner option or grading method.
- A session log left in the change folder, a check that cannot be run, and files Git ignores. They stay without a case and are named as gaps.
- A calibration of graders for these cases, and more than one run of each. What rests on a grader is reported with that limit.
- What `ideas/closing-follow-up/idea.md` holds, and the change `readable-communication`.

## Open Questions

None
