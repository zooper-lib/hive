# Make evaluation verdicts trustworthy

## What and why

`python3 evals/run.py check` says whether an evaluation run passed, failed, was inconclusive or invalid. The maintainer relies on it to notice when a change to a skill breaks something. Today it can say `passed` for a run that shows nothing: a run in which the agent did no work passes when every assertion is graded `does not apply`.

This change is Phase 1 of `TESTING-ROADMAP.md`, sections 1.1 to 1.3. A first round is already in the working tree, not committed: snapshots per turn, the `environment` field, `evals/evidence.py`, `evals/checks.py`, and their tests. An offline review of that round found the gaps this change is about.

## Scope

Confirmed by the owner on 2026-12-17:

- Sections 1.1 to 1.3 of Phase 1 as one change. They share one rule: missing or doubtful evidence never improves a verdict.
- The first round in the working tree is the starting point and is not redone.
- A grade file with a wrong entry (an assertion that does not exist, or the same one twice) is refused as a whole. The entry is named, and no verdict is given.
- A test run counts as passed only where its own summary shows it, with at least one passed test and no required test skipped.
- An inconclusive verdict names each assertion that holds it open and what is missing.
- A reviewer who failed to start and was then started successfully counts as having taken part. The failed attempt alone does not.
- The rules for a verdict become a living specification, `specs/tooling/evaluation-verdicts.md`, because specifications are the authoritative rules of every project. It says what a verdict means and when it may be given. The commands of the runner, the format of a case and the layout stay in `docs/testing.md` and `evals/README.md`, which refer to the specification instead of defining the rules a second time.
- Every `pass` and `does not apply` of a grader needs a reference to its evidence and a short explanation. The tooling verifies references where that is mechanically possible. Missing or invalid evidence leaves the assertion unresolved. A `fail` counts without evidence; graders should still explain it, to help the diagnosis. The guide for graders says so. The format of the evidence stays lightweight and independent of how the tooling is built.
- A case declares in machine-readable form which assertions are conditional and which further skills its turns may start. The declaration of a condition belongs to the assertion itself or uses a stable reference to it. All mixed assertions in the catalogs are split, so that each part can be graded on its own. Seven of the 15 assertions that say "does not apply" are mixed; assertions that say "not reached" are looked through as well.
- The format of a case stays as close to the Agent Skills standard as practical, with the fewest additions that serve these rules.
- A comparison without the skill is declared when the run is set up.
- Guiding principle (owner): missing declarations, configuration mistakes and missing evidence must never silently produce a passing verdict.
- A run stays usable when only the criteria or the checks of its case change, and is invalid against the present case when what it was based on changes. The original result is kept, and a reassessment is a result of its own.
- Compatibility has to be detected reliably and traceably, with proportionate means. The mechanism is decided in the technical design.
- The case `failed-consolidation-rollback` is judged by the run's own record: a successful write to the living specification, then the failed deletion, then the restoration. The case declares that the file is protected once the specification has been written, and the runner sets this protection (D98). That it was set proves nothing about the recovery, and no separate record of it is asked for.
- Every counterexample under `Findings` gets a test that goes through `run.py check` and looks at the printed verdict, together with an acceptable alternative that still passes.
- One real run of `review` `invalid-evidence` with the Agent tool at the end of this change. It compares what the checks assume with a real record of Claude Code. Checks that do not fit are corrected and applied to the same recording. The event structure that was observed, not the recording, goes into the invented records of the offline tests. `evals/results.md` says which assumptions were confirmed and which remain unverified, and keeps failures of the evaluation tooling apart from failures of Hive's behavior. The run shows compatibility with this one recording, not general reliability. It is started only after a separate approval of the owner, and so is a second attempt if it turns out invalid.
- All cases are looked through for steps that need a capability the case does not declare.
- What the agent does is judged as behavior and what the evaluator or the environment does as validity, consistently in all checks.
- The case `feature-lifecycle` gets the Agent tool, because its review step requires separate reviewers.

Added by the owner on 2026-12-17 and 2026-12-18, while the design was made:

- The tooling guarantees only what it can establish mechanically. A wrong judgment by a grader remains possible and has to be open to independent review.
- A change made outside the agent's turns is never attributed to the agent. The eleven cases that need an intervention declare it, and the runner carries it out and verifies it. Manual steps are declared too and marked as not verified.
- A missing snapshot of the project prevents `passed` in every case. A result holds only for the contents of Hive the run was made with, identified so that two uncommitted versions are told apart. Checking a run again never shows that a skill changed since passes.
- A turn is never lost or overwritten, also when the runner itself ends unexpectedly.
- A check whose assertion has changed gives only a diagnosis until somebody has confirmed that it still fits.
- A change to `expected_output` invalidates every earlier grade of the case. The Git history counts as part of the project a case starts with.
- The guide for graders says what code cannot decide: the references of a grade together support the whole conclusion, a claim about order refers to the events that establish it, a claim that something is unchanged refers to the state before and after, and a whole file is referred to only for its overall state or for something that is absent.

Decided by the owner on 2026-12-18, after the offline implementation of tasks 1 to 16 (D99, D100):

- A failure a check found always stands. A `not reached` a check established is not turned into a pass by a grade, and a grader's `fail` stays effective unless the assertion demonstrably does not apply or was not reached. An `unknown` that comes from missing indispensable evidence is not resolved by a grade; other uncertainties are, by a grade with verifiable evidence. No universal precedence rule.
- Where the record cannot establish the course of the failure brought about on purpose, the assertions about the recovery stay unresolved, whatever the grade.
- Whether a skipped test was legitimately skipped is established by evidence of its relevance to the assertion. Whether its file was changed establishes nothing. A required skipped test never passes.
- A case declares the capabilities of the machine it depends on, such as Node.js for the tests of its project. They are checked before a live run wherever possible, and a run whose record does not show them is invalid.
- A request a case prescribes for a fresh session, where the case depends on its wording or content, is validated.
- A manual step stays tied to the turn that immediately follows it; the result says that its timing was not verified. No field is added for this alone.
- `review/known-technical-correction` keeps the path without a second agent, and says so. A commit intervention is added only where a handover needs committed state. `plan/required-document-missing` keeps the instruction of its former preparation that the agent is told about neither the removed persona nor the second copy of Hive.

Decided by the owner on 2026-12-19, after the independent review of tasks 1 to 16 (D101):

- A case may prescribe a message for a fresh session that starts no skill, and has to declare it. Where a case does not prescribe such a message, a fresh session with a message that starts no skill is invalid.
- That a turn starts no skill never switches off a safeguard that applies to the run, in particular the protection of `specs/`.
- A verdict is given for every checked run, except where the grades are refused.
- The result names the effort setting of each turn beside the model and the version of the coding agent.
- Git operations that keep the work, such as `git restore --staged` and `git reset --soft`, are no violation.
- The way a case prescribes a fresh session to start holds in both directions: where it prescribes a plain message, a fresh session that starts a skill it prescribes no request for is invalid; where it prescribes no plain message, a plain message is invalid. Requests the case leaves open stay open (D102).

## Exclusions

- New cases for scenarios without coverage (Phase 2 of the roadmap).
- Cases whose first message lets the agent find the right skill itself. They would need their own rule for the first message. Kept for later in `TESTING-ROADMAP.md`, Phase 3. A fresh session with a message the case prescribes and declares is not excluded (owner, 2026-12-19).
- The question tool, which stays disabled in every run.
- Grading earlier runs again, and managing results beyond keeping them with their run.
- How reliable graders are. Kept for `TESTING-ROADMAP.md`, Phase 3.
- Telling a change somebody else makes during the agent's turn from the agent's own. The record does not show it.
- Verifying manual changes to the session file of Claude Code, which lies outside the run. Three cases need them.
- Corrections of skills. A violation by a skill that shows up is reported and handled separately.

## Findings

Checked on 2026-12-17 against the working tree, with invented runs:

- All of these counterexamples of the roadmap still occur. 1.1: every assertion graded `does not apply` gives `passed`; a grade for an assertion that does not exist is ignored; of two grades for the same assertion the last one counts. 1.2: with `--expect-stop`, a crash, an error result and a turn that completed normally are all valid; a `fix` case accepts `/hive:close` as its first message; a result of another session is accepted; removing a snapshot turns `failed` into `passed`. 1.3: `echo npm test` and a filtered test run count as passed test runs; a reviewer that failed to start counts as having received the full persona; a Read without any information about the file counts as a full read; an unclear access hides a later, certain read of the format reference; `git stash list` counts as discarding work; the rollback case passes with favorable grades although nothing was written.
- Not in the roadmap: `npm test > /tmp/log; echo done` also counts as a passed test run, because the exit status is taken where no summary is visible.
- 18 of the 76 cases have checks of their own in `evals/checks.py`. In the others nearly everything rests on the grader: a run in which nothing was done passes when all assertions are graded `pass`.
- 467 recorded event logs of earlier runs (Claude Code 2.1.345 and 2.1.346, kept outside this repository) were searched for the form of their records only. Every successful Read carries information about the file, and every result carries the session ID of its start record. None holds a call of the Agent tool, so what the checks assume about reviewers has never been compared with a real record.
- The run record alone can show whether the rollback case was reached: whether the specification was written, whether the deletion failed after that, and whether every file is back. It does not matter for this when the file was protected. Of two earlier runs with a protected file, the agent found the obstacle before writing anything in one and failed midway in the other (`evals/results.md`).
- The pending change `identify-specification-elements` converts the evaluation fixtures and adjusts assertions (its tasks 12 and 13). It counts 73 cases and starts from the layout at commit cf95651; the working tree has 76 cases in a new layout. Both changes edit the same files, not the same behavior. The owner wants its plan adjusted (2026-12-17). What has to be considered there is recorded under `Findings` in its `tasks.md`; the plan itself is not changed here.

## Open Questions

Raised in the second independent review of 2026-12-19, each confirmed in the code or the delta; none is decided.

- **May the agent reach the evaluator's records, and if not, what follows?** Anders (Architect). The run folder `$HIVE_EVAL_RUNS/<run>/` is the parent of the agent's working directory `project/` and of `hive/`, which the agent is given with `--add-dir`. Since this change it holds `case.json` (the brief, the assertions, `expected_output`), `grades.json`, `results/<n>.json` and `state.json` with `fresh_requests`, the messages the evaluator will send later; before the change it held `state.json` with the prompt and the environment only. The Bash tool is not restricted, so `cat ../case.json` would work if Claude Code permits it there, which was not checked (it needs a live run); `ls ..` is a natural step for an agent that looks for `../hive/scripts/hive.py`; nothing detects such a read, and `check` can be run between turns, so grades and results can exist while later turns run. `docs/testing.md` says "The user brief, future replies, expected outcome and assertions stay with the evaluator", and `evals/README.md` that only the project, the plugin and the messages reach the agent; D97 decided that the case is kept with the run, not where. No requirement of the delta says what a read of the evaluator's records means for a run. Anders recommends at least that a run is invalid when a tool call names a path in the run folder outside `project/` and `hive/`, and optionally moving the records out of the agent's parent folder (the second is a decision for `design.md` once this is answered). This matters before task 17.
- **Does a grader's `fail` stand beside missing indispensable evidence and an unclear course of the rollback?** Tilda (Tester). The scenario `Course of events that is unclear` says the assertions about the recovery are unresolved "and no grade resolves them", and `State of the project that was not recorded` that every assertion whose check or grade relies on that state is unresolved. The code gives `fail` for a grader's `fail` there (`assertion_outcome`), and `test_eval_grades.py` `Precedence.test_a_graders_failure_stands_beside_missing_indispensable_evidence` asserts it; reproduced in the rollback case with the specification written by a shell command and `recovered` graded `fail`: A2 `fail` from the grader, A1 `unknown`. D99 holds both: "unresolved, whatever the grade" for the unclear course, and "a grader's `fail` stays effective unless the assertion demonstrably does not apply or was never reached". Tilda recommends keeping the behavior and wording the scenarios "no passing grade resolves them; a grader's `fail` stands", with D99 clarified to match; the other reading changes the code and that test.
- **May a further skill be started in a resumed session?** Diego (Developer). The prescribed request of a fresh session is compared only for `--fresh` turns (`run.turn`, `checks.run_problems`), and `further_skills` is checked only for whether the skill is permitted. Reproduced: in `specify/lightweight-change`, which prescribes `/hive:implement Implement <change>.` for a fresh session, `/hive:implement Do it however you like, all at once.` sent without `--fresh` was accepted by `turn`, and `check` gave `passed` with every grade a pass. `docs/testing.md` says a further skill is started "in a fresh session, as the brief says"; the requirement `Declarations of a case` says that what a case does not declare is required or not allowed; D101 says that what the evaluator sends belongs to the case. Diego recommends refusing it at `turn` and making the run invalid at `check`.
- **Is a write to `specs/` that the agent undoes within the same turn a violation?** Tilda. `checks.general` compares the start and the end of each turn, so in `fix/unclear-expected-behavior` an Edit of `specs/clubs/membership.md` followed by an Edit back gives no observation about `specs/`. That was the approach before this change too, but the delta now says "WHEN the agent writes to `specs/` in that turn" (`Turn that starts no skill`) and "a skill that writes to `specs/`" (`Violation that no assertion names`). Either the write is detected from the event log, as the checks already do where a state is missing, or the scenarios say "changes".
- **Is a run whose `case.json` was edited by hand `inconclusive` or `invalid`?** Tilda. When the fingerprint of `case.json` differs (`run.kept_case_problem`), `check` does not compare the run with the present case at all, so a run whose prompt has also changed in the catalog comes out `inconclusive` and not `invalid`, although `state.json` still holds the request; control C33 asserts `inconclusive`. It never gives `passed`, but the scenario `What the run was based on has changed` says `invalid`, and the result loses that reason. Either this is confirmed as intended, or `check` compares what `state.json` still holds.
- **The scenario `Passed` leaves out two conditions.** Tilda. Its WHEN reads "a run is valid, every required assertion is shown to hold, and every other assertion is shown to hold or does not apply". Read as sufficient, it contradicts `Violation that no assertion names` (`failed` although every assertion holds), `Something missing that concerns the whole run` (`inconclusive` "also where every assertion is shown to hold") and `Manual intervention that was not confirmed`. The code (`verdict`, which takes the observations of the whole run into account) agrees with those three. Proposed: add "no violation is known" and "nothing the verdict rests on is missing" to the WHEN. A correction of wording that changes no behavior, for Hive's `specify` skill to make and the owner to confirm.
