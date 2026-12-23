# Activities [SPEC-BW6MW5CPB96C]

## MODIFIED Requirements

### Requirement: Carried out from the skill [REQ-SQWZKVSZ9GX4]

#### MODIFIED Scenario: Script that cannot be run [DELTA-GSC71X2B6CZ9]
**Target:** SCN-7ENFSHA8DN2Z

**Before:**
> - **WHEN** Hive's script cannot be run
> - **THEN** the same facts are read from the files, the user is told, and the activity is not abandoned for that reason

**After:**
- **WHEN** Hive's script cannot be run
- **THEN** the user is told at the start and what the activity only has to know is read from the files
- **AND** what only the script may do, assigning IDs, filling in the starting point of a delta and changing the living specifications, waits until it can be run, and the rest of the activity goes on

### Requirement: Questions [REQ-3J5S8P5G09G3]

#### ADDED Scenario: Element of a specification that is mentioned [DELTA-27NBAB32TH8R]
**Creates:** SCN-S2BBXDB8CCVT

- **WHEN** the user is told or asked something about a specification, a requirement, a scenario or an operation
- **THEN** it is called by its name with a short explanation of what it says, and its ID can stand beside it for looking it up and never stands alone

### Requirement: Specification integrity [REQ-YZ89X23WN9FP]

#### ADDED Scenario: Migration unit that stands only in part [DELTA-59NWE14M9WAP]
**Creates:** SCN-T04S79M4VEFX

- **WHEN** the script reports a migration unit of which only a part stands in `specs/`
- **THEN** the user is told, and the specifications concerned can be read and investigated
- **AND** nothing is built on the unit being complete: a change that targets or refers to it waits until the migration is settled, and other changes go on

#### MODIFIED Scenario: Who writes specifications [DELTA-PM2MNHAS2R5M]
**Target:** SCN-A5SHAW35PERS

**Before:**
> - **WHEN** an activity other than product definition finds that a delta has to change
> - **THEN** it does not change the delta, and the living specifications in `specs/` are changed only when a change is closed

**After:**
- **WHEN** an activity other than product definition finds that a delta has to change
- **THEN** it does not change what the delta says about behavior, and the living specifications in `specs/` are changed only when a change is closed
