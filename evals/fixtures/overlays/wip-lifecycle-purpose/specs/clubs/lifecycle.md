# Club lifecycle

## Purpose
How a club is archived and deleted, who may do it, and how long an archived club is kept before it is gone for good.

## Requirements

### Requirement: Club archiving
The system SHALL allow only an owner of a club to archive it.

#### Scenario: Owner archives an active club
- **WHEN** an owner of the club archives an `Active` club
- **THEN** the club transitions to `Archived`
- **AND** all members of the club are notified by email

#### Scenario: Non-owner tries to archive a club
- **WHEN** a moderator or member of the club tries to archive it
- **THEN** the request is refused
- **AND** the club stays `Active`

### Requirement: Club deletion
The system SHALL allow only an owner of a club to delete it, at any time.

#### Scenario: Owner deletes a club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### Scenario: Non-owner tries to delete a club
- **WHEN** a moderator or member of the club tries to delete it
- **THEN** the request is refused

### Requirement: Retention of archived clubs
The system SHALL delete an archived club and its data permanently 90 days after it was archived.

#### Scenario: Retention period has passed
- **GIVEN** a club that was archived 90 days ago
- **WHEN** the retention job runs
- **THEN** the club and its data are removed

#### Scenario: Retention period has not passed
- **GIVEN** a club that was archived less than 90 days ago
- **WHEN** the retention job runs
- **THEN** the club is kept
