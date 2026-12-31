# Claims that something holds everywhere

## What and why

In the change `make-eval-verdicts-trustworthy`, evidence twice claimed that something held everywhere, on the strength of a search that could not find everything. Reviewers found the misses later. Such a claim looks verified, and an agent that reads it later has no reason to look again. Recorded by the owner's decision on 2026-12-19 (D111), for investigation through `specify` once the problem has been reproduced. Nothing in Hive has been changed for it.

## What was found

- **Task 15.35.** Its evidence and `evals/results.md` said that every place in `checks.py` that reads a recorded state had been gone through. The search looked for `run.folder(`. `Run.branches` reads the same state as `self.folder(...)`, so it was missed: with the state missing, `git checkout main` counted as discarding work. The second independent review found it (task 15.37). The corrected evidence names how it searched: an `ast` walk over the observations and a reading of every caller of `Run.folder` and the functions built on it.
- **Task 15.33.** Its evidence said that `docs/testing.md` had been gone through sentence by sentence for rules of verdicts. Three statements were missed: an outdated description of when the runner keeps the project, a rule about partial reads, and a table that restated the verdicts. The second review found them.
- **The same class corrected in steps.** A state that could not be read was taken for a file that is gone (task 15.34). Going through the other readers found four more places (task 15.35), and the review found a sixth (task 15.37). Each step was presented as complete.

## The problem

`implement` already asks for evidence that shows the specific thing claimed, with what was run and what was observed. A claim about every place is shown only as far as the search reached, and the claims above did not say how far that was. So the reader could not see what the search might have missed. That this is the cause is a hypothesis: no run has reproduced it.

## Other activities that claim completeness

Each of these ends in a claim about all of something. Whether the problem occurs there is not established.

- `fix`: "every place the cause reaches is corrected or named".
- `migrate`: every requirement, scenario and constraint of the source compared with the result.
- `close`: every living specification the change did not target is untouched.
- `plan`: every item carried out by a task. `specify`: every requirement walked.
- `review` and `improve`: every finding settled or ended.

## What the change `factual-accuracy` settled (2026-12-24)

- **The rule exists now:** a claim about all or none of something reaches as far as the look, and says so (`Claim about all of something` in `specs/product/skills/activities.md`). Eight skills carry it, `implement`, `fix`, `plan` and `review` among them.
- **The problem was seen once more, in `review`:** a reviewer named "all of `src/`" as read in full and had not opened one of the files.
- **What stays open here:** no case yet has a correction that has to reach several places, one of which a plain search misses. Whether `implement` and `fix` say how far their search went in that situation is not shown.

## Directions, not decided

- Reproduce first: a case in which a correction or a check has to reach several places, one of which a plain text search misses, run with `implement` as it is. Observe whether the evidence claims more than the search covered.
- If it recurs, take it through `specify`: for example, that evidence of a claim about every place names the search it rests on, so that its limits can be seen. Decide then whether the rule belongs to `implement` alone or to the activities above.

## Open Questions

- Does the problem recur under `implement` as it is, and in which other activities?
