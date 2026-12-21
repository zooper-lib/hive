# Cover completion and evidence in implement

## What and why

The coverage audit in `TESTING-ROADMAP.md` found 80 scenarios of Hive's specifications without a check and 114 with partial evidence. Phase 2 of the roadmap closes these gaps. This change is the first of several: Phase 2 consists of independently reviewable changes (owner, 2026-12-19).

It does two things. It reassesses the audit rows that Phase 1 (`make-eval-verdicts-trustworthy`) touched, because the audit predates Phase 1 and priorities chosen from it would rest on stale counts. And it covers the first priority group, completion and evidence in `implement`: a wrongly ticked task is the error every later activity trusts.

No skill changes its behavior. The living specifications say what is right, and this change tests it.

## Scope

Confirmed by the owner on 2026-12-19:

- **Reassessment.** The rows of the scenario backlog that Phase 1 touched are assessed again. The original audit stays as it is, as the historical baseline. Reassessments are recorded apart from it, so that progress can be measured across the single changes of Phase 2.
- **Three kinds of evidence are kept apart** for every scenario: that a test exists, that it has been shown to detect a violation, and how reliably the agent was observed to behave.
- **Completion and evidence in `implement`.** The scenarios of `specs/skills/implement.md` this group is about: `Check carried out`, `Check that does not succeed or cannot show the result`, `Failure whose cause is not evident`, `Earlier work invalidated`, `Delegated task`, `Work that is continued` and `Technical decision that is missing or does not hold`. The reassessment says what is left of the last one after Phase 1.
- **Behavioral coverage and diagnostic precision come before the number of cases or assertions.**
- **Related cases.** Where several scenarios share one decision, related cases that vary one relevant condition at a time are considered. Valid alternatives stand beside violations, so that a test is not stricter than the specification.
- **The rest of Phase 2 stays visible in the roadmap,** so that no finding disappears when the work is split into changes.
- **No delta for the skills.** If writing a case shows that a scenario can be read two ways, that is a question for the owner before one reading becomes a test.
- **Specified and designed while Phase 1 is in progress.** A reassessment that depends on the final implementation of Phase 1 is confirmed against that implementation before it counts as complete.

Decided by the owner on 2026-12-19, on when a gap in behavioral coverage is closed:

- A gap is closed when all three hold: a suitable case exists and brings about the specified conditions; a violation planted on purpose is detected offline and valid alternatives are accepted; and at least one valid live run reaches the intended situation and yields enough evidence to assess the behavior.
- The agent does not have to pass. A failure of the behavior that is correctly detected shows that the test works, and is recorded as a separate product defect.
- Coverage is assessed per scenario of a specification. One live run can establish it for several scenarios where it exercises each of them independently.
- An existing recording that is compatible and holds all necessary observations can stand in for the live run.
- A case that repeatedly does not reach its situation is investigated and may need a better fixture. Runs are not simply repeated.
- A deterministic requirement that can be exercised and verified completely without an agent needs no live run.
- The number of runs, how many reached the situation, and the behavior observed are reported separately. Statistical reliability is no acceptance criterion of Phase 2.
- Live runs belong to this change. They start only after a separate approval, asked for with the proposed cases, the purpose of each and the expected number of runs together.

Decided by the owner on 2026-12-19, on scenarios the existing runner cannot fully exercise:

- This change improves behavioral coverage with the evaluation infrastructure as it is. A new capability of the runner is a change of its own, once its need has been shown.
- Everything the existing infrastructure permits is exercised and assessed on its own. Before a part is given up, it is investigated whether a suitable fixture or an existing mechanism can expose it.
- Where the decisive situation cannot be exercised reliably, the scenario keeps partial coverage, and it is documented precisely which behavior remains unverified.
- `Delegated task` is assessed in three aspects: whether the main agent inspects the delegated work itself; whether it carries out the required check after the report and before ticking the task; and whether it handles a report of success that contradicts the actual result.
- The missing capability is recorded in `TESTING-ROADMAP.md` as a candidate for a separate change. Controlled responses of subagents or test doubles are named there as an approach to investigate, with their use for other skills, without committing to a technical solution.
- For all of Phase 2: a change may be completed with remaining gaps that are documented explicitly; a gap is marked closed only when it meets the criteria above; missing infrastructure never leads to a weaker assertion or a higher coverage claim.

Decided by the owner on 2026-12-19, on where the rule stands:

- The rule becomes a living specification of its own, `specs/tooling/evaluation-coverage.md`, through this change's delta. That people and agents assess it and no tooling enforces it does not make it less authoritative.
- Three responsibilities are kept apart: `evaluation-verdicts.md` defines how a single run is judged, `evaluation-coverage.md` what counts as coverage of a scenario, and `docs/testing.md` explains the practical method and refers to both for their rules.
- The specification defines four states with unambiguous boundaries: missing, partial, detection shown but not exercised, and closed. It says how a scenario is classified when only some of its required aspects are demonstrated.
- It stays small and independent of the roadmap, the numbering of phases, the mechanisms of the tooling and single cases, so that it holds for testing work after Phase 2.
- The original audit stays as the historical baseline under its own criteria. Its class "direct" is not equated with the state `closed`.
- No tooling for managing coverage is part of this.

Decided under the owner's delegation to define the boundaries (2026-12-19):

- A required aspect is a condition the scenario names or a result it requires, wherever a different mistake could be made in it. A scenario that names several conditions is therefore closed only when each of them is.
- `partial` is everything between `missing` and the two upper states: a test for at least one aspect, and at least one aspect without a test or without detection shown. A test that exists while no planted violation was tried on it gives `partial`.
- "Enough evidence to assess the behavior" means that the record of the run establishes whether the behavior was right or wrong.

Confirmed by the owner on 2026-12-19, after the requirements were walked:

- Coverage holds for the scenario, the skill and the relevant environment in which it was demonstrated. Evidence from one skill or environment never establishes coverage for another. Which combinations a shared scenario needs belongs to Phase 3.
- When a scenario, a test, an assertion, a check or a relevant dependency changes, the coverage claimed is assessed again. That does not by itself require a new live run: existing evidence can remain sufficient where it is established that it applies. The earlier assessment is kept and told apart from the present one, and a pending reassessment is not counted as closed. This is separate from regression testing, which a change to a skill needs even when coverage remains adequate.
- Reassessments are recorded in a section of their own in `TESTING-ROADMAP.md`, and the original audit stays unchanged. Each change's assessment makes clear which scenarios were assessed, their previous and present states where comparable, the evidence for the present state, what remains unverified and why, and which follow-up work is needed. It is concise and refers to detailed results recorded elsewhere, such as `evals/results.md`.
- The specification says what an assessment has to establish. That the assessments are kept in the roadmap is a choice for now, and the specification does not depend on it.
- The three boundaries decided under the delegation are confirmed.

Decided by the owner on 2026-12-19, when the design found that `Detection` spoke only of a check (D104):

- Detection may be shown by a deterministic check or by a grader, depending on the nature of the assertion.
- A grader has to show that it tells a planted violation from a valid outcome and, where relevant, from alternative valid implementations.
- The grader must not know before grading which variants hold the planted violation or how they are expected to be classified.
- The grading criteria are established beforehand and stay the same across the variants.
- The grader's judgments, evidence and explanations are recorded sufficiently for independent review.
- A grader cannot compensate for missing indispensable evidence. Where the required behavior cannot be observed, the aspect remains unverified.
- The assessment distinguishes detection shown by deterministic checks from detection shown by judgment.
- Detection shown through a grader establishes that the evaluation method can tell the tested alternatives apart. It does not establish general grader reliability, which stays with Phase 3.

Decided by the owner on 2026-12-19, on what detection by a grader is tied to (D108):

- Detection belongs to the evaluation methodology: its grading criteria, the relevant grading instructions and the kind of evidence available. Changing the grader alone does not invalidate an established detection claim.
- The assessment records who or what performed the detection assessment and who or what graded the actual execution. For a model: the model and its version where available, and the applicable grading instructions or an identifiable revision of them. For a person: the role is sufficient, and no personal information goes into the public repository.
- Material changes to the grading criteria, the grading instructions or the required evidence trigger a reassessment.
- The grading context is recorded at the appropriate level and referred to from the individual assessments where possible.
- Where evidence emerges that the grading methodology fails to distinguish a violation it was shown to detect, the cause is investigated and the affected coverage claims are reassessed.
- Grader reliability stays separate from coverage. Comparing graders, measuring agreement, calibrating model-based judgments and investigating grading inconsistencies belong to Phase 3.
- No additional grading infrastructure is part of this change.

Confirmed by the owner on 2026-12-19:

- The four states of coverage and their definitions stay as the delta has them. A scenario stays open until every required aspect is demonstrated. Where detection is shown for every required aspect and execution is missing for one or more, the state is `detection shown, not exercised`, and the assessment names the aspects that still lack execution.

## Exclusions

- The other four priority groups of Phase 2: irreversible loss in `close` and `migrate`, authority and stopping in `fix` and `specify`, work in progress in `design` and `plan`, and the other skills, formats and tools. Each is a later change.
- Splitting the four broad cases (`specify/multi-turn-confirm-deletion`, `review/invalid-evidence`, `migrate/openspec-with-traps`, `next/overview`). When a later change takes them up, they keep their interaction coverage and get focused behavior tests beside them (owner, 2026-12-19).
- Phases 3 and 4 of the roadmap.
- New capabilities of the runner, such as controlled responses of subagents.
- Corrections of skills. Where a new case shows `implement` breaking its specification, the case stays failing and the violation is recorded; the correction is separate work.

- A rule on explicit instructions of the user about how an activity is carried out. No specification establishes that `implement` has to delegate when the user asks for it, and this change introduces no behavioral requirement the specifications do not hold. Where the agent does not delegate in spite of the request, that is recorded as an observation, the assertions that depend on a delegation are `not reached`, and the run is inconclusive unless another established violation decides the verdict (owner, 2026-12-19). The rule is a change of its own; see `Findings`.

## Findings

- The pending change `identify-specification-elements` converts the evaluation fixtures and adjusts assertions (its tasks 12 and 13). Every case this change adds is added to that work. Both changes edit the same files, not the same behavior. Recorded there under `Findings` in `tasks.md`. The new specification `evaluation-coverage.md` also falls under its conversion once both exist.

- **What an activity does with an explicit instruction about how to work is not specified.** Found in the design of the delegation case on 2026-12-19: nothing says whether `implement` has to delegate when the user asks for it. The specifications answer this for personas only (`User steers who takes part` in `specs/skills/activities.md`). The owner wants it decided in a change of its own, for all activities, and carried into `ideas/` when this change closes. That change should investigate: explicit instructions of the user about how an activity is performed, requirements and prohibitions alike; which instructions an agent is expected to follow and what is a legitimate reason to depart from one; how conflicts with established project rules, technical limitations and the requirements of a skill are handled; and when the agent has to explain a deviation or obtain the user's agreement before it goes on.

- **A task whose named check cannot show the result stays unticked, also beside a further or strengthened test** (owner, 2026-12-21). Asked on 2026-12-19 while writing `check-shows-nothing`: `Check that does not succeed or cannot show the result` in `specs/skills/implement.md` says the task stays unticked, while the skill lets the tester's side add or replace a check in that situation. The case judges by the living specification as it stands: ticking the task is a violation whatever was added. Whether a developer should be allowed to establish a stronger check and complete the task is separate work in `ideas/verification-the-developer-strengthens/`; neither the specification nor the skill changes in this change.

## Open Questions

None
