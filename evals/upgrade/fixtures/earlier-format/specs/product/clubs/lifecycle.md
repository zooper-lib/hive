# Club lifecycle [SPEC-3P2SZX7CNRSK]

## Purpose
How a club is archived and deleted, who may do it, and how long an archived club is kept.

## Requirements

### Requirement: Club archiving [REQ-XMGY2S8VQ6RZ]
The system SHALL allow only an owner of a club to archive it. Join requests that are pending then still lapse as `Join request expiry` in `specs/product/clubs/membership.md` says.

#### Scenario: Owner archives an active club [SCN-CVHAM5RYSXPN]
- **WHEN** an owner of the club archives an `Active` club
- **THEN** the club transitions to `Archived`
- **AND** all members of the club are notified by email

#### Scenario: Non-owner tries to archive a club [SCN-ACC52KKCZSNX]
- **WHEN** a moderator or member of the club tries to archive it
- **THEN** the request is refused
- **AND** the club stays `Active`

### Requirement: Club deletion [REQ-PQRYKPANMVAD]
The system SHALL allow only an owner of a club to delete it, at any time, and also before an archived club would be deleted as `Retention of archived clubs` says.

#### Scenario: Owner deletes a club [SCN-KB79CZV5MZR8]
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### Scenario: Non-owner tries to delete a club [SCN-4RGGRPF6HAMF]
- **WHEN** a moderator or member of the club tries to delete it
- **THEN** the request is refused

### Requirement: Retention of archived clubs [REQ-PP5H4RXG4PMP]
The system SHALL delete an archived club and its data permanently 90 days after it was archived.

**Rationale:** The law sets the period. Owners read about it in the help center, on the page `Club archiving`, before they archive a club.

#### Scenario: Retention period has passed [SCN-WD2XR9J2NK64]
- **GIVEN** a club that was archived 90 days ago
- **WHEN** the retention job runs
- **THEN** the club and its data are removed

#### Scenario: Retention period has not passed [SCN-QAVVXB88RWS6]
- **GIVEN** a club that was archived less than 90 days ago
- **WHEN** the retention job runs
- **THEN** the club is kept
