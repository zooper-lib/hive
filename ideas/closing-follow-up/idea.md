# Follow-up to closing and putting a consolidation back

## What and why

The change `restore-after-failed-closing` (closed 2026-12-25) lets Hive's script put the living specifications back when a closing fails after its consolidation: `consolidate <name> --keep` and `--put-back`, with `Putting a consolidation back` in `specs/tooling/specification-tooling.md` and `Closing is one operation` in `specs/skills/close.md`. What it found and left alone is kept here. One point is a known risk the owner set aside, the others are gaps in what was verified. The runs and their limits are in `evals/results.md`, "Closing and discarding".

## What was found

### Files outside `specs/` can be overwritten when a closing is put back

- **The risk.** A closing also modifies files outside `specs/`, such as the `Depends on` entry of a dependent change or an open question it records there. When the closing fails, the skill puts these back from the content it noted before it started. A change made to such a file in between, by the user or by another session, is overwritten. Comparing the result with what was noted does not show it.
- **Why it matters.** This is the loss the owner ruled out for the living specifications on 2026-12-25, where the script now refuses to put back a file that changed since the consolidation. For the files outside `specs/` the owner kept the existing handling and asked for the risk to be recorded separately.
- **What is known.** Nothing shows that it has happened. The time between noting and putting back is short, which makes it unlikely and does not rule it out.

### The agent keeps copies of its own

- In all three runs of 2026-12-25 the agent copied files to a temporary folder of its own before it started, in the run of the failed closing the living specification too. It wrote nothing from such a copy back into `specs/`, and removed the folder at the end in the two runs that closed.
- Nothing in the skill asks for these copies or forbids them. The skill says the script keeps what `specs/` held, and that nothing there is changed by hand, also not from what the script kept. The owner decided on 2026-12-25 against a rule about the agent's own copies in that change.
- A copy of a living specification outside the project that a failed closing leaves behind would be a second source for putting back, beside the script's. No run left one.

### What no run with an agent has shown

- **A putting back that the script refuses, or that fails.** The evaluation tooling can make the deletion of a file fail (`INTERVENTIONS` in `evals/run.py`) and cannot change a specification between the consolidation and the putting back. What `close` then tells the user, the scenario `Living specifications that are not put back`, is carried out by the instruction and shown by no run. The script's side is tested in `PuttingBack` of `tests/tooling/test_hive.py`. The owner accepted this on 2026-12-25 as a gap in coverage. A case for it needs a new kind of prepared failure.
- **Other failures and other consolidations.** A consolidation that creates or deletes a specification, a failure of the verification instead of the deletion, and a failure while discarding. The script is tested for the first.
- **More than one run.** Each situation was run once with the final wording: the failed closing in `close/failed-consolidation-rollback`, the closing that succeeds in `close/consolidate-with-dependents`. Both cases fail when the script is not asked to keep, or when the kept folder is deleted before or together with the change folder. How often an agent would do either is not known.

### How the defect stayed unnoticed

- **The situation was not run again after its instruction changed.** The step that notes the earlier content was changed on 2026-12-12 so that it left the living specifications out. The case that brings the failure about existed, and was run again only on 2026-12-25.
- **A check refused a valid, careful course, and only a live run showed it.** The check of `failed-consolidation-rollback` had been tested against planted violations and against valid recoveries. None of the valid ones kept a copy before the script ran, which the first live agent did. The check now accepts that course.

## Directions, not decided

- Let the script keep and put back the files outside `specs/` that a closing modifies as well, with the same refusal, or have the skill compare such a file with what the closing wrote before it puts the earlier content back.
- Add a prepared failure that changes a living specification after the consolidation, and with it a case for a refused putting back.
- When a step of a skill changes, look for the case that brings its situation about and run it, before the change is closed.

## Open Questions

- Is the risk for files outside `specs/` worth a safeguard, and should that be the script's or the skill's?
- Should `close` say anything about copies the agent makes for itself?
- Is a refused putting back worth a new kind of prepared failure in the evaluation tooling?
