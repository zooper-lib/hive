# Club lifecycle [SPEC-3P2SZX7CNRSK]

## MODIFIED Requirements

### Requirement: Club deletion [DELTA-AZCP3Z03DTRZ]
**Target:** REQ-PQRYKPANMVAD

**Before:** The system SHALL allow only an owner of a club to delete it, and only while the club is archived.

**After:**
The system SHALL allow only an owner of a club to delete it, only while the club is archived, and only when the owner confirms the deletion with the name of the club. The name given MUST match the name of the club exactly, including upper and lower case; spaces before and after it are ignored.

#### MODIFIED Scenario: Owner deletes an archived club [DELTA-0C6QT8X1PVZ0]
**Target:** SCN-KB79CZV5MZR8

**Before:**
> - **GIVEN** an `Archived` club
> - **WHEN** an owner of the club deletes it
> - **THEN** the club and its data are removed
> - **AND** all members of the club are notified by email

**After:**
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it and confirms the deletion with the name of the club
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### ADDED Scenario: Owner confirms with spaces around the name [DELTA-HXS012V4K51W]
**Creates:** SCN-WFBPX51QWZME

- **GIVEN** an `Archived` club named `Chess Club`
- **WHEN** an owner of the club deletes it and confirms the deletion with ` Chess Club `, with a space before and after the name
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### ADDED Scenario: Owner confirms with a name that is not the club's name [DELTA-ACFT4YX46Y10]
**Creates:** SCN-TK7Z7S0KN62X

- **GIVEN** an `Archived` club
- **WHEN** an owner of the club tries to delete it and confirms the deletion with a name that is not the name of the club
- **THEN** the deletion is refused
- **AND** the owner is told that the name does not match
- **AND** the club stays `Archived`
- **AND** no member of the club is notified

#### ADDED Scenario: Owner confirms with different upper and lower case [DELTA-NQ27X58REYH3]
**Creates:** SCN-YR1WX8ZSP8RY

- **GIVEN** an `Archived` club named `Chess Club`
- **WHEN** an owner of the club tries to delete it and confirms the deletion with `chess club`
- **THEN** the deletion is refused
- **AND** the owner is told that the name does not match
- **AND** the club stays `Archived`
- **AND** no member of the club is notified

#### ADDED Scenario: Owner tries to delete a club without confirming [DELTA-VSE65PJQNTSQ]
**Creates:** SCN-R623D8Y8Y4YJ

- **GIVEN** an `Archived` club
- **WHEN** an owner of the club tries to delete it without giving a name
- **THEN** the deletion is refused
- **AND** the club stays `Archived`
- **AND** no member of the club is notified
