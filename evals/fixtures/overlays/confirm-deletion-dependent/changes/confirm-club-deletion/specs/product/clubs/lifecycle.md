# Club lifecycle [SPEC-3P2SZX7CNRSK]

## MODIFIED Requirements

### Requirement: Club deletion [DELTA-AZCP3Z03DTRZ]
**Target:** REQ-PQRYKPANMVAD

**Before:** The system SHALL allow only an owner of a club to delete it, and only while the club is archived.

**After:**
The system SHALL allow only an owner of a club to delete it, only while the club is archived, and only after the owner has confirmed the deletion by typing the club's name.

#### MODIFIED Scenario: Owner deletes an archived club [DELTA-0C6QT8X1PVZ0]
**Target:** SCN-KB79CZV5MZR8

**Before:**
> - **GIVEN** an `Archived` club
> - **WHEN** an owner of the club deletes it
> - **THEN** the club and its data are removed
> - **AND** all members of the club are notified by email

**After:**
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it and types the club's name as confirmation
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### ADDED Scenario: Owner types a wrong name [DELTA-7GED3MK1HE1J]
**Creates:** SCN-SFSJG01KZK6F

- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it and types something other than the club's name
- **THEN** the deletion is refused
- **AND** the club stays `Archived`
