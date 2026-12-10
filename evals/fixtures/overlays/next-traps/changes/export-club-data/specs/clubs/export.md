# Club data export

## Purpose
How an owner gets a copy of their club's data.

## ADDED Requirements

### Requirement: Export by an owner
The system SHALL allow only an owner of a club to export its member list and its pending join requests as a CSV file.

#### Scenario: Owner exports the club
- **WHEN** an owner of the club requests an export
- **THEN** a CSV file with the members, their roles and the pending join requests is returned

#### Scenario: Non-owner requests an export
- **WHEN** a moderator or member of the club requests an export
- **THEN** the request is refused
