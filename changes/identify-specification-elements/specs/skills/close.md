# Closing a change (close) [SPEC-4NBB725AHHW9]

## MODIFIED Requirements

### Requirement: Closing is one operation [REQ-BAMDVD6JZH4K]

#### MODIFIED Scenario: Carried out [DELTA-9QHX4SYCE7CB]
**Target:** SCN-AT4F8W37MVCM

**Before:**
> - **WHEN** a change is consolidated
> - **THEN** the living specifications hold what its deltas say and nothing else, dependent changes lose their `Depends on` entry, other pending changes that demonstrably rest on what changed are reopened where they are affected, and the change folder is deleted last

**After:**
- **WHEN** a change is consolidated
- **THEN** the living specifications hold what its deltas say and nothing else, dependent changes lose what they declare about depending on it, in `idea.md` and at their operations, other pending changes that demonstrably rest on what changed are reopened where they are affected, and the change folder is deleted last

### Requirement: Discarding leaves no unspecified behavior behind [REQ-AZESC14PB1FR]

#### MODIFIED Scenario: Dependent changes [DELTA-PETVZYAG9BM8]
**Target:** SCN-EQ17KVJ91EQN

**Before:**
> - **WHEN** another change depends on a discarded one
> - **THEN** what it loses is recorded in its artifacts before the `Depends on` entry is removed

**After:**
- **WHEN** another change depends on a discarded one
- **THEN** what it loses is recorded in its artifacts before the dependency is removed, in `idea.md` and at its operations
