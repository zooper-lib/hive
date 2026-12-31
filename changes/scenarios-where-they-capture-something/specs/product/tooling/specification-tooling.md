# Specification tooling [SPEC-PN8TC3SQHW79]

## MODIFIED Requirements

### Requirement: Validation of a delta [REQ-XJQ6HMXGN59K]

#### MODIFIED Scenario: Malformed operation [DELTA-3EQEYDFBEZMA]
**Target:** SCN-V9HVN38EPGDJ

**Before:**
> - **WHEN** an operation lacks its ID, its target, what it introduces, its `Before`, its `After` or the reason for a removal, whichever it needs, or an added requirement lacks a normative statement or a scenario
> - **THEN** each of these is reported with the operation

**After:**
- **WHEN** an operation lacks its ID, its target, what it introduces, its `Before`, its `After` or the reason for a removal, whichever it needs, or an added requirement lacks a normative statement
- **THEN** each of these is reported with the operation

#### ADDED Scenario: Requirement without a scenario [DELTA-NBP9XACPEB8F]
**Creates:** SCN-2D821HF8KZKV

- **WHEN** a delta adds a requirement that has no scenario, removes the last scenario of a requirement, or alters a requirement that has none
- **THEN** that is a valid state, as Scenarios of a requirement [REQ-QVXMRWYFWKF3] allows: it is neither reported as a problem nor mentioned, and the delta fits where nothing else keeps it from fitting

### Requirement: Text that no operation targets [REQ-JPN7373V4ZTV]

#### MODIFIED Scenario: Position of what is added [DELTA-D0PTEK4ACYWN]
**Target:** SCN-1985HJ6A8V3J

**Before:**
> - **WHEN** a delta adds requirements and adds scenarios to an existing requirement
> - **THEN** the added requirements follow the last requirement of the specification, in the order the delta lists them
> - **AND** the added scenarios follow the last scenario of their requirement, in the order the delta lists them

**After:**
- **WHEN** a delta adds requirements and adds scenarios to an existing requirement
- **THEN** the added requirements follow the last requirement of the specification, in the order the delta lists them
- **AND** the added scenarios follow the last scenario of their requirement, in the order the delta lists them
- **AND** where the requirement has no scenario, they follow its statement, its `**References:**` list and its rationale

### Requirement: Checking the whole collection [REQ-K94YCZV09RPV]

#### ADDED Scenario: Requirement without a scenario [DELTA-K3C5C4D0BA82]
**Creates:** SCN-SSSVYAKNH4KS

- **WHEN** a requirement of a living specification has no scenario
- **THEN** that is a valid state, as Scenarios of a requirement [REQ-QVXMRWYFWKF3] allows: it is neither reported as a fault nor mentioned, and it holds up no change
