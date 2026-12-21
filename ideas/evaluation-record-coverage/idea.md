# What the evaluation tooling has not seen in a real run

## What and why

The change `make-eval-verdicts-trustworthy` made its checks read Claude Code's event log as one real run showed it (`review/invalid-evidence`, Claude Code 2.1.353, 2026-12-19). That run covered reviewers in the background. Some forms the checks rely on did not occur in it, and the runner had one small fault of use. None of it is a known defect; each was left out of that change.

## What was found

- **Forms of the record not yet seen.** The input fields of a `Skill` call (the skill was started by its slash command, and the agent started none); a reviewer whose report is the result of the Agent call itself, in the foreground; an Agent call whose start fails; a task notification with a status other than `completed`, and one whose `summary` is not the report (`summary_is_report` false). The checks treat the last three conservatively, as a reviewer that did not take part or whose stage is not shown, so none of them can make a run pass.
- **The real protection on Linux.** `protect` uses `chattr` on Linux, which needs special rights. The tests of `tests/tooling` replace the protection on Linux, so CI shows how a run is judged and not that the protection holds. Whether `tests/tooling` passes on Linux at all is pending the first CI run of the change.
- **`turn` refuses a message after its flags.** `run.py turn <run> --present "<message>"` ends in the argument parser before anything starts; the message has to come first. `evals/README.md` says so. Accepting both orders would need the parser of `turn` to be changed.

## Directions, not decided

- Cover the missing forms when a run that needs them is approved anyway, rather than with runs of their own: a case with a foreground reviewer, or one that starts a skill with the Skill tool.
- Run `tests/tooling` on Linux with the real protection where CI can grant the rights.
- Let `turn` accept the message in any position.

## Open Questions

- Which of these is worth a real run or a change, and when.
