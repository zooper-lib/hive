# Activities [SPEC-BW6MW5CPB96C]

## MODIFIED Requirements

### Requirement: Specification integrity [REQ-YZ89X23WN9FP]

#### MODIFIED Scenario: Who writes specifications [DELTA-KWETN0ST4PD0]
**Target:** SCN-A5SHAW35PERS

**Before:**
> - **WHEN** an activity other than product definition finds that a delta has to change
> - **THEN** it does not change what the delta says about behavior, and the living specifications in `specs/` are changed only when a change is closed

**After:**
- **WHEN** an activity other than product definition finds that a delta has to change
- **THEN** it does not change what the delta says about behavior, and the living specifications in `specs/` are changed only when a change is closed
- **AND** the one exception is the format: Hive's `upgrade` skill, started explicitly by the user, has the script convert existing living specifications and deltas into the present format, and changes nothing they say about behavior

#### ADDED Scenario: Files in an earlier format [DELTA-FZFS8Q696HSM]
**Creates:** SCN-1DKX1K9S218D

- **WHEN** a check the activity makes anyway, such as the status or the validation of a change, reports a living specification without IDs or a reference by title and path
- **THEN** the user is told what is affected, what can go on meanwhile, and that Hive's `upgrade` skill, specified in Upgrading project files [SPEC-2SBVZDW355FX], converts it and how it is started
- **AND** where it reports a delta in the earlier format that modifies, renames or removes something, the user is told that Hive's `specify` skill defines that change again from what the specifications hold now, and is not sent to the upgrade for it
- **AND** the activity converts nothing on the way, makes no further check to find such files, and reads no specification for that purpose
