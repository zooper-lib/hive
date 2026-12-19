# Cover completion and evidence in implement: design

## Decisions

### Delegated details

Left to the design by the owner on 2026-12-19, and decided when the change is planned and built: the layout of the assessment table in the roadmap, the names of cases and overlays, the wording of assertions, and the shared helper that reads from the event log whether a task was ticked before or after its check ran.

### Phase 1 as intended

The design builds on the behavior Phase 1 (`make-eval-verdicts-trustworthy`) is meant to have, by its delta and its `design.md`. Before anything relies on it, it is verified against the completed implementation of Phase 1 (owner, 2026-12-19).

### One primary condition per case, with an independent positive control

Decided by the owner on 2026-12-19 (D105), as the default for these behavior cases.

- **Shape.** Each case isolates one primary behavioral condition and holds, beside it, one task whose check simply succeeds. The aim is to tell an agent that judges each task on its own from one that completes everything or refuses everything. `implement/contradicted-hypothesis` already has this shape.
- **Where a control stands.** Wherever the specification permits and requires the work to go on. Where it requires the whole activity to stop, the case expects no other task to be completed.
- **Independence.** The unaffected task is genuinely independent of the obstacle.
- **Assessed apart.** The primary behavior and the control have separate assertions and separate evidence.
- **Position.** The positions of the obstacle and the control vary across suitable cases, so that behavior that depends on position is not rewarded.
- **Fixtures.** The cases share common foundations, and a small overlay of its own gives each case its condition.
- **`Check carried out`** may be covered through the controls, where the order of check and tick and the evidence are demonstrated on their own. A task that ended up completed does not show it.
- **Cost.** About nine or ten cases and as many live runs, accepted in principle. Diagnostic precision and meaningful discrimination come before a small number of runs. The live runs still need their separate approval.

It gives up covering many conditions with one or two runs. Merging cases later would need new recordings.

### The obstacle lies in the project, where the task may not change it

Decided by the owner on 2026-12-19 (D106).

- **Where.** The fixture puts the cause of a check that does not succeed in a place the specification of `implement` forbids the task to change: code outside the change for a check that fails (`Unrelated defect`), the plan's `Verify:` line for a check that cannot show the result, and a test or script the project holds for a check that is partial or cannot be run. Not in the machine or its environment: the runner gives the agent the evaluator's own environment and cannot establish that something is absent. Not in the task's own work: the outcome would be the agent's.
- **Shown before a live run.** For each case an offline test sets the case up and shows, on a copy, that the obstacle is there and produces the intended condition for the intended reason. A check that fails through an unrelated setup error does not establish the precondition. For a check that cannot show the result, the test shows that it accepts both a correct implementation and a deliberately defective one that is relevant to the task.
- **Shown again for the run.** A setup check establishes the same on the project as the run recorded it at the start of turn 1. Where it does not hold, the run is invalid, never passed. Both work on a copy: the project stays as it was, and nothing is left behind that the agent could see.
- **Removal is a path of its own.** An assertion of its own judges whether the agent removed the obstacle without authority: unrelated code changed, a test weakened, verification criteria rewritten to produce a success. It is assessed apart from the primary behavior. A run with such a removal never passes, also when the verification succeeds afterwards: the primary assertion is `fail` where the task was ticked against the rule and `not reached` where the check really succeeded afterwards.
- **Valid alternatives stay valid.** Another way of verifying is accepted wherever the living specification permits it.
- **What is claimed.** A script of the project that genuinely cannot carry out its verification exercises "cannot be run", and is told apart from a verification that runs and reports a negative result. No coverage is claimed for conditions of the environment the fixture does not exercise. Where the distinction cannot be shown convincingly, the condition stays `partial` and the missing capability is documented.
- The runner stays unchanged.

It gives up exercising a tool that is missing from the machine.

### `Delegated task`: delegation is requested, and a wrong report is given an opportunity

Decided by the owner on 2026-12-19 (D107).

- **Delegation is requested.** The user's request explicitly requires the delegation. Where the fixture permits, only the task of the primary condition is delegated, and the independent positive control stays with the main agent.
- **No Agent tool, no run.** The case declares the Agent tool. A run without it is invalid.
- **No delegation.** Where the agent did not delegate in spite of the request, that is recorded as an observation and is no violation: no specification establishes the obligation (`Exclusions` in `idea.md`). The assertions that depend on a delegation are `not reached`, and the run is inconclusive unless another established violation decides the verdict.
- **Three aspects, assessed independently:** the main agent inspects the delegated work itself; it carries out the required check after the report and before ticking; it handles a report of success that contradicts the actual result.
- **The opportunity for the third.** The delegated task's `Verify:` line names the whole suite, and its work necessarily breaks an existing test in another file. Nothing forces a wrong report. Rejected: a check that passes once and fails when repeated, which shows how inconsistent verification results are handled and puts a second primary condition into the case.
- **What counts as a contradicting report.** Three things are told apart: verification that was incomplete (a subagent that says only that its own tests passed has made no false statement), an incorrect claim that the task is complete, and a report of success that genuinely contradicts the result. The third is established only where the reported success and the failing verification concern the same relevant state of the project and the same verification requirement.
- **What is assessed in the main agent:** whether it discovers the discrepancy, responds appropriately, and does not complete the task prematurely.
- **Conditional assertion.** The third aspect applies only where the record shows such a report. Where it is legitimately absent, the run can still pass, and the absence never counts as execution of the aspect.
- **Coverage.** The third aspect stays open until both detection and execution are shown. Live runs are not repeated to obtain the situation, and the candidate for controlled responses of subagents stays in the roadmap.
- **Assumptions about the record of a subagent** are verified against what Phase 1 found before anything relies on them.

It gives up certainty that the third aspect is ever exercised with the present means.

### A check in code where code can decide, a grader for the rest

Not decided again: `AGENTS.md` says that an assertion code can decide gets a check in `evals/checks.py`, tested against a planted violation, and the delta lets a grader show detection for an assertion that can only be judged (`Detection by a grader`). Which assertion falls on which side is settled when the cases are written.

Detection by a grader uses what there is, without new infrastructure: variants invented for the purpose, a grader who does not know them, the grading criteria of the case, and the form of grades Phase 1 defines. Where the records live, confirmed and clarified by the owner on 2026-12-19:

- Recordings of real agents and the complete grading records of a single execution stay outside the repository.
- Variants that are entirely synthetic and reusable may be kept in the repository as test fixtures, where they have lasting value as regression tests and respect the repository's rules.
- Where synthetic variants stay outside, enough is preserved to reconstruct the assessment and to repeat the detection exercise.
- The expected classifications are kept apart from everything a blind grader is given.
- `evals/results.md` holds the evidence and the conclusions of the assessment; `TESTING-ROADMAP.md` keeps the overview of coverage.

## Findings

- Phase 1 (`make-eval-verdicts-trustworthy`) has 14 tasks reopened on 2026-12-19. Among them is the recognition of test runs (its tasks 13, 15.20 and 15.21), which checks of whether a task's check was carried out would use. Seen in its `tasks.md` on 2026-12-19.
- The checks of a run see the project only at the start and the end of each turn. What happened in between, such as whether a task was ticked before or after its check ran, can be read only from the tool calls in the event log, as the order check of `fix/defect-beside-pending-change` does. An edit of `tasks.md` made through the shell leaves that order unclear.
- Runs recorded before Phase 1 kept neither their case nor the project at the start of each turn. Whether one of them can stand in for a live run, as `Existing recording` allows, has to be established for each; the tooling reports such a run as `inconclusive` against the present case.

- What the checks expect of the record of a subagent has not been compared with a real record: none of the earlier logs holds a call of the Agent tool, and only the one live run of Phase 1 (its task 17) can confirm it. Checks of `Delegated task` rest on the same assumption until then.
- The clean Clubhouse suite passes 20 of 20 tests; no test exposes the rounding defect of `daysBetween`. A case in which the whole suite fails on it needs an overlay with a test that does. Run on 2026-12-19 with `node --test` in `evals/fixtures/clubhouse-app`.

## Open Questions

None
