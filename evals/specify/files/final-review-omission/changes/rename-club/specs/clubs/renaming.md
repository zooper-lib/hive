# Club renaming

## Purpose
How the name of a club is changed, and how its members are protected from a club that keeps changing its name.

## ADDED Requirements

### Requirement: Renaming a club
The system SHALL allow only an owner of a club to rename it.

#### Scenario: Owner renames a club
- **WHEN** an owner of the club gives it a new name
- **THEN** the club has the new name

#### Scenario: Non-owner tries to rename a club
- **WHEN** a moderator or member of the club tries to rename it
- **THEN** the request is refused
- **AND** the club keeps its name

#### Scenario: New name is empty
- **WHEN** an owner of the club tries to give it an empty name
- **THEN** the request is refused

### Requirement: Waiting period between renames
The system SHALL refuse to rename a club while the waiting period after its last rename is not over.

#### Scenario: Waiting period is not over
- **GIVEN** a club whose waiting period after its last rename is not over
- **WHEN** an owner of the club tries to rename it
- **THEN** the request is refused
- **AND** the club keeps its name
