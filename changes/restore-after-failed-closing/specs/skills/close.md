# Closing a change (close) [SPEC-4NBB725AHHW9]

## MODIFIED Purpose [DELTA-QE6RHCJKP229]
**Target:** SPEC-4NBB725AHHW9

**Before:** What Hive's `close` skill reliably achieves for one change beyond what `specs/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: the change is consolidated into the living specifications or discarded, completely or not at all, with nothing lost that the project still has to know.

**After:**
What Hive's `close` skill reliably achieves for one change beyond what `specs/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: the change is consolidated into the living specifications or discarded, completely or not at all, or, where a failed closing cannot be put back completely, with the user told exactly what stands, and with nothing lost that the project still has to know.

## MODIFIED Requirements

### Requirement: Closing is one operation [DELTA-R343NV6X4QF2]
**Target:** REQ-BAMDVD6JZH4K

**Before:** The skill SHALL work out and confirm every modification before making any, and SHALL leave the repository as it was when one fails.

**After:**
The skill SHALL work out and confirm every modification before making any, SHALL put the repository back as it was when one fails, and SHALL tell the user exactly what is not as it was where that cannot be done.

#### MODIFIED Scenario: Failure [DELTA-NRN34068FAGV]
**Target:** SCN-B1Q98GT0S5HM

**Before:**
> - **WHEN** a modification fails or the result cannot be verified
> - **THEN** the files this closing modified are put back, nothing else is touched, no Git operation that discards work is used, and the user is told that nothing was closed

**After:**
- **WHEN** a modification fails or the result cannot be verified
- **THEN** the files this closing modified are put back, nothing else is touched, and no Git operation that discards work is used
- **AND** living specifications that the consolidation of this closing wrote are put back by Hive's script, as `Putting a consolidation back` [REQ-PSD09Q7PT290] says, and the skill changes nothing in `specs/` itself
- **AND** the user is told that nothing was closed only once everything this closing modified is established to be as it was

#### ADDED Scenario: Living specifications that are not put back [DELTA-VQZDTYMH6SRX]
**Creates:** SCN-DF3W6RTE4YQA

- **WHEN** the script refuses to put the consolidation back, or putting it back fails
- **THEN** the skill changes nothing in `specs/` itself, the other files this closing modified are still put back, and what was kept for putting back stays
- **AND** the user is told what was put back, which living specifications still hold the consolidation and why they were not put back, what could not be verified, and where what was kept lies
- **AND** nothing says that the earlier state was restored

#### ADDED Scenario: What was kept for putting back [DELTA-RCDMT8W7ZZQ2]
**Creates:** SCN-CXXPZK71RNMF

- **WHEN** the skill has the living specifications consolidated
- **THEN** the consolidation is made so that it can be put back, as `Putting a consolidation back` [REQ-PSD09Q7PT290] says
- **AND** what was kept for that is removed only once the change is closed, or once everything was put back and that was established
- **AND** in every other case it stays, and the user is told where it lies
