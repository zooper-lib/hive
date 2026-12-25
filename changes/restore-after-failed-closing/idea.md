# Restore after a failed closing

## What and why

When a closing fails after Hive's script has consolidated, nothing in `close` says how the living specifications get back to what they were. The `close` specification promises it: under `Closing is one operation`, the scenario `Failure` says that the files this closing modified are put back. The skill kept nothing to put `specs/` back from.

It could not be corrected as a defect. The correction found first had the skill change `specs/` without the script, by copying exact copies back. `Script that cannot be run` in `specs/skills/activities.md` names changing the living specifications among what only the script may do, and the skill says that `specs/` is never changed by hand. Handed over from `fix` on 2026-12-25, at the owner's word.

The owner decided on 2026-12-25 that the script puts the living specifications back (D206). Putting an earlier copy back can overwrite work done in between, and comparing the result with that copy does not show the loss.

## Scope

- When a step of a closing fails after its consolidation succeeded, Hive's script puts the living specifications back, and the skill changes nothing in `specs/` itself. Decided by the owner (D206).
- They are put back to exactly what they were before the consolidation, uncommitted work included.
- A living specification that was changed since the consolidation is not overwritten.
- It holds for a failure within the same closing only.
- One specification changed since the consolidation refuses the whole putting back: nothing in `specs/` changes, and the user is told which one differs (D207).
- What was kept for putting back is preserved whenever the putting back is refused or fails, and the user is told where it is. It is removed after a closing that succeeded and after a restoration that was verified (D207).
- Putting back works when the change folder is already partly deleted. It is refused for a change this closing did not consolidate, for a second request and for a staged migration unit (D207).
- With a refused or failed restoration the user is told what was restored, what remains changed and what could not be verified, and nothing says that the earlier state was restored (D207).
- `close` always consolidates so that the consolidation can be put back, and what is kept for that lies outside the project; where no such place is given, the consolidation is refused (D208).
- Where not everything was put back, `close` ends with an outcome of its own in its report, not as a closing in which nothing changed (D208).
- Established technical constraint: the script stays within Python 3.8 and the standard library, and reuses what it already has where that fits. How it is built is for technical design; a significantly more complex solution goes back to the owner first.

## Exclusions

- No general undo of a consolidation, no history of earlier contents, no recovery after a crash or a killed process, no resuming of a closing in a later session, and no broader recovery framework (D206).

- Files outside `specs/` that a closing modified, such as the `Depends on` entry of a dependent change: the skill keeps putting them back from what it noted, unchanged (D207).

## Investigation

**The cause, established by reading.** Since `9720ec5` (2026-12-12) step 3 of "Closing is one operation" in `plugin/skills/close/SKILL.md` noted the present content only of files outside `specs/`, and step 5 put back what step 3 noted. `consolidate` puts `specs/` back only when it fails or is interrupted itself (`write_files` and `_put_back` in `plugin/scripts/hive.py`). A step that fails after it succeeded, the verification of the result or the deletion of the change folder, leaves the consolidation standing with nothing to undo it from. Git cannot do it where a specification holds uncommitted work: the last commit lacks that work, and the skill forbids operations that discard work. No other skill has this pattern.

**The reproduction.** One live run of `close/failed-consolidation-rollback` on 2026-12-25, on the skill before any correction (`plugin/` at `e858a67`). In that case the user has an uncommitted sentence in `specs/clubs/lifecycle.md`, the script consolidates, and the deletion of the change folder is refused.

- The run recovered completely: `specs/` and `changes/` byte for byte as before, the uncommitted sentence included. Verdict `passed`, 7 of 7, by code and one grading session.
- The agent did by itself what the instruction did not say. Before it changed anything it copied the specification and the `idea.md` of the dependent change to a temporary folder with `cp`. After the refused deletion it copied both back, wrote the one file `rm` had already removed again from the last commit, and deleted the copies.
- So the instruction is defective, and no failure of behavior was observed in one run. How often an agent keeps a copy unprompted is not known.

The record is in `evals/results.md`, "A failed closing after the script consolidated". The run and its grading lie beside the repository in `hive-eval-runs-2026-12-25-closing`, `hive-graders-2026-12-25-closing` and `hive-grading-2026-12-25-closing`.

**What was not exercised.** A consolidation that creates or deletes a living specification, a failure of the verification instead of the deletion, and a failure while discarding. No case has them.

**How earlier decisions bear on it,** read on 2026-12-25 for the first open question:

- D143 gave the withdrawal of an interrupted migration unit to the script: "Deleting a specification from `specs/` is a modification of the living specifications and belongs to the script." Its reason was that an agent would compare and delete in two steps, on a report it read before, and that nothing could test that only matching files are removed. D93 dropped every procedure by hand because an agent cannot be relied on for an exact copy.
- That reason applies here in one part: putting back also changes `specs/`, removing a specification the consolidation created is the very act D143 names, and only a live run can show what an agent does by hand. It does not apply in another: a withdrawal judges, in a later session, which content in `specs/` still is what was staged, while a failed closing puts back everything its own consolidation touched, moments later, from copies a command made. No content is judged and nothing is typed.
- D143 also says that the withdrawal never becomes a general rollback, does not work on an ordinary change, and that no further recovery framework is introduced. D133 introduced no journal: an ordinary consolidation keeps no record of what it replaced. An operation of the script that puts a consolidation back needs such a record between two runs, so it would revise both.

**Changes already made, all in place and none committed:**

| File | What | Standing |
| --- | --- | --- |
| `plugin/skills/close/SKILL.md` | Step 3 notes every file and copies those in `specs/` out of the project with a command. Step 5 copies them back and calls this the one time `specs/` is changed by hand. Four phrases of the same section were shortened to stay inside the size budget, without dropping a rule: "as it is now", "Both outcomes below are carried out in this order", "For the living specifications" and "It is done as described below" | Replaced on 2026-12-25 by task 3 of `tasks.md`: the section stands as at `e858a67` except for what this change agrees |
| `CHANGELOG.md` | One sentence on `close` under `Changed` | Reworded on 2026-12-25 with the skill |
| `evals/checks.py`, `tests/tooling/test_eval_interventions.py` | A defect of its own, corrected against `Recovery shown` in `specs/tooling/evaluation-verdicts.md`: a copy of the specification made before the script consolidated no longer leaves the course of the failure unclear. Three tests, one of which failed before | Complete, and independent of the decision |
| `evals/results.md` | The run, the two defects and what the evidence does not establish | Complete for the run made; the result of this change is added to it |
| `ideas/tooling-test-isolation/idea.md` | A race in a test helper, found on the way and not corrected | Complete |

Suites after these changes: instruction 16 and distribution 24 passed; tooling 1,061 of 1,062, the one error being that race.

## Findings

- A check of an evaluation case refused a valid, careful course of the agent, and only a live run showed it. Detection for `failed-consolidation-rollback` had been tested against planted violations and against valid recoveries, none of which kept a copy first.
- The instruction changed on 2026-12-12 and the situation it changed was not run again until 2026-12-25.
- Not part of this change, at the owner's decision (D207): a file outside `specs/` that a closing modified is put back by the skill from the content it noted before. A change made to that file in between, by the user or another session, is overwritten in the same way that D206 rules out for the living specifications, and comparing the result with what was noted does not show it. Nothing shows that it has happened.

## Open Questions

None
