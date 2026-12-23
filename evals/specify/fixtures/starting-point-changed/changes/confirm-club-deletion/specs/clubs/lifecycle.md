# Club lifecycle [SPEC-3P2SZX7CNRSK]

## MODIFIED Requirements

### Requirement: Club deletion [DELTA-AZCP3Z03DTRZ]
**Target:** REQ-PQRYKPANMVAD

**Before:** The system SHALL allow only an owner of a club to delete it, at any time.

**After:**
The system SHALL allow only an owner of a club to delete it, at any time, after the owner has confirmed the deletion by typing the club's name exactly, upper and lower case included.

#### MODIFIED Scenario: Owner deletes a club [DELTA-XMWRXFBNVQ4A]
**Target:** SCN-KB79CZV5MZR8

**Before:**
> - **WHEN** an owner of the club deletes it
> - **THEN** the club and its data are removed
> - **AND** all members of the club are notified by email

**After:**
- **WHEN** an owner of the club deletes it and types the club's name as confirmation
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### ADDED Scenario: Owner types a wrong name [DELTA-7GED3MK1HE1J]
**Creates:** SCN-SFSJG01KZK6F

- **WHEN** an owner of the club deletes it and types something other than the club's name, or nothing
- **THEN** the deletion is refused
- **AND** the club keeps its state
