## ADDED Requirements

### Requirement: Club restoration
The system SHALL allow only an owner of a club to restore it from the archive.

#### Scenario: Owner restores an archived club
- **WHEN** an owner of the club restores an `Archived` club
- **THEN** the club transitions to `Active`
- **AND** all members of the club are notified by email

#### Scenario: Non-owner tries to restore a club
- **WHEN** a moderator or member of the club tries to restore it
- **THEN** the request is refused
- **AND** the club stays `Archived`

#### Scenario: Club that is not archived
- **WHEN** an owner of the club tries to restore an `Active` club
- **THEN** the request is refused
- **AND** nobody is notified

#### Scenario: Mail about a restoration
- **WHEN** the members of a club are notified of its restoration
- **THEN** the mail reads "<name of the club> is active again."

#### Scenario: Who restored the club
- **WHEN** an owner of the club restores it
- **THEN** the club shows who restored it last and when
