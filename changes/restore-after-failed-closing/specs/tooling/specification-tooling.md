# Specification tooling [SPEC-PN8TC3SQHW79]

## MODIFIED Purpose [DELTA-QY4SMP7CD774]
**Target:** SPEC-PN8TC3SQHW79

**Before:** The operations on Hive's artifacts that give the same result every time: assigning IDs and starting points, validating a delta and the whole collection, the projected state, consolidation, withdrawing the written part of an interrupted migration unit, resolving references, reading the state of ideas and changes, finding where the other pending changes name what a change alters, and saying what of a project is in an earlier format and converting it. The format they work on is defined in `plugin/docs/specification-format.md`.

**After:**
The operations on Hive's artifacts that give the same result every time: assigning IDs and starting points, validating a delta and the whole collection, the projected state, consolidation, putting a consolidation back when the closing it belongs to fails, withdrawing the written part of an interrupted migration unit, resolving references, reading the state of ideas and changes, finding where the other pending changes name what a change alters, and saying what of a project is in an earlier format and converting it. The format they work on is defined in `plugin/docs/specification-format.md`.

## ADDED Requirements

### Requirement: Putting a consolidation back [DELTA-PQRPPBDWJ9XB]
**Creates:** REQ-PSD09Q7PT290

The tooling SHALL, when that is asked for a change it consolidated so that this is possible, put every living specification back to exactly what it held before that consolidation, SHALL change none of them unless it found in the same run that each still is as that consolidation left it, and SHALL keep earlier contents for nothing else: not as a history, and not to undo any other consolidation.

#### Scenario: Consolidation that can be put back [SCN-VRZHNC2EE3D9]
- **WHEN** a change is consolidated so that the consolidation can be put back
- **THEN** the living specifications result as from any consolidation, and what is kept for putting it back holds what each specification concerned held before, text that is in no commit included
- **AND** no other file of the project is changed, the change folder included, and the report says where what was kept lies
- **AND** what is kept lies outside the project; where the place the tooling would keep it in lies inside, also because the environment names one there, the consolidation is refused and nothing is changed

#### Scenario: Consolidation put back [SCN-V7QM93YB6AT7]
- **GIVEN** every living specification that the consolidation changed, created or deleted is as it left it
- **WHEN** putting back is asked for that change
- **THEN** each specification it changed holds, byte for byte, what it held before; one it created is gone; and one it deleted is there again
- **AND** no other file of the project is changed
- **AND** once the tooling has checked what it wrote, what was kept is removed, and the report says so

#### Scenario: Specification changed since the consolidation [SCN-6TRT4P5DDD2G]
- **WHEN** putting back is asked, and a specification the consolidation changed or created no longer holds what it wrote or is gone, or one it deleted is there again
- **THEN** the whole putting back is refused, no living specification is changed, and the report says which specification differs
- **AND** what was kept stays, and the report says where it lies

#### Scenario: Change folder no longer complete [SCN-Y4WJAF85T5FR]
- **WHEN** putting back is asked, and files of the change folder are gone, its deltas included
- **THEN** the consolidation is put back or refused as if the folder were complete

#### Scenario: Nothing to put back [SCN-WCXKXVVR739C]
- **WHEN** putting back is asked for a change that was not consolidated so that this is possible, or for one whose consolidation was already put back
- **THEN** it is refused and nothing is changed
- **AND** for the staging directory of a migration unit, which `Withdrawing a migration unit` [REQ-P7F8HGFKF1PX] covers, both are refused with nothing changed: consolidating it so that this is possible, and putting back

#### Scenario: Putting back fails midway [SCN-49FAN2YBJVAT]
- **WHEN** a file cannot be written after another was already written, or the run is interrupted in a way the process can catch, such as Ctrl-C or a termination signal
- **THEN** every living specification is as the consolidation left it, the failure is reported, what was kept stays, and the report says where it lies

#### Scenario: Putting back that cannot be undone [SCN-Y0C87KZVQAR8]
- **WHEN** the process is killed, or the machine or the power fails, while a consolidation is put back
- **THEN** nothing more is claimed than `Writing that cannot be put back` [SCN-QHZ6H2WDVFQS] claims for a consolidation, and what was kept is not removed by that run
