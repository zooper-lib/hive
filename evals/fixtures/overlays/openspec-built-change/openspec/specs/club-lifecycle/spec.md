# club-lifecycle Specification

## Purpose
Archiving and deleting clubs, and keeping archived clubs for a limited time.

## Requirements
### Requirement: Archive a club
Only owners of a club SHALL be able to archive it.

#### Scenario: Archived by an owner
- **WHEN** an owner archives an active club
- **THEN** the club becomes archived
- **AND** an email goes to every member of the club

#### Scenario: Archived by someone else
- **WHEN** a moderator or an ordinary member tries to archive the club
- **THEN** the attempt is rejected and the club remains active

### Requirement: Delete a club
Only owners of a club SHALL be able to delete it. They can do so at any time.

#### Scenario: Deleted by an owner
- **WHEN** an owner deletes the club
- **THEN** the club is removed together with its data
- **AND** an email goes to every member of the club

#### Scenario: Deleted by someone else
- **WHEN** a moderator or an ordinary member tries to delete the club
- **THEN** the attempt is rejected

### Requirement: Keep archived clubs for 90 days
Ninety days after a club was archived, the system SHALL permanently delete it and its data.

#### Scenario: 90 days are over
- **GIVEN** a club archived 90 days ago
- **WHEN** the retention job runs
- **THEN** the club and its data are gone

#### Scenario: 90 days are not over
- **GIVEN** a club archived less than 90 days ago
- **WHEN** the retention job runs
- **THEN** the club is still there
