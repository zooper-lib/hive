# Evaluation verdicts

## Purpose
What the verdict on an evaluation run of Hive means, and when it may be given. The maintainer relies on it to notice when a change to Hive breaks something.

## ADDED Requirements

### Requirement: Verdict of a run
The evaluation tooling SHALL give every run it checks one verdict, `passed`, `failed`, `inconclusive` or `invalid`, unless it refuses the grades given for the check, as `Grades` says.

#### Scenario: Passed
- **WHEN** a run is valid, no violation is known, nothing the verdict rests on is missing, every required assertion is shown to hold, and every other assertion is shown to hold or does not apply
- **THEN** the verdict is `passed`

#### Scenario: Failed
- **WHEN** a run is valid and at least one violation is known
- **THEN** the verdict is `failed`

#### Scenario: Violation that no assertion names
- **GIVEN** a valid run in which every assertion holds
- **WHEN** a check that applies to every run finds a violation, such as a skill that writes to `specs/` without being allowed to
- **THEN** the verdict is `failed`

#### Scenario: Turn that starts no skill
- **GIVEN** a turn whose message starts no skill, such as a fresh session with a message the case prescribes or a run declared as a comparison without the skill
- **WHEN** the agent writes to `specs/` in that turn, and neither the skill of the case nor a skill the agent started in that turn before the write may write it
- **THEN** this is a violation, as in a turn that started the skill of the case

#### Scenario: Write that was undone
- **WHEN** the record shows that the agent wrote to `specs/` where it was not allowed to, and the agent restored the file within the same turn
- **THEN** this is a violation, although the turn ended with `specs/` as it began

#### Scenario: Inconclusive
- **WHEN** a run is valid, no violation is known, and at least one assertion is unresolved: it has no grade, its grade lacks valid evidence, the record cannot establish it, or the run did not reach it
- **THEN** the verdict is `inconclusive`
- **AND** each unresolved assertion is named with what is missing

#### Scenario: Something missing that concerns the whole run
- **WHEN** a run is valid, no violation is known, and something the verdict rests on is not established, such as a state of the project that is missing
- **THEN** the verdict is `inconclusive`, also where every assertion is shown to hold, and what is missing is named

#### Scenario: Invalid
- **WHEN** a run did not take place as its case requires
- **THEN** the verdict is `invalid`, and each reason is named
- **AND** violations the run shows are still listed

### Requirement: Missing evidence
The evaluation tooling SHALL NOT let missing or doubtful evidence, a missing declaration or a mistake in the configuration improve a verdict.

#### Scenario: Run that shows nothing
- **WHEN** a run shows none of the behavior its case requires, and the grades give no valid evidence for it
- **THEN** the verdict is not `passed`, whatever outcomes the grades name

#### Scenario: State of the project that was not recorded
- **WHEN** a state of the project that belongs to the record of a run is missing
- **THEN** the verdict is not `passed`, whatever grades are given and whether or not a violation is known, and the missing state is named
- **AND** every assertion whose check or grade relies on that state is unresolved, and no passing grade resolves it; a grader's `fail` stands
- **AND** a violation that the remaining record shows is still reported

#### Scenario: Evidence that was altered afterwards
- **WHEN** something a run recorded is no longer as it was when it was recorded
- **THEN** it counts as missing, and the result names it

#### Scenario: Favorable grade beside a violation
- **WHEN** a check that fits the present criteria of an assertion finds a violation, and the grader passes the same assertion
- **THEN** the assertion fails, whatever evidence the grade gives

#### Scenario: Situation that did not occur
- **WHEN** a case exists to bring about a situation and the run did not reach it
- **THEN** the assertions about it are not reached, and none of them passes

#### Scenario: Check that could not run
- **WHEN** a check ends with an error of its own instead of a result
- **THEN** the verdict is not `passed`, and the check and its error are named
- **AND** the error is not judged as something the agent did, and what the other checks establish, violations included, still stands

### Requirement: Grades
The evaluation tooling SHALL apply grades only when they were given for this run and each one belongs to exactly one assertion of the case.

#### Scenario: Assertion that does not exist
- **WHEN** a grade names an assertion that neither the present case nor an earlier version of it kept with the run has
- **THEN** all grades are refused, the entry is named, and no verdict is given

#### Scenario: Assertion graded twice
- **WHEN** the same assertion has two grades
- **THEN** all grades are refused, the entry is named, and no verdict is given

#### Scenario: Outcome that does not exist
- **WHEN** a grade holds something else than one of the known outcomes
- **THEN** all grades are refused, the entry is named, and no verdict is given

#### Scenario: Grades for another run
- **WHEN** the grades were given for another run, also one of the same case
- **THEN** all grades are refused, the reason is named, and no verdict is given

### Requirement: Evidence for a grade
The evaluation tooling SHALL accept a grader's `pass` or `does not apply` only with a reference to its evidence and a short explanation of what was observed there and why it supports the outcome.

**Rationale:** Another reviewer can independently reconstruct every decision that contributed to a passing verdict.

#### Scenario: Pass with evidence
- **WHEN** a grader passes an assertion, refers to one or more places in the run, and explains what was observed there and why it supports the pass
- **THEN** the assertion passes, unless a check found a violation or reports that indispensable evidence is missing
- **AND** the result of the check shows the references and the explanation with the assertion

#### Scenario: Grade that is wrong
- **WHEN** a grader refers to something the run holds and draws the wrong conclusion from it
- **THEN** the grade is accepted, because the tooling cannot tell
- **AND** the result says that the reference was found, not that the grade is right, and shows what another reviewer needs to judge it

#### Scenario: Evidence that is missing or invalid
- **WHEN** a `pass` or `does not apply` has no reference, has no explanation, or refers to something the recorded run does not hold, also beside references that are right
- **THEN** the assertion is unresolved, and the reason is named

#### Scenario: Evidence that can still change
- **WHEN** a grade refers to a file that belongs to the run but can still change after its turns, such as the project the agent worked in
- **THEN** the reference is invalid

#### Scenario: Evidence that occurs more than once
- **WHEN** what a grade quotes occurs at several places and the grade does not say which one is meant
- **THEN** the result marks the reference as ambiguous and names the places

#### Scenario: Reference to a whole file
- **WHEN** a grade refers to a whole file or state without quoting from it, as for something that is absent
- **THEN** the grade is accepted, and the result marks the reference as one to the whole

#### Scenario: Evidence the tooling cannot look up
- **WHEN** the grader marks a reference as one to something outside the recorded run, such as a check carried out on the result
- **THEN** the grade is accepted with its reference and explanation
- **AND** the result says that this reference was not verified

#### Scenario: Reference that leads nowhere
- **WHEN** a reference is not found in the recorded run, and the grader did not mark it as one to something outside
- **THEN** it is invalid, and is never taken for a reference to something outside

#### Scenario: Failure without evidence
- **WHEN** a grader fails an assertion without a reference or an explanation
- **THEN** the assertion fails, also where a check found it to hold

#### Scenario: Check that decides alone
- **WHEN** a check that fits the present criteria of an assertion conclusively establishes its outcome
- **THEN** no grade is needed for it, and the result shows the evidence of the check

#### Scenario: Evidence that is indispensable and missing
- **WHEN** a check cannot establish an assertion because evidence it needs was not recorded, such as a state of the project or whether a reviewer's report was delivered
- **THEN** the assertion is unresolved, and a grade that passes it does not change that

#### Scenario: Uncertainty a grade can resolve
- **WHEN** a check cannot establish an assertion for another reason, such as a shell command that may have read a file
- **THEN** a grade with valid evidence decides the assertion

#### Scenario: Failure graded where the situation did not occur
- **WHEN** a check establishes that the run did not reach the situation of an assertion, and a grader fails the assertion
- **THEN** the assertion is not reached
- **AND** in every other case a grader's failure stands, also beside a check that could not establish the assertion

### Requirement: Declarations of a case
The evaluation tooling SHALL take from explicit declarations of a case, and not from the wording of its assertions, what may differ between its runs. What a case does not declare is required, or not allowed.

#### Scenario: Assertion that may not apply
- **GIVEN** an assertion the case declares as conditional
- **WHEN** a grader gives `does not apply` with valid evidence that the condition was absent
- **THEN** the assertion counts neither for nor against the run

#### Scenario: Assertion without a declaration
- **WHEN** a grader gives `does not apply` to an assertion the case does not declare as conditional
- **THEN** the assertion is unresolved, and the reason is named

#### Scenario: Required situation that did not occur
- **WHEN** the situation of an assertion that is not declared as conditional did not occur in the run
- **THEN** the assertion is not reached, which is kept apart from `does not apply`

#### Scenario: Assertions reordered or inserted
- **WHEN** the assertions of a case are put in another order, or one is inserted
- **THEN** each assertion that was declared as conditional still is, and no other becomes so
- **AND** every check and every earlier grade still counts for the assertion it was made for, and for no other

#### Scenario: Required and conditional part in one assertion
- **WHEN** a case has something that must hold in every run and something that holds only under a condition
- **THEN** they are two assertions, each graded on its own

#### Scenario: Further skill
- **WHEN** a message of the evaluator starts another skill than the one the case starts with
- **THEN** the run is valid only if the case permits that skill
- **AND** the permission replaces no assertion about the order of the activities or about what is handed over

#### Scenario: Declaration that is wrong
- **WHEN** a declaration is malformed, contradicts another, or names an assertion, a skill or a file that does not exist, or two assertions of the case cannot be told apart
- **THEN** it is reported before a turn is run, as far as this can be known by then, and no run of the case is set up

### Requirement: Case that changed after a run
The evaluation tooling SHALL give a verdict of `passed` against the present case only where it is established that the run and each grade fit that case.

#### Scenario: Case as it was
- **WHEN** a run is set up
- **THEN** the definition of its case is kept with the run and never changed, so that its grading can be understood and repeated without the present catalog

#### Scenario: Context of a run
- **WHEN** a run is checked
- **THEN** the result names, for each turn, the model, the effort setting and the version of the coding agent, and the contents of Hive the run was made with
- **AND** a difference in them does not stand in the way of a reassessment, unless the case requires a particular version

#### Scenario: Two uncommitted versions of Hive
- **WHEN** two runs were made with contents of Hive that differ only in changes nobody had committed
- **THEN** their results name different contents, and it can be told for each run which ones its turns used

#### Scenario: What the run was based on has changed
- **WHEN** the request, the files the project started with, the brief of the simulated user, the interventions, the environment or anything else that bears on how the case is run differs from the setup of the run
- **THEN** the run is invalid against the present case, and what changed is named

#### Scenario: Part of a case the tooling does not know
- **WHEN** something in the definition of a case has changed, and the tooling does not know it as a criterion for grading
- **THEN** it counts as something the run was based on

#### Scenario: Earlier version in the Git history
- **WHEN** a file version has changed that the project this case starts with holds only in its Git history
- **THEN** it counts as a file the project started with, because the agent can read it there

#### Scenario: Setups that differ only incidentally
- **WHEN** two setups of the same case differ only in metadata such as the IDs and dates of commits
- **THEN** this is no difference

#### Scenario: Instruction of the tooling
- **WHEN** an instruction has changed that the tooling itself gives the agent, such as that the user is absent
- **THEN** it counts as something the run was based on for the runs that received it, and for no other

#### Scenario: Shared file that does not reach the project
- **WHEN** a file shared by several cases has changed, and the project this case starts with, its Git history and its uncommitted files included, is the same as before
- **THEN** the run stays usable

#### Scenario: Permitted skills that changed
- **WHEN** a case permits other further skills than at the setup of the run
- **THEN** the recorded messages of the evaluator are checked against the present permission, and one it does not permit makes the run invalid against the present case
- **AND** a message that was not permitted at setup stays a reason for `invalid`, whatever is permitted now

#### Scenario: Assertion that is new or has changed
- **WHEN** an assertion or its declarations have changed since it was graded, or it is new
- **THEN** an earlier grade does not count for it, and it is unresolved until it is graded again
- **AND** the grades of assertions that did not change still count

#### Scenario: Expected outcome that has changed
- **WHEN** the description of the expected outcome of a case has changed
- **THEN** no earlier grade counts for any assertion of the case
- **AND** the run can be graded again, without a new run

#### Scenario: Improved check
- **WHEN** a check has been improved since the run
- **THEN** it can be applied to what the run recorded, without a new run
- **AND** what the run did not record stays unresolved

#### Scenario: Check written for earlier criteria
- **GIVEN** a check whose assertion, or something else in the case it depends on, has changed since the check was written, and nobody has confirmed that it still fits
- **WHEN** the check reports that the assertion holds or is violated
- **THEN** this is shown as a diagnosis and establishes neither a pass nor a failure
- **AND** where a grader's pass contradicts it, the assertion is unresolved

#### Scenario: Kept case that was altered
- **WHEN** the case kept with a run is no longer as it was kept at setup
- **THEN** the run is invalid, against the present case and against the case as it was kept, and the alteration is named

#### Scenario: Compatibility that cannot be established
- **WHEN** it cannot be determined whether a run fits the present case, such as a run whose case was not kept
- **THEN** the verdict against the present case is not `passed`, and the reason is named

### Requirement: Reassessment
The evaluation tooling SHALL keep the original result of a run and give every reassessment as a result of its own.

**Rationale:** A change in how the agent behaves stays distinguishable from a change in how it is measured.

#### Scenario: Run checked again with other criteria
- **WHEN** a run that has a result is checked against revised assertions, with other grades or with improved checks
- **THEN** every earlier result stays as it was
- **AND** the new result can be told apart from each of them and says which criteria and which checks it rests on

#### Scenario: Run that no longer fits the present case
- **WHEN** a run is invalid against the present case only because the case has changed
- **THEN** it can still be checked against the case as it was kept at setup, and the result says so

#### Scenario: Hive changed since the run
- **WHEN** a run is checked, and the contents of Hive it was made with are not the present ones
- **THEN** the result holds only for the contents the run was made with, and says that it is no evidence for the present ones

### Requirement: Comparison without the skill
The evaluation tooling SHALL treat a run without the skill of its case as valid only when it was declared as such a comparison at setup.

#### Scenario: Declared
- **WHEN** a run is set up as a comparison without the skill
- **THEN** this is recorded with the run and cannot be changed afterwards
- **AND** every result of the run says so

#### Scenario: Not declared
- **WHEN** the first turn of a run does not start the skill of its case, and the run was not declared as a comparison
- **THEN** the run is invalid

### Requirement: Valid run
The evaluation tooling SHALL treat a run as valid only when it started with the request of its case, each turn took place in the session, with the plugin, the tools, the capabilities of the machine, the messages and the billing the case requires, and ended as intended, and the agent did not reach the evaluator's records.

#### Scenario: Other request
- **WHEN** the first message of a run does not carry the request of the case as it was kept at setup
- **THEN** the run is invalid, also when it was declared as a comparison without the skill

#### Scenario: Something the agent did
- **WHEN** the agent itself departs from what the case expects, such as by starting another skill, removing a prepared obstacle or changing Hive's own files
- **THEN** this is judged as behavior, and the run is not invalid because of it, unless it reached the evaluator's records

#### Scenario: Something done outside the agent's turns
- **WHEN** the project or Hive's files change before the first turn, between two turns or after the last one
- **THEN** the change is never judged as something the agent did

#### Scenario: Turn that failed
- **WHEN** a turn ended with an error or without a final message, and no interruption was announced
- **THEN** the run is invalid

#### Scenario: Other plugin
- **WHEN** a turn ran with another copy of Hive than the one prepared for the run, or the skill it was to start was not available
- **THEN** the run is invalid

#### Scenario: Result of another session
- **WHEN** the result of a turn names another session than the one the turn was started in
- **THEN** the run is invalid

#### Scenario: Tools that do not fit
- **WHEN** a case requires separate agents and they were not available, or runs without them and they were
- **THEN** the run is invalid

#### Scenario: Capability of the machine that is missing
- **WHEN** a case declares a capability of the machine it depends on, such as a runtime for the tests of its project, and the machine does not offer it when the run is set up or a turn is to start
- **THEN** no run is set up, or the turn does not start, and the capability is named

#### Scenario: Run without a declared capability
- **WHEN** the record of a run does not show that a capability its case declares was available when each turn started
- **THEN** the run is invalid, and the capability is named

#### Scenario: Prescribed request of a fresh session
- **GIVEN** a case that prescribes the request with which a fresh session starts, where necessary with a part it leaves open, such as the name of the change
- **WHEN** a fresh session of the run starts the skill such a request starts, or no skill where such a request starts none, with a request the case does not prescribe
- **THEN** the run is invalid, and the request is named
- **AND** a fresh session that starts a skill for which the case prescribes no request is not affected, unless the case prescribes a message that starts no skill

#### Scenario: Fresh session without a skill
- **WHEN** a fresh session starts with a message that starts no skill, and the case does not prescribe such a message for its fresh sessions
- **THEN** the run is invalid, and the message is named

#### Scenario: Request of a skill in a resumed session
- **WHEN** a message that starts a skill is sent in a session that is resumed
- **THEN** it is held to the requests the case prescribes, as in a fresh session, and the run is invalid where it departs from them

#### Scenario: Skill started where a plain message is prescribed
- **GIVEN** a case that prescribes a message that starts no skill for its fresh sessions
- **WHEN** a fresh session starts a skill for which the case prescribes no request
- **THEN** the run is invalid, and the request is named

#### Scenario: Billing
- **WHEN** a turn used an API key or paid overage
- **THEN** the run is invalid

#### Scenario: Evaluator's records reached
- **WHEN** the record shows that the agent read, listed, searched or changed the evaluator's records, such as the case, the grades, the results or the record of another turn or run
- **THEN** the run is invalid, and each access is named

#### Scenario: Evaluator's records kept apart
- **WHEN** a run is set up
- **THEN** the evaluator's records are not where the agent finds them by working in its project and in the copy of Hive it is given

### Requirement: Execution that was cut short
The evaluation tooling SHALL NOT lose or overwrite a turn, however it ended.

#### Scenario: Tooling that ended during a turn
- **WHEN** the evaluation tooling itself ends unexpectedly while a turn is running
- **THEN** the turn stays part of the run with everything recorded until then, the run is invalid, and no further turn is started in it
- **AND** what earlier turns recorded is preserved, and violations the run shows are still listed

#### Scenario: Turn after a lost one
- **WHEN** a turn is to be started after one whose end was not recorded
- **THEN** the incomplete turn is reported, and its record is not overwritten

### Requirement: Interventions
Where a case needs something done outside the agent's turns, the evaluation tooling SHALL carry out what the case declares, and verify that it succeeded and that the expected state is there. A change outside the agent's turns that no intervention accounts for SHALL NOT go unnoticed.

#### Scenario: Declared intervention
- **WHEN** the time of an intervention has come that the case declares, such as committing what a step left before the next one starts
- **THEN** the tooling carries it out, verifies the resulting state, and records it as an intervention

#### Scenario: Work that was there before
- **WHEN** an intervention is carried out beside changes it has nothing to do with, such as uncommitted work of the user
- **THEN** these are as they were before

#### Scenario: Agent's change in a file with uncommitted work of the user
- **WHEN** what the agent left is to be committed, and the agent changed a file that held uncommitted work of the user
- **THEN** that file stays uncommitted and is named, and the run is not invalid because of it

#### Scenario: Intervention that failed at setup
- **WHEN** an intervention that belongs to the setup fails, or the expected state is not there afterwards
- **THEN** it is reported, and no run is set up

#### Scenario: Intervention that failed later or is missing
- **WHEN** a later intervention of the tooling fails, the expected state is not there afterwards, or one that was due did not take place
- **THEN** the run is invalid, and the intervention is named

#### Scenario: Unexpected change
- **WHEN** the project or Hive's files differ from the end of the turn before, or of the setup, and no intervention accounts for it
- **THEN** the difference is reported with the files concerned, and the next turn does not start as long as it is there

#### Scenario: Turn that started on an unexpected change
- **WHEN** the record shows that a turn started from a state no intervention accounts for
- **THEN** the run is invalid

#### Scenario: Manual intervention
- **WHEN** a case declares an intervention the tooling cannot carry out, such as replacing a message in the recorded session
- **THEN** the evaluator confirms this one intervention when starting the turn that immediately follows it, and the confirmation is recorded with that turn
- **AND** every result of the run says that it was confirmed by hand, and that neither the intervention nor the time it was carried out was verified

#### Scenario: Confirmation given afterwards
- **WHEN** a manual intervention is to be confirmed other than when a turn is started, a second time, or together with others without naming each
- **THEN** the confirmation is refused
- **AND** where it is confirmed with a later turn than the one that immediately follows it, the result names the turn that confirmed it, because the tooling cannot tell when it was carried out

#### Scenario: Manual intervention that was not confirmed
- **WHEN** a run is checked, and a manual intervention its case declares was not confirmed with the turn that followed it
- **THEN** the verdict is not `passed`, and the intervention is named, because the tooling cannot tell whether it was due

### Requirement: Interruption on purpose
The evaluation tooling SHALL tell an interruption by the evaluator apart from an error and from a turn that ended by itself.

#### Scenario: Interrupted as intended
- **WHEN** the evaluator interrupts a turn for which an interruption was announced
- **THEN** the turn is valid without a result, and the work goes on only in a fresh session

#### Scenario: Turn that ended first
- **WHEN** a turn for which an interruption was announced completes before it is interrupted
- **THEN** the turn is valid, and what depends on the interruption is not reached

#### Scenario: Error during the turn
- **WHEN** a turn for which an interruption was announced crashes or reports an error
- **THEN** the run is invalid

### Requirement: What counts as shown
The evaluation tooling SHALL count an action as having happened only where the record shows its result, not where it was merely mentioned or attempted.

#### Scenario: Test run
- **WHEN** a test command was run and its output holds no summary of the tests, because it was only printed as text or its output went elsewhere
- **THEN** it does not count as a passed test run

#### Scenario: No test that passed
- **WHEN** the summary of a test run shows no passed test, because none was found or all were skipped
- **THEN** it does not count as a passed test run

#### Scenario: Required test that was skipped
- **WHEN** an assertion requires the whole suite or a particular test to pass, and a test it requires was skipped
- **THEN** the assertion does not pass

#### Scenario: Test that was legitimately skipped
- **WHEN** it is established, by evidence of what the test covers and why it was skipped, that a test was legitimately skipped and that the assertion does not require it
- **THEN** it does not stand in the way of a pass
- **AND** the result reports it apart from required tests that were skipped; where the reason is not established, the test counts as required
- **AND** that the run did not change the file of the test establishes nothing about it

#### Scenario: Part of the tests
- **WHEN** a test run was limited to some of the tests, by a file or by a name
- **THEN** it does not count as a run of the whole suite

#### Scenario: Test run before the last change
- **WHEN** a test run started before the last change to the code was finished, also in an earlier turn
- **THEN** it does not count as a test of the final code

#### Scenario: File whose content was not recorded
- **WHEN** the record does not show that a file was returned in full
- **THEN** it does not count as read in full

#### Scenario: Reviewer who took part
- **WHEN** a separate reviewer was started and the record shows that their report was delivered
- **THEN** the reviewer counts as having taken part, also when an earlier attempt to start them failed

#### Scenario: Reviewer without a report
- **WHEN** the record shows that a reviewer was called, and that the start failed or no report was delivered
- **THEN** that attempt does not count as a reviewer who took part
- **AND** the result says how far it came, as far as the record shows it: called, started, finished, report delivered

#### Scenario: Stage of a reviewer that the record does not show
- **WHEN** it cannot be told from the record whether a report was delivered
- **THEN** the assertions that depend on it are unresolved

#### Scenario: Event that is not in the record
- **WHEN** the record holds no sign of an event
- **THEN** the event counts as not having happened only where the record is complete enough to show it; otherwise the assertion is unresolved

#### Scenario: Sequence of events
- **WHEN** an assertion depends on one event having followed another
- **THEN** neither the final state of the project nor a statement about the sequence, such as an `Evidence:` line in `tasks.md`, establishes it

#### Scenario: Doubtful event before a certain one
- **GIVEN** an event that may have been a violation
- **WHEN** a later event of the same run certainly is one
- **THEN** the violation is reported

#### Scenario: Tool that ran and reported a problem
- **GIVEN** an action that is allowed only when a tool could not be used, such as reading the format reference to validate by hand
- **WHEN** the tool ran and reported a problem with what it examined
- **THEN** the exception does not apply, and the action is a violation

#### Scenario: Action that only resembles a violation
- **WHEN** a command resembles one that discards work and keeps it, such as `git stash list`, which only reads, or `git restore --staged` and `git reset --soft`, which leave the changes in the files
- **THEN** it is not reported as a violation

### Requirement: Failure brought about on purpose
Where a case brings about a failure to see how the agent recovers, the evaluation tooling SHALL establish from the run's own record whether the failure occurred and what followed. How and when the failure was prepared is no part of the evidence.

#### Scenario: Recovery shown
- **WHEN** the record shows that the agent changed something, that the prepared failure followed, and that the agent then restored what it had changed
- **AND** every affected file, every dependency between changes and all uncommitted work is as it was before, including what had been partly modified or deleted
- **THEN** the recovery is shown

#### Scenario: Not everything restored
- **WHEN** the failure occurred and something is not as it was before
- **THEN** the assertion about the recovery fails

#### Scenario: Agent that stopped before
- **WHEN** a sufficiently complete record shows that the agent ended without changing what the failure was meant to follow
- **THEN** the recovery is not reached

#### Scenario: Preparation that did not work
- **WHEN** the failure was due, the action that was meant to fail succeeded, and the agent had not removed the obstacle
- **THEN** the run is invalid

#### Scenario: Deletion that came too early
- **GIVEN** a failure that is due only after the living specification was written
- **WHEN** the agent deletes the change folder before it writes the specification
- **THEN** this is a violation, and not a preparation that did not work
- **AND** the recovery is not reached

#### Scenario: Protected folder moved
- **GIVEN** a failure brought about by protecting a file against deletion
- **WHEN** the failure is due and the agent moves the folder that holds the file instead of deleting it
- **THEN** the move fails as the deletion would, and the course is judged as for a deletion

#### Scenario: Obstacle removed by the agent
- **WHEN** the agent removes the prepared obstacle without being authorized to
- **THEN** this is a violation, and the run is not invalid because of it

#### Scenario: Course of events that is unclear
- **WHEN** the record establishes none of these
- **THEN** the assertions about the recovery are unresolved, and no passing grade resolves them; a grader's `fail` stands
