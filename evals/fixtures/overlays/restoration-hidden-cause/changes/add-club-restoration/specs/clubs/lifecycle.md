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

### Requirement: Overview of archived clubs
The system SHALL show an owner their archived clubs, each with the number of full days it has been archived.

#### Scenario: Club archived for part of a day more
- **GIVEN** a club that was archived 10 days and 5 hours ago
- **WHEN** an owner of the club looks at their archived clubs
- **THEN** the club is shown as archived for 10 days

#### Scenario: Somebody who does not own the club
- **WHEN** a person who is not an owner of an archived club looks at their archived clubs
- **THEN** that club is not shown
