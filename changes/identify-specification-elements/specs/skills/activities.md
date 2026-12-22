## MODIFIED Requirements

### Requirement: Carried out from the skill

#### MODIFIED Scenario: Script that cannot be run
- **WHEN** Hive's script cannot be run
- **THEN** the user is told at the start and what the activity only has to know is read from the files
- **AND** what only the script may do, assigning IDs, filling in the starting point of a delta and changing the living specifications, waits until it can be run, and the rest of the activity goes on

### Requirement: Questions

#### ADDED Scenario: Element of a specification that is mentioned
- **WHEN** the user is told or asked something about a specification, a requirement, a scenario or an operation
- **THEN** it is called by its name with a short explanation of what it says, and its ID can stand beside it for looking it up and never stands alone

### Requirement: Specification integrity

#### ADDED Scenario: Migration unit that stands only in part
- **WHEN** the script reports a migration unit of which only a part stands in `specs/`
- **THEN** the user is told, and the specifications concerned can be read and investigated
- **AND** nothing is built on the unit being complete: a change that targets or refers to it waits until the migration is settled, and other changes go on

#### MODIFIED Scenario: Who writes specifications
- **WHEN** an activity other than product definition finds that a delta has to change
- **THEN** it does not change what the delta says about behavior, and the living specifications in `specs/` are changed only when a change is closed
