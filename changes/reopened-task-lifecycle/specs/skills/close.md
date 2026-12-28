# Closing a change (close) [SPEC-4NBB725AHHW9]

## MODIFIED Requirements

### Requirement: A change is consolidated only when every check holds [REQ-MSVCTB3SX66Z]

#### ADDED Scenario: Task with a Reopened line [DELTA-RN03PT4KZJAD]
**Creates:** SCN-7E2DT8X828AP

- **WHEN** a task of the change has a `Reopened:` line, also when its box is ticked and it has an `Evidence:` line as well
- **THEN** the change is not built and verified, as `Reopened line on a task` [SCN-HK2PX3C0147Q] says: nothing is consolidated or deleted, the user is told which task it is, and Hive's `implement` skill is recommended
