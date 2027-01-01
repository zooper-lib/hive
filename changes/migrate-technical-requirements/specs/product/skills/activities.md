# Activities [SPEC-BW6MW5CPB96C]

## MODIFIED Requirements

### Requirement: Specification integrity [REQ-YZ89X23WN9FP]

#### MODIFIED Scenario: Who writes specifications [DELTA-EAV8BBMRDF2Z]
**Target:** SCN-A5SHAW35PERS
**Depends on:** DELTA-KJC8R67730YC

**Before:**
> - **WHEN** a regular change needs a delta written or revised
> - **THEN** only Hive's `specify` skill writes or changes product intent and only Hive's `design` skill writes or changes technical intent in its deltas
> - **AND** the living specifications in `specs/` change only at closing, when the deltas of both kinds are consolidated together
> - **AND** the exception for format remains: Hive's `upgrade` skill, started explicitly by the user, has the script convert existing living specifications and deltas into the present format without changing either kind of intent

**After:**
- **WHEN** a regular change needs a delta written or revised
- **THEN** only Hive's `specify` skill writes or changes product intent and only Hive's `design` skill writes or changes technical intent in its deltas
- **AND** the living specifications in `specs/` change only at closing, when the deltas of both kinds are consolidated together
- **AND** the exception for format remains: Hive's `upgrade` skill, started explicitly by the user, has the script convert existing living specifications and deltas into the present format without changing either kind of intent
- **AND** Hive's `migrate` skill, specified in Migrating specifications [SPEC-FDWWGR1WB7EA], establishes no new intent of either kind: it transfers established intent into the living specifications, which the script writes, and converts the pending intent of a source into the deltas of the migrated change
