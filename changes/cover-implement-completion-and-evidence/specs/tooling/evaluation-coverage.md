# Evaluation coverage

## Purpose
What it means that a scenario of Hive's specifications is covered by a test, and which claim about coverage may be made. How a single evaluation run is judged is defined in `specs/tooling/evaluation-verdicts.md`.

## ADDED Requirements

### Requirement: States of coverage
The coverage of a scenario SHALL be stated as exactly one of four states, `missing`, `partial`, `detection shown, not exercised` or `closed`, by what has been demonstrated for each of its required aspects. A required aspect is a condition the scenario names or a result it requires, wherever a different mistake could be made in it.

**Rationale:** That a test exists, that it has been shown to detect a violation, and that it has been carried out are different facts. A single word for all of them lets a scenario count as covered while the decisive part is untested.

#### Scenario: Missing
- **WHEN** no test brings about the conditions of any required aspect of a scenario
- **THEN** its coverage is `missing`

#### Scenario: Closed
- **WHEN** for every required aspect of a scenario a test brings about its conditions, detection is shown as `Detection` says, and execution is shown as `Execution` says
- **THEN** its coverage is `closed`

#### Scenario: Detection shown, not exercised
- **WHEN** detection is shown for every required aspect of a scenario, and execution is not shown for at least one
- **THEN** its coverage is `detection shown, not exercised`, and it is not called closed

#### Scenario: Partial
- **WHEN** a test exists for at least one required aspect of a scenario, and for at least one aspect no test exists or detection is not shown
- **THEN** its coverage is `partial`

#### Scenario: Only some aspects demonstrated
- **WHEN** detection and execution are shown for some required aspects of a scenario and not for others
- **THEN** its coverage is not `closed`, and the assessment says for each aspect what is established and precisely which behavior remains unverified

#### Scenario: Several tests
- **WHEN** the required aspects of a scenario are demonstrated by different tests, or one test or run demonstrates aspects of several scenarios
- **THEN** each aspect counts where it is exercised and assessed on its own

### Requirement: Detection
Detection SHALL count as shown for an aspect only when what judges it, a deterministic check or a grader, depending on the nature of the assertion, fails a violation planted on purpose and accepts every valid alternative it was tried with.

**Rationale:** A check that cannot fail shows nothing, and a check stricter than the specification fails correct behavior.

#### Scenario: Violation detected and alternatives accepted
- **WHEN** a plausible violation of the aspect is planted and the check fails for it, and a result that satisfies the scenario in another valid way passes
- **THEN** detection is shown for that aspect

#### Scenario: Test that exists only
- **WHEN** a test exists and no planted violation has been tried on what judges it
- **THEN** the test counts as existing, and detection is not shown

#### Scenario: Valid alternative refused
- **WHEN** the check or the grader fails a result that satisfies the scenario
- **THEN** detection is not shown until that result is accepted

#### Scenario: Detection by a grader
- **GIVEN** an assertion that can only be judged
- **WHEN** a grader is given variants of a result, among them a planted violation, a valid outcome and, where relevant, alternative valid implementations, and judges each of them rightly
- **THEN** detection is shown for that aspect, by judgment

#### Scenario: Grader who knows the variants
- **WHEN** the grader knew before grading which variants hold the planted violation or how they are expected to be judged
- **THEN** detection is not shown

#### Scenario: Grading criteria
- **WHEN** the grading criteria were not established before the grading, or were not the same for every variant
- **THEN** detection is not shown

#### Scenario: Record of the judgment
- **WHEN** a grader has judged the variants
- **THEN** its judgments, the evidence for them and its explanations are recorded sufficiently for an independent review, and detection is not shown without that record

#### Scenario: Behavior that cannot be observed
- **WHEN** evidence that is indispensable for judging the behavior is missing
- **THEN** no judgment of a grader makes up for it, and the aspect remains unverified

#### Scenario: What detection by a grader establishes
- **WHEN** detection was shown by a grader
- **THEN** it establishes that the method can tell the tested alternatives apart, and it does not establish how reliable graders are in general

#### Scenario: What detection by a grader belongs to
- **WHEN** detection was shown by a grader
- **THEN** it holds for the grading criteria, the grading instructions and the kind of evidence it was shown with, and another grader alone does not end it

### Requirement: Execution
Execution SHALL count as shown for an aspect of an agent's behavior only when at least one valid run with an agent reached the intended situation and yielded enough evidence to assess the behavior.

#### Scenario: Run that reaches the situation
- **WHEN** a run is valid as `Valid run` in `specs/tooling/evaluation-verdicts.md` says, reaches the situation of the aspect, and its record establishes whether the behavior was right or wrong
- **THEN** execution is shown for that aspect

#### Scenario: Agent that fails
- **WHEN** such a run shows that the agent violated the scenario and the check detected it
- **THEN** execution is shown all the same, and the violation is reported separately as a defect of the product

#### Scenario: Run that shows nothing
- **WHEN** a run is invalid, does not reach the situation, or leaves the behavior unestablished
- **THEN** it does not show execution, and it is still counted among the runs

#### Scenario: Situation that is not reached repeatedly
- **WHEN** runs of a test repeatedly do not reach the intended situation
- **THEN** the cause is investigated, such as an unsuitable fixture, and further runs alone are no answer

#### Scenario: Existing recording
- **WHEN** the recording of an earlier run fits the test as it now stands and holds every observation the assessment needs
- **THEN** it can show execution in place of a new run

#### Scenario: Requirement that needs no agent
- **WHEN** an aspect can be exercised and verified completely by a deterministic test without an agent
- **THEN** it needs no run with an agent, and counts as executed when that test has been carried out with detection shown

### Requirement: Where a state holds
A state of coverage SHALL hold only for the scenario, the skill and the relevant environment in which it was demonstrated.

#### Scenario: Another skill or environment
- **WHEN** a scenario applies to several skills or environments and was demonstrated in one of them
- **THEN** the state is stated for that skill and environment, and nothing is established for the others by it

### Requirement: What an assessment states
An assessment of coverage SHALL state separately, for each scenario, which test exists, how detection was shown, what was executed, and which behavior was observed.

#### Scenario: What it makes clear
- **WHEN** scenarios are assessed
- **THEN** the assessment makes clear which scenarios were assessed, the state of each, the evidence that supports it, what remains unverified and why, and which further work is needed

#### Scenario: Kind of detection
- **WHEN** detection was shown for an aspect
- **THEN** the assessment says whether a deterministic check or a judgment showed it

#### Scenario: Who judged
- **WHEN** detection was shown by judgment for an aspect, or a run for it was graded
- **THEN** the assessment says who or what judged the variants and who or what graded the run: for a model, the model, its version where available, and the grading instructions or an identifiable revision of them; for a person, the role
- **AND** what holds for several assessments is recorded once and referred to from them

#### Scenario: Evidence recorded elsewhere
- **WHEN** the evidence for a state is already recorded in detail elsewhere
- **THEN** the assessment refers to it and does not repeat it

#### Scenario: Runs
- **WHEN** runs with an agent were made for a scenario
- **THEN** the assessment gives the number of runs, the number that reached the situation, and the behavior observed in them, each on its own

#### Scenario: Reliability
- **WHEN** the agent behaved rightly in some runs and wrongly in others, or was observed once only
- **THEN** that is reported as observed, and how reliably the agent behaves decides no state of coverage

#### Scenario: Assessment under other criteria
- **WHEN** an earlier assessment classified a scenario by other criteria
- **THEN** it is kept as it is under its own criteria, and none of its classes is restated as a state defined here without a new assessment

### Requirement: Reassessment of coverage
The coverage claimed for a scenario SHALL be assessed again when the scenario, a test, an assertion, a check or something else the claim depends on changes.

#### Scenario: Reassessment pending
- **WHEN** something a claim of coverage depends on has changed and the claim has not been assessed again
- **THEN** the scenario is shown as awaiting reassessment and is not counted as `closed`

#### Scenario: Evidence that still applies
- **WHEN** it is established that the existing evidence applies under the changed scenario, test or criteria
- **THEN** the state can be confirmed without a new run with an agent

#### Scenario: Grading method that changed
- **WHEN** the grading criteria, the grading instructions or the evidence required change materially
- **THEN** the coverage that rests on detection by a grader is assessed again, and a changed grader alone requires no reassessment

#### Scenario: Grading method that fails to distinguish
- **WHEN** evidence emerges that the grading method does not tell apart a violation it was shown to detect
- **THEN** the cause is investigated and the coverage claims it affects are assessed again

#### Scenario: Earlier and present assessment
- **WHEN** a scenario is assessed again
- **THEN** the earlier assessment is kept and told apart from the present one, and the previous and the present state are given side by side where they are comparable

#### Scenario: Regression testing
- **WHEN** a skill is changed and the coverage of its scenarios remains adequate
- **THEN** the change still needs its regression testing: adequate coverage does not show that the changed skill behaves as specified

### Requirement: Gaps that remain
A gap in coverage SHALL be called closed only when the scenario is `closed` as `States of coverage` says, whatever stands in the way of closing it.

#### Scenario: Missing infrastructure
- **WHEN** a required aspect cannot be exercised with the means for testing there are
- **THEN** no assertion is weakened and no higher state is claimed: everything those means permit is exercised and assessed, and the scenario keeps the state that was demonstrated, together with what is missing

#### Scenario: Work completed with gaps
- **WHEN** work on coverage ends while gaps remain
- **THEN** the work can be completed, and each remaining gap is documented explicitly with its state and what remains unverified
