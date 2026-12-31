# Evaluation coverage [SPEC-T708KWN6Y7DF]

## MODIFIED Purpose [DELTA-NP4T30KTK85M]
**Target:** SPEC-T708KWN6Y7DF

**Before:** What it means that a scenario of Hive's specifications is covered by a test, and which claim about coverage may be made. How a single evaluation run is judged is defined in `specs/product/tooling/evaluation-verdicts.md` [SPEC-36W8P353S533].

**After:**
What it means that a requirement of Hive's specifications is covered by a test, scenario by scenario and for what its statement requires beyond its scenarios, and which claim about coverage may be made. How a single evaluation run is judged is defined in `specs/product/tooling/evaluation-verdicts.md` [SPEC-36W8P353S533].

## ADDED Requirements

### Requirement: What a statement requires beyond its scenarios [DELTA-K7XKEXMD8NYG]
**Creates:** REQ-G25JQ4HE7QX3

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
