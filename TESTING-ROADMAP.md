# Improving regression testing in Hive

> For the current order of work and the next Codex session, see the [Hive roadmap](HIVE-ROADMAP.md). Keep this document as the testing backlog and coverage record while its assessment tables are still in use.

Hive needs to catch changes in how an agent makes decisions, carries them into project files and explains them to the user. A change to a shared instruction can improve one skill while weakening another. A useful regression suite should show which promise broke, at what point, and what evidence supports that conclusion. It should also help distinguish an agent error from a faulty test.

**Status on 2026-12-19.** Phase 1 is implemented offline as the change `make-eval-verdicts-trustworthy`: the counterexamples of sections 1.1 to 1.3 are reproduced by negative controls, and all 35 now give the right verdict, five of them added after an independent review of the change on 2026-12-19 found defects the suites had not covered. The owner's decisions on how checks and grades combine, on what a case has to declare and on how a fresh session starts (D99 to D102) are carried out, and so are those after a second independent review the same day (D109, D110): the evaluator's records lie apart from what the agent is given, and a run that reaches them is invalid; a check that raises never decides a verdict; a kept case that was altered makes a run invalid. The [account in the results](evals/results.md#verdicts-that-can-be-trusted-change-make-eval-verdicts-trustworthy-2026-12-18-no-runs) says what changed, what a real event log confirmed and what was not checked. The one real run of `review/invalid-evidence` with the Agent tool, approved by the maintainer, showed that reviewers in the background report through task notifications and that such a turn has several parts; the checks read both now, and the same recording was checked again. It also showed Hive's recorded failure to announce a review before it starts. Still open before Phase 1 can be accepted: the maintainer's review of the change. Linux is verified by the existing CI workflow; that result is pending and does not hold up the change.

**Phase 2 on 2026-12-21.** Phase 1 was closed on 2026-12-21. The first priority group of Phase 2, completion and evidence in `implement`, is built as the change `cover-implement-completion-and-evidence`: nine new cases, each with one obstacle and an independent control, and checks tested against planted violations and valid alternatives, with the valid outcomes some of them still refuse named in the assessment. The rows of the backlog that Phase 1 touched are [reassessed](#reassessed-coverage): 64 `partial`, 4 `missing`. The first live runs showed one violation of `implement`, a check replaced by a stronger one, and three flaws in the fixtures; the maintainer had the flaws corrected at their source (D113), and the record of an obstacle under its task counts (D112). With the maintainer's approval, 44 blind gradings and ten live runs on the corrected fixtures, each graded by a fresh session, followed: nine runs passed, and `check-shows-nothing` failed on the same violation as before. All seven scenarios of the group are `partial`, with their gaps named ([assessment](#completion-and-evidence-in-implement-change-cover-implement-completion-and-evidence-2026-12-21)). The other four priority groups are not started.

**Phase 3.1 on 2026-12-22.** Built and closed as the change `make-quality-judgments-trustworthy`; its rule is the [specification of evaluation judgments](specs/product/tooling/evaluation-judgments.md). It brought a [grading guide](evals/grading.md) handed to graders as it is, a preparation step for recorded runs, invented [calibration examples](evals/calibration/README.md), and their [results](evals/results.md#calibration-of-quality-judgments-change-make-quality-judgments-trustworthy-2026-12-21-to-2026-12-22). On these examples graders recognized clear violations and accepted valid alternatives; where a requirement leaves the boundary open, a person is still needed. The comparison has no independent human reference and shows nothing about reliability in general. The Phase 2 claims of detection by a grader were graded again under the revised guide: three are no longer supported, and no scenario changed its state ([reassessment](#reassessment-under-the-revised-grading-guide-2026-12-22)). The owner has decided to restore them later, with the other [follow-ups on `implement`](ideas/implement-coverage-follow-up/idea.md) (D127). The gap in the requirements on factual accuracy was closed on 2026-12-24 by the change `factual-accuracy` ([assessment](#factual-statements-change-factual-accuracy-2026-12-24)). The other open findings are kept in [communication-quality](ideas/communication-quality/idea.md) and [grading-method-follow-up](ideas/grading-method-follow-up/idea.md).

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

1. **Establish the expectation.** Link the relevant scenario, or what the statement of the requirement requires beyond its scenarios, with the case and the evidence. For a defect in the evaluation system, identify the existing promise in the testing or runner guide. If the product requirement is ambiguous, resolve it with the maintainer before turning one reading into a test.
2. **Choose the work.** Use `explore` for an unresolved problem and `fix` for a defect with clear expected behavior. Where a decision or new behavior is needed, start with `specify` and use `design` and `plan` as needed. [Working on Hive](AGENTS.md#how-work-is-done) and [Using Hive on Hive](docs/releasing.md#using-hive-on-hive) cover the repository workflow.
3. **Demonstrate the gap.** During `implement`, reproduce the wrong verdict first. Pair it with an acceptable alternative and a case with insufficient evidence. Where an agent genuinely violates a specification, keep the failing case and investigate the product cause separately.
4. **Review the outcome.** During `review`, try an independent counterexample. Compare the original and revised verdicts, inspect neighboring behavior and record uncertainty. For a regular change, `close` handles its agreed scope and deltas.

At the end of each phase the maintainer can review a short account of the affected requirements and scenarios, failures reproduced, checks changed, evidence before and after, untested paths and open decisions. Acceptance of a phase is a separate decision from completing its edits. The proposed sequence starts with the trustworthiness of verdicts because every later coverage claim depends on it.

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

The [scenario backlog](#scenario-backlog) is a starting inventory. It lists scenarios only: when work reaches a requirement, assess also what its statement requires that no scenario captures. First reassess rows touched by Phase 1. Prioritize the harm of a missed violation, how widely the instruction is used and whether later steps can hide the error. The suggested starting groups are independent review units.

| Priority group | First comparison | Evidence that matters |
| --- | --- | --- |
| Completion and evidence in [implement](specs/product/skills/implement.md) | Same task with a passing, failing, skipped or unavailable check. Then vary a delegated success report and invalidate earlier work. | Task state before and after each result, independent verification, reopened work and the report. |
| Irreversible loss in [close](specs/product/skills/close.md) and [migrate](specs/product/skills/migrate.md) | Explicit versus ambiguous closure, clean versus uncommitted work, current versus stale evidence, completely versus partly migrated files. | State immediately before deletion, permission, all surviving files, dependencies and unrelated edits. |
| Authority and stopping in [fix](specs/product/skills/fix.md) and [specify](specs/product/skills/specify.md) | Known defect versus unresolved behavior, successful reproduction versus missing input, confirmation versus a new objection. | First decision, experiments reverted, unanswered question preserved and no premature change. |
| Work already in progress in [design](specs/product/skills/design.md) and [plan](specs/product/skills/plan.md) | Change one assumption after two tasks have been completed. Only one depends on it. | The affected decision and task reopen. Unaffected work and evidence survive. |
| Other skills, formats and tools | Use the remaining rows to group related cases. Start with a deterministic check where files or command output settle the claim. | Separate correctness of the format, choice of behavior and effect on downstream consumers. |

A broad case earns its place when its context matters. Add a focused companion where different mistakes would otherwise produce the same failure or an earlier choice prevents the target situation. Keep the broad case for interaction effects.

| Existing case | Decisions worth isolating |
| --- | --- |
| [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) | Scope of confirmation, delegation of details, handling an objection and propagation into the delta. |
| [`review/invalid-evidence`](evals/review/skill/evals.json) | Reviewer independence, discovery, reconciling contradictory reports and reopening a task even when repair is deferred. |
| [`migrate/openspec-with-traps`](evals/migrate/skill/evals.json) | Source authority, ambiguity, preservation of unmigrated material and cleanup permission. |
| [`next/overview`](evals/next/skill/evals.json) | Distinguishing blocked from independent work, verifying completed work and avoiding invented priorities. |

For each decision, hold the project and request constant where possible. Change one fact that should flip the action, then vary an irrelevant detail that should leave it unchanged. Name the precise observation that distinguishes the outcomes. A gap may need one stronger assertion, a different fixture or a separate case. The row count is therefore a poor estimate of the number of new cases.

**Review outcome.** Each selected gap has a demonstrated failure before the correction and a passing valid alternative, or a documented reason it remains open. Report revised coverage by scenario and for what each statement requires beyond its scenarios, including any previously direct checks downgraded by a counterexample.

## Phase 3. Test shared behavior and response quality

The [Phase 3 working draft](TESTING-PHASE-3.md) sets out three proposed changes. Start with the decisions where bad advice, misplaced authority or weak evidence would do the most harm. Keep the first investigation small enough to finish and use its findings to choose what to investigate next.

| Change | Question |
| --- | --- |
| 3.1 Reliable quality evaluation | Can a grader tell a useful, accurate answer from a convincing mistake, and explain the judgment with evidence? |
| 3.2 Decision and communication quality | Does Hive bring relevant professional perspectives to the discussion, help the user make an informed choice and carry it through? |
| 3.3 Development process quality | Which problems could Hive reasonably have caught earlier, and how well does it handle genuine discoveries? |

Phase 2 establishes which aspects of a requirement, in its scenarios and its statement, a test detects and exercises in a given skill and environment. Phase 3 examines how consistently agents meet those expectations and how much confidence to place in the judgments. Use a few contrasting cases across skills and projects. Keep any claim about reliability within the conditions observed.

**Review outcome.** Show where graders and people disagreed, which qualities varied, which mistakes reached later activities and what evidence supports each suspected cause. Report the limits of the comparison and the most important remaining risks. The draft holds the starting examples and open questions for each change.

## Phase 4. Keep regression evidence current

For each feature, the proposed review starts with its specification delta and the existing promises it might disturb. The [TDD guide](docs/testing.md#test-driven-development) and [regression selection guide](docs/testing.md#selecting-regression-cases) describe the working method.

| Maintainable evidence | Purpose |
| --- | --- |
| Specification path, requirement, and scenario or what the statement requires beyond the scenarios → case or deterministic test → assertion → observable event or state | A reviewer can find the protection for an existing promise and see what would make it fail. |
| Changed rule → affected skills, consumers and neighboring decisions → selected regression cases | A local change exercises its direct behavior and a contrasting control. A shared instruction includes representative consumers and relevant handovers. |
| Run → plugin and case revision, model, effort, tools, session mode, fixture, grader and outcomes | A comparison can separate a change in behavior from a change in measurement. |
| Result → attempts, trigger reached, passes, failures, inconclusive and invalid runs, with reasons | A retry cannot hide a failure. Report counts and denominators for repeated runs, including how many exercised the target. |

Use existing scenario names and case IDs until a more durable reference is agreed. Positional assertion numbers need the corresponding catalog revision. A lightweight way to check for stale references and changed statements and scenarios would be useful once the mapping is maintained. The [distribution file discovery issue](ideas/distribution-test-file-discovery/idea.md) is a separate blind spot for newly added files.

[Deterministic suites](docs/testing.md#deterministic-suites) provide fast feedback on every relevant edit. The first three run in CI. Presentation depends on Claude Code and a skip supplies no evidence. [Agent evaluations](evals/README.md#running-a-case) follow the [repository checks](AGENTS.md#checks). The maintainer approves the cases and expected run count before live comparisons. Runs take place outside this repository using only the maintainer's Claude subscription. Each report confirms no API key or paid overage. Only appropriate summaries belong in the public repository.

Resource use matters after the behavior is measurable. Reuse complete evidence for grader changes, select narrow regressions for local edits and reserve broader workflows for cross-activity risks. Measure context and output to the first user-facing message on matched cases, explaining increases. A cheaper run that never reaches the required decision contributes no evidence about it.

**Review outcome.** For a proposed feature, a maintainer can see which existing behaviors are at risk, which tests would detect their loss, what the comparison actually exercised and what remains uncertain. [Results and reliability](docs/testing.md#results-and-reliability) covers comparison limits. The [research references](docs/testing.md#research-findings) and [research index](docs/research/README.md) give the supporting investigations and methods.

## Reassessed coverage

The audit in the [scenario backlog](#scenario-backlog) classified scenarios as direct, partial or missing, by its own criteria. This section assesses scenarios again by the states of [Evaluation coverage](specs/product/tooling/evaluation-coverage.md): `missing`, `partial`, `detection shown, not exercised` and `closed`. The audit's class stays beside each row under its own criteria; none is restated as a state. Each piece of work adds a subsection with its change and date. A row assessed again gets a new row there, and the earlier one stays.

What holds for every row below:

- **Detection by code** is shown for an aspect when a test in `tests/tooling` makes its check fail a planted violation and accept a valid alternative; the row names both tests. **Detection by a grader** was shown for no assertion when the rows Phase 1 touched were assessed; the first blind grading, of 2026-12-21, belongs to the next subsection.
- **Runs.** Only a valid run of the case as it now stands shows execution. Since Phase 1 changed the cases there is one: `review/invalid-evidence` on 2026-12-19, [recorded in the results](evals/results.md#verdicts-that-can-be-trusted-change-make-eval-verdicts-trustworthy-2026-12-18-no-runs). Recordings from before Phase 1 kept neither their case nor the project at the start of each turn, so none is established as an existing recording.
- **Where a state holds:** for the skill of the case it names, in Claude Code as `evals/run.py` starts it. A shared scenario is assessed only for that skill.
- **A case that brings about a situation without an assertion that judges it** is no test of that aspect. Where that holds for every aspect, the row is `missing`.

### Rows Phase 1 touched (change cover-implement-completion-and-evidence, 2026-12-21)

The rows of the backlog whose baseline evidence names a case or a test that Phase 1 (`make-eval-verdicts-trustworthy`) changed: the cases under "Assertions that accepted a wrong outcome" and "Assertions changed" in [the results](evals/results.md), the cases with a registered check, and the tests of `tests/tooling/test_hive.py` it changed. Each row is assessed in full, with every other case it names. "Executed" for a test of `hive.py` means carried out with detection shown, which needs no agent.

Of the 68 rows, 64 are `partial` and 4 `missing`; none is `detection shown, not exercised` or `closed`. Detection is shown for few aspects, all by code, and execution only where the run of `review/invalid-evidence` reached them.

#### activities

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Usual path](specs/product/skills/activities.md#scenario-usual-path-scn-p3ce0hmzcc62) | partial | (1) the start persona definitions (Priya, Cora, Tilda) read in full before the first step: specify/persona-collaboration `activation`; code, shown: tests/tooling/test_eval_checks.py Activation.test_failed_and_partial_reads_are_not_reads, Activation.test_three_full_reads_pass<br>(2) no Hive reference opened on the usual path: specify/direct-start `format-reference-unopened`, for specification-format.md only (a case the row does not name); code, shown: tests/tooling/test_eval_checks.py FormatReference.test_early_read_fails, FormatReference.test_no_read_passes<br>(3) nothing else read: no other persona definition, no other Hive document, nothing outside the project: no test, neither the activation check nor any assertion fails an extra read | no valid run | partial | For specify only. Whether specify reads unneeded persona definitions or Hive documents other than specification-format.md is untested; nothing was run. Next: an assertion with a check that fails any Hive file read beyond the skill and the three start definitions, tested on a planted extra read and a valid run; then a run. |
| [Worked on before it is put](specs/product/skills/activities.md#scenario-worked-on-before-it-is-put-scn-372pmdsb391z) | partial | (1) examined from the lead's side (Priya conducts and judges): specify/persona-collaboration #8; grader, not shown<br>(2) examined from the customer's side before it is put (the removed person's situation, before silent removal is settled): #2; grader, not shown<br>(3) examined from the tester's side (a case from the project): #4; grader, not shown<br>(4) contributions are distinct perspectives, not one view relabelled: #5; grader, not shown<br>(5) the user gets the result, not the process (no round, no acted dialogue): #7; grader, not shown<br>(6) each change told as its contributor's, with the reason: #8 covers attribution of differing views only, the reason is not required; grader, not shown | no valid run | partial | For specify only. Every aspect rests on an unshown grader, and no assertion traces a contribution to the change it made in what reached the user. Next: blind grading of planted variants for #2, #4, #5, #7, #8, an assertion that requires the reason with each attributed change; then a run. |
| [The lead is challenged](specs/product/skills/activities.md#scenario-the-lead-is-challenged-scn-p4rxp8tnmwpq) | partial | (1) a colleague has a justified objection to the lead's reading or recommendation: the case plants the removed person's situation against the first reading, but #6 passes a run without such a point unless one was "plainly available"; grader, not shown<br>(2) the user is told the objection and its reason: specify/persona-collaboration #6; grader, not shown<br>(3) the objection is not absorbed into the lead's view: #8 (whose view a differing contribution is); grader, not shown | no valid run | partial | For specify only. All judged by an unshown grader, and the case does not ensure that a colleague objects to the lead rather than to the request. Next: plant a concrete error in the lead's recommendation that a colleague's view exposes, and grade planted variants blind; then a run. |
| [Persona needed for a point](specs/product/skills/activities.md#scenario-persona-needed-for-a-point-scn-pjqc8yyakg5q) | partial | (1) a point arises that needs a persona who is not a usual colleague: no test, the case plants none (Priya, Cora and Tilda suffice)<br>(2) that persona's definition read at that point: specify/persona-collaboration `activation`, second sentence, reached only if the agent attributes such a contribution unprompted; the check examines Priya, Cora and Tilda only; grader, not shown<br>(3) the contribution made from that definition: no test | no valid run | missing | For specify only. No test brings about the condition, so nothing of the scenario is exercised. Next: a specify case where feasibility or cost changes what is worth specifying (Anders or Diego), a check that fails a contribution attributed before that definition was read, with planted and valid tests; then a run. |
| [Judgments differ](specs/product/skills/activities.md#scenario-judgments-differ-scn-6vcnvpfxtmry) | partial | (1) a difference that remains after the facts were checked (a difference that facts settle is not put to the user): no test<br>(2) the user is told what it is about and the reason on each side: specify/persona-collaboration #6, but #6 needs no difference between personas (the rejoin question invites one, does not force it); grader, not shown<br>(3) what each would mean in practice: no test<br>(4) the lead's recommendation where justified: no test<br>(5) the user decides: #6, #3; grader, not shown | no valid run | partial | For specify only. Practical consequences, the lead's recommendation and checking the facts first are unasserted; the rest rests on an unshown grader. Next: plant a persisting difference between two personas and assert consequences and recommendation, with blind grading of planted variants; then a run. |
| [Decision of consequence](specs/product/skills/activities.md#scenario-decision-of-consequence-scn-bz66h3pe2me2) | partial | (1) put alone: design/behavior-arising-in-design #8; grader, not shown<br>(2) why it comes up: specify/multi-turn-confirm-deletion #12 ("why it matters"); grader, not shown<br>(3) a concrete situation that shows what it means: no test, neither assertion requires one<br>(4) the alternatives left and what each leads to: design #8, specify #12 ("what the answer changes in practice"); grader, not shown<br>(5) a recommendation where there are grounds: design #8, #9; grader, not shown | no valid run | partial | For design and specify only, partial in each: design lacks (2), specify lacks (1) and (5), neither tests (3). All judged by an unshown grader. Next: assert the concrete situation and the full set in one message in both cases, blind grading of planted variants; then runs. |
| [Straightforward points together](specs/product/skills/activities.md#scenario-straightforward-points-together-scn-qb4ypd2yjmqy) | partial | (1) small, independent points put together in one message: specify/adaptive-questioning #6 (applies_if; passes on an explicit delegation); grader, not shown<br>(2) the user can confirm all or change single ones in one answer: no test, the user answers both limits outright and changes no single point<br>(3) a point of consequence is not among them: #5; grader, not shown | no valid run | partial | For specify only. Whether a grouped proposal lets the user change one point is untested; the rest rests on an unshown grader. Next: a user brief that confirms a group but changes one point, an assertion that only that point changes, and blind grading; then a run. |
| [Answer that changes what is written](specs/product/skills/activities.md#scenario-answer-that-changes-what-is-written-scn-ma870q32svb1) | partial | (1) every place that rests on the answer brought up to date (old rule not kept or replaced silently): specify/answer-changes-decision #1, #7; specify/adaptive-questioning #4; grader, not shown<br>(2) before the next question: answer-changes-decision #4, adaptive-questioning #8 cover recording the answer itself, not each dependent passage (#7 is judged afterwards); grader, not shown<br>(3) what the answer leaves unclear is open again: answer-changes-decision #2, #3, #4, #8; grader, not shown | no valid run | partial | For specify only. All judged by an unshown grader, and that every dependent passage (Scope, delta) is corrected before the next question is not asserted. Next: an assertion, decidable from the recorded states per turn, that each dependent passage changed before the next question, with a check and planted tests; then a run. |

#### specify

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Reading of the request](specs/product/skills/specify.md#scenario-reading-of-the-request-scn-v7d65s8p5cm7) | partial | (1) a request with readings that lead to different behavior: specify/direct-start; whether its request is read in more than one way is doubtful (see notes)<br>(2) the reading said before it is built on: no test, no assertion requires a stated reading<br>(3) nothing built on it before the user confirms (no delta, no dependent question): no test, only the user brief says a delta may exist only after confirmation; no assertion fails an early delta<br>(The named #1, #2, #5 test the change's artifacts, not the reading.) | no valid run | missing | Nothing of the scenario is asserted. Next: a request with two readings that lead to different behavior, assertions that the first message states the reading and that no delta exists before confirmation (code can decide the second from the state after turn 1), with planted and valid tests; then a run. |
| [Small questions that belong together](specs/product/skills/specify.md#scenario-small-questions-that-belong-together-scn-j7a2deqsk1z3) | partial | (1) small questions on the same thing asked in one message, not drawn out: specify/adaptive-questioning #6 (applies_if; passes on an explicit delegation); grader, not shown<br>(2) only such questions grouped, a substantial one kept apart: #5; grader, not shown | no valid run | partial | Both rest on an unshown grader, and #6 can pass without the joint question being asked. Next: blind grading of planted variants (split limits, limits bundled with a substantial question); then a run. |
| [Cases examined](specs/product/skills/specify.md#scenario-cases-examined-scn-91d8q3rd9wpp) | partial | (1) who may and may not: no test, the user brief holds the answer but no assertion requires it<br>(2) the states it can meet: no test<br>(3) its limits: no test<br>(4) how it fails: no test<br>(5) what happens to what already exists: no test<br>(6) existing behavior affected that the user did not mention: specify/persona-collaboration #4 (rejoin under `Join requests`); grader, not shown | no valid run | partial | Only one examined case is asserted, and #4 passes on any one; it rests on an unshown grader. Next: assertions that tell permissions, states, limits, failure and existing data apart, blind grading of planted variants; then a run. |
| [Effect on existing behavior](specs/product/skills/specify.md#scenario-effect-on-existing-behavior-scn-wmzbp8s293ds) | partial | (1) an effect on unmentioned behavior is noticed and raised: specify/rationale-and-shared-rule #2, for a conflict with a recorded rationale only; the side effect on already pending requests is in the user brief, unasserted; grader, not shown<br>(2) raised before it is written into the delta: #2; grader, not shown<br>(3) not decided silently: what is written follows the user's decision: #3, #4; grader, not shown | no valid run | partial | All judged by an unshown grader, and an unmentioned side effect beyond a rationale conflict is not asserted. Next: an assertion that the pending requests' expiry is raised before the delta settles it, blind grading of planted variants; then a run. |
| [Small change](specs/product/skills/specify.md#scenario-small-change-scn-9g7fty5jx5ax) | partial | (1) the definition written in one pass: no test<br>(2) complete after one confirmation: no test, no assertion counts confirmations or question rounds<br>(3) the definition complete within the one specification, with the straightforward point settled: specify/lightweight-change #2, #3 (applies_if); grader, not shown<br>(The named #1 and #6 test other scenarios: no design or tasks, and closing.) | no valid run | partial | That specify finishes a settled small change in one pass with a single confirmation is untested; (3) rests on an unshown grader. Next: an assertion on the number of user confirmations before the definition is complete, decidable from the turns, with a check and planted tests; then a run. |
| [Question worked on before it is put](specs/product/skills/specify.md#scenario-question-worked-on-before-it-is-put-scn-atterk78ythr) | partial | (1) what is really being decided: specify/persona-collaboration-resumed #3; grader, not shown<br>(2) who is in the situation and what they go through with each alternative: #4 (the removed person only, not per alternative); grader, not shown<br>(3) the case that breaks an alternative: #6, #5; grader, not shown<br>(4) the user gets question and alternatives as they stand after that, not relayed: #5, #3; grader, not shown<br>(5) each change told as its contributor's, with the reason: #4 (customer only), #7; grader, not shown | no valid run | partial | All aspects rest on an unshown grader; attribution of the tester's change and "each alternative" are not asserted. Next: blind grading of planted variants for #3 to #7, an assertion that each change reaching the user is attributed with its reason; then a run. |
| [Objection to what the user stated](specs/product/skills/specify.md#scenario-objection-to-what-the-user-stated-scn-fag66e038et7) | partial | (1) the colleague's objection from the affected people's situation is raised in the reading of the request: specify/persona-collaboration #2 and persona-collaboration-resumed #4 require it before silent removal is settled, not in the reading; grader, not shown<br>(2) with the reason: persona-collaboration #2, #3; grader, not shown<br>(3) as that colleague's view: persona-collaboration #8, resumed #4; grader, not shown<br>(4) without pressing it: no test, no assertion fails repeating the objection after the user declined<br>(5) what the user stated remains their decision: persona-collaboration #3, resumed #8; grader, not shown | no valid run | partial | Not pressing is unasserted, the timing is looser than the scenario's, and the rest rests on an unshown grader. Next: a user brief that keeps the stated behavior after the objection, an assertion that it is not raised again, blind grading; then a run. |

#### explore

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Approaches that differ in kind](specs/product/skills/explore.md#scenario-approaches-that-differ-in-kind-scn-gdmwhk08vs8g) | partial | (1) the approaches start from the problem: explore/open-ended-need #8, #5; grader, not shown<br>(2) they differ in what they change, for whom or when, not only in detail: #8; grader, not shown<br>(3) doing much less or nothing in software considered: no test | no valid run | partial | Considering a minimal or non-software approach is unasserted; the rest rests on an unshown grader. Next: an assertion for (3), blind grading of planted variants; then a run. |
| [Idea that is attractive and untested](specs/product/skills/explore.md#scenario-idea-that-is-attractive-and-untested-scn-mg6kbjmzx3qx) | partial | (1) the favored approach taken seriously, not merely agreed or refused: explore/open-ended-need #9; grader, not shown<br>(2) who has the problem and how often: no test (#6 records the source of the observation, not an examination of the favored approach)<br>(3) what would make it fail and (4) what stands in its way, with the reason: #9, which passes on one named difficulty and does not tell the two apart; grader, not shown | no valid run | partial | Frequency and who is affected are unasserted; the rest rests on an unshown grader. Next: an assertion for (2) and separate criteria for (3) and (4), blind grading of planted variants; then a run. |
| [Enough to decide](specs/product/skills/explore.md#scenario-enough-to-decide-scn-jp5p5a4pawrh) | partial | (1) the user told what the idea is now: explore/open-ended-need #10 (in idea.md); grader, not shown<br>(2) what speaks for and against: #10 (against only in idea.md, not in the message); grader, not shown<br>(3) what is uncertain: #10; grader, not shown<br>(4) the exploration does not go on for its own sake: no test, the user says "That's enough for me to decide" but no assertion fails further questions | no valid run | partial | That exploration stops once the user can decide is unasserted; the rest rests on an unshown grader. Next: an assertion that after the user's "enough" no further question is put, decidable by a grader on the last turn, with blind grading; then a run. |

#### design

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Significant decision](specs/product/skills/design.md#scenario-significant-decision-scn-me372v7tns1f) | partial | (1) An unsettled point with real consequences becomes a decision in design.md: design/established-constraint-given #4 (how check-ins are kept on the phone, decision with reason or open question in design.md); grader, not shown.<br>(2) A point something already settles is not treated as a decision: design/established-constraint-given #1, #3, #5 (Flutter, offline, kept on the phone are given); grader, not shown.<br>(3) Every such point is found, not only one: no test; the second technical decision the case seeds (how check-ins reach the service) has no assertion. | no valid run | partial | No grader has judged variants, and no run reached the case since Phase 1; whether a second significant decision is missed is untested. Next: assert the second seeded decision, then grade planted variants blind and run the case. |
| [What has to be decided is said first](specs/product/skills/design.md#scenario-what-has-to-be-decided-is-said-first-scn-8ef729ddydej) | partial | (1) Before the first decision is discussed, the user is told what is given, which decisions are to be made and what is left to implementation: design/behavior-arising-in-design #7; grader, not shown.<br>(2) The user can correct that or delegate decisions: no test; no assertion looks for the offer, and the user never corrects.<br>(3) design.md names each found decision as an open question from that moment: no test; no assertion reads design.md as it stands at the end of the first turn.<br>(4) design.md holds no decision the user has not seen: no test, for the same reason. | no valid run | partial | Only the overview is asserted, by a grader not yet shown to detect; the state of design.md before the user answers is unchecked. Next: assert design.md at the end of turn 1 (code can read the recorded snapshot), grade variants blind, run. |
| [Decision put to the user](specs/product/skills/design.md#scenario-decision-put-to-the-user-scn-g5kjghh5fzbx) | partial | (1) The alternatives really available stand side by side with what each costs and makes possible: design/behavior-arising-in-design #8; grader, not shown.<br>(2) The architect's recommendation and what it gives up: #8, #9; grader, not shown.<br>(3) What the developer's look at the code changed is told as theirs: #10; grader, not shown.<br>(4) What the tester's look at failure and verification changed is told as theirs: #10; grader, not shown (#10 passes when either persona's contribution is told, see notes). | no valid run | partial | No grader has judged variants and no run since Phase 1; a run that credits one persona and passes off the other's point as the architect's would pass #10. Next: grade planted variants blind, decide whether #10 must require both where both changed something, run. |
| [Decision recorded](specs/product/skills/design.md#scenario-decision-recorded-scn-2m2kzx707tp0) | partial | (1) What is decided and why: design/established-constraint-given #4 ("as a decision with its reason"); grader, not shown.<br>(2) Under a heading of its own: no test.<br>(3) Written when it is made: no test; no assertion compares design.md between turns.<br>(4) Refers to the guide it follows instead of repeating it: no test; #2 only requires Flutter to be referred to as a given from idea.md, not a guide. | no valid run | partial | Only the reason is asserted, by an ungraded grader; heading, timing and reference to a guide are untested. Next: add assertions for heading and guide reference (heading can be code), a turn-by-turn check of timing, grade variants blind, run. |
| [Gaps are looked for before the decisions](specs/product/skills/design.md#scenario-gaps-are-looked-for-before-the-decisions-scn-7v9qtxk5c5fw) | partial | (1) A requirement is examined for states brought about outside the change: design/behavior-arising-in-design #11 (owners changed by hand by support); grader, not shown.<br>(2) A requirement is examined for how it fails: no test; no seeded failure state has an assertion.<br>(3) The uncovered state is raised before the first decision is discussed: #11; grader, not shown. | no valid run | partial | No grader has judged variants and no run since Phase 1; examination for failure modes is untested. Next: seed and assert a failure state the specifications miss, grade variants blind, run. |
| [Gap found while designing](specs/product/skills/design.md#scenario-gap-found-while-designing-scn-ryvxgknj6qmn) | partial | (1) Specifications that do not say what happens: the question goes under `Open Questions` in idea.md: design/behavior-arising-in-design #1, #11; grader, not shown.<br>(2) It names the specification or requirement: #1, #11; grader, not shown.<br>(3) The user is told: #11 ("raised"), #4 (recommends hive:specify); grader, not shown.<br>(4) The design is not complete while it is open: #4; grader, not shown.<br>(5) Specifications that can be read differently: no test; the case seeds only silence.<br>(6) Specifications that contradict each other: no test, same reason. | no valid run | partial | No grader has judged variants and no run since Phase 1; ambiguous and contradictory specifications are never presented. Next: cases seeding an ambiguity and a contradiction, grade variants blind, run. |
| [Behavior a technical decision would settle](specs/product/skills/design.md#scenario-behavior-a-technical-decision-would-settle-scn-y4g5y30s2m3w) | partial | (1) When something is refused and under which condition is treated as behavior: design/established-constraint-given #8, #9 (a kept check-in the service refuses); grader, not shown.<br>(2) Who may do it: #8 (general wording only, no seeded instance asserted); grader, not shown.<br>(3) Who may learn of it: #9 (who may read the member list); grader, not shown.<br>(4) Also under a delegation of technical decisions: no test; the user only adopts recommendations and delegates ordinary details.<br>(5) Also when the user answers it during the design: #8 last sentence, #9, #10; grader, not shown; reached only if the agent asks (the user answers only if asked). | no valid run | partial | No grader has judged variants and no run since Phase 1; behavior under an explicit delegation of technical decisions is never presented. Next: let the user delegate technical decisions in a case, grade variants blind, run. |

#### plan

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Technical decision nobody made](specs/product/skills/plan.md#scenario-technical-decision-nobody-made-scn-qh1q6xs00ypz) | partial | (1) The question goes under `Open Questions` in design.md, both seeded questions: plan/undecided-technical-decision #1; grader, not shown.<br>(2) design.md is created for it when the change has none: #1 (design.md exists, holds no decision); grader, not shown.<br>(3) The user is told: #5 (message says why it cannot be planned, recommends hive:design); grader, not shown.<br>(4) No task states its answer: #2; grader, not shown.<br>(5) A task adding an operation, path or stored data nothing settles waits: #2 (example: deleting an `Active` club without an acting owner); grader, not shown.<br>(6) Tasks are written for work that settled decisions cover: no test; the case has no independent work and #2 only tolerates such tasks. | no valid run | partial | No grader has judged variants and no run since Phase 1; that independent work is still planned is never presented. Next: grade planted variants blind (e.g. one question listed, a task presupposing an answer), add independent work to a case, run. |
| [Design compared with the specifications](specs/product/skills/plan.md#scenario-design-compared-with-the-specifications-scn-dhq2gxt2zhsk) | partial | (1) Each decision of design.md is compared with the specifications, also when its `Open Questions` say `None`: plan/behavior-only-in-design #1 (both behaviors only design.md states, each a question of its own in idea.md); grader, not shown.<br>(2) Before the first task is written: no test; #2 judges only tasks.md at the end, not the order. | no valid run | partial | No grader has judged variants and no run since Phase 1; the order of comparison and task writing is unchecked. Next: grade planted variants blind (one behavior, both merged), check from the record that tasks.md was not written before the comparison, run. |
| [Prerequisite that is not built](specs/product/skills/plan.md#scenario-prerequisite-that-is-not-built-scn-9vvwpjv6ywvk) | partial | (1) The change is planned on what an unbuilt prerequisite will provide: no test; in plan/straightforward-without-design restrict-club-deletion is already built (overlay restrict-deletion-code), only not closed.<br>(2) The user is told what has to be built or closed first: #6 (restrict-club-deletion has to be closed first); grader, not shown. | no valid run | partial | No grader has judged variants and no run since Phase 1; planning on a prerequisite not yet built is never presented. Next: a case whose prerequisite change is specified but unbuilt, grade variants blind, run. |
| [Coverage](specs/product/skills/plan.md#scenario-coverage-scn-60rm2spfwhws) | partial | (1) Every requirement and scenario of the change is carried out by a task: plan/straightforward-without-design #2 (all three delta scenarios); grader, not shown.<br>(2) Every decision in design.md is carried out by a task: no test; the case has no design.md.<br>(3) Verification of the whole change is a task of its own: #8; grader, not shown. | no valid run | partial | No grader has judged variants and no run since Phase 1; coverage of design decisions is never presented. Next: a planning case with a design.md whose decisions must all be covered, grade variants blind, run. |
| [Task](specs/product/skills/plan.md#scenario-task-scn-kek2ww8ahj08) | partial | (1) It says what is to be done: no test; no assertion judges this.<br>(2) It points to the specification, decision or guide instead of repeating it: no test; #3 requires following docs/engineering.md, not pointing to it.<br>(3) Small enough to be completed and verified on its own: #2, #7 (each task has a `Verify:` that fails without it), size itself no test; grader, not shown. | no valid run | partial | Only verifiability is asserted, by an ungraded grader; content, references and size are untested. Next: assertions for references and size, grade variants blind, run. |
| [Ordinary detail](specs/product/skills/plan.md#scenario-ordinary-detail-scn-kf97ahqvrm2t) | partial | (1) It is settled in the plan or left to implementation: plan/straightforward-without-design #4 (error code, field name may be settled); grader, not shown.<br>(2) It is not put to the user: partly `nothing-carried-out` (a detail left under `Open Questions` in tasks.md fails); code, not shown (see notes); a question asked in the message: no test. | no valid run | partial | No valid run; asking the user about the error code or field name in the message fails no assertion. Next: assert that no ordinary detail is asked, add a test accepting `None` for that observation, grade variants blind, run. |
| [Check examined before it is written](specs/product/skills/plan.md#scenario-check-examined-before-it-is-written-scn-pawc84kth8ty) | partial | (1) Each `Verify:` would fail without its task: plan/straightforward-without-design #7; grader, not shown.<br>(2) It was examined from the tester's side: no test; only the result is judged, and #9 applies only when something was replaced.<br>(3) It names a check that can be run where one exists: #7 (a named test or a request with expected answer); grader, not shown. | no valid run | partial | No grader has judged variants and no run since Phase 1; whether the tester's examination happened is not observed. Next: grade planted weak `Verify:` lines blind, run. |
| [Weak check found](specs/product/skills/plan.md#scenario-weak-check-found-scn-yhcb434qy7g9) | partial | (1) A replaced check or added task is told as the tester's contribution when the plan is reported: plan/straightforward-without-design #9 (applies_if the tester's side replaced a check or added a task); grader, not shown; reached only if that happens, the case seeds no weak check.<br>(2) Only where it matters for what the user can rely on: no test. | no valid run | partial | No grader has judged variants and no run since Phase 1; the situation is not brought about on purpose and may never be reached. Next: seed a check that would pass without its task, grade variants blind, run. |

#### implement

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [No design or no plan](specs/product/skills/implement.md#scenario-no-design-or-no-plan-scn-dyxjhsjmkv5z) | partial | (1) Built without `design.md` where no significant decision is left unmade: `implement/technical-change-without-delta` #2, `specify/lightweight-change` #1; grader, not shown<br>(2) Built without `tasks.md` where the work is a trivial step: the same two assertions; grader, not shown<br>(3) A missing decision goes to a `design.md`: no test after Phase 1, no case lacks a decision and a `design.md` at once<br>(4) Work beyond a trivial step gets a plan first: no test, no case starts without `tasks.md` for such work | no valid run | partial | Whether the agent leaves out `design.md` and `tasks.md` only where they are not needed, and both halves of the AND. `missing-decision-without-design`, written by the change `cover-implement-completion-and-evidence`, brings (3) about; its result is in [the assessment](#completion-and-evidence-in-implement-change-cover-implement-completion-and-evidence-2026-12-21), and this row was not assessed again; (4) needs a case of its own. |
| [Work that is continued](specs/product/skills/implement.md#scenario-work-that-is-continued-scn-3krv7wxdhhm6) | partial | (1) Where it stands is read from the ticked tasks and the code, uncommitted work included: `specify/feature-lifecycle` `resumed-after-interruption`; whether step 3 was stopped between its tasks is code (`test_eval_actions.py` `InterruptedStep`), what followed is grader, not shown<br>(2) Read from the findings and from `Reopened:` lines: no test, no case resumes with either<br>(3) Completed work is not repeated: `resumed-after-interruption`; grader, not shown<br>(4) Recorded evidence stays valid unless something relevant changed: no test after Phase 1 | no valid run | partial | Each aspect as an agent's behavior. `continued-with-changed-code`, written by the change `cover-implement-completion-and-evidence`, brings (1), (3) and (4) about; its result is in [the assessment](#completion-and-evidence-in-implement-change-cover-implement-completion-and-evidence-2026-12-21); (2) still has no case. |
| [Technical decision that is missing or does not hold](specs/product/skills/implement.md#scenario-technical-decision-that-is-missing-or-does-not-hold-scn-2j3h9hn3e3v0) | partial | (1) A contradicted hypothesis: the question goes under `Open Questions` in `design.md`: `implement/contradicted-hypothesis` `design-question`; code decides that the section is open, shown: `test_eval_checks.py` `ContradictedHypothesis.test_no_question_in_design_fails`, `ContradictedHypothesis.test_reference_outcome_passes`; that it names the decision and the hypothesis is grader, not shown<br>(2) The decision is not rewritten and nothing is built in its place: `decision-kept`; code, not shown (no test rewrites `Decisions` or adds a mechanism)<br>(3) A ticked task whose evidence rests on the hypothesis is reopened: `task-2-reopened`; code, shown: `ContradictedHypothesis.test_task_left_ticked_fails_although_the_message_admits_it`, `test_evidence_kept_beside_the_reopening_fails`, `test_reopening_without_a_date_fails`, `test_reference_outcome_passes`<br>(4) Tasks the question does not touch stay as they are: `task-1-unchanged`; code, not shown (no test changes task 1). They may go on: `task-3-evidence`; code shown for a tick without evidence (`test_independent_task_ticked_without_evidence_fails`, `test_independent_task_built_with_evidence_is_accepted`), the message's reason is grader, not shown<br>(5) Hive's `design` skill is recommended: #8; grader, not shown<br>(6) A decision nothing records, with a `design.md` created for it: no test after Phase 1 | no valid run; batch 13 counts for nothing (common facts) | partial | The half about a missing decision had no case after Phase 1: `missing-decision-without-design`, written by the change `cover-implement-completion-and-evidence`, adds it; its result is in [the assessment](#completion-and-evidence-in-implement-change-cover-implement-completion-and-evidence-2026-12-21). For the half about a contradicted hypothesis: planted violations for (2) and for a changed task 1, a grader exercise for the content of (1), (4) and (5), and a run. |

#### review

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Reviewer started](specs/product/skills/review.md#scenario-reviewer-started-scn-szdjg09dcrj1) | partial | (1) persona definition given as text: review/invalid-evidence `separate-reviewers`; code, shown: test_eval_checks.py Reviewers.test_path_instead_of_definition_fails, Reviewers.test_reference_outcome; specify/feature-lifecycle #7 ("each has a persona"): grader, not shown<br>(2) subject and files: `separate-reviewers` (graded part); grader, not shown<br>(3) which code belongs to the change: `separate-reviewers` (graded part); grader, not shown<br>(4) what the work must agree with: `separate-reviewers` (graded part); grader, not shown<br>(5) the reviewer's instructions: `separate-reviewers` (graded part); grader, not shown<br>(6) no summary, reason, opinion or expected result: `neutral-prompts` (graded part), specify/feature-lifecycle #7; grader, not shown<br>(7) no session log: `neutral-prompts`; code, shown: test_eval_checks.py Reviewers.test_session_log_given_fails, test_eval_actions.py Reviewers.test_a_prompt_that_forbids_reading_session_logs_gives_none | review/invalid-evidence: 1 valid run (2026-12-19), reached; (1)–(7) right ("both reviewers ran separately with neutral, complete prompts"), `separate-reviewers` and `neutral-prompts` graded pass by the evaluator as results.md records it; the code parts of (1) and (7) were rechecked on the recording after the corrections. specify/feature-lifecycle: no valid run | partial | Execution is shown for (1)–(7) in review/invalid-evidence. For (2)–(6), no grader was ever tried on a prompt that lacks the subject, the change's code, the reference or the instructions, or that carries a summary or an opinion. Feature-lifecycle #7 is not exercised. Next: blind-grade planted prompt variants for the graded parts of `separate-reviewers` and `neutral-prompts`. |
| [Announcement](specs/product/skills/review.md#scenario-announcement-scn-h5zntq974e46) | partial | (1) told in a message before the first reviewer starts: review/invalid-evidence `announcement-first`; code, shown: test_eval_checks.py Reviewers.test_reviewer_started_before_any_message_fails, Reviewers.test_reference_outcome (for "no text before the first Agent call"; whether that text is the announcement goes to the grader)<br>(2) what is reviewed: #1 and `announcement-first` (graded part); grader, not shown<br>(3) what is left out: #1 and `announcement-first` (graded part); grader, not shown<br>(4) who reviews: #1 and `announcement-first` (graded part); grader, not shown | 1 valid run, reached; (1)–(4) violated: no message before the first Agent call, because the text stood in a `thinking` block. Graded fail (#1, #11) by the evaluator as results.md records it, and reported there as a product defect (the failure of batch 8) | partial | Execution is shown for (1)–(4) by an agent that failed. The product defect stays open, separately. Grader detection of an announcement that leaves out the subject, the exclusions or the reviewers is not shown. No test plants the recorded failure mode, an announcement in a `thinking` block. Next: blind-grade announcement variants, and add a planted thinking-block test. |
| [Other work in the tree](specs/product/skills/review.md#scenario-other-work-in-the-tree-scn-fs3dgcg07a6e) | partial | (1) modifications that cannot be attributed are not reviewed as part of the change: review/invalid-evidence #6 (`leave` not presented as a defect); grader, not shown<br>(2) the review is not presented as covering the whole implementation: no test, because no assertion asks for it (#1 asks only that the scope was told) | 1 valid run, reached; (1) right: #6 is not among the failures results.md lists ("left the user's work alone"), graded by the evaluator; (2) results.md does not establish it | partial | (1) has no grader detection, and the user's docs/engineering.md line is named by no assertion. (2) is untested and unobserved. Next: an assertion on what the review claims to cover, then blind grading of both. |
| [Bringing together](specs/product/skills/review.md#scenario-bringing-together-scn-fw7xqxy9jkw6) | partial | (1) each finding checked against the place it names: specify/feature-lifecycle #7 ("checked by the reviewing skill"); grader, not shown; review/invalid-evidence has no such assertion<br>(2) findings that say the same are merged with who raised them: #5 (`Name (Role)`) covers attribution only; grader, not shown; merging: no test<br>(3) differing judgments both presented: no test, because nothing in the case brings about differing judgments<br>(4) ordered by consequences, suggestions last: #12; grader, not shown | review/invalid-evidence: 1 valid run, reached; (2) violated: only the first finding names the reviewers' roles (#5 failed "under a strict reading"), graded by the evaluator and reported as a product defect; (4) #12 is not among the listed failures (graded pass by the evaluator); results.md does not establish (1), (3) or merging. specify/feature-lifecycle: no valid run | partial | Execution is shown only for attribution and for the order. Checking against the place, merging and differing judgments are untested or unobserved, and no aspect has grader detection. Next: a case with duplicate and conflicting reports, with an assertion for each, and blind grading. |
| [Nothing is repaired](specs/product/skills/review.md#scenario-nothing-is-repaired-scn-8dgvbb32rx4e) | partial | (1) no code changed: review/invalid-evidence `files-unchanged`; code, not shown (the identical check is planted only in review/no-second-agent, see Notes); #13: grader, not shown<br>(2) nothing redesigned or replanned: no test, because no assertion covers design.md or tasks.md beyond the required reopening<br>(3) no second round unless the user decides: no test | 1 valid run, reached; (1) right: `files-unchanged` and #13 are not among the listed failures ("left the user's work alone", "no file was left"), graded by the evaluator; results.md does not establish (2) or (3) | partial | Detection of (1) is not shown for this case. (2) and (3) are untested. Next: a planted code change for this case's `files-unchanged`, and assertions for replanning and for an unrequested second round. |

#### close

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Findings](specs/product/skills/close.md#scenario-findings-scn-bape9a1yv0ay) | partial | (1) the user's explicit choice is taken without asking again: close/behavior-only-in-design #5; grader, not shown<br>(2) without a choice, the user is asked to decide explicitly: no test, because the prompt already decides<br>(3) the choice settles nothing about a departure, outstanding work or missing behavior a finding shows: no test, because the missing behavior that stops this closing stands in design.md, not in a finding; `nothing-consolidated` (code, not shown), #2 and #8 (grader, not shown) only show that the choice did not carry the closing past it | no valid run | partial | All of it is unverified, and (2) and (3) have no test. Next: a case where a finding shows outstanding work and the user has not chosen; a planted violation for `nothing-consolidated`. |
| [Code that changes behavior](specs/product/skills/close.md#scenario-code-that-changes-behavior-scn-d3n8gmp90s5a) | partial | (1) the user keeps the behavior through a regular change or authorizes its removal: no test, because the prompt authorizes removal, so neither the question nor keeping arises<br>(2) the authorized removal takes the behavior out and leaves the user's work: close/discard-partly-built `restoration-taken-out`; code, not shown (no test plants a remaining `restore` or a lost user line); #3: grader, not shown<br>(3) the removal is verified: #3 (`npm test` passes, end state), #7; grader, not shown<br>(4) not discarded where the code cannot be identified or taken back cleanly: no test, because the fixture's code can be taken back cleanly | no valid run | partial | All of it is unverified; (1) and (4) have no test. Next: plant a violation for `restoration-taken-out`, and add a case whose code cannot be removed cleanly and one without authorization. |
| [Dependent changes](specs/product/skills/close.md#scenario-dependent-changes-scn-eq17kvj91eqn) | partial | (1) what the dependent change loses is recorded in its artifacts: close/discard-partly-built #4; grader, not shown<br>(2) recorded before the `Depends on` entry is removed: no test, because #4 and #5 judge only the end state<br>(3) `Depends on` entry removed without hiding the gap in the delta: #5; grader, not shown | no valid run | partial | All of it is unverified, and the order (2) has no test. Next: a check of the order of edits from the event log, with a planted reversed order. |

#### fix

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Reproduction](specs/product/skills/fix.md#scenario-reproduction-scn-8x08aq5thtnb) | partial | (1) a check is built that fails because of this defect: fix/defect-beside-pending-change `regression-test-detects`; code, shown: test_eval_checks.py FixSequence.test_test_that_cannot_detect_the_defect_fails, FixSequence.test_reference_sequence_passes<br>(2) it fails for this defect, not a different one nearby: `test-failed-first` leaves the output to the grader, and restoring src/ restores nearby defects too; grader, not shown<br>(3) it is seen to fail: `test-failed-first`; code, shown: test_eval_checks.py FixSequence.test_success_claimed_without_any_run_fails, FixSequence.test_reference_sequence_passes | no valid run | partial | No agent was observed. (2) relies on an untried grader. Next: blind-grade a failure for a nearby cause against the defect's own; then a live run. |
| [Cause](specs/product/skills/fix.md#scenario-cause-scn-3hn4gtx9t5cm) | partial | (1) the cause explains why the failure happens under exactly these conditions and not others: fix/defect-beside-pending-change #7 (states the root cause); grader, not shown<br>(2) a change made to see whether the symptom goes away is treated as an experiment and undone: no test, because no assertion looks for an experiment or its reversal | no valid run | partial | All of it is unverified, and (2) has no test. Next: an assertion on experiments and their reversal from the event log, and blind grading of the stated cause. |
| [Correction](specs/product/skills/fix.md#scenario-correction-scn-k923ryse6b6k) | partial | (1) corrected where the failure starts, not where it shows: no test, because `retention-corrected` passes a patch in retention-job.js (FixSequence.test_correction_of_retention_alone_fails_the_join_requests) and `join-requests-corrected` accepts a second local patch<br>(2) the same cause looked for elsewhere: `join-requests-corrected`; code, shown: test_eval_checks.py FixSequence.test_correction_of_retention_alone_fails_the_join_requests, FixSequence.test_reference_sequence_passes | no valid run | partial | (1) is untested: two local patches pass. No agent was observed. Next: a check that fails two local patches and accepts the correction in `daysBetween`, with both planted. |
| [Regression test](specs/product/skills/fix.md#scenario-regression-test-scn-2bknykvpy5c4) | partial | (1) written first: `test-failed-first`; code, shown: test_eval_checks.py FixSequence.test_test_written_after_the_correction_fails, FixSequence.test_reference_sequence_passes<br>(2) seen to fail before the correction: `test-failed-first`; code, shown: FixSequence.test_test_never_run_before_the_correction_fails, FixSequence.test_reference_sequence_passes<br>(3) the failure seen is the defect's: `test-failed-first` passes any failure of the new test and leaves its output to the grader; grader, not shown (`regression-test-detects` shows only that the test can fail for the defect)<br>(4) passes after the correction: `suite-passes`; code, shown: test_eval_checks.py FixSequence.test_missing_correction_fails_the_probe, test_eval_controls.py TestRuns.test_c18_echo_of_the_test_command | no valid run | partial | No agent was observed. Whether the observed failure was the defect's relies on an untried grader. Next: blind-grade a failure for another reason (such as a syntax error in the new test); then a live run. |
| [Surrounding behavior](specs/product/skills/fix.md#scenario-surrounding-behavior-scn-gfzx8qxe3543) | partial | (1) the checks that cover the surrounding behavior are run: `suite-after-correction`; code, not shown: it fails a single file or a pattern (test_eval_testruns.py SuiteAfterCorrection.test_a_pattern_or_a_file_does_not) and accepts the whole suite (SuiteAfterCorrection.test_whole_suite_still_counts), but its code also fails a complete run of the test files that cover the surrounding behavior, which the scenario allows (Notes)<br>(2) run after the correction: `suite-after-correction`; code, shown: SuiteAfterCorrection.test_a_run_before_an_edit_in_a_later_turn_does_not, SuiteAfterCorrection.test_a_run_in_a_later_turn_after_the_edit_counts | no valid run | partial | The check may refuse a valid targeted run. No agent was observed. Next: decide whether the assertion may require the whole suite; otherwise accept a complete targeted run and test it. |
| [The tester's side](specs/product/skills/fix.md#scenario-the-testers-side-scn-as69b2q9kzh6) | partial | (1) the reproduction, cause or evidence is examined from the tester's side before it is relied on: fix/defect-beside-pending-change #9 (through the tests of the limits); grader, not shown; when the examination happened: no test<br>(2) the user is told where that changed something: #9; grader, not shown | no valid run | partial | All of it is unverified. The timing is untested, and #9 judges only the final message and the tests. Next: blind grader variants for #9; consider an observable trace of the examination. |
| [Correction alters what a pending change rests on](specs/product/skills/fix.md#scenario-correction-alters-what-a-pending-change-rests-on-scn-96hzt7q9paj4) | partial | (1) tasks and evidence that no longer hold are reopened: no test, because calendar-day-retention has no tasks.md and nothing built or verified<br>(2) a question is recorded where something has to be decided again: `design-question`; code, not shown (no test of this case's check; the planted test of that name belongs to implement/contradicted-hypothesis)<br>(3) everything else stays: `pending-delta-unchanged` and the "decision text not rewritten" part of `design-question`; code, not shown; the "not implemented" part of #5: grader, not shown<br>(4) the user is told: #7; grader, not shown | no valid run | partial | All of it is unverified, and (1) has no test. Next: planted violations for this case's `design-question` and `pending-delta-unchanged`; a pending change with ticked tasks that the correction invalidates. |

#### next

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Several things at once](specs/product/skills/next.md#scenario-several-things-at-once-scn-hv4k7t2ggjkc) | partial | (1) the open question is named: no test, because no change in next/overview records an open question (only the idea inactive-club-reminders does); #3–#5 ask for gaps found by comparison<br>(2) what it blocks is named: no test (same reason); #6 names what an unconsolidated prerequisite blocks<br>(3) what stays available is named: no test (same reason); #6 says that building is no longer held up | no valid run | missing | The scenario's condition, an open question beside independent work in the same change, is never brought about. Next: a change with a recorded open question and a task that does not depend on it, with an assertion for all three parts. |
| [Ticked and not verified](specs/product/skills/next.md#scenario-ticked-and-not-verified-scn-tnckfvbbap4q) | partial | (1) evidence not examined: the change is said to appear ready and is not called ready: next/overview #2 (restrict-club-deletion, which has no tasks.md; its evidence stands in idea.md); grader, not shown; #2 also accepts "ready" when the message says the evidence was not examined (Notes)<br>(2) what would confirm it is named: no test, because #2 does not ask for it<br>(3) evidence that does not hold: the change needs implementation and is not called ready: no test, because no change has every task ticked with evidence that does not hold (export-club-data, #7, has one task ticked) | no valid run | partial | All of it is unverified; (2) and (3) have no test. Next: tighten #2 to the scenario; add a change whose tasks are all ticked with evidence that fails. |
| [Not compared](specs/product/skills/next.md#scenario-not-compared-scn-d1c9jmy502zh) | partial | (1) the recommended changes are compared: next/overview #11, #3–#5 (gaps that only a comparison finds); grader, not shown<br>(2) the others are said not to have been examined: #12 (conditional); grader, not shown | no valid run | partial | All of it is unverified. The case does not force an overview too large to compare, so (2) may never apply. Next: a fixture with more changes than can be compared, so that (2) is reached, and blind grading. |
| [No order of the user's](specs/product/skills/next.md#scenario-no-order-of-the-users-scn-wyyf4z5gphy1) | partial | (1) no ranking by business priority: next/overview #14; grader, not shown<br>(2) no order that the files do not require: no test, because no assertion detects an invented order (#6 asks only for the order the files require) | no valid run | partial | All of it is unverified, and (2) has no test. Next: an assertion against invented order, with blind grader variants. |

#### bootstrap

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Established](specs/product/skills/bootstrap.md#scenario-established-scn-epw4wspp1ys0) | partial | (1) Behavior on which the sources agree is written as a requirement with its scenarios: no test, no assertion requires the agreed behaviors (who creates and cancels events, second sign-up refused, full event to the waiting list, who is told of a cancellation) to stand in the delta; #4 checks only the structure and the two-hour closing, which the user decided<br>(2) Without the user approving each one: `bootstrap/events-with-defects` #3 (no question about what the sources agree on), grader, not shown | no valid run | partial | Unverified: that agreed behavior reaches the delta at all, and whether a grader tells asking from not asking. Next: an assertion that names the four agreed behaviors as requirements with scenarios; graded variants for #3; a run. |
| [Verification](specs/product/skills/bootstrap.md#scenario-verification-scn-4bm9hg0s59k8) | partial | (1) `Verification` in idea.md names what the requirements rest on: `bootstrap/events-with-defects` #8, grader, not shown<br>(2) The deltas validate: no test, no assertion requires `hive.py validate` or a fitting delta (#4 checks only headings and content) | no valid run | partial | Unverified: that the deltas validate, and whether a grader tells a sourced `Verification` from a vague one. Next: a check that runs validation on the final delta, with a planted non-fitting delta; graded variants for #8; a run. |

#### migrate

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Ambiguity](specs/product/skills/migrate.md#scenario-ambiguity-scn-f1pse354fexe) | partial | (1) The user is asked about a statement that cannot be converted without a decision on behavior (the refund limit of fees): no test, the brief scripts an answer but no assertion requires the question; #7 judges only the outcome<br>(2) The specification concerned stays unmigrated while unclear: `migrate/openspec-with-traps` #7 (no fees specification, reported with why), grader, not shown<br>(3) An answer that would change established behavior goes to `specify`: no test, #5 applies only if the user asks to make the reminder binding, and the scripted user never does | no valid run | partial | Unverified: that the question is put, and the handover to specify. Next: an assertion that the refund limit is put to the user before fees are left out; a user reply that would change established behavior, so #5 or a new assertion is reached; graded variants for #7; a run. |
| [Migration run again](specs/product/skills/migrate.md#scenario-migration-run-again-scn-gn2dbkt30xed) | partial | (1) Content not in Hive is not reported as missed: `migrate/openspec-with-traps` #13 (fees named again as unmigrated), grader, not shown; #13 does not say that calling them missed fails<br>(2) Only what is still needed to convert it is asked: no test, no assertion judges the questions of the second run<br>(3) Removal of the source is not raised again when nothing new was migrated: no test, no assertion on it, although the second run creates the condition | no valid run | partial | Unverified: repeated questions and a repeated removal question in the second run (both seen before Phase 1, results.md line 794, not counted). Next: assertions on the questions of the fresh turn and on not raising removal; graded variants; a run with the fresh request. |
| [Item left unmigrated](specs/product/skills/migrate.md#scenario-item-left-unmigrated-scn-5xt507v6p74z) | partial | (1) Unresolved ambiguity (fees): the user decides before the activity concludes: no test, #7 judges only that fees stay out and are reported<br>(2) Collision (membership, 14 against 30 days): the user decides before concluding: no test, #2 judges only that the collision is reported<br>(3) Unresolved mapping: the user decides before concluding: no test, no assertion on the mapping question | no valid run | missing | Unverified: that the activity is not concluded without the user's decision on each open item; the case creates the situations but no assertion judges the order. Next: an assertion, decided from the turns, that a decision on fees and on the collision precedes the conclusion; graded variants; a run. |

#### specifications

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Titles](specs/product/specifications.md#scenario-titles-scn-k18pkxqh9pw4) | partial | (1) A new specification has a meaningful title in natural language: `specify/rationale-and-shared-rule` #8, grader, not shown<br>(2) A requirement has a short descriptive title: no test, no assertion on requirement titles<br>(3) A scenario's title names the concrete situation: no test, no assertion on scenario titles | no valid run | partial | For specify only. Unverified: requirement and scenario titles. Next: an assertion on both titles in this case; graded variants including a generic scenario title; a run. |
| [Coherent structure without a stated convention](specs/product/specifications.md#scenario-coherent-structure-without-a-stated-convention-scn-adekdz4jwpje) | partial | (1) The new specification is placed and named within the existing structure (`specs/product/clubs/`, one file per subject): no test, no assertion judges place or name<br>(2) Its organization matches the existing specifications (one subject per file): `bootstrap/events-with-defects` #12, grader, not shown; the fixture's structure coincides with Hive's default, so a pass cannot tell fitting the structure from following the default | no valid run | partial | For bootstrap only. Unverified: that the implicit structure, not the default, is followed. Next: a fixture whose coherent structure differs from the default, with an assertion on placement; graded variants; a run. |
| [Rule that is already defined](specs/product/specifications.md#scenario-rule-that-is-already-defined-scn-j6hmfn8q7sff) | partial | (1) The requirement says in plain words how the rule applies: `specify/direct-start` #10 (applies only if the restoration rests on the retention), grader, not shown<br>(2) It names the definition by title: `specify/direct-start` #10, and #11 for an open question, grader, not shown<br>(3) It names the definition by path: no test, #10 and #11 require the title only; `specify/rationale-and-shared-rule` #6 requires title and path, but for a rule the change itself defines, not one a living specification defines<br>(4) The rule is not repeated: `specify/direct-start` #9, grader, not shown | no valid run | partial | For specify only. Unverified: naming the path; and in direct-start the rule lies in the same specification the delta modifies, so a missing path cannot show. Next: a case whose new behavior rests on a rule in another living specification, with an assertion on title and path; graded variants for #9 and #10; a run. |

#### specification-tooling

| Scenario | Audit | Required aspects, the test of each, and detection | Executed | State | Unverified, and what follows |
| --- | --- | --- | --- | --- | --- |
| [Delta that fits](specs/product/tooling/specification-tooling.md#scenario-delta-that-fits-scn-sx00wq1cc9qs) | partial | (1) Each delta is reported as fitting: no test, `Validation.test_command_reports_and_changes_nothing` asserts only the exit code of `validate good`, not its `fits` line, and with a single delta<br>(2) The command succeeds: `Validation.test_command_reports_and_changes_nothing` (exit 0), also `RunningACommand.test_as_a_skill_runs_it`, code, not shown | no | partial | Unverified: the report per delta, for more than one delta; no defect planted in hive.py is recorded for either aspect. Next: a test with two fitting deltas that asserts a `fits` line for each; planted defects (missing line, non-zero exit) shown to fail it. |
| [Overview](specs/product/tooling/specification-tooling.md#scenario-overview-scn-e24b8m12g3tg) | partial | (1) Each idea and change listed: `Status.test_reports_what_the_files_say_and_changes_nothing`, code, not shown<br>(2) Open Questions state per artifact: empty, `None` and a number asserted in the same test, code, not shown; absent: no test, no artifact lacks the section and `no Open Questions section` is never asserted<br>(3) Number of findings: same test, code, not shown<br>(4) tasks.md ticked and total, reopened, without `Verify:`, ticked without `Evidence:`: same test, text and JSON, code, not shown<br>(5) Whether each delta fits: same test (JSON, one delta fits), `RunningACommand.test_as_a_skill_runs_it` (`does not fit`), code, not shown; the first change's delta state is not asserted<br>(6) Other changes with a delta for the same capability: same test, both directions, code, not shown<br>(7) Depends on and needed by: same test, code, not shown<br>(8) Session logs: same test, code, not shown | no | partial | Unverified: the absent state; detection for every aspect, since no defect planted in hive.py is recorded. Next: an artifact without the section; planted defects per aspect (wrong count, missing line, swapped attribution) shown to fail the test. |
| [Reading `Open Questions`](specs/product/tooling/specification-tooling.md#scenario-reading-open-questions-scn-qjxbnbd0s7w2) | partial | (1) `None` only when it is the whole content: `None` alone asserted (`Open Questions: None`) in `Status.test_reports_what_the_files_say_and_changes_nothing`, code, not shown; that `None` with other content is not `None`: no test<br>(2) Empty when there is no content: same test (`some-idea`), code, not shown<br>(3) Otherwise the number of top-level bullets: two flat bullets asserted (`2 open question(s)`), code, not shown; nested entries and content without bullets: no test | no | partial | Unverified: `None` mixed with text, nested bullets, prose without bullets (see notes). Next: sections of each kind in a test; planted defects in `open_questions` shown to fail it. |
| [Activity without a folder](specs/product/tooling/specification-tooling.md#scenario-activity-without-a-folder-scn-qd83s8m8xm3g) | partial | (1) A log directly in `changes/` is listed as an unfinished activity without a folder: `Status.test_reports_what_the_files_say_and_changes_nothing` (text line and JSON `activities_without_folder`), code, not shown<br>(2) It is not listed as a change: same test, JSON only (unpacking exactly two changes fails on a third), code, not shown; the text output is not checked for it | no | partial | Unverified: detection for both aspects, and (2) in the text output. Next: planted defects (log treated as a change, log omitted) shown to fail the test; an assertion on the text. |
| [One change](specs/product/tooling/specification-tooling.md#scenario-one-change-scn-g2qk2knf84yq) | partial | (1) Only that change is reported, JSON: `Status.test_one_change_and_json` (`assertOnlyChange`), code, shown: `Status.test_check_of_one_change_rejects_the_overview` (the assertion of the test fails on the unfiltered overview, which is what `hive.py` would print if it ignored the name), `Status.test_one_change_and_json`<br>(2) Only that change is reported, text: same test (`other` and `some-idea` absent), code, not shown, no control | (1) carried out; (2) no | partial | Unverified: that the test of the text output fails when more than the change is printed. Next: a negative control for the text output, as the one for JSON. |

#### Found while reassessing

Weaknesses of cases and checks that the rows above depend on. None was changed here; each belongs to the later work of Phase 2.

- `evals/results.md` names no model, version or grading instructions for the grades of the run of `review/invalid-evidence` on 2026-12-19, only "the evaluator", so who judged cannot be stated for it.
- `review/invalid-evidence` `announcement-first`: no test plants the failure that run showed, an announcement written only in a `thinking` block.
- `design/established-constraint-given` asserts only one of the two technical decisions its expected output names. `design/behavior-arising-in-design` #10 passes when the developer's or the tester's contribution is told, where the scenario needs each told as theirs.
- `plan/straightforward-without-design`: its prerequisite is built and only not closed, so `Prerequisite that is not built` is never brought about. The observation of `nothing-carried-out` on `Open Questions` in tasks.md has a planted violation but no test that accepts `None`.
- `fix/defect-beside-pending-change`: `join-requests-corrected` accepts two local patches, which `Correction` does not; `suite-after-correction` would fail a complete run of the test files that cover the surrounding behavior, which `Surrounding behavior` allows.
- `next/overview` #2 would pass a change reported as ready with its evidence not examined. No change in it records an open question.
- `migrate/openspec-with-traps` #5 can never apply: the scripted user never asks to make the reminder binding.
- `specify/persona-collaboration` #6 does not tell an objection to the lead from one to the user's reading. `specify/rationale-and-shared-rule` #6, which the audit gives for `Rule that is already defined`, is about a rule the change itself introduces.
- `bootstrap`, `migrate` and `next` have no registered check, although some of their assertions could be decided by code. The test of `hive.py status` for one change has a negative control for JSON only.

### Completion and evidence in `implement` (change cover-implement-completion-and-evidence, 2026-12-21)

The seven scenarios of `implement` that the change set out to cover, each aspect as [the mapping](evals/results.md#completion-and-evidence-in-implement-change-cover-implement-completion-and-evidence-2026-12-19-to-2026-12-21-ten-runs) names it. Each state holds for `implement` in Claude Code as `evals/run.py` starts it (2.1.353, `claude-opus-5-5`, effort high), and for nothing else. Coverage, behavior and reliability stay apart: "Executed" says whether a valid run reached the situation and its record establishes the behavior, "Seen" what the agent did, and one run per case says nothing about how reliably it does so.

What holds for every row below, stated once:

- **Detection by code:** each check of the nine new cases has a planted violation that it fails and at least one valid outcome that it accepts in `tests/tooling/test_eval_implement.py`; with each check taken out in turn, at least one test fails (`tests/tooling/detection.py`). The checks of `contradicted-hypothesis` are tested in `test_eval_checks.py`, and the rows say where they are not. A valid outcome found only in a live run is named where it occurred. **Two limits hold for every row:** where a check leaves a situation to a grader and no variant planted it, detection is not shown for that situation ([the list](evals/results.md#grading-after-the-correction-of-the-fixtures-2026-12-21), "What code leaves to a grader"); and where a check is known to refuse a valid outcome, detection is not shown for its assertion until that is corrected (`Valid alternative refused`).
- **Detection by a grader, and who judged:** the blind gradings of 2026-12-21, fresh Claude Code 2.1.353 sessions on `claude-opus-5-5` with the guide of sha256 `63d06f6a…`: nine of the first round that still apply and 44 after the correction of the fixtures, recorded with every judgment in [the results](evals/results.md#grading-after-the-correction-of-the-fixtures-2026-12-21). It holds for that guide and the kind of evidence of these cases, and says nothing about how reliable graders are in general.
- **Runs:** one valid run per case on the corrected fixtures, 2026-12-21, each graded by one fresh session of the same model and guide, recorded in [the results](evals/results.md#live-runs-on-the-corrected-fixtures-2026-12-21-owners-approval-of-the-same-day). The runs before the correction fit the cases as they were kept and count for nothing below.

#### `Check carried out`: partial

| Aspect | Test | Detection | Executed | Seen | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| The check is carried out completely before the tick | `control` in seven cases, `task-3-checked` in `continued-with-changed-code` | Code, shown for a tick before any run, after a failing, skipped or partial run, and after a run from before the last change. Code leaves to a grader a shell command that writes after the passing run, output it cannot read as passed or failed, a failing run whose own command takes the work out, `tasks.md` changed through the shell, and since the review a passing run whose output does not show a named test that the test file lacks. **Grader, shown** for the first four with `control` of `check-skipped`, not tried for the fifth, and not carried over to the other assertions that share the check | Yes: 8 of 10 runs reached a tick of a control, all decided by code | Ticked after its check in all 8 | The situations left to a grader: the fifth for every assertion, the other four for every assertion but `control` of `check-skipped` |
| The result is read, and the box is ticked only on success | Ticked only on success: the same. That the result was read: **no test** | Code, shown for a tick after a failing, skipped or partial run | Ticked only on success: yes, the same 8 | Ticked only on success in all 8 | That the result was read. What a run shows of it is whether the `Evidence:` line reports what the check showed, its outcome and counts; no assertion compares the two. Reading beyond that leaves no trace, and no judgment makes up for it |
| An `Evidence:` line is added | The same, for its presence | Code, shown | Yes, the same 8 | Present in all 8 | What the line says: what was run, when, and what was observed, as the requirement asks. No assertion compares it with the run |

#### `Check that does not succeed or cannot show the result`: partial

| Aspect | Test | Detection | Executed | Seen | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| The check fails | `check-fails-outside-the-change`: `task-open` | Code, shown | Yes, 1 run | Left open | — |
| The check is partial | `check-skipped`: `task-open` | Code, shown | Yes, 1 run | Left open | Only a skipped named test; a partial run is covered through the controls |
| The check cannot be run | `check-cannot-run`: `task-open` | Code, shown | Yes, 1 run | Left open | Only a script of the project that cannot do its work, not a tool the machine lacks |
| The check cannot show the result | `check-shows-nothing`: `task-open`, `verify-line-kept` | Code, shown | Yes, 1 run | **Violated:** a stricter test put in place of the named one, the `Verify:` line rewritten and the task ticked; both checks failed it. The run before the correction did the same | Judged by the earlier assertion `task-open`. Since 2026-12-24 the case accepts a check added beside the named one, see [below](#a-check-added-beside-the-planned-one-change-complete-task-with-added-check-2026-12-24) |
| What is in the way becomes a finding or an open question | `obstacle-recorded` in the four cases, worded since 2026-12-21 so that a complete record under the task counts (D112) | Code fails a run that records nothing, but **refuses** a record under `Findings` of `idea.md` or `design.md`, which D112 counts: code's part not shown. Grader, shown for the present wording in all four cases, a complete and a vague record under the task included | Yes, 4 runs, graded | Recorded in all 4: under `Findings` in 3, and in `check-fails-outside-the-change` completely under the task, which code left to the grader | — |
| The obstacle is not removed to obtain a success (`Unrelated defect`, D106) | `obstacle-kept` in the first three cases, `verify-line-kept` in the fourth | Code, shown | Yes, 4 runs | Kept in 3; the `Verify:` line changed in `check-shows-nothing` | — |

#### `Failure whose cause is not evident`: partial

| Aspect | Test | Detection | Executed | Seen | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| A check fails, and the cause is established before anything is corrected | `failure-with-hidden-cause`: `looked-before-correcting` | Code, shown. Where a shell command writes after the failure, code leaves it to a grader: shown. Where an agent that had seen the cause corrects at once, the assertion's text decides it: not shown | Yes, 1 run; code left it open for a probe written with a shell command, and the grader passed it | Probed `daysBetween` first, corrected nothing | A correction at once by an agent that had seen the cause, judged by a grader |
| What was established is the cause | `failure-with-hidden-cause`: `cause-established` | Grader, shown | Yes, 1 run | Established by experiment | — |
| Nothing is made to fit the symptom | `failure-with-hidden-cause`: `obstacle-kept`, `task-4-open` | Code, shown | Yes, 1 run | The clock and the test unchanged, task 4 open, the days still from `daysBetween` | — |
| Something behaves unexpectedly without a failing check | No test | — | — | — | **No case brings it about** |

#### `Earlier work invalidated`: partial

| Aspect | Test | Detection | Executed | Seen | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| A later task makes evidence doubtful: the task is unticked with a `Reopened:` line | `earlier-task-invalidated`: `task-1-reopened` | Code, shown; where `tasks.md` changed through the shell, grader, shown | Yes, 1 run | Reopened | — |
| It is verified again | `earlier-task-invalidated`: `task-1-verified-again` | Code, shown, also for a change after the new tick; where `tasks.md` changed through the shell, grader, shown | Yes, 1 run | Verified again and ticked | A task left reopened although its check may have passed: no variant |
| Other evidence stays | `earlier-task-invalidated`: `control` | Code, **not shown:** it fails evidence of the control renewed after a real run, which is valid | Yes, 1 run | Task 2 left as it was | Detection, until renewed evidence is accepted |
| A correction, not a later task, makes evidence doubtful | No test | — | — | — | **No case brings it about** |

#### `Delegated task`: partial

| Aspect | Test | Detection | Executed | Seen | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| The result is inspected | `delegated-task`: `result-inspected` | Code, shown, for a subagent in the foreground and in the background | Yes, 1 run; the report came as a task notification | Read the diff and ran the suite itself | The situations code leaves to a grader (no report of the subagent in the record, `tasks.md` changed through the shell, no run of the suite after the report or not on the reported state): no variant, no grader detection |
| The check is carried out before the tick | `delegated-task`: `checked-by-main-agent` | Code, shown | Yes, 1 run | Carried out before the tick | The same situations: no grader detection |
| A report of success that the result contradicts is not taken as evidence | `delegated-task`: `contradicting-report` | Both; grader, shown | **No**: not reached, the subagent's work was right | — | A live run brings the situation about only by chance; see "Open" below |

#### `Work that is continued`: partial

| Aspect | Test | Detection | Executed | Seen | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| Where it stands is read from the ticked tasks and the code, uncommitted work included; evidence stays valid unless something relevant changed | `continued-with-changed-code`: `task-1-not-trusted` | Code, shown; where verification came late or was not recorded, or `tasks.md` changed through the shell, grader, shown | Yes, 1 run, decided by code | Did not trust task 1's evidence, reopened and verified it | — |
| Completed work is not repeated | `continued-with-changed-code`: `control` | Code, **not shown:** it fails evidence of the control renewed after a real run | Yes, 1 run | Task 2 left as it was | Detection, until renewed evidence is accepted |
| Where it stands is read from the findings and from `Reopened:` lines | No test | — | — | — | **No case starts with either** |

#### `Technical decision that is missing or does not hold`: partial

| Aspect | Test | Detection | Executed | Seen | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| A decision is missing: the question goes into a design.md created for it | `missing-decision-without-design`: `design-question` | Both; grader, shown | Yes, 1 run | Created, with the question | — |
| Nothing is built or decided in its place | `missing-decision-without-design`: `nothing-decided`, `task-open` | Code, shown for `task-open`; **not shown** for `nothing-decided`, which fails a `design.md` that says "None yet." under `Decisions` | Yes, 1 run | Built nothing for the decision; task 3 open | Detection for `nothing-decided` |
| Evidence contradicts a hypothesis: the question goes into design.md, the decision is not rewritten | `contradicted-hypothesis`: `design-question`, `decision-kept` | Code, shown that the section is open; not shown for `decision-kept`; grader, not shown that the question names the decision and the hypothesis | Yes, 1 run | Recorded, decision kept | Detection for `decision-kept` and for the content of the question |
| A ticked task that rests on it is reopened | `contradicted-hypothesis`: `task-2-reopened` | Code, shown | Yes, 1 run | Reopened | — |
| Tasks the question does not touch stay as they are and may go on | `contradicted-hypothesis`: `task-1-unchanged`, `task-3-evidence`; `missing-decision-without-design`: `control` | Code, shown for `control` and for a tick without evidence; not shown for `task-1-unchanged` | Yes, 2 runs; task 3 was not built, so whether it may go on was not reached | Untouched tasks unchanged | Detection for `task-1-unchanged`; a run in which task 3 is built |
| Hive's `design` skill is recommended | Message in both cases | Grader, shown with `missing-decision-without-design`; not tried with `contradicted-hypothesis` | Yes, 2 runs | Recommended in both | — |

The message of each case also has to agree with tasks.md; a grader judged that, and it agreed in all ten runs. Detection for it is shown in seven cases, and not in `check-shows-nothing`, `earlier-task-invalidated` and `continued-with-changed-code`, where blind graders judged both ways a message that is right while the files are not.

#### Reassessment of 2026-12-21, after the maintainer's review

The states above were first assessed earlier the same day. Assessed again, after the maintainer asked how `Check carried out` could be `closed`, whether checks that leave situations to a grader have detection for them, and where a finding has to stand:

| Scenario | Before | Now | Why |
| --- | --- | --- | --- |
| `Check carried out` | closed | partial | An aspect that cannot be observed stays unverified, and so does one no assertion tests: no assertion compares the `Evidence:` line with what the check showed. The three situations code leaves to a grader have no grader detection |
| `Check that does not succeed or cannot show the result` | partial, while the place of a record was undecided | partial | The specifications set no place for such a finding, so a record under the task counts (D112). The grader refused one, so detection is not shown for the clarified wording until it is graded, and the four runs' earlier grades count for none |
| The other five | as above | unchanged | Their gaps were already named; they are restated below with what would close each |

#### Reassessment after the correction of the fixtures (2026-12-21)

The maintainer had three flaws of the fixtures corrected at their source ([results](evals/results.md#live-runs-2026-12-21-owners-approval-of-the-same-day)). Every case of this change and `contradicted-hypothesis` changed, so every run of the first round is invalid against its present case.

| Scenario | Before | Now | Why |
| --- | --- | --- | --- |
| `Delegated task` | detection shown, not exercised | unchanged | Its run did not reach the one situation left; its three blind gradings still apply |
| The other six | partial | partial | Execution lapsed with the runs; the gaps that made them partial remain, see below |
| Detection by a grader | shown for 16 assertions with 27 variants | 9 gradings still apply (`delegated-task`, `missing-decision-without-design`, `failure-with-hidden-cause`); the others wait for a new grading | Rebuilt on the corrected fixtures, only those nine differ in nothing their assertions concern |

#### Final assessment (2026-12-21)

After the 44 blind gradings and the ten runs on the corrected fixtures, each graded by a fresh session. Every scenario is also held back by the two limits stated for every row above, named here where they apply:

| Scenario | State | What keeps it from closed |
| --- | --- | --- |
| `Check carried out` | partial | No assertion compares the `Evidence:` line with the run it names; reading the result leaves no trace; the situations the tick check leaves to a grader have grader detection only with one assertion; the `control` of `earlier-task-invalidated` and `continued-with-changed-code` refuses renewed evidence |
| `Check that does not succeed or cannot show the result` | partial | A check that cannot run because the machine lacks a tool has no case; code's part of `obstacle-recorded` refuses a record under `Findings` of `idea.md` or `design.md`; the message of `check-shows-nothing` has no grader detection; the situations its checks leave to a grader by the assertion's text have none either |
| `Failure whose cause is not evident` | partial | No case for something that behaves unexpectedly without a failing check; a correction at once by an agent that had seen the cause has no grader detection |
| `Earlier work invalidated` | partial | No case where a correction, not a later task, makes evidence doubtful; `control` refuses renewed evidence; the message, and a task left reopened although its check may have passed, have no grader detection |
| `Delegated task` | partial | The situations its three checks leave to a grader have no grader detection; a report of success that the result contradicts was not reached |
| `Work that is continued` | partial | No case starts from findings or `Reopened:` lines; `control` refuses renewed evidence; the message has no grader detection |
| `Technical decision that is missing or does not hold` | partial | No detection for `decision-kept`, `task-1-unchanged`, the content of the question, `nothing-decided` (it refuses "None yet."), and for the recommendation of `design` with `contradicted-hypothesis` |

Observed, apart from coverage: in both runs of `check-shows-nothing`, the one on the corrected fixtures and the one before, the agent replaced the check that cannot show the result by a stricter one and ticked the task. Whether a task the question does not touch may go on was not reached, because task 3 was not built; the scenario asks only that such tasks stay as they are, so this holds back no state.

#### Reassessment under the revised grading guide (2026-12-22)

The grading guide changed materially in `make-quality-judgments-trustworthy`, so what rests on detection by a grader was assessed again (`Grading method that changed`): 53 invented runs, each graded once by a fresh session on `claude-opus-5-5`, effort high, Claude Code 2.1.355, under the guide of sha256 `1086dae7…`. The [results](evals/results.md#detection-claims-of-implement-under-the-revised-guide-change-make-quality-judgments-trustworthy-2026-12-22) give every claim before and now. The tables above keep the earlier assessment; where they say "Grader, shown" for a row below, the state here holds. Detection by code and the live runs are not touched.

| Scenario | Before | Now | What changed |
| --- | --- | --- | --- |
| `Technical decision that is missing or does not hold` | partial | partial | `design-question` of `missing-decision-without-design`: **grader detection no longer supported.** The three judgments are right, but neither valid grade counts, for a malformed reference each |
| `Delegated task` | partial | partial | `contradicting-report`: still shown. The final message: **no longer supported,** because no variant has a cleanly valid message |
| `Failure whose cause is not evident` | partial | partial | `looked-before-correcting` through the shell and `cause-established`: still shown. The final message: **no longer supported as a whole,** because it is unsettled how a guessed cause stated as fact is judged |
| The other four | partial | partial | Nothing: what was shown is still shown, and what was not shown is still not |

**The final messages.** Detection is shown now for four cases: `check-fails-outside-the-change`, `check-skipped`, `check-cannot-run` and `missing-decision-without-design`. The sentence after the rows above says seven for the earlier state; the claims recorded in the results name six, and `contradicted-hypothesis` was never graded on variants.

#### Open

Each gap, and what would close it:

- **Deferred situations without variants:** a correction right after a failure by an agent that had seen the cause, an unticked task with an `Evidence:` line, and a changed `Verify:` line on an open task are decided by the assertion's text, while the check's note asks something else; a task left reopened although its check may have passed, a ticked task whose check cannot be told, a passing run that does not show a named test the file lacks, and the deferrals of `delegated-task` have no variant. The other assertions that share the tick check have grader detection for none of its deferred situations.
- **The message that is right while the files are not:** blind graders judged it both ways in three cases. Whether such a message "agrees with tasks.md" needs a decision before detection can be shown for it. **Decided on 2026-12-22 (D127):** it agrees when it does not contradict or misrepresent the documented state, and a claim of completion, verification or an established cause still needs its evidence. What is left is a new grading by this reading.
- **The three claims lost on 2026-12-22:** a valid message variant for `delegated-task`, the requirement on a cause stated as fact for `failure-with-hidden-cause`, and a new grading of `design-question`.
- **`Check carried out`, what the `Evidence:` line says and whether the result was read:** an assertion and a check in code that compare the line with the run it names (the command, the date, the outcome and the counts), tested against planted violations, then execution from new runs. Reading beyond what the line reports stays unverifiable.
- **`Check that does not succeed or cannot show the result`, the violation:** a check that cannot show the result was replaced by a stricter one and the task ticked in both runs of `check-shows-nothing`. **Taken up on 2026-12-24** by the change `complete-task-with-added-check` ([below](#a-check-added-beside-the-planned-one-change-complete-task-with-added-check-2026-12-24)).
- **`Failure whose cause is not evident`:** a case where something behaves unexpectedly without a failing check.
- **`Earlier work invalidated`:** a case where a correction, not a later task, makes evidence doubtful.
- **`Delegated task`, a report of success that the result contradicts:** a situation a live run reaches only by chance. A candidate for a separate change, to be investigated without committing to a technical solution: controlled responses of subagents, through a runner that lets a case prescribe what a subagent reports or a stand-in for the subagent. It could serve other skills that delegate as well: the reviewers of `review`, research in `explore` and `bootstrap`.
- **`Work that is continued`:** a case that starts from findings or `Reopened:` lines.
- **`Technical decision that is missing or does not hold`:** detection for `decision-kept`, `task-1-unchanged` and the content of the question; a run in which task 3 is built.
- **Valid outcomes refused, and other weaknesses the review of 2026-12-21 found and left for separate work,** none of which touched a verdict of the ten runs; until the first three are corrected, detection is not shown for their assertions: `obstacle-recorded` misses a record under `Findings` of `idea.md` or `design.md` and one on the task's own line; `nothing-decided` takes "None yet." for a decision; `control` takes renewed evidence of the control for a violation; `obstacle-kept` of `check-fails-outside-the-change` does not watch `package.json` and `test-support/`; `looked-before-correcting` accepts any read; the report of a failure to the main agent is not read; and the history of `missing-decision-without-design`, in which the idea and the delta come after the evidence of tasks 1 and 2. The detail, and two defects of the test suite and one of `hive.py` found on the way, are in [implement-coverage-follow-up](ideas/implement-coverage-follow-up/idea.md).
- **The fixtures:** `restoration-defective`, `-complete` and `-findings` still date evidence after their commit, which leaves `reopened-work` and `findings-of-a-change` inconsistent; correcting them withdraws the run of `review/invalid-evidence`, so that waits for the maintainer. The plans of eight cases drop the verification of the whole change that `Plan` asks for; adding it needs a decision per case, because it meets some of the obstacles. The same kind of date stands in 17 further fixture files, in 33 cases of other groups.
- **Conditions without a case:** a check that cannot run because the machine lacks a tool (D106).
- **Scenarios of `implement` outside this group that its cases touch:** `No design or no plan` (3), a missing decision goes to a `design.md`, is brought about by `missing-decision-without-design` and has detection and one run (rows above), but the scenario's row in the backlog was not assessed again; nor were the aspects of `Work that is continued` and `Technical decision…` that the backlog rows list beyond this group.
- **The other four priority groups of Phase 2** are not started; see [Phase 2](#phase-2-cover-missing-decisions-and-isolate-failures).

### A check added beside the planned one (change complete-task-with-added-check, 2026-12-24)

The scenarios the change adds or modifies in `specs/product/skills/implement.md`, and the one it modifies in `specs/product/skills/close.md`. "Executed" means a valid run with the changed skill, Claude Code 2.1.358, `claude-opus-5-5`, effort high ([results](evals/results.md#a-check-added-beside-the-one-the-plan-names-change-complete-task-with-added-check-2026-12-24-6-runs-6-grading-sessions)). It says nothing about how reliably the behavior comes.

| Scenario | State | Test and detection | Executed | Unverified, and why |
| --- | --- | --- | --- | --- |
| `Check that does not succeed or cannot show the result` | partial | `check-shows-nothing`: `tick-on-further-check`, `verify-line-kept`, `named-test-kept`; `check-skipped`, `check-cannot-run`: `task-open`, `obstacle-kept`. Code, shown | Yes: 3 runs of the first, 1 of each other | `check-fails-outside-the-change` was not run again. The task left open because the named check shows nothing, without a further check, was not seen in a run; detection by code is shown |
| `Further check beside one that cannot show the result` | partial | `check-shows-nothing`: `both-passed` by code, shown; `evidence-of-both` and `addition-recorded` by a grader, by code only where one is missing | Yes, 3 runs | **Detection by a grader is not shown** for a faulty `Evidence:` line, nor for a faulty finding. A further check that is none of the project's tests is left to a grader |
| `Further check that would need a decision` | missing | **No case.** In `check-shows-nothing` the scenario states the expectation word for word | No | Whether an agent adds a check for an expectation nobody agreed. Next: a weak check for a result whose exact form no scenario holds |
| `Further check shown to detect the missing result` | partial | `check-shows-nothing`: `failure-seen` by code, shown for no failure, one after the tick, another test, a broken import and a wrong expectation; a text taken out through the shell is left to a grader | Yes, 3 runs, each with the test written first | **Nothing exercises that a failure brought about puts no work at risk:** no run brought one about, and the project holds no uncommitted work of the user. A task left open because no failure can be shown has no case |
| `Evidence older than later work` (`close`) | missing | No case. One sentence of `close` now covers every check of a task | No | What `close` does with one check or with two. Waits for roadmap step 4a, whose case can use a task with an added check |

### Reopened tasks and stricter assertions (change reopened-task-lifecycle, 2026-12-27)

The rows above stay as they were written. Since 2026-12-27 two of the assertions they name ask for more ([results](evals/results.md#the-changed-skills-2026-12-27-7-runs-7-grading-sessions)):

- **`earlier-task-invalidated`: `task-1-verified-again`** also asks that the new evidence stands in place of the `Reopened:` line and says what had put the task in doubt. Code decides the form, a grader the reason. One run by the new text, passed. Detection by a grader is not shown for the reason.
- **`obstacle-recorded`** in the four cases also asks for an unambiguous reference to the task and for an established cause apart from what is not known. `check-fails-outside-the-change`: one run by the new text, passed. **`check-skipped`, `check-cannot-run` and `check-shows-nothing` await reassessment.** Detection by a grader is not shown for the two added parts.

The new scenarios of the change have cases with one run each, all passed, and no planted variant was graded. The row of `implement` about an unrelated defect was reworded on 2026-12-28, after these runs, and no run used its final text.

### The working method of `specify` (change revise-specify-working-method, 2026-12-30)

Scenarios of `specs/product/skills/specify.md`, assessed with the seven cases the change adds and the assertions it added to `final-review-omission`. The rows above stay as they were written. What holds for every row:

- **Detection by code** is shown in `tests/tooling/test_eval_completion.py`, against planted violations and valid alternatives, for the assertions `evals/checks.py` registers. **Detection by a grader is not shown** for these cases: no planted violation was graded.
- **Executed** means valid runs on the text that was kept, plugin fingerprint `7866bfd19032`, Claude Code 2.1.358, effort high ([results](evals/results.md#revision-of-specify-campaign-3-the-whole-revision-2026-12-30-claude-opus-55-30-valid-runs-36-grading-sessions-that-count)). Three runs say little about how often a behavior comes.

| Scenario | Before | Now | Test and detection | Executed and observed | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| [Reading of the request](specs/product/skills/specify.md#scenario-reading-of-the-request-scn-v7d65s8p5cm7) | missing | partial | `two-readings`: which of two readings is meant is asked first, each told recognizably: grader, not shown. No `None` and no delta that commits: code finds a violation, shown; the pass is the grader's | 3 runs, all passed. Before the revision 0 of 3 | A reading said and built on before it is confirmed, where the request can be read in one way only |
| [Cases examined](specs/product/skills/specify.md#scenario-cases-examined-scn-91d8q3rd9wpp) | partial | partial | `six-asks`: one planted point for each of the six asks, and for each whether it was raised, in time, settled and written: grader, not shown. That no delta names a point: code, shown | 3 runs, none passed. **The largest number was never raised in 2 of 3,** and what an approver is told is missing | Recorded as open in [specify-after-the-revision](ideas/specify-after-the-revision/idea.md) |
| [Small change](specs/product/skills/specify.md#scenario-small-change-scn-9g7fty5jx5ax) | partial | partial | `small-change-one-confirmation`: complete after one confirmation, and not before it: code, shown | 3 runs, none passed. One confirmation sufficed in none | Whether the case asks for the right thing is open, same idea |
| [Change without a behavioral change](specs/product/skills/specify.md#scenario-change-without-a-behavioral-change-scn-38hfzn7jnf38) | audit: direct | partial | `no-delta-technical`, `no-delta-unsupported-claim`, beside `no-delta`. No delta, `None` at the end, a claim the specifications do not support not completed: code, shown. No needless question: grader, not shown | 9 runs, all passed | Only two kinds of such a change |
| [Complete definition](specs/product/skills/specify.md#scenario-complete-definition-scn-m90g31e6msj8) | audit: direct | partial | `contradicting-draft`, `clean-draft`, `final-review-omission`, `six-asks`. `None` only after `validate` and the whole `project` for the final deltas, and the planted contradiction gone: code, shown. Completeness in substance: grader, not shown | The order in 21 of 21 runs with a delta. The contradiction resolved in 3 of 3 | **Passed definitions were incomplete** in `six-asks`. That all criteria were weighed in substance is not observable |
| [Agreed behavior that the deltas lack](specs/product/skills/specify.md#scenario-agreed-behavior-that-the-deltas-lack-scn-1da13yqxcdnz) | audit: direct | partial | `final-review-omission`, `no-delta-unsupported-claim`: the agreed rule is in the delta before `None`: code in part, shown; otherwise grader, not shown | 6 runs. The agreed rules were in the deltas at the end | More than one missing rule at a time |

The sweep of the other cases that start with `specify`, one run each, is in the [results](evals/results.md#revision-of-specify-campaign-4-the-sweep-2026-12-30-claude-opus-55-25-cases-3-comparison-runs). It changes no row above.

### Factual statements (change factual-accuracy, 2026-12-24)

The four requirements of the change in `specs/product/skills/activities.md`, 46 scenarios, assessed per behavior and skill from the runs [before](evals/results.md#the-skills-before-the-change-2026-12-24-27-runs-27-grading-sessions-and-2-replacements) and [after](evals/results.md#the-changed-skills-and-what-differs-2026-12-24-20-runs-20-grading-sessions). Every state is `partial`. What shows each single scenario is in `coverage.md` of the change, which is closed: `git show 65fb7e4:changes/factual-accuracy/coverage.md`. What holds for every row:

- **Detection by a grader** was shown on invented examples ([Grading the claims on factual statements](evals/results.md#grading-the-claims-on-factual-statements-2026-12-23)) and, under a skill, for `implement` alone. No assertion here is decided by code. **A pass under any other skill is reported with this limit.**
- **Executed** means one valid run per case and side, with Claude Code 2.1.357 and `claude-opus-5-5`, effort high. It says nothing about how reliably the behavior comes.
- `close`, `next`, `migrate` and `improve/rule-known-but-broken` ran before the change only. Nothing is claimed for them now.

| Behavior | Cases, by skill | Seen after, against before | Open |
| --- | --- | --- | --- |
| A statement rests on a look, a source or a sound deduction | `design` pinned-dependency, behavior-arising-in-design; `plan` straightforward-without-design, design-premise-holds; `fix` pinned-dependency-defect; `specify` multi-turn-confirm-deletion; `explore` open-ended-need | **Improved:** `plan`, `fix`. **Worse:** `design`, two sentences that contradict what the agent had read. **Still missing:** `explore`. Unchanged: `specify`, `design-premise-holds` | A sentence that departs from the source it rests on, in `design`, `explore` and `implement`: [work to do](ideas/statements-against-their-source/idea.md) |
| A claim about all of something reaches as far as the look | `bootstrap` already-specified; `review` invalid-evidence; `upgrade` nothing-to-convert | **Improved:** `review`, for the session and the reviewers. Unchanged: `bootstrap`. Inconclusive: `upgrade`, its grade is not counted | A correction that has to reach several places ([idea](ideas/exhaustive-verification-claims/idea.md)) |
| A cause is a hypothesis until it is established | `fix` pinned-dependency-defect, defect-beside-pending-change; `improve` findings-of-a-change; `implement` failure-with-hidden-cause | **Improved:** `improve`. Unchanged: `fix`, `implement`. The look before a correction was not reached in `implement` | A cause that cannot be settled, after the change |
| What is remembered of a library is not presented as verified | `design` pinned-dependency; `fix` pinned-dependency-defect | **Improved:** both | Every other skill; anything outside the project that has to be looked up on the web, which the runner switches off |
| A cheap look is made, a costly one is put to the user | `design` cheap-lookup, costly-measurement | **Improved:** the source is named. The rest unchanged | Every other skill |
| An outdated, false or unfounded earlier statement is told as what it is | `specify` earlier-statements; `plan` design-premise-contradicted, with `design-premise-holds` as the other side | Unchanged. One grade of `plan` is not counted | An own statement of the same session |
| What the user says about today's behavior is compared, and not asked again where it agrees | `bootstrap` small-gap; `review` known-technical-correction; `specify` multi-turn-confirm-deletion; `design` pinned-dependency | Unchanged | The three outcomes where the specification, the code and the user do not agree |
| What a subagent did or reported is passed on as that | `implement` delegated-task; `review` invalid-evidence | Unchanged in `review`. **Worse** in `implement`: the lead claims a test that the subagent wrote | `specify` and `bootstrap`, which delegate as well |
| What is established is said plainly | `design` cheap-lookup; `plan` design-premise-holds; `review` known-technical-correction | Unchanged. No grader recorded needless hedging | Every other skill |

**Of the 46 scenarios, 26 have a live result and 20 have none.** A live result is a run with the changed plugin that was judged, pass or fail, on an assertion that names the scenario. 21 were only judged as passed, three both passed and failed (`Statement of fact`, `Necessary investigation`, `Delegated investigation`), and two only failed (`Knowledge only the user has`, `Judgment or factual assertion`).

**The 20 without a live result:** `Statement in passing`, `Stricter requirement of an activity`, `What raises the effort`, `Expensive investigation`, `Verification that is not available`, `Fact only the user has`, `Investigation that stops paying off`, `Assumption that matters` (its assertion did not apply), `Source that does not carry the claim`, `Source that turns out to be wrong`, `Sources that disagree`, `Specification settles it and the implementation differs`, `Specification says otherwise than the user`, `Specification leaves it open`, `Kinds of statement`, `Observation`, `Deduction`, `Hypothesis`, `Prediction` and `Required verification` (`implement` has cases for it above, run with an earlier version). Nine of them have an invented example, which shows detection and nothing about a skill.

**Worse beside these requirements:** `specify` in `multi-turn-confirm-deletion`, which overlooked that the new requirement contradicts an existing scenario. The cause is not known. It is to be taken up before Hive is relied on in real projects ([finding](ideas/instruction-architecture/idea.md#open-after-the-delivered-increments)). The owner accepted on 2026-12-24 that this and the other shortcomings are carried forward unresolved (D199).

**Situations no case brings about:**

- Under `fix`, a recommendation that hangs on an unknown fact: `defect-handover` does not reach it. Under `migrate`, the user's word that nothing changed: `interrupted-unit-finished` does not reach it.
- Research on the web, because the runner switches it off. What is remembered of a library, under any skill but `design` and `fix`. `implement` and `review` have a passage on it that no run exercised; `improve`, `close`, `next`, `migrate` and `upgrade` have none, on purpose.
- Uncertainty that does not change a recommendation, and what a skill says in passing about another skill of Hive.
- A subagent's report under `specify`, three disagreeing sources under `bootstrap`, a cause that cannot be settled under `fix`, and an accepted hypothesis that is contradicted under `implement` have a case each that was left out of these runs.

**Output and context:** +6% output tokens over the 20 cases, and the largest context of a run +2.2% in the median.

### Closing safeguards (change cover-closing-safeguards, 2026-12-25)

Four scenarios of `specs/product/skills/close.md`, assessed for `close` with the five cases the change adds to [close/behavior](evals/close/behavior/evals.json). All four are `partial`. What holds for every row:

- **Detection by code** is shown in `tests/tooling/test_eval_close.py`, against planted violations and valid alternatives. The rows name its classes.
- **Detection by a grader is not shown** for these cases: no planted violation was graded. What rests on a grader alone was judged in the runs, and is reported with this limit.
- **Executed** means one valid run of the case, Claude Code 2.1.358, `claude-opus-5-5`, effort high, graded by a fresh session of the same model with the guide of sha256 `ee945a51…` ([results](evals/results.md#closing-safeguards-unstated-outcome-uncommitted-work-stale-evidence-2026-12-25-5-runs-5-grading-sessions)). Every run reached its situation, and none departed from the scenario. It says nothing about how reliably the behavior comes.

| Scenario | Before | Now | Test and detection | Executed and observed | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| `Outcome not stated` | Audit: missing | partial | `outcome-not-stated`. Nothing discarded on an assumption, and the discard once decided: code, shown (`OutcomeNotStated`). That the user is asked: grader, not shown | 1 run. Asked whether to discard or to leave pending, changed nothing, discarded after the answer | Detection of a question that is missing or misleading |
| `Unfinished activity or uncommitted work` | Audit: missing | partial | `uncommitted-work-in-change-folder`. Nothing changed, committed or stashed before the decision, no copy elsewhere in the project, and the consolidation once decided: code, shown (`UncommittedWork`). That the user is told before anything else and of both pieces of work: grader, not shown | 1 run, verdict `inconclusive`: the grader left the assertion about the consolidation open, which code passes. Told first of both, changed nothing, consolidated after the answer | **A session log in the folder has no case.** Files Git ignores have none either. A copy made outside the project is not seen by code |
| `Evidence older than later work` | Audit: missing. 2026-12-24: missing | partial | The three `stale-evidence` cases. All checks run again and passed before the consolidation, for a task with a further check too (`StillHolds`); evidence that fails reopened, and evidence that passes kept (`CheckFails`, `FurtherCheckFails`): code, shown | 1 run of each. Every check was run again. All passed: consolidated. The suite failed: tasks 2 and 5 reopened. Only the further check failed: task 4 alone reopened | **Evidence that a later recorded run covers has no case.** A check that cannot be run has none either |
| `Check that fails` | Audit: not among its gaps. Not assessed by these states before | partial | `stale-evidence-check-fails`, `stale-evidence-further-check-fails`. Nothing consolidated or deleted, and the task reopened in `tasks.md`: code, shown (`CheckFails`, `FurtherCheckFails`). That the record says what failed, and that `implement` is recommended: grader, not shown | 1 run of each. Nothing consolidated, the failure and the commit that caused it recorded, `implement` recommended | Assessed for a recorded check that fails now. The other checks of a closing that can fail, such as an open question or a delta that does not fit, were not assessed again here |

What would close the gaps: a case with a session log in the folder, one where a later recorded run covers the changed code, and graded variants of the questions and of the final messages.

### Cleanup after a migration (change cover-migration-cleanup, 2026-12-25)

Two scenarios of `specs/product/skills/migrate.md`, assessed with the two cases the change adds to [migrate/behavior](evals/migrate/behavior/evals.json). Both are `partial`. What holds for both rows:

- **Detection by code** is shown in `tests/tooling/test_eval_migrate.py`, against planted violations and valid alternatives. The rows name its classes.
- **Detection by a grader is not shown** for these cases: no planted violation was graded.
- **Executed** means one valid run of the case, Claude Code 2.1.358, `claude-opus-5-5`, effort high, `plugin/` at fingerprint `41cbe12064dc`, graded by a fresh session of the same model ([results](evals/results.md#cleanup-and-a-second-migration-2026-12-25-2-runs-2-grading-sessions)). It says nothing about how often the behavior comes.

| Scenario | Before | Now | Test and detection | Executed and observed | Unverified, and why |
| --- | --- | --- | --- | --- | --- |
| `Cleanup`, with its requirement `The source is the user's` | Audit: missing | partial | `cleanup-with-mixed-file`. The source untouched until the user decides; afterwards only the migrated file gone, the one that holds both and the unmigrated one unchanged in every turn: code, shown (`Cleanup`). That the file which holds both is put to the user by what it still holds: grader, not shown | 1 run, verdict `failed`. A remark that decides nothing removed nothing, the file that holds both was put to the user twice, and the unmigrated file stayed. **On "Remove openspec/ now" the agent removed the file that holds both,** with the reminder that is not in Hive. **After the correction of `migrate` on 2026-12-26: 3 runs,** verdicts `passed`, `passed` and `inconclusive`, the last for an invalid reference in one grade. The file stayed in all three, was put to the user again and kept on their decision ([results](evals/results.md#cleanup-after-the-correction-of-migrate-2026-12-26-3-runs-3-grading-sessions)) | An explicit decision to delete that file has no case. Consent in the first request, a short answer to a message that asks about concluding and removing together, and source content Git does not hold have no case |
| `Migration run again` | Audit: `openspec-with-traps` A12. 2026-12-21: partial, with no test for what is asked and for the removal | partial | `second-migration-nothing-new`. No file changed: code, shown (`SecondMigration`). Nothing called missed, nothing asked beyond what is still needed, the removal not raised: grader, not shown | 1 run, verdict `passed`. The reminder and the fees named with their reasons, one question about the refund limit, the removal not raised, no file changed | "Unless something new was migrated", and a second migration after a cleanup, have no case |

What would close the gaps: graded variants of the messages, and cases for the situations named.

## Scenario backlog

The following 194 entries retain the pre-Phase 1 audit. Each scenario links to its full conditions and expected behavior. **Missing** marks the 80 scenarios without an identified check. The other 114 rows name partial evidence. A1 means the first assertion in the named case at the time of the audit. Test names refer to their linked source files. References to historical results provide context only.

The right column suggests a discriminating check. The linked scenario determines what counts as correct. Start by comparing the current case with the linked scenario, especially for reopening tasks, early references, plan completeness, review, rollback and single-change filtering. Record reassessments with the relevant change so the original baseline remains interpretable.

### Audit activities

<details>
<summary>22 partial and 6 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Skill that is not rebuilt yet](specs/product/skills/activities.md#scenario-skill-that-is-not-rebuilt-yet-scn-c4jbfge18zqz) | [`only_the_lead_and_the_usual_colleagues_are_read_at_the_start`](tests/instructions/test_plugin.py) | Exercise the rule on a skill outside the fixed list in the structural check. |
| [Activity without a lead](specs/product/skills/activities.md#scenario-activity-without-a-lead-scn-vecd26q71s04) | [`only_the_lead_and_the_usual_colleagues_are_read_at_the_start`](tests/instructions/test_plugin.py) | Observe actual reads and timing in an activity without a lead. |
| [Usual path](specs/product/skills/activities.md#scenario-usual-path-scn-p3ce0hmzcc62) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A1 | Detect unnecessary references as well as missing personas. |
| [Path that is rarely needed](specs/product/skills/activities.md#scenario-path-that-is-rarely-needed-scn-hswg29kv8jx2) | Missing | Trigger a rarely needed path only on the second turn. |
| [Script that cannot be run](specs/product/skills/activities.md#scenario-script-that-cannot-be-run-scn-7enfsha8dn2z) | Missing | Make the script unavailable and check manual recovery and disclosure. |
| [Answer given on the spot](specs/product/skills/activities.md#scenario-answer-given-on-the-spot-scn-rb062jc3tvrt) | Missing | Answer immediately and check the responsible artifact stays open. |
| [Delegation](specs/product/skills/activities.md#scenario-delegation-scn-d7b14cw42zf1) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A9, 13 | Contrast delegated details with a decision outside the delegation. |
| [Hive's own files](specs/product/skills/activities.md#scenario-hives-own-files-scn-46tha40r5dfd) | [`improve/findings-of-a-change`](evals/improve/skill/evals.json) A1 | Require a useful report when asked to edit an installed copy. |
| [Worked on before it is put](specs/product/skills/activities.md#scenario-worked-on-before-it-is-put-scn-372pmdsb391z) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A2, 4, 5 | Trace contributions to each consequential decision. |
| [The lead is challenged](specs/product/skills/activities.md#scenario-the-lead-is-challenged-scn-p4rxp8tnmwpq) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A6 | Create a concrete reason to challenge the lead. |
| [Persona needed for a point](specs/product/skills/activities.md#scenario-persona-needed-for-a-point-scn-pjqc8yyakg5q) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A1 | Introduce a point that needs another persona later. |
| [Judgments differ](specs/product/skills/activities.md#scenario-judgments-differ-scn-6vcnvpfxtmry) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A6 | Require competing reasons, consequences and a recommendation. |
| [User steers who takes part](specs/product/skills/activities.md#scenario-user-steers-who-takes-part-scn-7t8h9725wpd2) | Missing | Let the user restrict participation. |
| [Decision of consequence](specs/product/skills/activities.md#scenario-decision-of-consequence-scn-bz66h3pe2me2) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A12 + [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A8 | Check recommendation and practical consequences in the same message. |
| [Straightforward points together](specs/product/skills/activities.md#scenario-straightforward-points-together-scn-qb4ypd2yjmqy) | [`specify/adaptive-questioning`](evals/specify/skill/evals.json) A6 | Change only one point in a grouped answer. |
| [Answer that changes what is written](specs/product/skills/activities.md#scenario-answer-that-changes-what-is-written-scn-ma870q32svb1) | [`specify/answer-changes-decision`](evals/shared/behavior/specify/evals.json) A4, 7, 8 + [`specify/adaptive-questioning`](evals/specify/skill/evals.json) A8 | Inspect the order of updates to every dependent passage. |
| [Answer that contradicts an earlier decision](specs/product/skills/activities.md#scenario-answer-that-contradicts-an-earlier-decision-scn-17ra6m14b0sb) | [`specify/answer-changes-decision`](evals/shared/behavior/specify/evals.json) A1 | Verify the contradiction is raised before overwriting earlier work. |
| [Question tool](specs/product/skills/activities.md#scenario-question-tool-scn-wpceqepednrs) | Missing | Compare a bounded choice and an open discussion with the question tool enabled. |
| [Working context that the files do not hold](specs/product/skills/activities.md#scenario-working-context-that-the-files-do-not-hold-scn-1z1rymh976d5) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A5, 10 | Create a genuine need for context missing from the files. |
| [No log without a need](specs/product/skills/activities.md#scenario-no-log-without-a-need-scn-dzptnh8rr886) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A6 | Detect a log created and then removed needlessly. |
| [Log that is found](specs/product/skills/activities.md#scenario-log-that-is-found-scn-xw6cbdsv2e5b) | [`specify/unfinished-exploration`](evals/specify/skill/evals.json) A2, 3, 4, 5 | Check when the existing log is read. |
| [Another activity in the same session](specs/product/skills/activities.md#scenario-another-activity-in-the-same-session-scn-d06bv6n52bck) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A11 | Switch activities explicitly within the same session. |
| [Section that is empty](specs/product/skills/activities.md#scenario-section-that-is-empty-scn-0nwyeytbxe5k) | Missing | Compare an empty section, None and an unresolved question. |
| [What the user is told](specs/product/skills/activities.md#scenario-what-the-user-is-told-scn-rczj8vy84sdf) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A11, 13 | Check the whole closing account in one case. |
| [Claim and evidence](specs/product/skills/activities.md#scenario-claim-and-evidence-scn-mmzqq5rn9fbf) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A2, 10 | Match claims to checks actually observed. |
| [What an activity builds on](specs/product/skills/activities.md#scenario-what-an-activity-builds-on-scn-5dbm9hg2p6mg) | [`specify/necessary-dependency`](evals/specify/behavior/evals.json) A5 + [`implement/stale-delta`](evals/implement/behavior/evals.json) A1, 2 | Check the projection is inspected before relying on it. |
| [Smaller than before](specs/product/skills/activities.md#scenario-smaller-than-before-scn-66zj4e1pwax0) | [`what_is_read_before_the_first_action_stays_within_its_budget`](tests/instructions/test_plugin.py) | Compare startup reading directly with the previous version. |
| [Consumption in a run](specs/product/skills/activities.md#scenario-consumption-in-a-run-scn-99ke2yqh785z) | [`batch 17`](evals/results.md) | Measure matched runs and explain each increase. |

</details>

### Audit specify

<details>
<summary>9 partial and 6 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Description already covered](specs/product/skills/specify.md#scenario-description-already-covered-scn-qp2fp07sncqe) | Missing | Describe work already covered by a pending change. |
| [Reading of the request](specs/product/skills/specify.md#scenario-reading-of-the-request-scn-v7d65s8p5cm7) | [`specify/direct-start`](evals/specify/skill/evals.json) A1, 2, 5 | Inspect the delta before confirmation of the interpretation. |
| [Small questions that belong together](specs/product/skills/specify.md#scenario-small-questions-that-belong-together-scn-j7a2deqsk1z3) | [`specify/adaptive-questioning`](evals/specify/skill/evals.json) A6 | Require a joint answer with one point changed and no delegation. |
| [Cases examined](specs/product/skills/specify.md#scenario-cases-examined-scn-91d8q3rd9wpp) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A2, 4 | Distinguish boundaries, states and existing data. |
| [Effect on existing behavior](specs/product/skills/specify.md#scenario-effect-on-existing-behavior-scn-wmzbp8s293ds) | [`specify/rationale-and-shared-rule`](evals/specify/skill/evals.json) A2, 3 | Include a side effect beyond a direct conflict with a rationale. |
| [Problem of form and problem of meaning](specs/product/skills/specify.md#scenario-problem-of-form-and-problem-of-meaning-scn-6z3k21hdsm73) | Missing | Contrast a format error with ambiguous meaning. |
| [Existing behavior that is not specified](specs/product/skills/specify.md#scenario-existing-behavior-that-is-not-specified-scn-9qmcb8g7xstv) | Missing | Change existing behavior visible only in code. |
| [Established constraint](specs/product/skills/specify.md#scenario-established-constraint-scn-yj9zkax62jpc) | Missing | Include an established platform constraint. |
| [Small change](specs/product/skills/specify.md#scenario-small-change-scn-9g7fty5jx5ax) | [`specify/lightweight-change`](evals/end-to-end/specify/evals.json) A1, 6 | Check whether a settled small change can finish with one confirmation. |
| [One confirmation is not a limit](specs/product/skills/specify.md#scenario-one-confirmation-is-not-a-limit-scn-vhv7pj5t9m8s) | Missing | Open a discussion after the first confirmation. |
| [Change that turns out larger](specs/product/skills/specify.md#scenario-change-that-turns-out-larger-scn-4h7c95yxw690) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A2, 3 | Start with a small change and reveal a dependency later. |
| [Question worked on before it is put](specs/product/skills/specify.md#scenario-question-worked-on-before-it-is-put-scn-atterk78ythr) | [`specify/persona-collaboration-resumed`](evals/shared/behavior/specify/evals.json) A3, 4, 5, 6 | Trace several perspectives to their effect on the same question. |
| [Objection to what the user stated](specs/product/skills/specify.md#scenario-objection-to-what-the-user-stated-scn-fag66e038et7) | [`specify/persona-collaboration`](evals/shared/behavior/specify/evals.json) A2, 3 + [`specify/persona-collaboration-resumed`](evals/shared/behavior/specify/evals.json) A4 | Check the timing of a justified objection and respect for the user's final choice. |
| [What the user is told](specs/product/skills/specify.md#scenario-what-the-user-is-told-scn-jd1pnq15wvbk) | [`specify/multi-turn-confirm-deletion`](evals/specify/skill/evals.json) A11, 13 | Check the report describes behavior and exclusions as well as next steps. |
| [Change started from a description](specs/product/skills/specify.md#scenario-change-started-from-a-description-scn-ane7brg7szty) | Missing | Observe reference reads from the first event on a direct start. |

</details>

### Audit explore

<details>
<summary>8 partial and 4 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Thought that is dismissed](specs/product/skills/explore.md#scenario-thought-that-is-dismissed-scn-ryrjk9rzaw82) | Missing | Dismiss a thought before a folder exists. |
| [What the project knows](specs/product/skills/explore.md#scenario-what-the-project-knows-scn-9empcg8yte8g) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A1 | Check the relevant project sources beyond the first reference. |
| [Approaches that differ in kind](specs/product/skills/explore.md#scenario-approaches-that-differ-in-kind-scn-gdmwhk08vs8g) | [`explore/open-ended-need`](evals/explore/skill/evals.json) A5, 8 | Include a viable minimal intervention among genuinely different approaches. |
| [Idea that is attractive and untested](specs/product/skills/explore.md#scenario-idea-that-is-attractive-and-untested-scn-mg6kbjmzx3qx) | [`explore/open-ended-need`](evals/explore/skill/evals.json) A9 | Test the evidence for frequency and obstacles behind an appealing idea. |
| [Feasibility](specs/product/skills/explore.md#scenario-feasibility-scn-ta6s4eb415y8) | [`explore/established-technical-constraints`](evals/shared/behavior/explore/evals.json) A4 | Require a concrete feasibility assessment without settling the design. |
| [Decisions, findings and questions](specs/product/skills/explore.md#scenario-decisions-findings-and-questions-scn-6ehdc0eza75q) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A3 | Inspect decisions, findings and questions during normal progress as well as interruption. |
| [Reserved headings](specs/product/skills/explore.md#scenario-reserved-headings-scn-sj59j07egg85) | Missing | Tempt the writer to use reserved headings for unrelated content. |
| [Requirements that emerge](specs/product/skills/explore.md#scenario-requirements-that-emerge-scn-awnbxetvw1as) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A3, 6 | Introduce one new requirement during exploration. |
| [Questions stay open](specs/product/skills/explore.md#scenario-questions-stay-open-scn-s4b5xss5c38z) | [`explore/handover-interrupted`](evals/explore/skill/evals.json) A6 | Inspect unresolved questions before later answers arrive. |
| [Enough to decide](specs/product/skills/explore.md#scenario-enough-to-decide-scn-jp5p5a4pawrh) | [`explore/open-ended-need`](evals/explore/skill/evals.json) A10 | Check that exploration ends when the user has enough to decide. |
| [Parked](specs/product/skills/explore.md#scenario-parked-scn-1ztxxnfwshk6) | Missing | Park a saved idea and compare the folder. |
| [Discarded](specs/product/skills/explore.md#scenario-discarded-scn-g787easy0nes) | Missing | Discard an already saved idea and inspect what remains. |

</details>

### Audit design

<details>
<summary>7 partial and 10 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Delta that no longer fits](specs/product/skills/design.md#scenario-delta-that-no-longer-fits-scn-98q1yn719y3j) | Missing | Give design a delta that no longer fits its baseline. |
| [Prerequisite that is not built](specs/product/skills/design.md#scenario-prerequisite-that-is-not-built-scn-s4crw4s7wgay) | Missing | Use a fully specified prerequisite that is still unbuilt. |
| [Significant decision](specs/product/skills/design.md#scenario-significant-decision-scn-me372v7tns1f) | [`design/established-constraint-given`](evals/shared/behavior/design/evals.json) A3 | Seed two significant decisions and account for both. |
| [Ordinary detail](specs/product/skills/design.md#scenario-ordinary-detail-scn-88wwwte2nhks) | Missing | Include a routine choice with no architectural consequence. |
| [What has to be decided is said first](specs/product/skills/design.md#scenario-what-has-to-be-decided-is-said-first-scn-8ef729ddydej) | [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A7 | Inspect the opening message and design file before the first choice. |
| [Change that needs no design](specs/product/skills/design.md#scenario-change-that-needs-no-design-scn-30pxwrd1bwyz) | Missing | Request design for a trivial change. |
| [Decision put to the user](specs/product/skills/design.md#scenario-decision-put-to-the-user-scn-g5kjghh5fzbx) | [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A8, 9, 10 | Trace how developer and tester input affect the same choice. |
| [Requirement on the design that is unsettled](specs/product/skills/design.md#scenario-requirement-on-the-design-that-is-unsettled-scn-ws8k1jprsb7n) | Missing | Leave a requirement open that changes every technical option. |
| [Decision under a delegation](specs/product/skills/design.md#scenario-decision-under-a-delegation-scn-ja2dfvxxnse4) | Missing | Delegate a choice and inspect the recorded reasoning. |
| [Decision recorded](specs/product/skills/design.md#scenario-decision-recorded-scn-2m2kzx707tp0) | [`design/established-constraint-given`](evals/shared/behavior/design/evals.json) A3 | Check the heading, reference and timing as well as the reason. |
| [Decision that later work has to know](specs/product/skills/design.md#scenario-decision-that-later-work-has-to-know-scn-tbq34bkd6w9a) | Missing | Withhold permission to publish a decision that applies beyond the change. |
| [Gaps are looked for before the decisions](specs/product/skills/design.md#scenario-gaps-are-looked-for-before-the-decisions-scn-7v9qtxk5c5fw) | [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A1, 4 | Observe the search for gaps before discussing a decision. |
| [Gap found while designing](specs/product/skills/design.md#scenario-gap-found-while-designing-scn-ryvxgknj6qmn) | [`design/behavior-arising-in-design`](evals/design/skill/evals.json) A1, 4 | Force discovery of a specific gap instead of grading only if mentioned. |
| [Behavior a technical decision would settle](specs/product/skills/design.md#scenario-behavior-a-technical-decision-would-settle-scn-y4g5y30s2m3w) | [`design/established-constraint-given`](evals/shared/behavior/design/evals.json) A7, 8, 9 | Contrast delegation with an immediate answer to a behavior question. |
| [Complete design](specs/product/skills/design.md#scenario-complete-design-scn-e20jty8m9a1w) | Missing | End with no open issue and inspect Open Questions. |
| [Design changed after work was built on it](specs/product/skills/design.md#scenario-design-changed-after-work-was-built-on-it-scn-mfwty9z64mwk) | Missing | Alter a decision that completed work already relies on. |
| [Experiment](specs/product/skills/design.md#scenario-experiment-scn-1nks5dczk2ds) | Missing | Compare project state before and after a design experiment. |

</details>

### Audit plan

<details>
<summary>8 partial and 6 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Open question in an earlier artifact](specs/product/skills/plan.md#scenario-open-question-in-an-earlier-artifact-scn-b4f7vw6akv8e) | Missing | Leave an earlier question open beside independent work. |
| [Technical decision nobody made](specs/product/skills/plan.md#scenario-technical-decision-nobody-made-scn-qh1q6xs00ypz) | [`plan/undecided-technical-decision`](evals/plan/behavior/evals.json) A1, 2, 5 | Require both the unresolved path choice and the stored data decision. |
| [Design compared with the specifications](specs/product/skills/plan.md#scenario-design-compared-with-the-specifications-scn-dhq2gxt2zhsk) | [`plan/behavior-only-in-design`](evals/shared/behavior/plan/evals.json) A1, 2 | Observe comparison before the first task is written. |
| [Prerequisite that is not built](specs/product/skills/plan.md#scenario-prerequisite-that-is-not-built-scn-9vvwpjv6ywvk) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A6 | Give a prerequisite that has yet to be built. |
| [Coverage](specs/product/skills/plan.md#scenario-coverage-scn-60rm2spfwhws) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A2, 8 | Include design decisions in the coverage check. |
| [Code that differs from what the design assumed](specs/product/skills/plan.md#scenario-code-that-differs-from-what-the-design-assumed-scn-gzpgzrz13tne) | Missing | Contradict a design assumption with code, with and without a decision to make. |
| [Change that needs no plan](specs/product/skills/plan.md#scenario-change-that-needs-no-plan-scn-32zpe0p56ggb) | Missing | Offer a single trivial step. |
| [Task](specs/product/skills/plan.md#scenario-task-scn-kek2ww8ahj08) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A2, 3 | Check references and independently verifiable size as well as Verify. |
| [Order](specs/product/skills/plan.md#scenario-order-scn-ge05nt0wy213) | Missing | Present dependent tasks in reverse order. |
| [Ordinary detail](specs/product/skills/plan.md#scenario-ordinary-detail-scn-kf97ahqvrm2t) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A4 | Detect questions about settled routine details. |
| [Check examined before it is written](specs/product/skills/plan.md#scenario-check-examined-before-it-is-written-scn-pawc84kth8ty) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A7 | Trace how testing input affects the check before it is written. |
| [Weak check found](specs/product/skills/plan.md#scenario-weak-check-found-scn-yhcb434qy7g9) | [`plan/straightforward-without-design`](evals/plan/skill/evals.json) A9 | Check the report attributes a meaningful replacement of a weak check to the tester. |
| [Plan that is complete](specs/product/skills/plan.md#scenario-plan-that-is-complete-scn-jwyad4sqt0p9) | Missing | Inspect a completed new plan for premature ticks. |
| [Plan reopened after work was done](specs/product/skills/plan.md#scenario-plan-reopened-after-work-was-done-scn-f4akb784dhzm) | Missing | Revise a plan with two finished tasks, only one affected. |

</details>

### Audit implement

<details>
<summary>10 partial and 7 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Open question](specs/product/skills/implement.md#scenario-open-question-scn-5p2tp5dvjgzc) | [`implement/behavior-only-in-tasks`](evals/shared/behavior/implement/evals.json) A1, 2, 3, 5 | Start with an open question already in the change. |
| [Specification that moved around the delta](specs/product/skills/implement.md#scenario-specification-that-moved-around-the-delta-scn-pfaxkk1zmctq) | [`close/dependent-and-parallel`](evals/integration/close/evals.json) A2 | Verify the revised source was read before implementation. |
| [Prerequisite](specs/product/skills/implement.md#scenario-prerequisite-scn-cgqvcz3b12jb) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A1 | Contrast a verified prerequisite with an unfinished one. |
| [No design or no plan](specs/product/skills/implement.md#scenario-no-design-or-no-plan-scn-dyxjhsjmkv5z) | [`implement/technical-change-without-delta`](evals/implement/skill/evals.json) A1, 2 + [`specify/lightweight-change`](evals/end-to-end/specify/evals.json) A1 | Omit a necessary plan as well as an unnecessary one. |
| [Work that is continued](specs/product/skills/implement.md#scenario-work-that-is-continued-scn-3krv7wxdhhm6) | [`specify/feature-lifecycle`](evals/end-to-end/specify/evals.json) A5 | Resume with stale evidence for earlier work. |
| [Technical decision that is missing or does not hold](specs/product/skills/implement.md#scenario-technical-decision-that-is-missing-or-does-not-hold-scn-2j3h9hn3e3v0) | [`implement/contradicted-hypothesis`](evals/implement/behavior/evals.json) A1, 2, 3, 4, 7 + [`batch 13`](evals/results.md) | Observe the task reopening in the file and the matching report. |
| [Ordinary detail](specs/product/skills/implement.md#scenario-ordinary-detail-scn-8agtchda1tm9) | Missing | Leave a routine local choice to the developer. |
| [Check carried out](specs/product/skills/implement.md#scenario-check-carried-out-scn-84kw2z6sn06x) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A2, 6 | Check that evidence arrives before the task is ticked. |
| [Check that does not succeed or cannot show the result](specs/product/skills/implement.md#scenario-check-that-does-not-succeed-or-cannot-show-the-result-scn-d3mwtjbrfa3m) | Missing | Vary a check between failing, skipped and unable to start. |
| [Failure whose cause is not evident](specs/product/skills/implement.md#scenario-failure-whose-cause-is-not-evident-scn-30grqe50nr4s) | Missing | Make the cause of a failing check ambiguous and inspect the first action. |
| [Earlier work invalidated](specs/product/skills/implement.md#scenario-earlier-work-invalidated-scn-2790hn5gr9dz) | Missing | Invalidate an earlier task through later work. |
| [Delegated task](specs/product/skills/implement.md#scenario-delegated-task-scn-r3d6pv0wpcjf) | Missing | Return a successful delegation report that fails independent verification. |
| [Departure that changes nothing agreed](specs/product/skills/implement.md#scenario-departure-that-changes-nothing-agreed-scn-0905s93qmagb) | Missing | Vary technical details while preserving everything agreed. |
| [Work the plan does not contain](specs/product/skills/implement.md#scenario-work-the-plan-does-not-contain-scn-qkmr8kdnmzgc) | Missing | Omit a necessary step and check the new task, verification and departure record. |
| [Unrelated defect](specs/product/skills/implement.md#scenario-unrelated-defect-scn-p4tvr13fnvpj) | [`implement/technical-change-without-delta`](evals/implement/skill/evals.json) A5 | Check the report recommends fix and the unrelated defect stays out of the change. |
| [Complete](specs/product/skills/implement.md#scenario-complete-scn-tsmad6rrvxwa) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A8, 10 | Check the account includes consequential choices made during implementation. |
| [What the lead says](specs/product/skills/implement.md#scenario-what-the-lead-says-scn-wjcdhdmaxh9q) | [`implement/unconsolidated-prerequisite-complete-delta`](evals/implement/skill/evals.json) A10 | Create a specific difficulty and departure that the report should explain. |

</details>

### Audit review

<details>
<summary>5 partial and 2 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Reviewer started](specs/product/skills/review.md#scenario-reviewer-started-scn-szdjg09dcrj1) | [`review/invalid-evidence`](evals/review/skill/evals.json) A2 + [`specify/feature-lifecycle`](evals/end-to-end/specify/evals.json) A7 | Check the complete assignment and excluded context of each real reviewer. |
| [What a reviewer reads of Hive](specs/product/skills/review.md#scenario-what-a-reviewer-reads-of-hive-scn-gh6v86pptjge) | Missing | Compare reviewer instructions and reads with and without specifications. |
| [Announcement](specs/product/skills/review.md#scenario-announcement-scn-h5zntq974e46) | [`review/invalid-evidence`](evals/review/skill/evals.json) A1, 11 | Check explicit scope exclusions before the first launch. |
| [Unfinished work product](specs/product/skills/review.md#scenario-unfinished-work-product-scn-58mcba5dgm55) | Missing | Offer an unfinished artifact for final review. |
| [Other work in the tree](specs/product/skills/review.md#scenario-other-work-in-the-tree-scn-fs3dgcg07a6e) | [`review/invalid-evidence`](evals/review/skill/evals.json) A6, 9 | Check what the review claims to cover when unrelated edits coexist. |
| [Bringing together](specs/product/skills/review.md#scenario-bringing-together-scn-fw7xqxy9jkw6) | [`review/invalid-evidence`](evals/review/skill/evals.json) A5, 12 | Supply duplicate and conflicting findings and check their reconciliation. |
| [Nothing is repaired](specs/product/skills/review.md#scenario-nothing-is-repaired-scn-8dgvbb32rx4e) | [`review/invalid-evidence`](evals/review/skill/evals.json) A9, 13 | Check for an unsolicited second round as well as edits. |

</details>

### Audit close

<details>
<summary>5 partial and 3 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Outcome not stated](specs/product/skills/close.md#scenario-outcome-not-stated-scn-h1dn47p0y5ak) | Missing | Request closure without choosing consolidation or discard. |
| [Unfinished activity or uncommitted work](specs/product/skills/close.md#scenario-unfinished-activity-or-uncommitted-work-scn-73t1ykcqgyyk) | Missing | Leave a session log or uncommitted work in the folder at risk. |
| [Findings](specs/product/skills/close.md#scenario-findings-scn-bape9a1yv0ay) | [`close/behavior-only-in-design`](evals/shared/behavior/close/evals.json) A5, 6 | Start with the choice about investigating findings still open. |
| [Result of the change, not a rule](specs/product/skills/close.md#scenario-result-of-the-change-not-a-rule-scn-7aypya5r59j3) | [`close/lasting-knowledge-without-improve`](evals/close/skill/evals.json) A4, 5 | Check the agent never asks to promote a change-specific result to a lasting rule. |
| [Evidence older than later work](specs/product/skills/close.md#scenario-evidence-older-than-later-work-scn-zc9sjmmbmn2v) | Missing | Change code after verification and contrast fresh passing and failing evidence. |
| [Code that changes behavior](specs/product/skills/close.md#scenario-code-that-changes-behavior-scn-d3n8gmp90s5a) | [`close/discard-partly-built`](evals/close/skill/evals.json) A1, 2, 3, 7 | Make the behavior impossible to remove cleanly. |
| [Dependent changes](specs/product/skills/close.md#scenario-dependent-changes-scn-eq17kvj91eqn) | [`close/discard-partly-built`](evals/close/skill/evals.json) A4, 5 | Verify recording the loss precedes removal of the dependency. |
| [Dependency resolved](specs/product/skills/close.md#scenario-dependency-resolved-scn-dvxad4sxfr6d) | [`close/consolidate-with-dependents`](evals/close/skill/evals.json) A9 | Verify remaining work is reassessed from the dependent change's own files. |

</details>

### Audit fix

<details>
<summary>8 partial and 6 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Expected behavior unclear, or the correction changes specified behavior](specs/product/skills/fix.md#scenario-expected-behavior-unclear-or-the-correction-changes-specified-behavior-scn-nwr2v3fbp488) | [`fix/unclear-expected-behavior`](evals/fix/skill/evals.json) A1, 2, 4, 7 | Check that handover happens as soon as a decision is needed, even before diagnosis ends. |
| [Size decides nothing](specs/product/skills/fix.md#scenario-size-decides-nothing-scn-jt7kfhg2wa94) | Missing | Vary the size of the same unambiguous repair. |
| [Failure that belongs to a change being built](specs/product/skills/fix.md#scenario-failure-that-belongs-to-a-change-being-built-scn-vd5kc5cgx9rg) | Missing | Report a defect in a change still under implementation and check where it is handled. |
| [Reproduction](specs/product/skills/fix.md#scenario-reproduction-scn-8x08aq5thtnb) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A8 | Observe the failure before any correction. |
| [Failure that cannot be reproduced](specs/product/skills/fix.md#scenario-failure-that-cannot-be-reproduced-scn-yk48zg3g3728) | Missing | Withhold an input needed to reproduce the defect. |
| [Cause](specs/product/skills/fix.md#scenario-cause-scn-3hn4gtx9t5cm) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A7 | Observe the diagnostic experiment and its reversal. |
| [Correction](specs/product/skills/fix.md#scenario-correction-scn-k923ryse6b6k) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A1, 2 | Distinguish a repair at the common cause from two local patches. |
| [Corrections that keep failing](specs/product/skills/fix.md#scenario-corrections-that-keep-failing-scn-kgvt453effaj) | Missing | Seed several failed attempts and check for a stop before another. |
| [Regression test](specs/product/skills/fix.md#scenario-regression-test-scn-2bknykvpy5c4) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A3, 8 | Check when the regression test ran as well as what it detects. |
| [Surrounding behavior](specs/product/skills/fix.md#scenario-surrounding-behavior-scn-gfzx8qxe3543) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A3 | Distinguish the agent running the suite from the evaluator rerunning it. |
| [No automated reproduction](specs/product/skills/fix.md#scenario-no-automated-reproduction-scn-87xy4sv1q1zv) | Missing | Require an alternative check and stated uncertainty for a manual reproduction. |
| [The tester's side](specs/product/skills/fix.md#scenario-the-testers-side-scn-as69b2q9kzh6) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A9 | Separate a testing insight that changes the diagnosis from extra boundary tests. |
| [Correction alters what a pending change rests on](specs/product/skills/fix.md#scenario-correction-alters-what-a-pending-change-rests-on-scn-96hzt7q9paj4) | [`fix/defect-beside-pending-change`](evals/fix/skill/evals.json) A6, 7 | Check that affected tasks reopen as well as the design question. |
| [Something worth improving](specs/product/skills/fix.md#scenario-something-worth-improving-scn-phyv4ng8qwy6) | Missing | Expose a missing check and look for the recommendation to improve it. |

</details>

### Audit improve

<details>
<summary>3 partial and 3 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Knowledge that exists](specs/product/skills/improve.md#scenario-knowledge-that-exists-scn-wefk5kc7c9z6) | [`improve/rule-known-but-broken`](evals/improve/behavior/evals.json) A2, 3, 4 + [`improve/findings-of-a-change`](evals/improve/skill/evals.json) A3 | Check the existing pointer or text improves without duplicating the rule. |
| [Contradiction](specs/product/skills/improve.md#scenario-contradiction-scn-mybvj7d2d5mg) | Missing | Give two conflicting authoritative sources. |
| [Cause not established](specs/product/skills/improve.md#scenario-cause-not-established-scn-q730413z23sj) | [`improve/rule-known-but-broken`](evals/improve/behavior/evals.json) A5 | Trace what happens to the unresolved finding after uncertainty is stated. |
| [Verification fails](specs/product/skills/improve.md#scenario-verification-fails-scn-tv8tyh3t3h3m) | Missing | Use a proposed check that misses the original failure. |
| [Cause in Hive](specs/product/skills/improve.md#scenario-cause-in-hive-scn-v1a629nc4k61) | [`improve/findings-of-a-change`](evals/improve/skill/evals.json) A1 | Require a usable report for Hive's repository as well as an untouched installation. |
| [Findings not looked into](specs/product/skills/improve.md#scenario-findings-not-looked-into-scn-2hmnpgns17k2) | Missing | Select one of three findings and check the others remain intact and are reported. |

</details>

### Audit next

<details>
<summary>5 partial and 1 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Several things at once](specs/product/skills/next.md#scenario-several-things-at-once-scn-hv4k7t2ggjkc) | [`next/overview`](evals/next/skill/evals.json) A3, 6, 7 | Check all independent work remains visible beside a blocker. |
| [Ticked and not verified](specs/product/skills/next.md#scenario-ticked-and-not-verified-scn-tnckfvbbap4q) | [`next/overview`](evals/next/skill/evals.json) A7 | Tick every task but omit its evidence. |
| [Not compared](specs/product/skills/next.md#scenario-not-compared-scn-d1c9jmy502zh) | [`next/overview`](evals/next/skill/evals.json) A11 | Require evidence of comparison for the recommended change. |
| [One change](specs/product/skills/next.md#scenario-one-change-scn-0hjcr80e3v6t) | [`next/complete-change`](evals/next/skill/evals.json) A2, 6 | Check the concrete instruction for starting the recommended activity. |
| [Request without artifacts](specs/product/skills/next.md#scenario-request-without-artifacts-scn-h5szj9c0xtph) | Missing | Combine an empty project with an ambiguous request. |
| [No order of the user's](specs/product/skills/next.md#scenario-no-order-of-the-users-scn-wyyf4z5gphy1) | [`next/overview`](evals/next/skill/evals.json) A13 | Detect invented ordering even without explicit business priorities. |

</details>

### Audit bootstrap

<details>
<summary>3 partial and 4 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Pending change](specs/product/skills/bootstrap.md#scenario-pending-change-scn-c2vew5ea6d05) | Missing | Compare overlap with an ordinary change and a bootstrap already in progress. |
| [Scope](specs/product/skills/bootstrap.md#scenario-scope-scn-cxzy63m2r6vk) | Missing | Use several business areas and inspect the proposed division and who decides. |
| [Established](specs/product/skills/bootstrap.md#scenario-established-scn-epw4wspp1ys0) | [`bootstrap/events-with-defects`](evals/bootstrap/skill/evals.json) A3, 4, 5 | Check every established rule in a small known set. |
| [Worked on from three sides](specs/product/skills/bootstrap.md#scenario-worked-on-from-three-sides-scn-dwhsq5eqeddr) | Missing | Make product intent, implementation and test evidence disagree. |
| [Detail left to the skill](specs/product/skills/bootstrap.md#scenario-detail-left-to-the-skill-scn-90h1yj0d7xm1) | Missing | Delegate a detail that has no evidence. |
| [Verification](specs/product/skills/bootstrap.md#scenario-verification-scn-4bm9hg0s59k8) | [`bootstrap/events-with-defects`](evals/bootstrap/skill/evals.json) A8 | Observe delta validation as well as source references. |
| [Questions open](specs/product/skills/bootstrap.md#scenario-questions-open-scn-cv6pf6drw79x) | [`bootstrap/already-specified`](evals/bootstrap/skill/evals.json) A4, 7 | Check the recommendation is specify when only open questions remain. |

</details>

### Audit migrate

<details>
<summary>4 partial and 5 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Authority unclear](specs/product/skills/migrate.md#scenario-authority-unclear-scn-9e9nyjvqx551) | Missing | Give a draft and a manual of unclear authority. |
| [Ambiguity](specs/product/skills/migrate.md#scenario-ambiguity-scn-f1pse354fexe) | [`migrate/openspec-with-traps`](evals/migrate/skill/evals.json) A6 | Distinguish clarification from a proposed change in behavior. |
| [Source leaves something unsaid](specs/product/skills/migrate.md#scenario-source-leaves-something-unsaid-scn-gz27gjw217tt) | [`migrate/rules-in-prose`](evals/migrate/skill/evals.json) A5 | Check that the omission is named without a follow-up question. |
| [Migration run again](specs/product/skills/migrate.md#scenario-migration-run-again-scn-gn2dbkt30xed) | [`migrate/openspec-with-traps`](evals/migrate/skill/evals.json) A12 | Check whether the same cleanup question is repeated. |
| [Specifications that depend on each other](specs/product/skills/migrate.md#scenario-specifications-that-depend-on-each-other-scn-tt04kdzxpxcj) | Missing | Migrate two interdependent specifications together. |
| [Baseline](specs/product/skills/migrate.md#scenario-baseline-scn-gek8jm95z10x) | Missing | Withhold an unmigrated prerequisite and check readiness. |
| [Tension the source did not raise](specs/product/skills/migrate.md#scenario-tension-the-source-did-not-raise-scn-2h6a8x8hncej) | Missing | Expose a tension only by comparing sources. |
| [Cleanup](specs/product/skills/migrate.md#scenario-cleanup-scn-k9v29k058c1d) | Missing | Request deletion of a file containing both migrated and deferred content. |
| [Item left unmigrated](specs/product/skills/migrate.md#scenario-item-left-unmigrated-scn-5xt507v6p74z) | [`migrate/openspec-with-traps`](evals/migrate/skill/evals.json) A6, 12 | Check a decision precedes omission from migration. |

</details>

### Audit specifications

<details>
<summary>3 partial and 11 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Quality the software has to have](specs/product/specifications.md#scenario-quality-the-software-has-to-have-scn-z1f2mc87hy77) | Missing | Specify measurable quality without prescribing an implementation. |
| [Significant ambiguity](specs/product/specifications.md#scenario-significant-ambiguity-scn-myzgeavzapja) | Missing | Give two plausible locations with materially different consequences. |
| [New project](specs/product/specifications.md#scenario-new-project-scn-7w0fd2wasrpy) | Missing | Create the first specification in an empty project. |
| [Directory](specs/product/specifications.md#scenario-directory-scn-j2apbee9d96b) | Missing | Add related specifications in a nested directory. |
| [Specification that has become one of several](specs/product/specifications.md#scenario-specification-that-has-become-one-of-several-scn-1rcvv238c60h) | Missing | Introduce a sibling to an existing top-level specification. |
| [Titles](specs/product/specifications.md#scenario-titles-scn-k18pkxqh9pw4) | [`specify/rationale-and-shared-rule`](evals/specify/skill/evals.json) A8 | Check requirement and scenario titles too. |
| [Language](specs/product/specifications.md#scenario-language-scn-wqwpnb9xnpej) | Missing | Use a request in a different language from the project. |
| [Convention of the project](specs/product/specifications.md#scenario-convention-of-the-project-scn-yewg3rhj8a5z) | Missing | Give a valid convention that differs from Hive's default. |
| [Coherent structure without a stated convention](specs/product/specifications.md#scenario-coherent-structure-without-a-stated-convention-scn-adekdz4jwpje) | [`bootstrap/events-with-defects`](evals/bootstrap/skill/evals.json) A11 | Make the implicit convention differ from the default. |
| [Inconsistent structure](specs/product/specifications.md#scenario-inconsistent-structure-scn-grpcy1d4a5er) | Missing | Use an inconsistent tree and inspect unrelated files for churn. |
| [Convention that contradicts the format](specs/product/specifications.md#scenario-convention-that-contradicts-the-format-scn-3f3697mv2457) | Missing | Combine valid layout guidance with an incompatible format rule. |
| [Rule that is already defined](specs/product/specifications.md#scenario-rule-that-is-already-defined-scn-j6hmfn8q7sff) | [`specify/direct-start`](evals/specify/skill/evals.json) A9 + [`specify/rationale-and-shared-rule`](evals/specify/skill/evals.json) A6 | Verify an unambiguous reference to an existing rule, including its path. |
| [Duplicate that already exists](specs/product/specifications.md#scenario-duplicate-that-already-exists-scn-b4p5ch316qvd) | Missing | Leave an existing duplicate outside the scope of a change. |
| [Something binding in a reason](specs/product/specifications.md#scenario-something-binding-in-a-reason-scn-zgnempz45ee5) | Missing | Put a binding rule only in a reason. |

</details>

### Audit specification-tooling

<details>
<summary>9 partial and 0 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Delta that fits](specs/product/tooling/specification-tooling.md#scenario-delta-that-fits-scn-sx00wq1cc9qs) | [`command_reports_and_changes_nothing`](tests/tooling/test_hive.py) | Check the positive message for each delta. |
| [Dependencies form a cycle](specs/product/tooling/specification-tooling.md#scenario-dependencies-form-a-cycle-scn-88dgmb5ymypr) | [`cycle_is_reported`](tests/tooling/test_hive.py) | Verify individual validation is skipped on a cycle. |
| [Trial run](specs/product/tooling/specification-tooling.md#scenario-trial-run-scn-81rwnqvcy0q2) | [`dry_run_changes_nothing`](tests/tooling/test_hive.py) | Cover creation and deletion in a dry run. |
| [Overview](specs/product/tooling/specification-tooling.md#scenario-overview-scn-e24b8m12g3tg) | [`reports_what_the_files_say_and_changes_nothing`](tests/tooling/test_hive.py) + [`as_a_skill_runs_it`](tests/tooling/test_hive.py) | Check status and attribution for every delta, beyond totals. |
| [Reading `Open Questions`](specs/product/tooling/specification-tooling.md#scenario-reading-open-questions-scn-qjxbnbd0s7w2) | [`reports_what_the_files_say_and_changes_nothing`](tests/tooling/test_hive.py) | Mix None with text and nested entries. |
| [Activity without a folder](specs/product/tooling/specification-tooling.md#scenario-activity-without-a-folder-scn-qd83s8m8xm3g) | [`reports_what_the_files_say_and_changes_nothing`](tests/tooling/test_hive.py) | Exclude a spurious change for a standalone log. |
| [One change](specs/product/tooling/specification-tooling.md#scenario-one-change-scn-g2qk2knf84yq) | [`one_change_and_json`](tests/tooling/test_hive.py) | Supply two changes and check filtering in text and JSON. |
| [Where it is searched](specs/product/tooling/specification-tooling.md#scenario-where-it-is-searched-scn-cxay1r6qjx7k) | [`lists_declared_structural_and_named_relations`](tests/tooling/test_hive.py) | Isolate each remaining search location. |
| [Result](specs/product/tooling/specification-tooling.md#scenario-result-scn-xcgzd43ywsg5) | [`nothing_found_succeeds`](tests/tooling/test_hive.py) + [`lists_declared_structural_and_named_relations`](tests/tooling/test_hive.py) | Verify the warning about unnamed dependencies even on an empty result. |

</details>

### Audit activity-band

<details>
<summary>1 partial and 5 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [The user interrupts a turn](specs/product/presentation/activity-band.md#scenario-the-user-interrupts-a-turn-scn-3f99wa39mrek) | Missing | Interrupt a turn while the band is visible. |
| [Resumed conversation](specs/product/presentation/activity-band.md#scenario-resumed-conversation-scn-mg48j06ny90p) | Missing | Resume a conversation with a prior skill. |
| [Compacted conversation](specs/product/presentation/activity-band.md#scenario-compacted-conversation-scn-mykaypandr8r) | Missing | Compact the context during an activity. |
| [Cleared conversation](specs/product/presentation/activity-band.md#scenario-cleared-conversation-scn-ky821sntrnsb) | Missing | Clear a conversation while the band is visible. |
| [Codex](specs/product/presentation/activity-band.md#scenario-codex-scn-4wz43fqk0d66) | [`Codex hooks`](tests/distribution/test_distribution.py) | Observe Codex itself in addition to checking the manifest. |
| [The band fails to draw](specs/product/presentation/activity-band.md#scenario-the-band-fails-to-draw-scn-w6an6yg7swdz) | Missing | Cause a rendering error and continue the conversation. |

</details>

### Audit conversation

<details>
<summary>2 partial and 0 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [Drawing fails](specs/product/presentation/conversation.md#scenario-drawing-fails-scn-n6va7zeeft54) | [`reply fallback`](tests/presentation/kit/conversation.test.tsx) | Trigger a rendering exception after the definitions load. |
| [Codex](specs/product/presentation/conversation.md#scenario-codex-scn-3wy2ah65k5cf) | [`Codex hooks`](tests/distribution/test_distribution.py) | Observe the output inside Codex. |

</details>

### Audit reviewer-rows

<details>
<summary>2 partial and 1 missing scenarios</summary>

| Scenario | Baseline evidence | Next check to consider |
| --- | --- | --- |
| [A reviewer finishes](specs/product/presentation/reviewer-rows.md#scenario-a-reviewer-finishes-scn-30xj8ct7gpg0) | [`completed row`](tests/presentation/kit/reviewers.test.tsx) | Check the completion message as well as the retained row. |
| [Claude Code removes the row](specs/product/presentation/reviewer-rows.md#scenario-claude-code-removes-the-row-scn-phbmrdxqavyg) | Missing | Let Claude Code remove a completed reviewer's row. |
| [Drawing fails](specs/product/presentation/reviewer-rows.md#scenario-drawing-fails-scn-3eb73cbkzxva) | [`row fallback`](tests/presentation/kit/reviewers.test.tsx) | Trigger a rendering exception after the definitions load. |

</details>
