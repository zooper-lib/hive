# Club lifecycle [SPEC-3P2SZX7CNRSK]

## MODIFIED Requirements

### Requirement: Club deletion [DELTA-NB4F0HXV987S]
**Target:** REQ-PQRYKPANMVAD

**Before:** The system SHALL allow only an owner of a club to delete it, at any time.

**After:**
The system SHALL allow only an owner of a club to delete it, and only while the club is archived.

#### MODIFIED Scenario: Owner deletes a club [DELTA-P413TQD59XM5]
**Target:** SCN-KB79CZV5MZR8

**Before:**
> - **WHEN** an owner of the club deletes it
> - **THEN** the club and its data are removed
> - **AND** all members of the club are notified by email

**After:**
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### RENAMED Scenario: Owner deletes a club [DELTA-5MXJMDE2Q67M]
**Target:** SCN-KB79CZV5MZR8

**Before:** Owner deletes a club

**After:** Owner deletes an archived club

#### ADDED Scenario: Owner tries to delete an active club [DELTA-92P0PT7T9GP6]
**Creates:** SCN-3ASRRRX0D1FP

- **WHEN** an owner of the club tries to delete an `Active` club
- **THEN** the deletion is refused
- **AND** the club stays `Active`
