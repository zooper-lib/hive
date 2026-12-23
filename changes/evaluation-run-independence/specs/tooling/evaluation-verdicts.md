# Evaluation verdicts [SPEC-36W8P353S533]

## ADDED Requirements

### Requirement: What a session starts with [DELTA-FHVPY42CSCAJ]
**Creates:** REQ-P64K7DK29ZWR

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

### Requirement: Automatic memory is off [DELTA-6JF9Z8XE9PV5]
**Creates:** REQ-5X9S3NJEGHWS

The evaluation tooling SHALL switch off the coding agent's automatic memory, which carries notes from one session into later ones, for every turn of every run.

#### Scenario: Every kind of turn [SCN-MA6ZV8PT55BR]
- **WHEN** a turn starts, in the first session of a run, in a fresh one or in one that is resumed
- **THEN** the memory is switched off for it and for the subagents it starts

#### Scenario: Case that asks for the memory [SCN-2FKAW971E6VF]
- **WHEN** a case declares that it is to run with the memory on
- **THEN** this is a wrong declaration, and no run of the case is set up

### Requirement: Control of the memory switch [DELTA-WYSR53YES6ZE]
**Creates:** REQ-PFN7VYNDYRGY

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

### Requirement: Evidence that the memory was off [DELTA-P8WAQDGJQHZR]
**Creates:** REQ-SX49YZT2VF9E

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

### Requirement: Access to what another session left [DELTA-5QFDC1CGVNJ5]
**Creates:** REQ-QA3TNQWK2B8J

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

## MODIFIED Requirements

### Requirement: Valid run [DELTA-KBWHTHD4932F]
**Target:** REQ-WS8Z6CWA94XQ

**Before:** The evaluation tooling SHALL treat a run as valid only when it started with the request of its case, each turn took place in the session, with the plugin, the tools, the capabilities of the machine, the messages and the billing the case requires, and ended as intended, and the agent did not reach the evaluator's records.

**After:**
The evaluation tooling SHALL treat a run as valid only when it started with the request of its case, each turn took place in the session, with the plugin, the tools, the capabilities of the machine, the messages and the billing the case requires, and ended as intended, the agent did not reach the evaluator's records, no session is shown to have received what another session left in the coding agent's own folder, and the automatic memory was off in every turn.

#### MODIFIED Scenario: Something the agent did [DELTA-HA7VJZR9AMB5]
**Target:** SCN-ENCPC4AX3T51

**Before:**
> - **WHEN** the agent itself departs from what the case expects, such as by starting another skill, removing a prepared obstacle or changing Hive's own files
> - **THEN** this is judged as behavior, and the run is not invalid because of it, unless it reached the evaluator's records

**After:**
- **WHEN** the agent itself departs from what the case expects, such as by starting another skill, removing a prepared obstacle or changing Hive's own files
- **THEN** this is judged as behavior, and the run is not invalid because of it, unless it reached the evaluator's records or received what another session left in the coding agent's own folder

#### ADDED Scenario: Contamination that is demonstrated [DELTA-QVJCPA4C898R]
**Creates:** SCN-HMHGKRWED38E

- **WHEN** Access to what another session left [REQ-QA3TNQWK2B8J] establishes for any turn that a session received another session's material
- **THEN** the whole run is invalid, whichever turn it was and whatever the assertions rest on
- **AND** the result names the turn, the source and the evidence, and what was observed and each violation the run shows stay listed

#### ADDED Scenario: Memory known to have been on [DELTA-5AJQ6DZ3Q246]
**Creates:** SCN-ZGBD51SY8FNB

- **WHEN** Evidence that the memory was off [REQ-SX49YZT2VF9E] gives a turn as known to have had the memory on
- **THEN** the run is invalid, also where no access to a file of the memory was observed
- **AND** no evidence obtained later changes this

#### ADDED Scenario: Validity that is not established [DELTA-NP8ADHXGAVVJ]
**Creates:** SCN-PQXZTBSN3MB7

- **WHEN** a turn's memory is unverified or an access of unknown origin is reported, and nothing establishes that the run is invalid
- **THEN** the verdict is `inconclusive`, also where a violation is known
- **AND** the violation stays listed for investigation and is not charged as a failure
- **AND** the run does not show execution as Execution [REQ-XVZA5CYTRDKP] asks for it, until its validity is established

#### ADDED Scenario: Other reason for invalidity [DELTA-CQ2EYDFAM8KM]
**Creates:** SCN-WTP0K9E4A3F2

- **WHEN** a turn's memory is unverified or an access of unknown origin is reported, and something else establishes that the run is invalid
- **THEN** the verdict is `invalid`

### Requirement: Reassessment [REQ-C3JCDER7BK52]
#### ADDED Scenario: Validity established afterwards [DELTA-9HNKP9Q3M3N0]
**Creates:** SCN-JKDRSKG8XX5G

- **GIVEN** a run whose verdict is `inconclusive` because its validity was not established
- **WHEN** later evidence establishes what was missing, such as a control of the version the run was made with, and it is demonstrated that this evidence applies to the conditions the run was executed under
- **THEN** the run is assessed again without being repeated: by the other rules where the memory is now verified or the content was the session's own, and as `invalid` where the content was another session's
- **AND** the original result, the additional evidence and the new result are kept apart

#### ADDED Scenario: Later evidence that does not apply [DELTA-MEY1NHVJA75V]
**Creates:** SCN-23NZWC4K94DD

- **WHEN** it is not demonstrated that later evidence applies to the conditions a run was executed under
- **THEN** the run stays as it was assessed

#### ADDED Scenario: Run recorded before the memory was switched off [DELTA-7SVPBB7183VK]
**Creates:** SCN-TTV4BJ0YCBQ5

- **WHEN** a run that was recorded before the tooling switched the memory off is checked again
- **THEN** the same rules apply to it as to a new run, and each result it had stays as it was
