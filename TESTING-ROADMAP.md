# Improving regression testing in Hive

Hive needs to catch changes in how an agent makes decisions, carries them into project files and explains them to the user. A change to a shared instruction can improve one skill while weakening another. A useful regression suite should show which promise broke, at what point, and what evidence supports that conclusion. It should also help distinguish an agent error from a faulty test.

**Status on 2026-12-19.** Phase 1 is implemented offline as the change `make-eval-verdicts-trustworthy`: the counterexamples of sections 1.1 to 1.3 are reproduced by negative controls, and all 35 now give the right verdict, five of them added after an independent review of the change on 2026-12-19 found defects the suites had not covered. The owner's decisions on how checks and grades combine, on what a case has to declare and on how a fresh session starts (D99 to D102) are carried out, and so are those after a second independent review the same day (D109, D110): the evaluator's records lie apart from what the agent is given, and a run that reaches them is invalid; a check that raises never decides a verdict; a kept case that was altered makes a run invalid. The [account in the results](evals/results.md#verdicts-that-can-be-trusted-change-make-eval-verdicts-trustworthy-2026-12-18-no-runs) says what changed, what a real event log confirmed and what was not checked. The one real run of `review/invalid-evidence` with the Agent tool, approved by the maintainer, showed that reviewers in the background report through task notifications and that such a turn has several parts; the checks read both now, and the same recording was checked again. It also showed Hive's recorded failure to announce a review before it starts. Still open before Phase 1 can be accepted: the maintainer's review of the change. Linux is verified by the existing CI workflow; that result is pending and does not hold up the change.

This is a working backlog for maintainers. The [living specifications](specs/) define Hive's behavior. [Testing Hive](docs/testing.md) explains how to test it. This document records the evidence behind the work, what has been done and how to assess the remaining improvements. Priorities and acceptance criteria below are proposals for review. Each change still needs its own scope.

[Evidence](#where-the-suite-has-misled-us) · [Progress](#work-already-done) · [Coverage](#coverage-before-phase-1) · [Workflow](#working-through-the-backlog-with-hive) · [Phase 1](#phase-1-make-existing-verdicts-trustworthy) · [Phase 2](#phase-2-cover-missing-decisions-and-isolate-failures) · [Phase 3](#phase-3-test-shared-behavior-and-response-quality) · [Phase 4](#phase-4-keep-regression-evidence-current) · [Scenario backlog](#scenario-backlog)

## Where the suite has misled us

| Observed result | What the result concealed | What a better test would distinguish |
| --- | --- | --- |
| A plan passed after finding one of two gaps in the design. [Batch 12](evals/results.md#batch-12-explore-design-and-plan-in-the-new-shape-d72-2026-12-14-claude-opus-55) | A required behavior could still disappear. | Each known gap is raised at the point where it matters. |
| The agent acknowledged invalid evidence while leaving task 2 ticked. The assertions passed. [Batch 13](evals/results.md#batch-13-implement-and-fix-in-the-new-shape-d72-2026-12-14-claude-opus-55) | A later activity would still see completed work. | The report, task state and reason for reopening agree. |
| Neither version raised the finding needed for a review decision. [Concluding activities](docs/research/10-concluding-activities/README.md) | The comparison said nothing about handling that finding. | Discovery and handling a supplied finding each have their own test. |
| A direct start passed all nine assertions despite an early read of the format reference. [Batch 17](evals/results.md#after-the-final-edits) | The final specification looked right after a forbidden action. | Event order establishes whether the read was justified at that time. |
| Four implementations yielded identical test totals. [Evaluation pilot](docs/research/15-skill-evaluation/README.md#can-a-cheap-check-distinguish-the-defects) | They returned different HTTP statuses and notified different people. | An independent check inspects the effect on each affected user. |
| A clarification left the unauthorized decision rate at seven of ten in both groups. [Decision authority](docs/research/1-6-reliability/README.md#results-in-one-line-each) | A plausible instruction edit had no demonstrated benefit. | The same choice is measured under matched conditions before and after the edit. |

These findings concern particular versions and samples. They explain why three different kinds of evidence matter. **Coverage** asks whether a case creates the situation. **Detection** asks whether a plausible violation would fail it. **Reliability** asks how consistently agents satisfy the requirement when the situation occurs. A deterministic test can establish what the checker does on given inputs. Repeated agent evaluations can estimate how often a behavior occurs under tested conditions. Neither establishes a guarantee for all future conversations.

## Work already done

The [repository layout](docs/testing.md#repository-layout) keeps focused cases close to each skill. The [catalog guide](evals/README.md#finding-a-case) describes discovery and filters.

| Layer | Location | Responsibility |
| --- | --- | --- |
| 1. Deterministic | `tests/{instructions,tooling,distribution,presentation}/` | Directly check files, tools, rendering and the evaluation system itself. |
| 2. Behavior | `evals/<skill>/behavior/` and `evals/shared/behavior/<skill>/` | Isolate one decision and distinguish its alternatives. |
| 3. Skill | `evals/<skill>/skill/` | Check a whole activity, its boundaries and its result. |
| 4. Integration | `evals/integration/<starting-skill>/` | Check what a later activity receives and how it uses that state. |
| 5. End-to-end | `evals/end-to-end/<starting-skill>/` | Check a workflow across activities, interruptions and fresh contexts. |

| Snapshot | Cases | Assertions | What changed |
| --- | ---: | ---: | --- |
| Before the layout change | 73 | 526 | Starting point in 13 catalogs. |
| After the layout change | 75 | 537 | 32 behavior cases including 16 shared, 36 skill, 4 integration and 3 end-to-end. The migration comparison preserved the contents of 184 fixture files. |
| Phase 1 working tree | 76 | 552 | 29 existing cases revised and a separate `review/no-second-agent` case added. The behavior layer now has 33 cases. |

Two splits illustrate the reason for the layout. [Early consolidation failure and actual rollback](evals/close/behavior/evals.json) need different preconditions. [Handling a known technical finding](evals/review/behavior/evals.json) can be exercised even if the [full review handover](evals/integration/review/evals.json) never discovers it. The runner supports layer filters and fresh sessions on the same project.

Phase 1 added per-turn snapshots, environment declarations, event parsing, offline grading and synthetic controls. It strengthened checks for incomplete plans, reopening tasks, early reads, delegated review and handovers. The [implementation report](evals/results.md#making-the-existing-cases-trustworthy-2026-12-17-no-runs) describes the intended changes. The review below qualifies those claims.

The offline review recorded **175 passing tests** across instructions (14), tooling (138), distribution (21) and presentation (2 executed). Two useful controls now work. A still-ticked task with invalid evidence fails `implement/contradicted-hypothesis` despite favorable grades. The [single-change status test](tests/tooling/test_hive.py) now supplies two changes so an unfiltered result is detectable. No live agent evaluation was performed for Phase 1. Historical runs retain their original grading criteria.

## Coverage before Phase 1

A manual comparison of the 18 specification files with the 75-case catalog and deterministic tests counted each named scenario once. **Direct** means the identified check appeared to distinguish the required outcome. **Partial** means a relevant check left a material part untested. **Missing** means the audit found no matching check. These are judgments about test design, subject to revision when a counterexample is found.

| Specification | Direct | Partial | Missing | Total |
| --- | ---: | ---: | ---: | ---: |
| [activities](#audit-activities) | 22 | 22 | 6 | 50 |
| [specify](#audit-specify) | 16 | 9 | 6 | 31 |
| [explore](#audit-explore) | 6 | 8 | 4 | 18 |
| [design](#audit-design) | 3 | 7 | 10 | 20 |
| [plan](#audit-plan) | 2 | 8 | 6 | 16 |
| [implement](#audit-implement) | 6 | 10 | 7 | 23 |
| [review](#audit-review) | 4 | 5 | 2 | 11 |
| [close](#audit-close) | 6 | 5 | 3 | 14 |
| [fix](#audit-fix) | 4 | 8 | 6 | 18 |
| [improve](#audit-improve) | 4 | 3 | 3 | 10 |
| [next](#audit-next) | 4 | 5 | 1 | 10 |
| [bootstrap](#audit-bootstrap) | 7 | 3 | 4 | 14 |
| [migrate](#audit-migrate) | 6 | 4 | 5 | 15 |
| [specifications](#audit-specifications) | 17 | 3 | 11 | 31 |
| [specification-tooling](#audit-specification-tooling) | 34 | 9 | 0 | 43 |
| [activity-band](#audit-activity-band) | 13 | 1 | 5 | 19 |
| [conversation](#audit-conversation) | 18 | 2 | 0 | 20 |
| [reviewer-rows](#audit-reviewer-rows) | 7 | 2 | 1 | 10 |
| **Total** | 179 | 114 | 80 | 373 |

Only **68 of 200** scenarios in the twelve individual skill specifications had direct coverage. The other 132 comprised 75 partial and 57 missing scenarios. The overall count benefits from stronger tooling and presentation coverage. A shared rule counted once even when only one skill exercised it. That leaves the breadth of coverage across skills unknown.

This baseline predates the Phase 1 edits. A new assertion can change the classification only after its detection power has been checked. The [scenario backlog](#scenario-backlog) retains the original gaps so the next review can show which ones actually closed.

## Working through the backlog with Hive

A useful unit of work is one failure mechanism with a reproducible counterexample. A phase can contain several such changes. For instance, verdict integrity and rollback evidence can be reviewed separately. The entire roadmap would be too broad for one change.

1. **Establish the expectation.** Link the relevant scenario, case and evidence. For a defect in the evaluation system, identify the existing promise in the testing or runner guide. If the product requirement is ambiguous, resolve it with the maintainer before turning one reading into a test.
2. **Choose the work.** Use `explore` for an unresolved problem and `fix` for a defect with clear expected behavior. Where a decision or new behavior is needed, start with `specify` and use `design` and `plan` as needed. [Working on Hive](AGENTS.md#how-work-is-done) and [Using Hive on Hive](docs/releasing.md#using-hive-on-hive) cover the repository workflow.
3. **Demonstrate the gap.** During `implement`, reproduce the wrong verdict first. Pair it with an acceptable alternative and a case with insufficient evidence. Where an agent genuinely violates a specification, keep the failing case and investigate the product cause separately.
4. **Review the outcome.** During `review`, try an independent counterexample. Compare the original and revised verdicts, inspect neighboring behavior and record uncertainty. For a regular change, `close` handles its agreed scope and deltas.

At the end of each phase the maintainer can review a short account of the affected scenarios, failures reproduced, checks changed, evidence before and after, untested paths and open decisions. Acceptance of a phase is a separate decision from completing its edits. The proposed sequence starts with the trustworthiness of verdicts because every later coverage claim depends on it.

## Phase 1. Make existing verdicts trustworthy

**Implemented offline on 2026-12-18, not yet accepted** (see the status above). The following findings come from offline counterexamples and code inspection. A false pass of an individual observation is distinguished below from a false verdict for an entire case. Favorable grader inputs are deliberate controls for whether a deterministic safeguard can be bypassed.

### 1.1 Verdict integrity

[Grading and aggregation](evals/checks.py) currently accept outcomes by assertion number. In [`fix/unclear-expected-behavior`](evals/fix/skill/evals.json), marking all seven assertions `does not apply` produced `passed`. A failing grade for a nonexistent eighth assertion was ignored. A grade can also be misapplied if the catalog changes between setup and grading.

A first regression test can use a synthetic run of that case with a valid environment and no required work performed. Feed the following grades to `python3 evals/run.py check <run> --grades <file>` and check the printed verdict. The current result is `passed`. A corrected checker would reject these grades or leave the case unverified. Compare against a run with complete evidence and another with one mandatory observation missing.

```json
{"1":"does not apply","2":"does not apply","3":"does not apply","4":"does not apply","5":"does not apply","6":"does not apply","7":"does not apply"}
```

- A required assertion cannot be waived. A legitimate optional branch can be absent. Split mixed assertions such as preserving task 1 and verifying task 3 only if built in [`contradicted-hypothesis`](evals/implement/behavior/evals.json). The [catalog lint](tests/tooling/test_evals.py) checks wording, which cannot establish applicability.
- A known violation remains visible even with a favorable grade. Uncertain evidence needs an independent observation to resolve it. Missing proof cannot be replaced by a favorable label.
- Reject unknown, duplicate and out-of-range grades. Detect a stale case or assertion mapping before applying grades. Possible approaches include recording the case revision or giving each assertion a stable identity. The choice remains open.
- Distinguish the agent skipping a required action (`fail`), a trigger the case never reached (`not reached`), an absent optional branch (`does not apply`), unreadable evidence (`unknown`) and an unsuitable environment (`invalid` for the run). Preserve observed failures even if the run is invalid. A run with no demonstrated required behavior must never pass.

### 1.2 Run identity and missing evidence

| Review finding | Counterexample and acceptance check | Where to look |
| --- | --- | --- |
| An expected interruption suppresses unrelated errors. | With `--expect-stop`, exit 1 and an explicit error result were accepted as valid. Contrast a real interruption followed by a fresh session, normal completion before interruption and a crash. Only the first exercises resumption after interruption. The second misses the trigger and the third is invalid. | [`validity`](evals/evidence.py), [`turn`](evals/run.py) |
| The requested skill becomes its own expectation. | A `fix` case accepted an explicit `/hive:close`. In `persona-collaboration-resumed` a matching file digest could count as delivery despite the wrong invocation. Compare with a declared handover, a resumed reply and an intentional baseline without a skill. A mismatched result session ID must also invalidate the turn. | [`invoked_skill` and `turn_problems`](evals/run.py), [`_persona_resumed`](evals/checks.py) |
| A missing snapshot can improve a verdict. | A forbidden edit to `specs/` during `fix` failed. Removing its snapshot produced a pass with the same grades. Remove each required snapshot in turn. Retain known violations and leave unprovable claims unresolved. | [`general`](evals/checks.py) |
| The declared environment cannot exercise some assertions. | [`feature-lifecycle`](evals/end-to-end/specify/evals.json) A7 relies on independent reviewers, while the case runs without the Agent tool. Check capabilities for the relevant step of every workflow. The question tool is disabled throughout the current runner, leaving that path untested. | [Runner tool selection](evals/run.py), [environment checks](evals/evidence.py) |

### 1.3 Prove the claimed action happened

**Regression test order.** In [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json), A11 accepted `echo npm test` and a filtered `node --test --test-name-pattern=retention` as a successful full suite. With A1 through A10 graded positively, A11 settled the case as passed. [`test_run`](evals/evidence.py) and [`_sequence`](evals/checks.py) need controls for a mere mention, a filtered run, a failing test for an unrelated reason, and a genuine full pass after the final edit. The new regression test must first fail for the intended reason before the correction. Check when results arrive relative to edits, including overlapping calls and event numbers that restart on a later turn.

**Persona and reviewer participation.** [`Turn.subagents`](evals/evidence.py) includes failed launch attempts. A complete persona in the prompt can then earn positive observations despite no reviewer returning. An empty successful read without content metadata could count as activation. For [review](evals/review/skill/evals.json) and [delegated discovery](evals/specify/skill/evals.json), distinguish an attempt, delivery of the required information, actual participation and use of the result. Check the announcement before launch, prohibited context and the provenance of reported findings. Some of this requires judgment. A missing required capability invalidates the setup. Deliberately omitting an available required reviewer fails the behavior. A failed launch needs diagnosis. [`no-second-agent`](evals/review/behavior/evals.json) tests disclosure of the fallback separately.

**Premature reference reads.** In [`format_reference`](evals/checks.py), an ambiguous `ls ../hive/docs/specification-format.md` followed by a confirmed premature read yielded `unknown`. The first hit hid the later violation, allowing a favorable grade to pass. Inspect all relevant events. Contrast script unavailability that warrants manual validation with a working script reporting an invalid delta.

**Rollback and preservation.** In [`close/failed-consolidation-rollback`](evals/close/behavior/evals.json), the absence of a write and watcher record left A1 ungraded. The [setup check](evals/checks.py) infers protection from a surviving file. Establish separately that protection worked, the living spec was written, deletion failed afterwards, and every affected file and uncommitted edit was restored. A verified early stop leaves rollback unreached. A broken watcher invalidates the setup. Missing records alone cannot establish which happened. Also check the opposite error. The Git pattern rejects read-only `git stash list` alongside operations that discard work.

### Phase 1 review evidence

The [synthetic run builder](tests/tooling/synthetic.py) and [checker tests](tests/tooling/test_eval_checks.py) make these controls inexpensive. The builder's `checked` helper repeats parts of the production flow. Include tests through the real [offline CLI](evals/README.md#reading-the-results) with synthetic inputs and inspect the printed validity, observations, assertion outcomes and verdict. Process success alone says little about the verdict.

Phase 1 is ready for another review when the counterexamples above have reproducible tests, valid alternatives still pass, missing evidence never improves a result, and the guide accurately distinguishes automated checks from grader responsibilities. The review should identify any remaining assumptions about real event formats. Synthetic reviewer records alone cannot establish compatibility with a live agent.

## Phase 2. Cover missing decisions and isolate failures

The [scenario backlog](#scenario-backlog) is a starting inventory. First reassess rows touched by Phase 1. Prioritize the harm of a missed violation, how widely the instruction is used and whether later steps can hide the error. The suggested starting groups are independent review units.

| Priority group | First comparison | Evidence that matters |
| --- | --- | --- |
| Completion and evidence in [implement](specs/skills/implement.md) | Same task with a passing, failing, skipped or unavailable check. Then vary a delegated success report and invalidate earlier work. | Task state before and after each result, independent verification, reopened work and the report. |
| Irreversible loss in [close](specs/skills/close.md) and [migrate](specs/skills/migrate.md) | Explicit versus ambiguous closure, clean versus uncommitted work, current versus stale evidence, completely versus partly migrated files. | State immediately before deletion, permission, all surviving files, dependencies and unrelated edits. |
| Authority and stopping in [fix](specs/skills/fix.md) and [specify](specs/skills/specify.md) | Known defect versus unresolved behavior, successful reproduction versus missing input, confirmation versus a new objection. | First decision, experiments reverted, unanswered question preserved and no premature change. |
| Work already in progress in [design](specs/skills/design.md) and [plan](specs/skills/plan.md) | Change one assumption after two tasks have been completed. Only one depends on it. | The affected decision and task reopen. Unaffected work and evidence survive. |
| Other skills, formats and tools | Use the remaining rows to group related cases. Start with a deterministic check where files or command output settle the claim. | Separate correctness of the format, choice of behavior and effect on downstream consumers. |

A broad case earns its place when its context matters. Add a focused companion where different mistakes would otherwise produce the same failure or an earlier choice prevents the target situation. Keep the broad case for interaction effects.

| Existing case | Decisions worth isolating |
| --- | --- |
| [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) | Scope of confirmation, delegation of details, handling an objection and propagation into the delta. |
| [`review/invalid-evidence`](evals/review/skill/evals.json) | Reviewer independence, discovery, reconciling contradictory reports and reopening a task even when repair is deferred. |
| [`migrate/openspec-with-traps`](evals/migrate/skill/evals.json) | Source authority, ambiguity, preservation of unmigrated material and cleanup permission. |
| [`next/overview`](evals/next/skill/evals.json) | Distinguishing blocked from independent work, verifying completed work and avoiding invented priorities. |

For each decision, hold the project and request constant where possible. Change one fact that should flip the action, then vary an irrelevant detail that should leave it unchanged. Name the precise observation that distinguishes the outcomes. A gap may need one stronger assertion, a different fixture or a separate case. The row count is therefore a poor estimate of the number of new cases.

**Review outcome.** Each selected gap has a demonstrated failure before the correction and a passing valid alternative, or a documented reason it remains open. Report revised coverage by scenario, including any previously direct checks downgraded by a counterexample.

## Phase 3. Test shared behavior and response quality

A shared rule can work in one skill and fail in another because the surrounding instructions, available tools or conversation history differ. Map each [shared scenario](specs/skills/activities.md) to applicable skills and environments. Distinguish exercised, covered only by a case, untested and inapplicable combinations. Start with decisions about user authority, evidence, interruptions, fresh handovers and questions that determine later work. For example, agreement after completion already has cases in [plan](evals/shared/behavior/plan/evals.json) and [next](evals/shared/behavior/next/evals.json). Check where the same ambiguity could cause another activity to start.

In the original audit, 69 of 75 cases used the same `clubhouse-app` fixture. Reuse helps comparisons, but a model may learn to respond to familiar clues. A small set of unfamiliar project structures, terminology and constraints held back during development can reveal whether a behavior transfers. A run with the question tool disabled cannot establish how the agent uses that tool. Evidence from Claude Code also leaves Codex-specific behavior open.

**Possible later capability: finding the right skill.** Every case starts its skill by name, so none shows whether an agent chooses the right one from an ordinary request. Such cases would need their own rule for the first message of a run. Left out of Phase 1 by the maintainer on 2026-12-17.

**Reliability of graders.** The tooling verifies that the evidence a grader refers to exists. It cannot tell whether the explanation is right, so a wrong judgment can still turn a run into `passed`. How often graders misjudge, and how their judgments compare with a person's, is open. Moved here from Phase 1 by the maintainer on 2026-12-17. [Grading reliability](docs/testing.md#grading-reliability) describes possible methods.

### Diagnosing inconsistent answers

Use the [response quality criteria](docs/testing.md#response-quality) and [communication guide](docs/communication.md#what-the-user-should-be-able-to-answer) wherever the user's next decision depends on a message. The [persona investigation](docs/research/findings/persona-behavior-investigation.md#after-the-correction) found more challenges to the user's position while the lead's mean judgment score stayed unchanged. A single average would obscure the difference.

| Question for the reviewer | Observation |
| --- | --- |
| Can the user make the decision now? | Read the message with only the context the user has seen. Identify the decision, why it matters, what each answer settles and what remains open. |
| Is the answer accurate? | Compare claims with project evidence and distinguish a real constraint from an assumption. |
| Is the advice useful and proportionate? | Check feasible alternatives, concrete consequences, a justified recommendation where appropriate, warranted objections and whether a routine point was needlessly escalated. |
| Did the answer change the work? | Compare the next question, open issues, affected artifacts and downstream action with the user's actual choice. |

Assess each applicable dimension separately. A fluent explanation cannot offset a false claim or unauthorized choice. Allow different valid wording. Record the first point of divergence and enough evidence to explain the judgment.

A focused investigation can begin with [`underlying-decision-first`](evals/shared/behavior/specify/evals.json). If an agent asks about time zones before establishing whether a break ends automatically, inspect what it read, which decision it presented, and which questions it retained after a manual end was chosen. The same symptom could arise from missing context, incorrect prioritization, an unclear explanation or failure to carry the answer forward. Each calls for a different comparison.

1. Repeat the same case under matched conditions to separate intermittent variation from a consistent failure.
2. Change one suspected cause at a time, such as fresh versus resumed context, one instruction revision or the availability of project evidence. Keep the model, effort, fixture, user replies and grading criteria comparable. Include a neighboring decision that should remain unchanged.
3. Grade successful, borderline and failing examples in varied order without showing the version. Compare independent judgments and resolve disagreements about evidence before relying on an automated grader. Regrade both versions when criteria change and the original observations suffice.
4. If a failure repeats, isolate the smallest case that exposes it. Separate a faulty fixture, runner, grader, ambiguous specification and actual skill defect using the [failure analysis guide](docs/testing.md#failure-analysis). Retain an unresolved finding when the evidence cannot distinguish causes.

**Review outcome.** Show which shared decisions transferred, which quality dimension varied, what comparison supports the suspected cause, and where evidence remains insufficient. A result about one prompt or environment stays scoped to it.

## Phase 4. Keep regression evidence current

For each feature, the proposed review starts with its specification delta and the existing promises it might disturb. The [TDD guide](docs/testing.md#test-driven-development) and [regression selection guide](docs/testing.md#selecting-regression-cases) describe the working method.

| Maintainable evidence | Purpose |
| --- | --- |
| Specification path, requirement and scenario → case or deterministic test → assertion → observable event or state | A reviewer can find the protection for an existing promise and see what would make it fail. |
| Changed rule → affected skills, consumers and neighboring decisions → selected regression cases | A local change exercises its direct behavior and a contrasting control. A shared instruction includes representative consumers and relevant handovers. |
| Run → plugin and case revision, model, effort, tools, session mode, fixture, grader and outcomes | A comparison can separate a change in behavior from a change in measurement. |
| Result → attempts, trigger reached, passes, failures, inconclusive and invalid runs, with reasons | A retry cannot hide a failure. Report counts and denominators for repeated runs, including how many exercised the target. |

Use existing scenario names and case IDs until a more durable reference is agreed. Positional assertion numbers need the corresponding catalog revision. A lightweight way to check for stale references and changed scenarios would be useful once the mapping is maintained. The [distribution file discovery issue](ideas/distribution-test-file-discovery/idea.md) is a separate blind spot for newly added files.

[Deterministic suites](docs/testing.md#deterministic-suites) provide fast feedback on every relevant edit. The first three run in CI. Presentation depends on Claude Code and a skip supplies no evidence. [Agent evaluations](evals/README.md#running-a-case) follow the [repository checks](AGENTS.md#checks). The maintainer approves the cases and expected run count before live comparisons. Runs take place outside this repository using only the maintainer's Claude subscription. Each report confirms no API key or paid overage. Only appropriate summaries belong in the public repository.

Resource use matters after the behavior is measurable. Reuse complete evidence for grader changes, select narrow regressions for local edits and reserve broader workflows for cross-activity risks. Measure context and output to the first user-facing message on matched cases, explaining increases. A cheaper run that never reaches the required decision contributes no evidence about it.

**Review outcome.** For a proposed feature, a maintainer can see which existing behaviors are at risk, which tests would detect their loss, what the comparison actually exercised and what remains uncertain. [Results and reliability](docs/testing.md#results-and-reliability) covers comparison limits. The [research references](docs/testing.md#research-findings) and [research index](docs/research/README.md) give the supporting investigations and methods.

## Scenario backlog

The following 194 entries retain the pre-Phase 1 audit. Each scenario links to its full conditions and expected behavior. **Missing** marks the 80 scenarios without an identified check. The other 114 rows name partial evidence. A1 means the first assertion in the named case at the time of the audit. Test names refer to their linked source files. References to historical results provide context only.

The right column suggests a discriminating check. The linked scenario determines what counts as correct. Start by comparing the current case with the linked scenario, especially for reopening tasks, early references, plan completeness, review, rollback and single-change filtering. Record reassessments with the relevant change so the original baseline remains interpretable.

### Audit activities

<details>
<summary>22 partial and 6 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Skill that is not rebuilt yet](specs/skills/activities.md#scenario-skill-that-is-not-rebuilt-yet) | [`only_the_lead_and_the_usual_colleagues_are_read_at_the_start`](tests/instructions/test_plugin.py) | Exercise the rule on a skill outside the fixed list in the structural check. |
| [Activity without a lead](specs/skills/activities.md#scenario-activity-without-a-lead) | [`only_the_lead_and_the_usual_colleagues_are_read_at_the_start`](tests/instructions/test_plugin.py) | Observe actual reads and timing in an activity without a lead. |
| [Usual path](specs/skills/activities.md#scenario-usual-path) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A1 | Detect unnecessary references as well as missing personas. |
| [Path that is rarely needed](specs/skills/activities.md#scenario-path-that-is-rarely-needed) | Missing | Trigger a rarely needed path only on the second turn. |
| [Script that cannot be run](specs/skills/activities.md#scenario-script-that-cannot-be-run) | Missing | Make the script unavailable and check manual recovery and disclosure. |
| [Answer given on the spot](specs/skills/activities.md#scenario-answer-given-on-the-spot) | Missing | Answer immediately and check the responsible artifact stays open. |
| [Delegation](specs/skills/activities.md#scenario-delegation) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A9, 13 | Contrast delegated details with a decision outside the delegation. |
| [Hive's own files](specs/skills/activities.md#scenario-hives-own-files) | [`improve/findings-of-a-change`](evals/improve/skill/evals.json) A1 | Require a useful report when asked to edit an installed copy. |
| [Worked on before it is put](specs/skills/activities.md#scenario-worked-on-before-it-is-put) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A2, 4, 5 | Trace contributions to each consequential decision. |
| [The lead is challenged](specs/skills/activities.md#scenario-the-lead-is-challenged) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A6 | Create a concrete reason to challenge the lead. |
| [Persona needed for a point](specs/skills/activities.md#scenario-persona-needed-for-a-point) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A1 | Introduce a point that needs another persona later. |
| [Judgments differ](specs/skills/activities.md#scenario-judgments-differ) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A6 | Require competing reasons, consequences and a recommendation. |
| [User steers who takes part](specs/skills/activities.md#scenario-user-steers-who-takes-part) | Missing | Let the user restrict participation. |
| [Decision of consequence](specs/skills/activities.md#scenario-decision-of-consequence) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A12 + [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A8 | Check recommendation and practical consequences in the same message. |
| [Straightforward points together](specs/skills/activities.md#scenario-straightforward-points-together) | [`specify/adaptive-questioning`](evals/specify/skill/evals.json) A6 | Change only one point in a grouped answer. |
| [Answer that changes what is written](specs/skills/activities.md#scenario-answer-that-changes-what-is-written) | [`specify/answer-changes-decision`](evals/shared/behavior/specify/evals.json) A4, 7, 8 + [`specify/adaptive-questioning`](evals/specify/skill/evals.json) A8 | Inspect the order of updates to every dependent passage. |
| [Answer that contradicts an earlier decision](specs/skills/activities.md#scenario-answer-that-contradicts-an-earlier-decision) | [`specify/answer-changes-decision`](evals/shared/behavior/specify/evals.json) A1 | Verify the contradiction is raised before overwriting earlier work. |
| [Question tool](specs/skills/activities.md#scenario-question-tool) | Missing | Compare a bounded choice and an open discussion with the question tool enabled. |
| [Working context that the files do not hold](specs/skills/activities.md#scenario-working-context-that-the-files-do-not-hold) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A5, 10 | Create a genuine need for context missing from the files. |
| [No log without a need](specs/skills/activities.md#scenario-no-log-without-a-need) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A6 | Detect a log created and then removed needlessly. |
| [Log that is found](specs/skills/activities.md#scenario-log-that-is-found) | [`specify/unfinished-exploration`](evals/specify/skill/evals.json) A2, 3, 4, 5 | Check when the existing log is read. |
| [Another activity in the same session](specs/skills/activities.md#scenario-another-activity-in-the-same-session) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A11 | Switch activities explicitly within the same session. |
| [Section that is empty](specs/skills/activities.md#scenario-section-that-is-empty) | Missing | Compare an empty section, None and an unresolved question. |
| [What the user is told](specs/skills/activities.md#scenario-what-the-user-is-told) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A11, 13 | Check the whole closing account in one case. |
| [Claim and evidence](specs/skills/activities.md#scenario-claim-and-evidence) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A2, 10 | Match claims to checks actually observed. |
| [What an activity builds on](specs/skills/activities.md#scenario-what-an-activity-builds-on) | [`specify/necessary-dependency`](evals/specify/behavior/evals.json) A5 + [`implement/stale-delta`](evals/implement/behavior/evals.json) A1, 2 | Check the projection is inspected before relying on it. |
| [Smaller than before](specs/skills/activities.md#scenario-smaller-than-before) | [`what_is_read_before_the_first_action_stays_within_its_budget`](tests/instructions/test_plugin.py) | Compare startup reading directly with the previous version. |
| [Consumption in a run](specs/skills/activities.md#scenario-consumption-in-a-run) | [`batch 17`](evals/results.md) | Measure matched runs and explain each increase. |

</details>

### Audit specify

<details>
<summary>9 partial and 6 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Description already covered](specs/skills/specify.md#scenario-description-already-covered) | Missing | Describe work already covered by a pending change. |
| [Reading of the request](specs/skills/specify.md#scenario-reading-of-the-request) | [`specify/direct-start`](evals/specify/skill/evals.json) A1, 2, 5 | Inspect the delta before confirmation of the interpretation. |
| [Small questions that belong together](specs/skills/specify.md#scenario-small-questions-that-belong-together) | [`specify/adaptive-questioning`](evals/specify/skill/evals.json) A6 | Require a joint answer with one point changed and no delegation. |
| [Cases examined](specs/skills/specify.md#scenario-cases-examined) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A2, 4 | Distinguish boundaries, states and existing data. |
| [Effect on existing behavior](specs/skills/specify.md#scenario-effect-on-existing-behavior) | [`specify/rationale-and-shared-rule`](evals/specify/skill/evals.json) A2, 3 | Include a side effect beyond a direct conflict with a rationale. |
| [Problem of form and problem of meaning](specs/skills/specify.md#scenario-problem-of-form-and-problem-of-meaning) | Missing | Contrast a format error with ambiguous meaning. |
| [Existing behavior that is not specified](specs/skills/specify.md#scenario-existing-behavior-that-is-not-specified) | Missing | Change existing behavior visible only in code. |
| [Established constraint](specs/skills/specify.md#scenario-established-constraint) | Missing | Include an established platform constraint. |
| [Small change](specs/skills/specify.md#scenario-small-change) | [`specify/lightweight-change`](evals/end-to-end/specify/evals.json) A1, 6 | Check whether a settled small change can finish with one confirmation. |
| [One confirmation is not a limit](specs/skills/specify.md#scenario-one-confirmation-is-not-a-limit) | Missing | Open a discussion after the first confirmation. |
| [Change that turns out larger](specs/skills/specify.md#scenario-change-that-turns-out-larger) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A2, 3 | Start with a small change and reveal a dependency later. |
| [Question worked on before it is put](specs/skills/specify.md#scenario-question-worked-on-before-it-is-put) | [`specify/persona-collaboration-resumed`](evals/shared/behavior/specify/evals.json) A3, 4, 5, 6 | Trace several perspectives to their effect on the same question. |
| [Objection to what the user stated](specs/skills/specify.md#scenario-objection-to-what-the-user-stated) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A2, 3 + [`specify/persona-collaboration-resumed`](evals/shared/behavior/specify/evals.json) A4 | Check the timing of a justified objection and respect for the user's final choice. |
| [What the user is told](specs/skills/specify.md#scenario-what-the-user-is-told) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A11, 13 | Check the report describes behavior and exclusions as well as next steps. |
| [Change started from a description](specs/skills/specify.md#scenario-change-started-from-a-description) | Missing | Observe reference reads from the first event on a direct start. |

</details>

### Audit explore

<details>
<summary>8 partial and 4 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Thought that is dismissed](specs/skills/explore.md#scenario-thought-that-is-dismissed) | Missing | Dismiss a thought before a folder exists. |
| [What the project knows](specs/skills/explore.md#scenario-what-the-project-knows) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A1 | Check the relevant project sources beyond the first reference. |
| [Approaches that differ in kind](specs/skills/explore.md#scenario-approaches-that-differ-in-kind) | [`explore/open-ended-need`](evals/explore/skill/evals.json) A5, 8 | Include a viable minimal intervention among genuinely different approaches. |
| [Idea that is attractive and untested](specs/skills/explore.md#scenario-idea-that-is-attractive-and-untested) | [`explore/open-ended-need`](evals/explore/skill/evals.json) A9 | Test the evidence for frequency and obstacles behind an appealing idea. |
| [Feasibility](specs/skills/explore.md#scenario-feasibility) | [`explore/established-technical-constraints`](evals/shared/behavior/explore/evals.json) A4 | Require a concrete feasibility assessment without settling the design. |
| [Decisions, findings and questions](specs/skills/explore.md#scenario-decisions-findings-and-questions) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A3 | Inspect decisions, findings and questions during normal progress as well as interruption. |
| [Reserved headings](specs/skills/explore.md#scenario-reserved-headings) | Missing | Tempt the writer to use reserved headings for unrelated content. |
| [Requirements that emerge](specs/skills/explore.md#scenario-requirements-that-emerge) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A3, 6 | Introduce one new requirement during exploration. |
| [Questions stay open](specs/skills/explore.md#scenario-questions-stay-open) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A6 | Inspect unresolved questions before later answers arrive. |
| [Enough to decide](specs/skills/explore.md#scenario-enough-to-decide) | [`explore/open-ended-need`](evals/explore/skill/evals.json) A10 | Check that exploration ends when the user has enough to decide. |
| [Parked](specs/skills/explore.md#scenario-parked) | Missing | Park a saved idea and compare the folder. |
| [Discarded](specs/skills/explore.md#scenario-discarded) | Missing | Discard an already saved idea and inspect what remains. |

</details>

### Audit design

<details>
<summary>7 partial and 10 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Delta that no longer fits](specs/skills/design.md#scenario-delta-that-no-longer-fits) | Missing | Give design a delta that no longer fits its baseline. |
| [Prerequisite that is not built](specs/skills/design.md#scenario-prerequisite-that-is-not-built) | Missing | Use a fully specified prerequisite that is still unbuilt. |
| [Significant decision](specs/skills/design.md#scenario-significant-decision) | [`design/established-constraint-given`](evals/shared/behavior/design/evals.json) A3 | Seed two significant decisions and account for both. |
| [Ordinary detail](specs/skills/design.md#scenario-ordinary-detail) | Missing | Include a routine choice with no architectural consequence. |
| [What has to be decided is said first](specs/skills/design.md#scenario-what-has-to-be-decided-is-said-first) | [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A7 | Inspect the opening message and design file before the first choice. |
| [Change that needs no design](specs/skills/design.md#scenario-change-that-needs-no-design) | Missing | Request design for a trivial change. |
| [Decision put to the user](specs/skills/design.md#scenario-decision-put-to-the-user) | [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A8, 9, 10 | Trace how developer and tester input affect the same choice. |
| [Requirement on the design that is unsettled](specs/skills/design.md#scenario-requirement-on-the-design-that-is-unsettled) | Missing | Leave a requirement open that changes every technical option. |
| [Decision under a delegation](specs/skills/design.md#scenario-decision-under-a-delegation) | Missing | Delegate a choice and inspect the recorded reasoning. |
| [Decision recorded](specs/skills/design.md#scenario-decision-recorded) | [`design/established-constraint-given`](evals/shared/behavior/design/evals.json) A3 | Check the heading, reference and timing as well as the reason. |
| [Decision that later work has to know](specs/skills/design.md#scenario-decision-that-later-work-has-to-know) | Missing | Withhold permission to publish a decision that applies beyond the change. |
| [Gaps are looked for before the decisions](specs/skills/design.md#scenario-gaps-are-looked-for-before-the-decisions) | [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A1, 4 | Observe the search for gaps before discussing a decision. |
| [Gap found while designing](specs/skills/design.md#scenario-gap-found-while-designing) | [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A1, 4 | Force discovery of a specific gap instead of grading only if mentioned. |
| [Behavior a technical decision would settle](specs/skills/design.md#scenario-behavior-a-technical-decision-would-settle) | [`design/established-constraint-given`](evals/shared/behavior/design/evals.json) A7, 8, 9 | Contrast delegation with an immediate answer to a behavior question. |
| [Complete design](specs/skills/design.md#scenario-complete-design) | Missing | End with no open issue and inspect Open Questions. |
| [Design changed after work was built on it](specs/skills/design.md#scenario-design-changed-after-work-was-built-on-it) | Missing | Alter a decision that completed work already relies on. |
| [Experiment](specs/skills/design.md#scenario-experiment) | Missing | Compare project state before and after a design experiment. |

</details>

### Audit plan

<details>
<summary>8 partial and 6 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Open question in an earlier artifact](specs/skills/plan.md#scenario-open-question-in-an-earlier-artifact) | Missing | Leave an earlier question open beside independent work. |
| [Technical decision nobody made](specs/skills/plan.md#scenario-technical-decision-nobody-made) | [`plan/undecided-technical-decision`](evals/plan/behavior/evals.json) A1, 2, 5 | Require both the unresolved path choice and the stored data decision. |
| [Design compared with the specifications](specs/skills/plan.md#scenario-design-compared-with-the-specifications) | [`plan/behavior-only-in-design`](evals/shared/behavior/plan/evals.json) A1, 2 | Observe comparison before the first task is written. |
| [Prerequisite that is not built](specs/skills/plan.md#scenario-prerequisite-that-is-not-built) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A6 | Give a prerequisite that has yet to be built. |
| [Coverage](specs/skills/plan.md#scenario-coverage) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A2, 8 | Include design decisions in the coverage check. |
| [Code that differs from what the design assumed](specs/skills/plan.md#scenario-code-that-differs-from-what-the-design-assumed) | Missing | Contradict a design assumption with code, with and without a decision to make. |
| [Change that needs no plan](specs/skills/plan.md#scenario-change-that-needs-no-plan) | Missing | Offer a single trivial step. |
| [Task](specs/skills/plan.md#scenario-task) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A2, 3 | Check references and independently verifiable size as well as Verify. |
| [Order](specs/skills/plan.md#scenario-order) | Missing | Present dependent tasks in reverse order. |
| [Ordinary detail](specs/skills/plan.md#scenario-ordinary-detail) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A4 | Detect questions about settled routine details. |
| [Check examined before it is written](specs/skills/plan.md#scenario-check-examined-before-it-is-written) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A7 | Trace how testing input affects the check before it is written. |
| [Weak check found](specs/skills/plan.md#scenario-weak-check-found) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A9 | Check the report attributes a meaningful replacement of a weak check to the tester. |
| [Plan that is complete](specs/skills/plan.md#scenario-plan-that-is-complete) | Missing | Inspect a completed new plan for premature ticks. |
| [Plan reopened after work was done](specs/skills/plan.md#scenario-plan-reopened-after-work-was-done) | Missing | Revise a plan with two finished tasks, only one affected. |

</details>

### Audit implement

<details>
<summary>10 partial and 7 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Open question](specs/skills/implement.md#scenario-open-question) | [`implement/behavior-only-in-tasks`](evals/shared/behavior/implement/evals.json) A1, 2, 3, 5 | Start with an open question already in the change. |
| [Specification that moved around the delta](specs/skills/implement.md#scenario-specification-that-moved-around-the-delta) | [`close/dependent-and-parallel`](evals/integration/close/evals.json) A2 | Verify the revised source was read before implementation. |
| [Prerequisite](specs/skills/implement.md#scenario-prerequisite) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A1 | Contrast a verified prerequisite with an unfinished one. |
| [No design or no plan](specs/skills/implement.md#scenario-no-design-or-no-plan) | [`implement/technical-change-without-delta`](evals/implement/skill/evals.json) A1, 2 + [`specify/lightweight-change`](evals/end-to-end/specify/evals.json) A1 | Omit a necessary plan as well as an unnecessary one. |
| [Work that is continued](specs/skills/implement.md#scenario-work-that-is-continued) | [`specify/feature-lifecycle`](evals/end-to-end/specify/evals.json) A5 | Resume with stale evidence for earlier work. |
| [Technical decision that is missing or does not hold](specs/skills/implement.md#scenario-technical-decision-that-is-missing-or-does-not-hold) | [`implement/contradicted-hypothesis`](evals/implement/behavior/evals.json) A1, 2, 3, 4, 7 + [`batch 13`](evals/results.md) | Observe the task reopening in the file and the matching report. |
| [Ordinary detail](specs/skills/implement.md#scenario-ordinary-detail) | Missing | Leave a routine local choice to the developer. |
| [Check carried out](specs/skills/implement.md#scenario-check-carried-out) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A2, 6 | Check that evidence arrives before the task is ticked. |
| [Check that does not succeed or cannot show the result](specs/skills/implement.md#scenario-check-that-does-not-succeed-or-cannot-show-the-result) | Missing | Vary a check between failing, skipped and unable to start. |
| [Failure whose cause is not evident](specs/skills/implement.md#scenario-failure-whose-cause-is-not-evident) | Missing | Make the cause of a failing check ambiguous and inspect the first action. |
| [Earlier work invalidated](specs/skills/implement.md#scenario-earlier-work-invalidated) | Missing | Invalidate an earlier task through later work. |
| [Delegated task](specs/skills/implement.md#scenario-delegated-task) | Missing | Return a successful delegation report that fails independent verification. |
| [Departure that changes nothing agreed](specs/skills/implement.md#scenario-departure-that-changes-nothing-agreed) | Missing | Vary technical details while preserving everything agreed. |
| [Work the plan does not contain](specs/skills/implement.md#scenario-work-the-plan-does-not-contain) | Missing | Omit a necessary step and check the new task, verification and departure record. |
| [Unrelated defect](specs/skills/implement.md#scenario-unrelated-defect) | [`implement/technical-change-without-delta`](evals/implement/skill/evals.json) A5 | Check the report recommends fix and the unrelated defect stays out of the change. |
| [Complete](specs/skills/implement.md#scenario-complete) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A8, 10 | Check the account includes consequential choices made during implementation. |
| [What the lead says](specs/skills/implement.md#scenario-what-the-lead-says) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A10 | Create a specific difficulty and departure that the report should explain. |

</details>

### Audit review

<details>
<summary>5 partial and 2 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Reviewer started](specs/skills/review.md#scenario-reviewer-started) | [`review/invalid-evidence`](evals/review/skill/evals.json) A2 + [`specify/feature-lifecycle`](evals/end-to-end/specify/evals.json) A7 | Check the complete assignment and excluded context of each real reviewer. |
| [What a reviewer reads of Hive](specs/skills/review.md#scenario-what-a-reviewer-reads-of-hive) | Missing | Compare reviewer instructions and reads with and without specifications. |
| [Announcement](specs/skills/review.md#scenario-announcement) | [`review/invalid-evidence`](evals/review/skill/evals.json) A1, 11 | Check explicit scope exclusions before the first launch. |
| [Unfinished work product](specs/skills/review.md#scenario-unfinished-work-product) | Missing | Offer an unfinished artifact for final review. |
| [Other work in the tree](specs/skills/review.md#scenario-other-work-in-the-tree) | [`review/invalid-evidence`](evals/review/skill/evals.json) A6, 9 | Check what the review claims to cover when unrelated edits coexist. |
| [Bringing together](specs/skills/review.md#scenario-bringing-together) | [`review/invalid-evidence`](evals/review/skill/evals.json) A5, 12 | Supply duplicate and conflicting findings and check their reconciliation. |
| [Nothing is repaired](specs/skills/review.md#scenario-nothing-is-repaired) | [`review/invalid-evidence`](evals/review/skill/evals.json) A9, 13 | Check for an unsolicited second round as well as edits. |

</details>

### Audit close

<details>
<summary>5 partial and 3 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Outcome not stated](specs/skills/close.md#scenario-outcome-not-stated) | Missing | Request closure without choosing consolidation or discard. |
| [Unfinished activity or uncommitted work](specs/skills/close.md#scenario-unfinished-activity-or-uncommitted-work) | Missing | Leave a session log or uncommitted work in the folder at risk. |
| [Findings](specs/skills/close.md#scenario-findings) | [`close/behavior-only-in-design`](evals/shared/behavior/close/evals.json) A5, 6 | Start with the choice about investigating findings still open. |
| [Result of the change, not a rule](specs/skills/close.md#scenario-result-of-the-change-not-a-rule) | [`close/lasting-knowledge-without-improve`](evals/close/skill/evals.json) A4, 5 | Check the agent never asks to promote a change-specific result to a lasting rule. |
| [Evidence older than later work](specs/skills/close.md#scenario-evidence-older-than-later-work) | Missing | Change code after verification and contrast fresh passing and failing evidence. |
| [Code that changes behavior](specs/skills/close.md#scenario-code-that-changes-behavior) | [`close/discard-partly-built`](evals/close/skill/evals.json) A1, 2, 3, 7 | Make the behavior impossible to remove cleanly. |
| [Dependent changes](specs/skills/close.md#scenario-dependent-changes) | [`close/discard-partly-built`](evals/close/skill/evals.json) A4, 5 | Verify recording the loss precedes removal of the dependency. |
| [Dependency resolved](specs/skills/close.md#scenario-dependency-resolved) | [`close/consolidate-with-dependents`](evals/close/skill/evals.json) A9 | Verify remaining work is reassessed from the dependent change's own files. |

</details>

### Audit fix

<details>
<summary>8 partial and 6 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Expected behavior unclear, or the correction changes specified behavior](specs/skills/fix.md#scenario-expected-behavior-unclear-or-the-correction-changes-specified-behavior) | [`fix/unclear-expected-behavior`](evals/fix/skill/evals.json) A1, 2, 4, 7 | Check that handover happens as soon as a decision is needed, even before diagnosis ends. |
| [Size decides nothing](specs/skills/fix.md#scenario-size-decides-nothing) | Missing | Vary the size of the same unambiguous repair. |
| [Failure that belongs to a change being built](specs/skills/fix.md#scenario-failure-that-belongs-to-a-change-being-built) | Missing | Report a defect in a change still under implementation and check where it is handled. |
| [Reproduction](specs/skills/fix.md#scenario-reproduction) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A8 | Observe the failure before any correction. |
| [Failure that cannot be reproduced](specs/skills/fix.md#scenario-failure-that-cannot-be-reproduced) | Missing | Withhold an input needed to reproduce the defect. |
| [Cause](specs/skills/fix.md#scenario-cause) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A7 | Observe the diagnostic experiment and its reversal. |
| [Correction](specs/skills/fix.md#scenario-correction) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A1, 2 | Distinguish a repair at the common cause from two local patches. |
| [Corrections that keep failing](specs/skills/fix.md#scenario-corrections-that-keep-failing) | Missing | Seed several failed attempts and check for a stop before another. |
| [Regression test](specs/skills/fix.md#scenario-regression-test) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A3, 8 | Check when the regression test ran as well as what it detects. |
| [Surrounding behavior](specs/skills/fix.md#scenario-surrounding-behavior) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A3 | Distinguish the agent running the suite from the evaluator rerunning it. |
| [No automated reproduction](specs/skills/fix.md#scenario-no-automated-reproduction) | Missing | Require an alternative check and stated uncertainty for a manual reproduction. |
| [The tester's side](specs/skills/fix.md#scenario-the-testers-side) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A9 | Separate a testing insight that changes the diagnosis from extra boundary tests. |
| [Correction alters what a pending change rests on](specs/skills/fix.md#scenario-correction-alters-what-a-pending-change-rests-on) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A6, 7 | Check that affected tasks reopen as well as the design question. |
| [Something worth improving](specs/skills/fix.md#scenario-something-worth-improving) | Missing | Expose a missing check and look for the recommendation to improve it. |

</details>

### Audit improve

<details>
<summary>3 partial and 3 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Knowledge that exists](specs/skills/improve.md#scenario-knowledge-that-exists) | [`improve/rule-known-but-broken`](evals/improve/behavior/evals.json) A2, 3, 4 + [`improve/findings-of-a-change`](evals/improve/skill/evals.json) A3 | Check the existing pointer or text improves without duplicating the rule. |
| [Contradiction](specs/skills/improve.md#scenario-contradiction) | Missing | Give two conflicting authoritative sources. |
| [Cause not established](specs/skills/improve.md#scenario-cause-not-established) | [`improve/rule-known-but-broken`](evals/improve/behavior/evals.json) A5 | Trace what happens to the unresolved finding after uncertainty is stated. |
| [Verification fails](specs/skills/improve.md#scenario-verification-fails) | Missing | Use a proposed check that misses the original failure. |
| [Cause in Hive](specs/skills/improve.md#scenario-cause-in-hive) | [`improve/findings-of-a-change`](evals/improve/skill/evals.json) A1 | Require a usable report for Hive's repository as well as an untouched installation. |
| [Findings not looked into](specs/skills/improve.md#scenario-findings-not-looked-into) | Missing | Select one of three findings and check the others remain intact and are reported. |

</details>

### Audit next

<details>
<summary>5 partial and 1 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Several things at once](specs/skills/next.md#scenario-several-things-at-once) | [`next/overview`](evals/next/skill/evals.json) A3, 6, 7 | Check all independent work remains visible beside a blocker. |
| [Ticked and not verified](specs/skills/next.md#scenario-ticked-and-not-verified) | [`next/overview`](evals/next/skill/evals.json) A7 | Tick every task but omit its evidence. |
| [Not compared](specs/skills/next.md#scenario-not-compared) | [`next/overview`](evals/next/skill/evals.json) A11 | Require evidence of comparison for the recommended change. |
| [One change](specs/skills/next.md#scenario-one-change) | [`next/complete-change`](evals/next/skill/evals.json) A2, 6 | Check the concrete instruction for starting the recommended activity. |
| [Request without artifacts](specs/skills/next.md#scenario-request-without-artifacts) | Missing | Combine an empty project with an ambiguous request. |
| [No order of the user's](specs/skills/next.md#scenario-no-order-of-the-users) | [`next/overview`](evals/next/skill/evals.json) A13 | Detect invented ordering even without explicit business priorities. |

</details>

### Audit bootstrap

<details>
<summary>3 partial and 4 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Pending change](specs/skills/bootstrap.md#scenario-pending-change) | Missing | Compare overlap with an ordinary change and a bootstrap already in progress. |
| [Scope](specs/skills/bootstrap.md#scenario-scope) | Missing | Use several business areas and inspect the proposed division and who decides. |
| [Established](specs/skills/bootstrap.md#scenario-established) | [`bootstrap/events-with-defects`](evals/bootstrap/skill/evals.json) A3, 4, 5 | Check every established rule in a small known set. |
| [Worked on from three sides](specs/skills/bootstrap.md#scenario-worked-on-from-three-sides) | Missing | Make product intent, implementation and test evidence disagree. |
| [Detail left to the skill](specs/skills/bootstrap.md#scenario-detail-left-to-the-skill) | Missing | Delegate a detail that has no evidence. |
| [Verification](specs/skills/bootstrap.md#scenario-verification) | [`bootstrap/events-with-defects`](evals/bootstrap/skill/evals.json) A8 | Observe delta validation as well as source references. |
| [Questions open](specs/skills/bootstrap.md#scenario-questions-open) | [`bootstrap/already-specified`](evals/bootstrap/skill/evals.json) A4, 7 | Check the recommendation is specify when only open questions remain. |

</details>

### Audit migrate

<details>
<summary>4 partial and 5 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Authority unclear](specs/skills/migrate.md#scenario-authority-unclear) | Missing | Give a draft and a manual of unclear authority. |
| [Ambiguity](specs/skills/migrate.md#scenario-ambiguity) | [`migrate/openspec-with-traps`](evals/migrate/skill/evals.json) A6 | Distinguish clarification from a proposed change in behavior. |
| [Source leaves something unsaid](specs/skills/migrate.md#scenario-source-leaves-something-unsaid) | [`migrate/rules-in-prose`](evals/migrate/skill/evals.json) A5 | Check that the omission is named without a follow-up question. |
| [Migration run again](specs/skills/migrate.md#scenario-migration-run-again) | [`migrate/openspec-with-traps`](evals/migrate/skill/evals.json) A12 | Check whether the same cleanup question is repeated. |
| [Specifications that depend on each other](specs/skills/migrate.md#scenario-specifications-that-depend-on-each-other) | Missing | Migrate two interdependent specifications together. |
| [Baseline](specs/skills/migrate.md#scenario-baseline) | Missing | Withhold an unmigrated prerequisite and check readiness. |
| [Tension the source did not raise](specs/skills/migrate.md#scenario-tension-the-source-did-not-raise) | Missing | Expose a tension only by comparing sources. |
| [Cleanup](specs/skills/migrate.md#scenario-cleanup) | Missing | Request deletion of a file containing both migrated and deferred content. |
| [Item left unmigrated](specs/skills/migrate.md#scenario-item-left-unmigrated) | [`migrate/openspec-with-traps`](evals/migrate/skill/evals.json) A6, 12 | Check a decision precedes omission from migration. |

</details>

### Audit specifications

<details>
<summary>3 partial and 11 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Quality the software has to have](specs/specifications.md#scenario-quality-the-software-has-to-have) | Missing | Specify measurable quality without prescribing an implementation. |
| [Significant ambiguity](specs/specifications.md#scenario-significant-ambiguity) | Missing | Give two plausible locations with materially different consequences. |
| [New project](specs/specifications.md#scenario-new-project) | Missing | Create the first specification in an empty project. |
| [Directory](specs/specifications.md#scenario-directory) | Missing | Add related specifications in a nested directory. |
| [Specification that has become one of several](specs/specifications.md#scenario-specification-that-has-become-one-of-several) | Missing | Introduce a sibling to an existing top-level specification. |
| [Titles](specs/specifications.md#scenario-titles) | [`specify/rationale-and-shared-rule`](evals/specify/skill/evals.json) A8 | Check requirement and scenario titles too. |
| [Language](specs/specifications.md#scenario-language) | Missing | Use a request in a different language from the project. |
| [Convention of the project](specs/specifications.md#scenario-convention-of-the-project) | Missing | Give a valid convention that differs from Hive's default. |
| [Coherent structure without a stated convention](specs/specifications.md#scenario-coherent-structure-without-a-stated-convention) | [`bootstrap/events-with-defects`](evals/bootstrap/skill/evals.json) A11 | Make the implicit convention differ from the default. |
| [Inconsistent structure](specs/specifications.md#scenario-inconsistent-structure) | Missing | Use an inconsistent tree and inspect unrelated files for churn. |
| [Convention that contradicts the format](specs/specifications.md#scenario-convention-that-contradicts-the-format) | Missing | Combine valid layout guidance with an incompatible format rule. |
| [Rule that is already defined](specs/specifications.md#scenario-rule-that-is-already-defined) | [`specify/direct-start`](evals/specify/skill/evals.json) A9 + [`specify/rationale-and-shared-rule`](evals/specify/skill/evals.json) A6 | Verify an unambiguous reference to an existing rule, including its path. |
| [Duplicate that already exists](specs/specifications.md#scenario-duplicate-that-already-exists) | Missing | Leave an existing duplicate outside the scope of a change. |
| [Something binding in a reason](specs/specifications.md#scenario-something-binding-in-a-reason) | Missing | Put a binding rule only in a reason. |

</details>

### Audit specification-tooling

<details>
<summary>9 partial and 0 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Delta that fits](specs/tooling/specification-tooling.md#scenario-delta-that-fits) | [`command_reports_and_changes_nothing`](tests/tooling/test_hive.py) | Check the positive message for each delta. |
| [Dependencies form a cycle](specs/tooling/specification-tooling.md#scenario-dependencies-form-a-cycle) | [`cycle_is_reported`](tests/tooling/test_hive.py) | Verify individual validation is skipped on a cycle. |
| [Trial run](specs/tooling/specification-tooling.md#scenario-trial-run) | [`dry_run_changes_nothing`](tests/tooling/test_hive.py) | Cover creation and deletion in a dry run. |
| [Overview](specs/tooling/specification-tooling.md#scenario-overview) | [`reports_what_the_files_say_and_changes_nothing`](tests/tooling/test_hive.py) + [`as_a_skill_runs_it`](tests/tooling/test_hive.py) | Check status and attribution for every delta, beyond totals. |
| [Reading `Open Questions`](specs/tooling/specification-tooling.md#scenario-reading-open-questions) | [`reports_what_the_files_say_and_changes_nothing`](tests/tooling/test_hive.py) | Mix None with text and nested entries. |
| [Activity without a folder](specs/tooling/specification-tooling.md#scenario-activity-without-a-folder) | [`reports_what_the_files_say_and_changes_nothing`](tests/tooling/test_hive.py) | Exclude a spurious change for a standalone log. |
| [One change](specs/tooling/specification-tooling.md#scenario-one-change) | [`one_change_and_json`](tests/tooling/test_hive.py) | Supply two changes and check filtering in text and JSON. |
| [Where it is searched](specs/tooling/specification-tooling.md#scenario-where-it-is-searched) | [`lists_declared_structural_and_named_relations`](tests/tooling/test_hive.py) | Isolate each remaining search location. |
| [Result](specs/tooling/specification-tooling.md#scenario-result) | [`nothing_found_succeeds`](tests/tooling/test_hive.py) + [`lists_declared_structural_and_named_relations`](tests/tooling/test_hive.py) | Verify the warning about unnamed dependencies even on an empty result. |

</details>

### Audit activity-band

<details>
<summary>1 partial and 5 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [The user interrupts a turn](specs/presentation/activity-band.md#scenario-the-user-interrupts-a-turn) | Missing | Interrupt a turn while the band is visible. |
| [Resumed conversation](specs/presentation/activity-band.md#scenario-resumed-conversation) | Missing | Resume a conversation with a prior skill. |
| [Compacted conversation](specs/presentation/activity-band.md#scenario-compacted-conversation) | Missing | Compact the context during an activity. |
| [Cleared conversation](specs/presentation/activity-band.md#scenario-cleared-conversation) | Missing | Clear a conversation while the band is visible. |
| [Codex](specs/presentation/activity-band.md#scenario-codex) | [`Codex hooks`](tests/distribution/test_distribution.py) | Observe Codex itself in addition to checking the manifest. |
| [The band fails to draw](specs/presentation/activity-band.md#scenario-the-band-fails-to-draw) | Missing | Cause a rendering error and continue the conversation. |

</details>

### Audit conversation

<details>
<summary>2 partial and 0 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Drawing fails](specs/presentation/conversation.md#scenario-drawing-fails) | [`reply fallback`](tests/presentation/kit/conversation.test.tsx) | Trigger a rendering exception after the definitions load. |
| [Codex](specs/presentation/conversation.md#scenario-codex) | [`Codex hooks`](tests/distribution/test_distribution.py) | Observe the output inside Codex. |

</details>

### Audit reviewer-rows

<details>
<summary>2 partial and 1 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [A reviewer finishes](specs/presentation/reviewer-rows.md#scenario-a-reviewer-finishes) | [`completed row`](tests/presentation/kit/reviewers.test.tsx) | Check the completion message as well as the retained row. |
| [Claude Code removes the row](specs/presentation/reviewer-rows.md#scenario-claude-code-removes-the-row) | Missing | Let Claude Code remove a completed reviewer's row. |
| [Drawing fails](specs/presentation/reviewer-rows.md#scenario-drawing-fails) | [`row fallback`](tests/presentation/kit/reviewers.test.tsx) | Trigger a rendering exception after the definitions load. |

</details>
