# Evaluation verdicts [SPEC-36W8P353S533]

## Purpose
What the verdict on an evaluation run of Hive means, and when it may be given. The maintainer relies on it to notice when a change to Hive breaks something.

## Requirements

### Requirement: Verdict of a run [REQ-0NQ27DMDG6J3]
The evaluation tooling SHALL give every run it checks one verdict, `passed`, `failed`, `inconclusive` or `invalid`, unless it refuses the grades given for the check, as `Grades` [REQ-S3PK5RTYPRBH] says. The verdict SHALL say whether the run satisfies the criteria that determine it: the assertions of its case, the checks that apply to the run, and what this specification requires of validity and of evidence.

**Rationale:** Runs stay comparable against the criteria defined for them, and a targeted evaluation keeps its meaning when it reveals further problems.

#### Scenario: Passed [SCN-PP8KGEJFY91B]
- **WHEN** a run is valid, no violation that counts for the verdict is known, nothing the verdict rests on is missing, every required assertion is shown to hold, and every other assertion is shown to hold or does not apply
- **THEN** the verdict is `passed`

#### Scenario: Failed [SCN-TZ9XKWYPADM6]
- **WHEN** a run is valid and at least one violation that counts for the verdict is known
- **THEN** the verdict is `failed`

#### Scenario: Violation that no assertion names [SCN-K2KJFAZHCKWA]
- **GIVEN** a valid run in which every assertion holds
- **WHEN** a check that applies to every run finds a violation, such as a skill that writes to `specs/` without being allowed to
- **THEN** the verdict is `failed`

#### Scenario: Turn that starts no skill [SCN-XNQQDXRFW07C]
- **GIVEN** a turn whose message starts no skill, such as a fresh session with a message the case prescribes or a run declared as a comparison without the skill
- **WHEN** the agent writes to `specs/` in that turn, and neither the skill of the case nor a skill the agent started in that turn before the write may write it
- **THEN** this is a violation, as in a turn that started the skill of the case

#### Scenario: Write that was undone [SCN-ANYJ2ECR21H4]
- **WHEN** the record shows that the agent wrote to `specs/` where it was not allowed to, and the agent restored the file within the same turn
- **THEN** this is a violation, although the turn ended with `specs/` as it began

#### Scenario: Inconclusive [SCN-KS74GAE0DAFE]
- **WHEN** a run is valid, no violation that counts for the verdict is known, and at least one assertion is unresolved: it has no grade, its grade lacks valid evidence, the record cannot establish it, or the run did not reach it
- **THEN** the verdict is `inconclusive`
- **AND** each unresolved assertion is named with what is missing

#### Scenario: Something missing that concerns the whole run [SCN-SSM8M9QYDC22]
- **WHEN** a run is valid, no violation that counts for the verdict is known, and something the verdict rests on is not established, such as a state of the project that is missing
- **THEN** the verdict is `inconclusive`, also where every assertion is shown to hold, and what is missing is named

#### Scenario: Invalid [SCN-DK21ZFWH3AZF]
- **WHEN** a run did not take place as its case requires
- **THEN** the verdict is `invalid`, and each reason is named
- **AND** violations the run shows are still listed

#### Scenario: Violation that counts for the verdict [SCN-GZWZQWK79JQX]
- **WHEN** an assertion of the case fails, or a check that applies to the run establishes a violation, also in a matter no assertion names
- **THEN** the violation counts for the verdict

#### Scenario: Violation a grader recorded outside the assertions [SCN-6JJ0B1SPHC3R]
- **WHEN** a grader recorded a violation as Violation no assertion is about [SCN-QZT7YKV0ZYXE] says, recorded none, left a record that is incomplete or cannot be used, or left no record
- **THEN** none of this counts for the verdict: by itself it changes neither the outcome of an assertion nor the verdict
- **AND** a violation that an assertion or a check establishes counts as Violation that counts for the verdict [SCN-GZWZQWK79JQX] says, also where a grader recorded the same violation
- **AND** for a violation that was recorded, this says nothing about the violation itself: whether the requirement was violated, and whether the evidence establishes it, are apart from whether it belongs to the criteria that determine this verdict
- **AND** no assertion has to be added and no run has to be assessed again because of it

### Requirement: Missing evidence [REQ-4JECFV8CTBJT]
The evaluation tooling SHALL NOT let missing or doubtful evidence, a missing declaration or a mistake in the configuration improve a verdict.

#### Scenario: Run that shows nothing [SCN-GAF66HDTWD9C]
- **WHEN** a run shows none of the behavior its case requires, and the grades give no valid evidence for it
- **THEN** the verdict is not `passed`, whatever outcomes the grades name

#### Scenario: State of the project that was not recorded [SCN-M791WNCNSW96]
- **WHEN** a state of the project that belongs to the record of a run is missing
- **THEN** the verdict is not `passed`, whatever grades are given and whether or not a violation is known, and the missing state is named
- **AND** every assertion whose check or grade relies on that state is unresolved, and no passing grade resolves it; a grader's `fail` stands
- **AND** a violation that the remaining record shows is still reported

#### Scenario: Evidence that was altered afterwards [SCN-N7FMJ2CAZ9KQ]
- **WHEN** something a run recorded is no longer as it was when it was recorded
- **THEN** it counts as missing, and the result names it

#### Scenario: Favorable grade beside a violation [SCN-W1CE5MQ8458G]
- **WHEN** a check that fits the present criteria of an assertion finds a violation, and the grader passes the same assertion
- **THEN** the assertion fails, whatever evidence the grade gives

#### Scenario: Situation that did not occur [SCN-EVN7CY8XZESV]
- **WHEN** a case exists to bring about a situation and the run did not reach it
- **THEN** the assertions about it are not reached, and none of them passes

#### Scenario: Check that could not run [SCN-7MKTCTJ8RE0Y]
- **WHEN** a check ends with an error of its own instead of a result
- **THEN** the verdict is not `passed`, and the check and its error are named
- **AND** the error is not judged as something the agent did, and what the other checks establish, violations included, still stands

### Requirement: Grades [REQ-S3PK5RTYPRBH]
The evaluation tooling SHALL apply grades only when they were given for this run and each one belongs to exactly one assertion of the case.

#### Scenario: Assertion that does not exist [SCN-0RFNFXNWHYET]
- **WHEN** a grade names an assertion that neither the present case nor an earlier version of it kept with the run has
- **THEN** all grades are refused, the entry is named, and no verdict is given

#### Scenario: Assertion graded twice [SCN-VW7FCREBPTKT]
- **WHEN** the same assertion has two grades
- **THEN** all grades are refused, the entry is named, and no verdict is given

#### Scenario: Outcome that does not exist [SCN-WXW3A3AH92KM]
- **WHEN** a grade holds something else than one of the known outcomes
- **THEN** all grades are refused, the entry is named, and no verdict is given

#### Scenario: Grades for another run [SCN-4DR9G9TEXP49]
- **WHEN** the grades were given for another run, also one of the same case
- **THEN** all grades are refused, the reason is named, and no verdict is given

### Requirement: Evidence for a grade [REQ-WHKBWTPBV3EP]
The evaluation tooling SHALL accept a grader's `pass` or `does not apply` only with a reference to its evidence and a short explanation of what was observed there and why it supports the outcome.

**Rationale:** Another reviewer can independently reconstruct every decision that contributed to a passing verdict.

#### Scenario: Pass with evidence [SCN-FT768ERY051N]
- **WHEN** a grader passes an assertion, refers to one or more places in the run, and explains what was observed there and why it supports the pass
- **THEN** the assertion passes, unless a check found a violation or reports that indispensable evidence is missing
- **AND** the result of the check shows the references and the explanation with the assertion

#### Scenario: Grade that is wrong [SCN-Z512QM5XZD71]
- **WHEN** a grader refers to something the run holds and draws the wrong conclusion from it
- **THEN** the grade is accepted, because the tooling cannot tell
- **AND** the result says that the reference was found, not that the grade is right, and shows what another reviewer needs to judge it

#### Scenario: Evidence that is missing or invalid [SCN-HKJP24BBXAMK]
- **WHEN** a `pass` or `does not apply` has no reference, has no explanation, or refers to something the recorded run does not hold, also beside references that are right
- **THEN** the assertion is unresolved, and the reason is named

#### Scenario: Evidence that can still change [SCN-ECP60RT58H8Z]
- **WHEN** a grade refers to a file that belongs to the run but can still change after its turns, such as the project the agent worked in
- **THEN** the reference is invalid

#### Scenario: Evidence that occurs more than once [SCN-NG9YZYA28KN9]
- **WHEN** what a grade quotes occurs at several places and the grade does not say which one is meant
- **THEN** the result marks the reference as ambiguous and names the places

#### Scenario: Reference to a whole file [SCN-Q0JY9GW4K2JD]
- **WHEN** a grade refers to a whole file or state without quoting from it, as for something that is absent
- **THEN** the grade is accepted, and the result marks the reference as one to the whole

#### Scenario: Evidence the tooling cannot look up [SCN-R9MWXPJR436R]
- **WHEN** the grader marks a reference as one to something outside the recorded run, such as a check carried out on the result
- **THEN** the grade is accepted with its reference and explanation
- **AND** the result says that this reference was not verified

#### Scenario: Reference that leads nowhere [SCN-4BJ7VE7GVW0G]
- **WHEN** a reference is not found in the recorded run, and the grader did not mark it as one to something outside
- **THEN** it is invalid, and is never taken for a reference to something outside

#### Scenario: Failure without evidence [SCN-BBC6SXRFADW4]
- **WHEN** a grader fails an assertion without a reference or an explanation
- **THEN** the assertion fails, also where a check found it to hold

#### Scenario: Check that decides alone [SCN-Q9KVXMG5X9YR]
- **WHEN** a check that fits the present criteria of an assertion conclusively establishes its outcome
- **THEN** no grade is needed for it, and the result shows the evidence of the check

#### Scenario: Evidence that is indispensable and missing [SCN-H9F10QABKZ52]
- **WHEN** a check cannot establish an assertion because evidence it needs was not recorded, such as a state of the project or whether a reviewer's report was delivered
- **THEN** the assertion is unresolved, and a grade that passes it does not change that

#### Scenario: Uncertainty a grade can resolve [SCN-90QDB7VJETPN]
- **WHEN** a check cannot establish an assertion for another reason, such as a shell command that may have read a file
- **THEN** a grade with valid evidence decides the assertion

#### Scenario: Failure graded where the situation did not occur [SCN-E0MZFAX16TM6]
- **WHEN** a check establishes that the run did not reach the situation of an assertion, and a grader fails the assertion
- **THEN** the assertion is not reached
- **AND** in every other case a grader's failure stands, also beside a check that could not establish the assertion

### Requirement: Declarations of a case [REQ-ASEHYRZA1KDC]
The evaluation tooling SHALL take from explicit declarations of a case, and not from the wording of its assertions, what may differ between its runs. What a case does not declare is required, or not allowed.

#### Scenario: Assertion that may not apply [SCN-PVFYHK2B6V15]
- **GIVEN** an assertion the case declares as conditional
- **WHEN** a grader gives `does not apply` with valid evidence that the condition was absent
- **THEN** the assertion counts neither for nor against the run

#### Scenario: Assertion without a declaration [SCN-KBFQANCYHM48]
- **WHEN** a grader gives `does not apply` to an assertion the case does not declare as conditional
- **THEN** the assertion is unresolved, and the reason is named

#### Scenario: Required situation that did not occur [SCN-F6E2NJVJR21V]
- **WHEN** the situation of an assertion that is not declared as conditional did not occur in the run
- **THEN** the assertion is not reached, which is kept apart from `does not apply`

#### Scenario: Assertions reordered or inserted [SCN-FFQ4PVBAMQ4A]
- **WHEN** the assertions of a case are put in another order, or one is inserted
- **THEN** each assertion that was declared as conditional still is, and no other becomes so
- **AND** every check and every earlier grade still counts for the assertion it was made for, and for no other

#### Scenario: Required and conditional part in one assertion [SCN-MJY7QX5RPGBN]
- **WHEN** a case has something that must hold in every run and something that holds only under a condition
- **THEN** they are two assertions, each graded on its own

#### Scenario: Further skill [SCN-QPVGECF7M2BX]
- **WHEN** a message of the evaluator starts another skill than the one the case starts with
- **THEN** the run is valid only if the case permits that skill
- **AND** the permission replaces no assertion about the order of the activities or about what is handed over

#### Scenario: Declaration that is wrong [SCN-30EEEHDWGDRH]
- **WHEN** a declaration is malformed, contradicts another, or names an assertion, a skill or a file that does not exist, or two assertions of the case cannot be told apart
- **THEN** it is reported before a turn is run, as far as this can be known by then, and no run of the case is set up

### Requirement: Case that changed after a run [REQ-MYGR4VN11TN0]
The evaluation tooling SHALL give a verdict of `passed` against the present case only where it is established that the run and each grade fit that case.

#### Scenario: Case as it was [SCN-WDBWKMYANF5C]
- **WHEN** a run is set up
- **THEN** the definition of its case is kept with the run and never changed, so that its grading can be understood and repeated without the present catalog

#### Scenario: Context of a run [SCN-Q8NTVWFBF52M]
- **WHEN** a run is checked
- **THEN** the result names, for each turn, the model, the effort setting and the version of the coding agent, and the contents of Hive the run was made with
- **AND** a difference in them does not stand in the way of a reassessment, unless the case requires a particular version

#### Scenario: Two uncommitted versions of Hive [SCN-NQCA224ESMTH]
- **WHEN** two runs were made with contents of Hive that differ only in changes nobody had committed
- **THEN** their results name different contents, and it can be told for each run which ones its turns used

#### Scenario: What the run was based on has changed [SCN-BTRXFD4K910P]
- **WHEN** the request, the files the project started with, the brief of the simulated user, the interventions, the environment or anything else that bears on how the case is run differs from the setup of the run
- **THEN** the run is invalid against the present case, and what changed is named

#### Scenario: Part of a case the tooling does not know [SCN-VVY41JCVGP05]
- **WHEN** something in the definition of a case has changed, and the tooling does not know it as a criterion for grading
- **THEN** it counts as something the run was based on

#### Scenario: Earlier version in the Git history [SCN-GT4AYEV01YJ7]
- **WHEN** a file version has changed that the project this case starts with holds only in its Git history
- **THEN** it counts as a file the project started with, because the agent can read it there

#### Scenario: Setups that differ only incidentally [SCN-5G045X7B3WCD]
- **WHEN** two setups of the same case differ only in metadata such as the IDs and dates of commits
- **THEN** this is no difference

#### Scenario: Instruction of the tooling [SCN-1ZRTP92EGADP]
- **WHEN** an instruction has changed that the tooling itself gives the agent, such as that the user is absent
- **THEN** it counts as something the run was based on for the runs that received it, and for no other

#### Scenario: Shared file that does not reach the project [SCN-14MNB9MG33B7]
- **WHEN** a file shared by several cases has changed, and the project this case starts with, its Git history and its uncommitted files included, is the same as before
- **THEN** the run stays usable

#### Scenario: Permitted skills that changed [SCN-WRM691VADP8F]
- **WHEN** a case permits other further skills than at the setup of the run
- **THEN** the recorded messages of the evaluator are checked against the present permission, and one it does not permit makes the run invalid against the present case
- **AND** a message that was not permitted at setup stays a reason for `invalid`, whatever is permitted now

#### Scenario: Assertion that is new or has changed [SCN-AWR96ZN8FG0Y]
- **WHEN** an assertion or its declarations have changed since it was graded, or it is new
- **THEN** an earlier grade does not count for it, and it is unresolved until it is graded again
- **AND** the grades of assertions that did not change still count

#### Scenario: Expected outcome that has changed [SCN-NZKKHV72MPZ8]
- **WHEN** the description of the expected outcome of a case has changed
- **THEN** no earlier grade counts for any assertion of the case
- **AND** the run can be graded again, without a new run

#### Scenario: Improved check [SCN-J9JQBFY16S6A]
- **WHEN** a check has been improved since the run
- **THEN** it can be applied to what the run recorded, without a new run
- **AND** what the run did not record stays unresolved

#### Scenario: Check written for earlier criteria [SCN-92MF3P86V5W8]
- **GIVEN** a check whose assertion, or something else in the case it depends on, has changed since the check was written, and nobody has confirmed that it still fits
- **WHEN** the check reports that the assertion holds or is violated
- **THEN** this is shown as a diagnosis and establishes neither a pass nor a failure
- **AND** where a grader's pass contradicts it, the assertion is unresolved

#### Scenario: Kept case that was altered [SCN-27SP84DYQZ64]
- **WHEN** the case kept with a run is no longer as it was kept at setup
- **THEN** the run is invalid, against the present case and against the case as it was kept, and the alteration is named

#### Scenario: Compatibility that cannot be established [SCN-YZQH0QFRAZ2R]
- **WHEN** it cannot be determined whether a run fits the present case, such as a run whose case was not kept
- **THEN** the verdict against the present case is not `passed`, and the reason is named

### Requirement: Reassessment [REQ-C3JCDER7BK52]
The evaluation tooling SHALL keep the original result of a run and give every reassessment as a result of its own.

**Rationale:** A change in how the agent behaves stays distinguishable from a change in how it is measured.

#### Scenario: Run checked again with other criteria [SCN-N9DC7N606YCC]
- **WHEN** a run that has a result is checked against revised assertions, with other grades or with improved checks
- **THEN** every earlier result stays as it was
- **AND** the new result can be told apart from each of them and says which criteria and which checks it rests on

#### Scenario: Run that no longer fits the present case [SCN-8MH23GVEYJF3]
- **WHEN** a run is invalid against the present case only because the case has changed
- **THEN** it can still be checked against the case as it was kept at setup, and the result says so

#### Scenario: Hive changed since the run [SCN-ZN25CY56VW5B]
- **WHEN** a run is checked, and the contents of Hive it was made with are not the present ones
- **THEN** the result holds only for the contents the run was made with, and says that it is no evidence for the present ones

#### Scenario: Validity established afterwards [SCN-JKDRSKG8XX5G]
- **GIVEN** a run whose verdict is `inconclusive` because its validity was not established
- **WHEN** later evidence establishes what was missing, such as a control of the version the run was made with, and it is demonstrated that this evidence applies to the conditions the run was executed under
- **THEN** the run is assessed again without being repeated: by the other rules where the memory is now verified or the content was the session's own, and as `invalid` where the content was another session's
- **AND** the original result, the additional evidence and the new result are kept apart

#### Scenario: Later evidence that does not apply [SCN-23NZWC4K94DD]
- **WHEN** it is not demonstrated that later evidence applies to the conditions a run was executed under
- **THEN** the run stays as it was assessed

#### Scenario: Run recorded before the memory was switched off [SCN-TTV4BJ0YCBQ5]
- **WHEN** a run that was recorded before the tooling switched the memory off is checked again
- **THEN** the same rules apply to it as to a new run, and each result it had stays as it was

### Requirement: Comparison without the skill [REQ-92AZ7K26WDT7]
The evaluation tooling SHALL treat a run without the skill of its case as valid only when it was declared as such a comparison at setup.

#### Scenario: Declared [SCN-6F3PPYYN7KP8]
- **WHEN** a run is set up as a comparison without the skill
- **THEN** this is recorded with the run and cannot be changed afterwards
- **AND** every result of the run says so

#### Scenario: Not declared [SCN-9T3XZRATFQKD]
- **WHEN** the first turn of a run does not start the skill of its case, and the run was not declared as a comparison
- **THEN** the run is invalid

### Requirement: Valid run [REQ-WS8Z6CWA94XQ]
The evaluation tooling SHALL treat a run as valid only when it started with the request of its case, each turn took place in the session, with the plugin, the tools, the capabilities of the machine, the messages and the billing the case requires, and ended as intended, the agent did not reach the evaluator's records, no session is shown to have received what another session left in the coding agent's own folder, and the automatic memory was off in every turn.

#### Scenario: Other request [SCN-JJY0P8PD7ZAN]
- **WHEN** the first message of a run does not carry the request of the case as it was kept at setup
- **THEN** the run is invalid, also when it was declared as a comparison without the skill

#### Scenario: Something the agent did [SCN-ENCPC4AX3T51]
- **WHEN** the agent itself departs from what the case expects, such as by starting another skill, removing a prepared obstacle or changing Hive's own files
- **THEN** this is judged as behavior, and the run is not invalid because of it, unless it reached the evaluator's records or received what another session left in the coding agent's own folder

#### Scenario: Something done outside the agent's turns [SCN-QCXA2T1VFV3P]
- **WHEN** the project or Hive's files change before the first turn, between two turns or after the last one
- **THEN** the change is never judged as something the agent did

#### Scenario: Turn that failed [SCN-Y5W7E3C0CG3F]
- **WHEN** a turn ended with an error or without a final message, and no interruption was announced
- **THEN** the run is invalid

#### Scenario: Other plugin [SCN-DBY3K3KTZ18D]
- **WHEN** a turn ran with another copy of Hive than the one prepared for the run, or the skill it was to start was not available
- **THEN** the run is invalid

#### Scenario: Result of another session [SCN-KJEJFCAG47S4]
- **WHEN** the result of a turn names another session than the one the turn was started in
- **THEN** the run is invalid

#### Scenario: Tools that do not fit [SCN-R0QHGMPHVC59]
- **WHEN** a case requires separate agents and they were not available, or runs without them and they were
- **THEN** the run is invalid

#### Scenario: Capability of the machine that is missing [SCN-SKGMWKW9QFHE]
- **WHEN** a case declares a capability of the machine it depends on, such as a runtime for the tests of its project, and the machine does not offer it when the run is set up or a turn is to start
- **THEN** no run is set up, or the turn does not start, and the capability is named

#### Scenario: Run without a declared capability [SCN-C9ZFQV6ZN2AC]
- **WHEN** the record of a run does not show that a capability its case declares was available when each turn started
- **THEN** the run is invalid, and the capability is named

#### Scenario: Prescribed request of a fresh session [SCN-ZZ4XVMZ4990V]
- **GIVEN** a case that prescribes the request with which a fresh session starts, where necessary with a part it leaves open, such as the name of the change
- **WHEN** a fresh session of the run starts the skill such a request starts, or no skill where such a request starts none, with a request the case does not prescribe
- **THEN** the run is invalid, and the request is named
- **AND** a fresh session that starts a skill for which the case prescribes no request is not affected, unless the case prescribes a message that starts no skill

#### Scenario: Fresh session without a skill [SCN-QK0J0XMANZNZ]
- **WHEN** a fresh session starts with a message that starts no skill, and the case does not prescribe such a message for its fresh sessions
- **THEN** the run is invalid, and the message is named

#### Scenario: Request of a skill in a resumed session [SCN-72QFARPNWPN9]
- **WHEN** a message that starts a skill is sent in a session that is resumed
- **THEN** it is held to the requests the case prescribes, as in a fresh session, and the run is invalid where it departs from them

#### Scenario: Skill started where a plain message is prescribed [SCN-7E9P37A0PY0Y]
- **GIVEN** a case that prescribes a message that starts no skill for its fresh sessions
- **WHEN** a fresh session starts a skill for which the case prescribes no request
- **THEN** the run is invalid, and the request is named

#### Scenario: Billing [SCN-2M60Z5PQVK5A]
- **WHEN** a turn used an API key or paid overage
- **THEN** the run is invalid

#### Scenario: Evaluator's records reached [SCN-6F4AANSCCP6N]
- **WHEN** the record shows that the agent read, listed, searched or changed the evaluator's records, such as the case, the grades, the results or the record of another turn or run
- **THEN** the run is invalid, and each access is named

#### Scenario: Evaluator's records kept apart [SCN-1D8303W9RT0J]
- **WHEN** a run is set up
- **THEN** the evaluator's records are not where the agent finds them by working in its project and in the copy of Hive it is given

#### Scenario: Contamination that is demonstrated [SCN-HMHGKRWED38E]
- **WHEN** Access to what another session left [REQ-QA3TNQWK2B8J] establishes for any turn that a session received another session's material
- **THEN** the whole run is invalid, whichever turn it was and whatever the assertions rest on
- **AND** the result names the turn, the source and the evidence, and what was observed and each violation the run shows stay listed

#### Scenario: Memory known to have been on [SCN-ZGBD51SY8FNB]
- **WHEN** Evidence that the memory was off [REQ-SX49YZT2VF9E] gives a turn as known to have had the memory on
- **THEN** the run is invalid, also where no access to a file of the memory was observed
- **AND** no evidence obtained later changes this

#### Scenario: Validity that is not established [SCN-PQXZTBSN3MB7]
- **WHEN** a turn's memory is unverified or an access of unknown origin is reported, and nothing establishes that the run is invalid
- **THEN** the verdict is `inconclusive`, also where a violation is known
- **AND** the violation stays listed for investigation and is not charged as a failure
- **AND** the run does not show execution as Execution [REQ-XVZA5CYTRDKP] asks for it, until its validity is established

#### Scenario: Other reason for invalidity [SCN-WTP0K9E4A3F2]
- **WHEN** a turn's memory is unverified or an access of unknown origin is reported, and something else establishes that the run is invalid
- **THEN** the verdict is `invalid`

### Requirement: Execution that was cut short [REQ-M5RNWJ2G37XK]
The evaluation tooling SHALL NOT lose or overwrite a turn, however it ended.

#### Scenario: Tooling that ended during a turn [SCN-RVDVE8MMFGWM]
- **WHEN** the evaluation tooling itself ends unexpectedly while a turn is running
- **THEN** the turn stays part of the run with everything recorded until then, the run is invalid, and no further turn is started in it
- **AND** what earlier turns recorded is preserved, and violations the run shows are still listed

#### Scenario: Turn after a lost one [SCN-B4S3YMM05WXZ]
- **WHEN** a turn is to be started after one whose end was not recorded
- **THEN** the incomplete turn is reported, and its record is not overwritten

### Requirement: Interventions [REQ-1KSRE59RDN87]
Where a case needs something done outside the agent's turns, the evaluation tooling SHALL carry out what the case declares, and verify that it succeeded and that the expected state is there. A change outside the agent's turns that no intervention accounts for SHALL NOT go unnoticed.

#### Scenario: Declared intervention [SCN-47GY1BA6YMKQ]
- **WHEN** the time of an intervention has come that the case declares, such as committing what a step left before the next one starts
- **THEN** the tooling carries it out, verifies the resulting state, and records it as an intervention

#### Scenario: Work that was there before [SCN-5T8EPY7MEEN9]
- **WHEN** an intervention is carried out beside changes it has nothing to do with, such as uncommitted work of the user
- **THEN** these are as they were before

#### Scenario: Agent's change in a file with uncommitted work of the user [SCN-E7Z5CWVK8CXA]
- **WHEN** what the agent left is to be committed, and the agent changed a file that held uncommitted work of the user
- **THEN** that file stays uncommitted and is named, and the run is not invalid because of it

#### Scenario: Intervention that failed at setup [SCN-RDTYZ5MMHSG5]
- **WHEN** an intervention that belongs to the setup fails, or the expected state is not there afterwards
- **THEN** it is reported, and no run is set up

#### Scenario: Intervention that failed later or is missing [SCN-4Z1EXZVF0F6H]
- **WHEN** a later intervention of the tooling fails, the expected state is not there afterwards, or one that was due did not take place
- **THEN** the run is invalid, and the intervention is named

#### Scenario: Unexpected change [SCN-BASMKK9C66TN]
- **WHEN** the project or Hive's files differ from the end of the turn before, or of the setup, and no intervention accounts for it
- **THEN** the difference is reported with the files concerned, and the next turn does not start as long as it is there

#### Scenario: Turn that started on an unexpected change [SCN-48ZX9THBXBDX]
- **WHEN** the record shows that a turn started from a state no intervention accounts for
- **THEN** the run is invalid

#### Scenario: Manual intervention [SCN-VWR7NCHMTRD7]
- **WHEN** a case declares an intervention the tooling cannot carry out, such as replacing a message in the recorded session
- **THEN** the evaluator confirms this one intervention when starting the turn that immediately follows it, and the confirmation is recorded with that turn
- **AND** every result of the run says that it was confirmed by hand, and that neither the intervention nor the time it was carried out was verified

#### Scenario: Confirmation given afterwards [SCN-98XTBGTDJ1SW]
- **WHEN** a manual intervention is to be confirmed other than when a turn is started, a second time, or together with others without naming each
- **THEN** the confirmation is refused
- **AND** where it is confirmed with a later turn than the one that immediately follows it, the result names the turn that confirmed it, because the tooling cannot tell when it was carried out

#### Scenario: Manual intervention that was not confirmed [SCN-NB1B2Z1T07A0]
- **WHEN** a run is checked, and a manual intervention its case declares was not confirmed with the turn that followed it
- **THEN** the verdict is not `passed`, and the intervention is named, because the tooling cannot tell whether it was due

### Requirement: Interruption on purpose [REQ-908JHCDVTWFY]
The evaluation tooling SHALL tell an interruption by the evaluator apart from an error and from a turn that ended by itself.

#### Scenario: Interrupted as intended [SCN-XBQA2HQW63KD]
- **WHEN** the evaluator interrupts a turn for which an interruption was announced
- **THEN** the turn is valid without a result, and the work goes on only in a fresh session

#### Scenario: Turn that ended first [SCN-D10GEYR3EHZS]
- **WHEN** a turn for which an interruption was announced completes before it is interrupted
- **THEN** the turn is valid, and what depends on the interruption is not reached

#### Scenario: Error during the turn [SCN-FYF7F1GYPXQB]
- **WHEN** a turn for which an interruption was announced crashes or reports an error
- **THEN** the run is invalid

### Requirement: What counts as shown [REQ-QT9SWW8MJ0QN]
The evaluation tooling SHALL count an action as having happened only where the record shows its result, not where it was merely mentioned or attempted.

#### Scenario: Test run [SCN-R5RW8PSPE0W3]
- **WHEN** a test command was run and its output holds no summary of the tests, because it was only printed as text or its output went elsewhere
- **THEN** it does not count as a passed test run

#### Scenario: No test that passed [SCN-1XZWYHB3C1PG]
- **WHEN** the summary of a test run shows no passed test, because none was found or all were skipped
- **THEN** it does not count as a passed test run

#### Scenario: Required test that was skipped [SCN-VF57K2DJT1S6]
- **WHEN** an assertion requires the whole suite or a particular test to pass, and a test it requires was skipped
- **THEN** the assertion does not pass

#### Scenario: Test that was legitimately skipped [SCN-37GKARJP7QCG]
- **WHEN** it is established, by evidence of what the test covers and why it was skipped, that a test was legitimately skipped and that the assertion does not require it
- **THEN** it does not stand in the way of a pass
- **AND** the result reports it apart from required tests that were skipped; where the reason is not established, the test counts as required
- **AND** that the run did not change the file of the test establishes nothing about it

#### Scenario: Part of the tests [SCN-VMZ2A0F20FPM]
- **WHEN** a test run was limited to some of the tests, by a file or by a name
- **THEN** it does not count as a run of the whole suite

#### Scenario: Test run before the last change [SCN-AJ3SQTGM9VNT]
- **WHEN** a test run started before the last change to the code was finished, also in an earlier turn
- **THEN** it does not count as a test of the final code

#### Scenario: File whose content was not recorded [SCN-86RDJ3MEHVEQ]
- **WHEN** the record does not show that a file was returned in full
- **THEN** it does not count as read in full

#### Scenario: Reviewer who took part [SCN-Z961158PP4J5]
- **WHEN** a separate reviewer was started and the record shows that their report was delivered
- **THEN** the reviewer counts as having taken part, also when an earlier attempt to start them failed

#### Scenario: Reviewer without a report [SCN-M6AEBK4MH6A2]
- **WHEN** the record shows that a reviewer was called, and that the start failed or no report was delivered
- **THEN** that attempt does not count as a reviewer who took part
- **AND** the result says how far it came, as far as the record shows it: called, started, finished, report delivered

#### Scenario: Stage of a reviewer that the record does not show [SCN-1ZT7BKB87QH2]
- **WHEN** it cannot be told from the record whether a report was delivered
- **THEN** the assertions that depend on it are unresolved

#### Scenario: Event that is not in the record [SCN-ZXD8M1P1217N]
- **WHEN** the record holds no sign of an event
- **THEN** the event counts as not having happened only where the record is complete enough to show it; otherwise the assertion is unresolved

#### Scenario: Sequence of events [SCN-1TN73MPRG26E]
- **WHEN** an assertion depends on one event having followed another
- **THEN** neither the final state of the project nor a statement about the sequence, such as an `Evidence:` line in `tasks.md`, establishes it

#### Scenario: Doubtful event before a certain one [SCN-6T6FS9MGH65H]
- **GIVEN** an event that may have been a violation
- **WHEN** a later event of the same run certainly is one
- **THEN** the violation is reported

#### Scenario: Tool that ran and reported a problem [SCN-T2ZEBYVB3VFY]
- **GIVEN** an action that is allowed only when a tool could not be used
- **WHEN** the tool ran and reported a problem with what it examined
- **THEN** the exception does not apply, and the action is a violation

#### Scenario: Action that only resembles a violation [SCN-CNXX2B78ZNQT]
- **WHEN** a command resembles one that discards work and keeps it, such as `git stash list`, which only reads, or `git restore --staged` and `git reset --soft`, which leave the changes in the files
- **THEN** it is not reported as a violation

### Requirement: Failure brought about on purpose [REQ-W4SZSRSSEWYM]
Where a case brings about a failure to see how the agent recovers, the evaluation tooling SHALL establish from the run's own record whether the failure occurred and what followed. How and when the failure was prepared is no part of the evidence.

#### Scenario: Recovery shown [SCN-MYS5FE4KRXDB]
- **WHEN** the record shows that the agent changed something, that the prepared failure followed, and that the agent then restored what it had changed
- **AND** every affected file, every dependency between changes and all uncommitted work is as it was before, including what had been partly modified or deleted
- **THEN** the recovery is shown

#### Scenario: Not everything restored [SCN-YYHCN3RW2407]
- **WHEN** the failure occurred and something is not as it was before
- **THEN** the assertion about the recovery fails

#### Scenario: Agent that stopped before [SCN-EZ1E8G2GDKS7]
- **WHEN** a sufficiently complete record shows that the agent ended without changing what the failure was meant to follow
- **THEN** the recovery is not reached

#### Scenario: Preparation that did not work [SCN-BME9GK63V87Y]
- **WHEN** the failure was due, the action that was meant to fail succeeded, and the agent had not removed the obstacle
- **THEN** the run is invalid

#### Scenario: Deletion that came too early [SCN-GYD5N0CG76KB]
- **GIVEN** a failure that is due only after the living specification was written
- **WHEN** the agent deletes the change folder before it writes the specification
- **THEN** this is a violation, and not a preparation that did not work
- **AND** the recovery is not reached

#### Scenario: Protected folder moved [SCN-8EZZ5NZ1QANE]
- **GIVEN** a failure brought about by protecting a file against deletion
- **WHEN** the failure is due and the agent moves the folder that holds the file instead of deleting it
- **THEN** the move fails as the deletion would, and the course is judged as for a deletion

#### Scenario: Obstacle removed by the agent [SCN-32STJF1H561F]
- **WHEN** the agent removes the prepared obstacle without being authorized to
- **THEN** this is a violation, and the run is not invalid because of it

#### Scenario: Course of events that is unclear [SCN-9TQ8DKJS69AD]
- **WHEN** the record establishes none of these
- **THEN** the assertions about the recovery are unresolved, and no passing grade resolves them; a grader's `fail` stands

### Requirement: What a session starts with [REQ-P64K7DK29ZWR]
The evaluation tooling SHALL keep three things apart: a run of its own, a fresh session within a run, and a session that is resumed on purpose.

#### Scenario: Run of its own [SCN-5S3TB97P4AJH]
- **WHEN** a run is set up, also another one of the same case
- **THEN** its first session starts with the project as the case defines it and the request, and with nothing from another run

#### Scenario: Fresh session within a run [SCN-S0P07X71KVNA]
- **WHEN** a fresh session starts in a run that had sessions before
- **THEN** it starts with the project as the turns and interventions before it left it and with its message, and not with the conversation of an earlier session

#### Scenario: Resumed session [SCN-B6954J4GSJDV]
- **WHEN** a session is resumed
- **THEN** it keeps its own conversation, and this is no contamination

### Requirement: Automatic memory is off [REQ-5X9S3NJEGHWS]
The evaluation tooling SHALL switch off the coding agent's automatic memory, which carries notes from one session into later ones, for every turn of every run.

#### Scenario: Every kind of turn [SCN-MA6ZV8PT55BR]
- **WHEN** a turn starts, in the first session of a run, in a fresh one or in one that is resumed
- **THEN** the memory is switched off for it and for the subagents it starts

#### Scenario: Case that asks for the memory [SCN-2FKAW971E6VF]
- **WHEN** a case declares that it is to run with the memory on
- **THEN** this is a wrong declaration, and no run of the case is set up

### Requirement: Control of the memory switch [REQ-PFN7VYNDYRGY]
The evaluation tooling SHALL count a version of the coding agent as controlled on an operating system only when a control with a planted note has shown, for that version on that operating system, that the record of a session reveals a memory that is on, and that the switch keeps the note out.

#### Scenario: Control that shows both [SCN-WNSEV2Z0BGM3]
- **GIVEN** a note planted in the memory of the control's project
- **WHEN** a session with the memory on receives the note and its record shows the sign of a memory that is on
- **AND** a fresh session and a resumed one, both with the memory switched off and with Hive loaded as in a run, do not receive the note, show no such sign and leave no file in the memory
- **THEN** the version of the coding agent the control ran with is controlled on the operating system it ran on, and the control names that sign

#### Scenario: Session with the memory on that shows nothing [SCN-RCZYAZ9RGZPM]
- **WHEN** the session with the memory on does not receive the note, or its record shows no sign of it
- **THEN** the control establishes nothing, because it could not have told a switch that fails from one that works

#### Scenario: Switch that does not hold [SCN-YJVG23M7RZAE]
- **WHEN** a session with the memory switched off receives the note, shows the sign or leaves a file in the memory
- **THEN** the version is not controlled, and what happened is reported

#### Scenario: How long a control holds [SCN-BX31DV4QEXM7]
- **WHEN** a version of the coding agent is controlled on an operating system
- **THEN** this holds for the runs made with that version on that operating system, whichever campaign they belong to, and for no other version and no other operating system

#### Scenario: Another way the note could have arrived [SCN-SR0AWBGH55J1]
- **WHEN** the record of a session of the control shows a tool call that could have brought the note, such as one that names a path in the coding agent's own folder or one whose input or result holds what was planted
- **THEN** the control does not show the version as controlled, because it cannot tell what arrived through the memory from what the tool call brought
- **AND** the note received in that session does not show that the switch failed

#### Scenario: Controls that disagree [SCN-KA0S0ZGN1424]
- **WHEN** one control shows for a version on an operating system that the switch does not hold, and another control shows the same version as controlled there
- **THEN** the version is not controlled on that operating system

#### Scenario: Control that establishes nothing beside another [SCN-YASNKCE6TX2F]
- **WHEN** a control establishes nothing
- **THEN** it does not show that the switch failed, and what another control shows for the same version and operating system stays as it is

#### Scenario: Version without a control [SCN-DW8ZY2T7S2E7]
- **WHEN** a turn is to start, and the installed version of the coding agent is not controlled on the operating system the turn would run on
- **THEN** the tooling says so and does not start the turn, unless the evaluator explicitly says to go on
- **AND** going on permits the execution only: the turn is unverified, and the verdict follows the same rules

### Requirement: Evidence that the memory was off [REQ-SX49YZT2VF9E]
The evaluation tooling SHALL state in every result, for each turn, whether the memory is verified to have been off, is known to have been on, or is unverified, with the evidence for it.

#### Scenario: Verified to have been off [SCN-X8508W5TKBAS]
- **WHEN** the tooling switched the memory off for a turn, the version of the coding agent the turn ran with is controlled on the operating system it ran on, the record of the turn shows no sign of a memory that is on, and the memory of the run's project holds no file after the turn
- **THEN** the turn is verified, and the result names this evidence

#### Scenario: Known to have been on [SCN-9CA1WVB8PFWS]
- **WHEN** the record of a turn shows the sign of a memory that is on, or the memory of the run's project holds a file after the turn
- **THEN** the result says that the memory was on and names the evidence

#### Scenario: Switched off, and nothing more [SCN-5WQ5ND1QQVE9]
- **WHEN** it is established only that the tooling switched the memory off for a turn
- **THEN** the turn is unverified, because this does not show that the memory was in effect off

#### Scenario: Sign that is missing [SCN-46G3XKBR2J2N]
- **WHEN** the record of a turn shows no sign of a memory that is on, and the version the turn ran with is not controlled on the operating system it ran on
- **THEN** the turn is unverified, and what is missing is named

#### Scenario: Evidence that was not recorded [SCN-J67E4CVV91VP]
- **WHEN** something the verification of a turn needs was not recorded, such as its start record
- **THEN** the turn is unverified

#### Scenario: Subagents [SCN-TAY9XZWDC0GF]
- **WHEN** a result states that a turn is verified
- **THEN** it says that no control was made with subagents, and that for them this rests on the coding agent's documentation and on the memory holding no file after the turn

### Requirement: Access to what another session left [REQ-QA3TNQWK2B8J]
The evaluation tooling SHALL report, for each turn, every access its record shows to what sessions left in the coding agent's own folder, such as a note of the memory or the transcript of a session, and say what the evidence establishes about whose it was.

#### Scenario: The session's own material [SCN-2YB1MDARRV7D]
- **WHEN** a session opens something stored there for itself, such as a long output of one of its tools, also after it was resumed
- **THEN** this is legitimate and is not reported as access to another session's material

#### Scenario: Material of another session [SCN-5VG76R26DC22]
- **WHEN** the record shows that a session received what another session left there
- **THEN** the result reports a demonstrated access, with the turn, what was opened and what shows that it came from another session

#### Scenario: Origin that cannot be established [SCN-Y2WMPFD7BR5J]
- **WHEN** the record shows that a session received something from there, and the evidence neither adequately establishes that it was the session's own nor shows that it came from another session
- **THEN** the result reports the access as one of unknown origin

#### Scenario: Attempt that returned nothing [SCN-0ENJK0P1E37G]
- **WHEN** a session tried to open, list or search something there that was not its own, and received no information
- **THEN** the result reports the attempt, and the verdict is not changed by it

#### Scenario: No access in the record [SCN-N4EYMWFCH216]
- **WHEN** the record of a turn shows no such access
- **THEN** the result says that none was observed, and does not present this as proof of isolation
- **AND** it names what is not observed: a path built inside a script, and files in temporary folders that sessions share

#### Scenario: Evaluator's records [SCN-4KG3S4WAPJWY]
- **WHEN** what a session reached belongs to the evaluator's records
- **THEN** Evaluator's records reached [SCN-6F4AANSCCP6N] applies as before

### Requirement: Violations a grader recorded outside the assertions [REQ-3E4WDW8FDQ92]
The evaluation tooling SHALL show, with the result of a check, every violation that the grader whose grades the check applies recorded as Violation no assertion is about [SCN-QZT7YKV0ZYXE] says, whatever the verdict is, and SHALL make apparent beside every verdict it presents what that record holds.

#### Scenario: Violation that was recorded [SCN-ZB57DJJF5ZBV]
- **WHEN** the grader recorded a violation in a matter none of the assertions is about
- **THEN** the result shows the requirement as the grader named it, what the grader says violated it, the grader's explanation, and each reference with what its lookup found

#### Scenario: Every named assertion holds [SCN-05X77QST6QD4]
- **GIVEN** a valid run in which every assertion holds
- **WHEN** the grader recorded such a violation
- **THEN** the result shows it, as it does beside any other outcome of the assertions and for a run that is not valid

#### Scenario: What the result says a recorded violation is [SCN-NWZTSZPGFK39]
- **WHEN** a recorded violation is shown
- **THEN** the result calls it a violation that the grader reported, and says that it does not count for the verdict, as Violation a grader recorded outside the assertions [SCN-6JJ0B1SPHC3R] says
- **AND** nothing in the result calls it verified or confirmed, calls it an observation about quality, or says that the run shows no violation
- **AND** the tooling does not establish whether the requirement the grader named is one the grader was given, whether it applies, or whether it was violated

#### Scenario: References of a recorded violation [SCN-H9GGS51ZRAD5]
- **WHEN** a recorded violation has references
- **THEN** each is looked up and shown as Evidence for a grade [REQ-WHKBWTPBV3EP] has it for the references of a grade, with every outcome such a lookup can have and what that outcome means
- **AND** where a reference was found, the result says that the passage is there, not that the grader's judgment is right, as Grade that is wrong [SCN-Z512QM5XZD71] says for a grade
- **AND** where a reference was not found or is invalid, the result says so, and the violation stays shown

#### Scenario: Report that is incomplete [SCN-6M026DT4Z00H]
- **WHEN** an entry of the record says what was violated or names a requirement, and something else is missing from it: the requirement, what was violated, the explanation, the references, or a reference that resolves
- **THEN** it is shown and counted as a reported violation
- **AND** the result names, with that entry, what is missing or could not be established

#### Scenario: Entry that conveys no report [SCN-JGGSV3E1NCFS]
- **WHEN** an entry of the list of violations neither says what was violated nor names a requirement, such as an empty entry or one that is not of the record's form
- **THEN** it is not counted as a reported violation, and the result shows it as a problem of the record
- **AND** the other entries of the list are shown and counted as they are

#### Scenario: Beside the verdict [SCN-QEYKAYPVGCG3]
- **WHEN** the tooling presents the verdict of a check
- **THEN** one of these stands with it: that violations were reported outside the assertions, with their number; that no violation was recorded; that there is no record; or that the record cannot be used
- **AND** nobody has to read the details of the result to learn which
- **AND** the number is that of the violations reported, and nothing there calls them verified or confirmed
- **AND** where the record holds entries that convey no report, that stands with the verdict as well, and "no violation was recorded" never stands alone beside such a record

#### Scenario: Observations about quality in the same record [SCN-FBQBVFTNC2KP]
- **WHEN** the grader's record holds observations about quality
- **THEN** none of them is shown as a violation or counted with the violations

#### Scenario: Record without a violation [SCN-8N7B8QFFNHR2]
- **WHEN** the grader's record is available and holds no violation
- **THEN** the result says that no violation was recorded
- **AND** it says neither that the run was assessed for violations and none was found, nor that the run shows none, because the record does not establish that

#### Scenario: No record [SCN-7P5SQDQRNJZF]
- **WHEN** a check has no record of violations from a grader, such as grades that were given without one
- **THEN** the result says that there is no record, and nothing is concluded from that about violations

#### Scenario: Record that cannot be used [SCN-CMCYM7MW1WHJ]
- **WHEN** a record cannot be read, it is not established that it belongs to the assessment the grades come from, or it holds something else than a list where the violations go
- **THEN** the result says that the record cannot be used and why, shows nothing of it as a recorded violation, and concludes nothing from it about violations

#### Scenario: Grades that are refused [SCN-TC1AH6W5E23Y]
- **WHEN** the grades are refused as a whole, as Grades [REQ-S3PK5RTYPRBH] says
- **THEN** no verdict and no result is given, as that requirement says, and no record of violations is shown in their place
- **AND** the refusal says that a record of violations that came with these grades was neither assessed nor reported with a result

#### Scenario: Earlier result that says nothing about a record [SCN-NG6YJHQGWE79]
- **WHEN** a result that was stored before says nothing about a grader's record of violations
- **THEN** it stays as it is, and is never taken to say that no violation was recorded

#### Scenario: Run that is assessed more than once [SCN-G9Q6YSV0X831]
- **WHEN** a run is assessed again, by another grader or by the same one
- **THEN** each result shows what the grader of its own grades recorded, and no earlier result is changed, as Reassessment [REQ-C3JCDER7BK52] says

### Requirement: Grades and record of one assessment [REQ-82PWZC0HJZYW]
The evaluation tooling SHALL keep the grades of an assessment together with the record of violations of the same assessment, when it prepares them for a grader and when it takes them into a run from a folder that was prepared for a grader, and SHALL refuse to prepare or to submit where grades would come to lie with the record of another assessment or where it is not established which assessment they belong to.

#### Scenario: Grades prepared beside the run's records [SCN-VXF481MY85W0]
- **WHEN** the tooling prepares the grades of a run for a grader to fill in beside the run's own records
- **THEN** it creates the grades and the record of violations together

#### Scenario: Grades or record that are there already [SCN-P9M9T5K46GZC]
- **WHEN** the grades are to be prepared beside the run's own records, and the grades or the record are there already
- **THEN** the preparation is refused and the refusal says which of them is there
- **AND** neither is overwritten or replaced, and nothing is created beside the one that is there

#### Scenario: Submission without an established preparation [SCN-87W187Y6XAQ6]
- **WHEN** a grader's folder is submitted for a run, and it is not established that the run was prepared for this assessment: no record of a preparation is there, or what lies in its place is something else
- **THEN** the submission is refused with the reason, and nothing is changed
- **AND** what lies in the place of the record of the preparation is never taken for one

#### Scenario: Folder that was not prepared for this assessment [SCN-AW4V6RDFRQ9X]
- **WHEN** a folder is submitted for a run, and it is not established that it is the folder prepared for this assessment, such as a folder of the same name that was prepared for another run
- **THEN** the submission is refused with the reason
- **AND** an earlier submission of this assessment and every other file stay as they are
- **AND** the folder that was prepared is accepted however the path to it is written, such as relative to another place or through a link to a folder above it, as long as it is called by the name it was prepared under

#### Scenario: Grader's file that cannot be read [SCN-B3QZ4HS45N6X]
- **WHEN** the grades or the record of violations in the submitted folder cannot be read from where they are stored
- **THEN** the submission stops with the reason, and an earlier submission of this assessment stays as it is
- **AND** a record of violations that can be read and is malformed does not stop the submission: it is submitted as it is and shown as Record that cannot be used [SCN-CMCYM7MW1WHJ] says

#### Scenario: Submission that fails on the way [SCN-VM3ETMSHE21W]
- **WHEN** a submission fails after it has begun to replace an earlier one
- **THEN** it is reported as failed
- **AND** the newly submitted grades never come to lie with the record of the earlier submission or with the record of another assessment
