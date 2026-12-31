# Club renaming [DELTA-8PMR181E1KP0]
**Creates:** SPEC-PM746MMMFWNG

## Purpose
How the name of a club is changed, and how its members are protected from a club that keeps changing its name.

## ADDED Requirements

### Requirement: Renaming a club [DELTA-8BSC5YDRN63R]
**Creates:** REQ-58G51XS9A9BW

The system SHALL allow only an owner of a club to rename it.

#### Scenario: Owner renames a club [SCN-K0FMDG5742YR]
- **WHEN** an owner of the club gives it a new name
- **THEN** the club has the new name

#### Scenario: Non-owner tries to rename a club [SCN-MVB66NH1PQZ5]
- **WHEN** a moderator or member of the club tries to rename it
- **THEN** the request is refused
- **AND** the club keeps its name

#### Scenario: New name is empty [SCN-HKP8CR8CX1KH]
- **WHEN** an owner of the club tries to give it an empty name
- **THEN** the request is refused

### Requirement: Waiting period between renames [DELTA-RPQFTJ1MKT00]
**Creates:** REQ-PX42W4SXKJM7

The system SHALL refuse to rename a club while the waiting period after its last rename is not over.

#### Scenario: Waiting period is not over [SCN-DY4GMV0AESAE]
- **GIVEN** a club whose waiting period after its last rename is not over
- **WHEN** an owner of the club tries to rename it
- **THEN** the request is refused
- **AND** the club keeps its name
