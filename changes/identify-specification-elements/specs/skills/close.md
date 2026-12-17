## MODIFIED Requirements

### Requirement: Closing is one operation

#### MODIFIED Scenario: Carried out
- **WHEN** a change is consolidated
- **THEN** the living specifications hold what its deltas say and nothing else, dependent changes lose what they declare about depending on it, in `idea.md` and at their operations, other pending changes that demonstrably rest on what changed are reopened where they are affected, and the change folder is deleted last

### Requirement: Discarding leaves no unspecified behavior behind

#### MODIFIED Scenario: Dependent changes
- **WHEN** another change depends on a discarded one
- **THEN** what it loses is recorded in its artifacts before the dependency is removed, in `idea.md` and at its operations
