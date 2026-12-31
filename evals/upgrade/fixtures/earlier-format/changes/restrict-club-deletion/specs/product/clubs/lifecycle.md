# Club lifecycle [SPEC-3P2SZX7CNRSK]

## MODIFIED Requirements

### Requirement: Club deletion [DELTA-NB4F0HXV987S]
**Target:** REQ-PQRYKPANMVAD

**Before:** The system SHALL allow only an owner of a club to delete it, at any time, and also before an archived club would be deleted as `Retention of archived clubs` says.

**After:**
The system SHALL allow only an owner of a club to delete it, and only while the club is archived, before it would be deleted as `Retention of archived clubs` says.

#### ADDED Scenario: Owner tries to delete an active club [DELTA-92P0PT7T9GP6]
**Creates:** SCN-3ASRRRX0D1FP

- **WHEN** an owner of the club tries to delete an `Active` club
- **THEN** the deletion is refused
- **AND** the club stays `Active`
