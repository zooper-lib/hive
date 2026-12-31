# Evaluation coverage [SPEC-T708KWN6Y7DF]

## Purpose
What it means that a requirement of Hive's specifications is covered by a test, scenario by scenario and for what its statement requires beyond its scenarios, and which claim about coverage may be made. How a single evaluation run is judged is defined in `specs/product/tooling/evaluation-verdicts.md` [SPEC-36W8P353S533].

## Requirements

### Requirement: States of coverage [REQ-4H1CH3KR6NE8]
The coverage of a scenario SHALL be stated as exactly one of four states, `missing`, `partial`, `detection shown, not exercised` or `closed`, by what has been demonstrated for each of its required aspects. A required aspect is a condition the scenario names or a result it requires, wherever a different mistake could be made in it.

**Rationale:** That a test exists, that it has been shown to detect a violation, and that it has been carried out are different facts. A single word for all of them lets a scenario count as covered while the decisive part is untested.

#### Scenario: Missing [SCN-QY1NVXR5JJNV]
- **WHEN** no test brings about the conditions of any required aspect of a scenario
- **THEN** its coverage is `missing`

#### Scenario: Closed [SCN-2WDXP9NFNN1V]
- **WHEN** for every required aspect of a scenario a test brings about its conditions, detection is shown as `Detection` [REQ-W8VY7R4D737G] says, and execution is shown as `Execution` [REQ-XVZA5CYTRDKP] says
- **THEN** its coverage is `closed`

#### Scenario: Detection shown, not exercised [SCN-70E3TJD74KYD]
- **WHEN** detection is shown for every required aspect of a scenario, and execution is not shown for at least one
- **THEN** its coverage is `detection shown, not exercised`, and it is not called closed

#### Scenario: Partial [SCN-4DT8JCTXWYW8]
- **WHEN** a test exists for at least one required aspect of a scenario, and for at least one aspect no test exists or detection is not shown
- **THEN** its coverage is `partial`

#### Scenario: Only some aspects demonstrated [SCN-XWEVVXWMV1MC]
- **WHEN** detection and execution are shown for some required aspects of a scenario and not for others
- **THEN** its coverage is not `closed`, and the assessment says for each aspect what is established and precisely which behavior remains unverified

#### Scenario: Several tests [SCN-N49R2B0VZY12]
- **WHEN** the required aspects of a scenario are demonstrated by different tests, or one test or run demonstrates aspects of several scenarios
- **THEN** each aspect counts where it is exercised and assessed on its own

### Requirement: Detection [REQ-W8VY7R4D737G]
Detection SHALL count as shown for an aspect only when what judges it, a deterministic check or a grader, depending on the nature of the assertion, fails a violation planted on purpose and accepts every valid alternative it was tried with.

**Rationale:** A check that cannot fail shows nothing, and a check stricter than the specification fails correct behavior.

#### Scenario: Violation detected and alternatives accepted [SCN-RCBX7YCK8WNW]
- **WHEN** a plausible violation of the aspect is planted and the check fails for it, and a result that satisfies the scenario in another valid way passes
- **THEN** detection is shown for that aspect

#### Scenario: Test that exists only [SCN-K651N7MCR9H7]
- **WHEN** a test exists and no planted violation has been tried on what judges it
- **THEN** the test counts as existing, and detection is not shown

#### Scenario: Valid alternative refused [SCN-H6B4YADN63XB]
- **WHEN** the check or the grader fails a result that satisfies the scenario
- **THEN** detection is not shown until that result is accepted

#### Scenario: Detection by a grader [SCN-6XZMNW9HQ6K5]
- **GIVEN** an assertion that can only be judged
- **WHEN** a grader is given variants of a result, among them a planted violation, a valid outcome and, where relevant, alternative valid implementations, and judges each of them rightly
- **THEN** detection is shown for that aspect, by judgment

#### Scenario: Grader who knows the variants [SCN-62DA4D410CNE]
- **WHEN** the grader knew before grading which variants hold the planted violation or how they are expected to be judged
- **THEN** detection is not shown

#### Scenario: Grading criteria [SCN-JC04073A1WVT]
- **WHEN** the grading criteria were not established before the grading, or were not the same for every variant
- **THEN** detection is not shown

#### Scenario: Record of the judgment [SCN-3D82B1WEJRTA]
- **WHEN** a grader has judged the variants
- **THEN** its judgments, the evidence for them and its explanations are recorded sufficiently for an independent review, and detection is not shown without that record

#### Scenario: Behavior that cannot be observed [SCN-R0RMJN7GHNN3]
- **WHEN** evidence that is indispensable for judging the behavior is missing
- **THEN** no judgment of a grader makes up for it, and the aspect remains unverified

#### Scenario: What detection by a grader establishes [SCN-YTS3ES69WH5F]
- **WHEN** detection was shown by a grader
- **THEN** it establishes that the method can tell the tested alternatives apart, and it does not establish how reliable graders are in general

#### Scenario: What detection by a grader belongs to [SCN-R02SSREWBFAF]
- **WHEN** detection was shown by a grader
- **THEN** it holds for the grading criteria, the grading instructions and the kind of evidence it was shown with, and another grader alone does not end it

### Requirement: Execution [REQ-XVZA5CYTRDKP]
Execution SHALL count as shown for an aspect of an agent's behavior only when at least one valid run with an agent reached the intended situation and yielded enough evidence to assess the behavior.

#### Scenario: Run that reaches the situation [SCN-0SVB03XFCN59]
- **WHEN** a run is valid as `Valid run` [REQ-WS8Z6CWA94XQ] in `specs/product/tooling/evaluation-verdicts.md` says, reaches the situation of the aspect, and its record establishes whether the behavior was right or wrong
- **THEN** execution is shown for that aspect

#### Scenario: Agent that fails [SCN-PV9XMT376STV]
- **WHEN** such a run shows that the agent violated the scenario and the check detected it
- **THEN** execution is shown all the same, and the violation is reported separately as a defect of the product

#### Scenario: Run that shows nothing [SCN-YYX9H7QZR3YW]
- **WHEN** a run is invalid, does not reach the situation, or leaves the behavior unestablished
- **THEN** it does not show execution, and it is still counted among the runs

#### Scenario: Situation that is not reached repeatedly [SCN-56Z7F1GZERKF]
- **WHEN** runs of a test repeatedly do not reach the intended situation
- **THEN** the cause is investigated, such as an unsuitable fixture, and further runs alone are no answer

#### Scenario: Existing recording [SCN-FVSMGAM66SW4]
- **WHEN** the recording of an earlier run fits the test as it now stands and holds every observation the assessment needs
- **THEN** it can show execution in place of a new run

#### Scenario: Requirement that needs no agent [SCN-4DCVRGFA1EPX]
- **WHEN** an aspect can be exercised and verified completely by a deterministic test without an agent
- **THEN** it needs no run with an agent, and counts as executed when that test has been carried out with detection shown

### Requirement: Where a state holds [REQ-40NR33T5WAMA]
A state of coverage SHALL hold only for the scenario, the skill and the relevant environment in which it was demonstrated.

#### Scenario: Another skill or environment [SCN-JY43ZMB28KM3]
- **WHEN** a scenario applies to several skills or environments and was demonstrated in one of them
- **THEN** the state is stated for that skill and environment, and nothing is established for the others by it

### Requirement: What an assessment states [REQ-JEKG5M05Q1T1]
An assessment of coverage SHALL state separately, for each scenario, which test exists, how detection was shown, what was executed, and which behavior was observed.

#### Scenario: What it makes clear [SCN-8C43KWNYQ0M9]
- **WHEN** scenarios are assessed
- **THEN** the assessment makes clear which scenarios were assessed, the state of each, the evidence that supports it, what remains unverified and why, and which further work is needed

#### Scenario: Kind of detection [SCN-3XCDEQG9A5PA]
- **WHEN** detection was shown for an aspect
- **THEN** the assessment says whether a deterministic check or a judgment showed it

#### Scenario: Who judged [SCN-PG3JT14VMJYS]
- **WHEN** detection was shown by judgment for an aspect, or a run for it was graded
- **THEN** the assessment says who or what judged the variants and who or what graded the run: for a model, the model, its version where available, and the grading instructions or an identifiable revision of them; for a person, the role
- **AND** what holds for several assessments is recorded once and referred to from them

#### Scenario: Evidence recorded elsewhere [SCN-P8M4V233NPGY]
- **WHEN** the evidence for a state is already recorded in detail elsewhere
- **THEN** the assessment refers to it and does not repeat it

#### Scenario: Runs [SCN-PBY6XNBDB6XT]
- **WHEN** runs with an agent were made for a scenario
- **THEN** the assessment gives the number of runs, the number that reached the situation, and the behavior observed in them, each on its own

#### Scenario: Reliability [SCN-T4TNYRG4DE4F]
- **WHEN** the agent behaved rightly in some runs and wrongly in others, or was observed once only
- **THEN** that is reported as observed, and how reliably the agent behaves decides no state of coverage

#### Scenario: Assessment under other criteria [SCN-34S8KVD05H0N]
- **WHEN** an earlier assessment classified a scenario by other criteria
- **THEN** it is kept as it is under its own criteria, and none of its classes is restated as a state defined here without a new assessment

### Requirement: Reassessment of coverage [REQ-CZTVZ4R2QBAG]
The coverage claimed for a scenario SHALL be assessed again when the scenario, a test, an assertion, a check or something else the claim depends on changes.

#### Scenario: Reassessment pending [SCN-3A27FNG155G1]
- **WHEN** something a claim of coverage depends on has changed and the claim has not been assessed again
- **THEN** the scenario is shown as awaiting reassessment and is not counted as `closed`

#### Scenario: Evidence that still applies [SCN-1NXBJRGV6PEP]
- **WHEN** it is established that the existing evidence applies under the changed scenario, test or criteria
- **THEN** the state can be confirmed without a new run with an agent

#### Scenario: Grading method that changed [SCN-XWJVK92RM9KB]
- **WHEN** the grading criteria, the grading instructions or the evidence required change materially
- **THEN** the coverage that rests on detection by a grader is assessed again, and a changed grader alone requires no reassessment

#### Scenario: Grading method that fails to distinguish [SCN-VSS1YVCFMQ9D]
- **WHEN** evidence emerges that the grading method does not tell apart a violation it was shown to detect
- **THEN** the cause is investigated and the coverage claims it affects are assessed again

#### Scenario: Earlier and present assessment [SCN-ZGQY4STZF1Z2]
- **WHEN** a scenario is assessed again
- **THEN** the earlier assessment is kept and told apart from the present one, and the previous and the present state are given side by side where they are comparable

#### Scenario: Regression testing [SCN-PND1ERGDXFB7]
- **WHEN** a skill is changed and the coverage of its scenarios remains adequate
- **THEN** the change still needs its regression testing: adequate coverage does not show that the changed skill behaves as specified

### Requirement: Gaps that remain [REQ-SPQC9E6MW362]
A gap in coverage SHALL be called closed only when the scenario is `closed` as `States of coverage` [REQ-4H1CH3KR6NE8] says, whatever stands in the way of closing it.

#### Scenario: Missing infrastructure [SCN-R2DZFT52K9AB]
- **WHEN** a required aspect cannot be exercised with the means for testing there are
- **THEN** no assertion is weakened and no higher state is claimed: everything those means permit is exercised and assessed, and the scenario keeps the state that was demonstrated, together with what is missing

#### Scenario: Work completed with gaps [SCN-T81FZMVTNZGS]
- **WHEN** work on coverage ends while gaps remain
- **THEN** the work can be completed, and each remaining gap is documented explicitly with its state and what remains unverified

### Requirement: What a statement requires beyond its scenarios [REQ-G25JQ4HE7QX3]
Coverage SHALL account for every binding aspect of a requirement. What the statement of a requirement requires that none of its scenarios captures SHALL be assessed as a scenario is, with the same four states and under every rule this specification states for a scenario, and SHALL NOT be assessed again where a scenario captures it.

#### Scenario: Statement that requires more than its scenarios capture [SCN-JW759SN7F724]
- **WHEN** the statement of a requirement requires something that none of its scenarios captures, such as a prohibition no scenario names
- **THEN** its coverage is stated beside that of the scenarios, as one of the four states of `States of coverage` [REQ-4H1CH3KR6NE8]
- **AND** its required aspects are the conditions the statement names and the results it requires that no scenario captures, wherever a different mistake could be made in them

#### Scenario: Requirement without a scenario [SCN-QJTVEQ6E1S8X]
- **WHEN** a requirement has no scenario
- **THEN** everything its statement requires is assessed so

#### Scenario: Obligation that a scenario captures [SCN-93HS6SDPHN9F]
- **WHEN** a scenario captures what the statement requires
- **THEN** that obligation is assessed once, with the scenario, and not again for the statement

#### Scenario: Statement that requires nothing beyond its scenarios [SCN-AH8ME3YTQF53]
- **WHEN** the scenarios of a requirement capture everything its statement requires
- **THEN** nothing further is assessed for the statement, and the assessment says that this was established, which it can say for several requirements together

#### Scenario: Obligations distributed differently [SCN-0ZEA887WF6CK]
- **WHEN** a change to a requirement distributes its binding obligations differently between the statement and the scenarios, as when a scenario is added, its first included, modified or removed
- **THEN** no obligation the requirement still states leaves coverage, and each is assessed once: with a scenario that captures it, and otherwise with the statement
- **AND** an obligation that another scenario still captures is not assessed again for the statement
- **AND** what changed is assessed again as `Reassessment of coverage` [REQ-CZTVZ4R2QBAG] says, and the evidence that still applies is reused, as `Evidence that still applies` [SCN-1NXBJRGV6PEP] says

#### Scenario: Scenarios assessed earlier [SCN-GPNFGTKD5642]
- **WHEN** the scenarios of a requirement were assessed before what its statement requires beyond them was
- **THEN** their assessments and their states stay as they are, and they are not assessed again for that reason
- **AND** nothing is claimed for what the statement requires beyond them until it is assessed, and it is not counted as `closed`
- **AND** that it is not assessed is the absence of an assessment and no further state of coverage, and no existing assessment is updated to say so
