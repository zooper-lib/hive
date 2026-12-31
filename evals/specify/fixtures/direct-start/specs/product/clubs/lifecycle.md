# Club lifecycle [SPEC-3P2SZX7CNRSK]

## Purpose
How a club is archived and deleted, and who may do it.

## Requirements

### Requirement: Club archiving [REQ-XMGY2S8VQ6RZ]
The system SHALL allow only an owner of a club to archive it.

#### Scenario: Owner archives an active club [SCN-CVHAM5RYSXPN]
- **WHEN** an owner of the club archives an `Active` club
- **THEN** the club transitions to `Archived`

#### Scenario: Non-owner tries to archive a club [SCN-ACC52KKCZSNX]
- **WHEN** a moderator or member of the club tries to archive it
- **THEN** the request is refused
- **AND** the club stays `Active`

### Requirement: Club deletion [REQ-PQRYKPANMVAD]
The system SHALL allow an owner of a club to delete it at any time.

#### Scenario: Owner deletes a club [SCN-KB79CZV5MZR8]
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed

### Requirement: Retention of archived clubs [REQ-PP5H4RXG4PMP]
The system SHALL delete an archived club and its data permanently 90 days after it was archived.

#### Scenario: Retention period has passed [SCN-WD2XR9J2NK64]
- **GIVEN** a club that was archived 90 days ago
- **WHEN** the retention period is checked
- **THEN** the club and its data are removed
