# Guidance (next) [SPEC-XPVMJETGKCDS]

## MODIFIED Requirements

### Requirement: Where a change stands is derived from its files [REQ-8BNDTCFSJX9R]

#### ADDED Scenario: Task with a Reopened line [DELTA-SS85CP087MBR]
**Creates:** SCN-X31N91WP68E1

- **WHEN** a task of a change has a `Reopened:` line, also when its box is ticked and it has an `Evidence:` line as well
- **THEN** the task is named as outstanding, as `Reopened line on a task` [SCN-HK2PX3C0147Q] says, and the change is said to need Hive's `implement` skill
- **AND** the change is not called built, verified or ready to be closed
