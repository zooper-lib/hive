# Club events [DELTA-68DRE5980JFA]
**Creates:** SPEC-V5824VH0C69M

## Purpose
Who can create an event of a club, and how a member gets a place at it.

## ADDED Requirements

### Requirement: Creating an event [DELTA-9HRJCJ6K5PEX]
**Creates:** REQ-QEYW8CVSV42C

The system SHALL allow only owners and moderators of a club to create an event for it.

#### Scenario: Ordinary member tries to create an event [SCN-JN23S3DMCQ68]
- **WHEN** a member who is neither owner nor moderator tries to create an event for the club
- **THEN** the attempt is refused

### Requirement: Getting a place [DELTA-XDW4H6WWN3RP]
**Creates:** REQ-56BKXS0WMXWZ

An event SHALL have a fixed number of places, and the system SHALL give a member of the club who signs up a place as long as one is free.

#### Scenario: Member signs up while a place is free [SCN-H66VHACAHJZ5]
- **GIVEN** an event with a free place
- **WHEN** a member of the club signs up for it
- **THEN** the member has a place

#### Scenario: Member with a place signs up again [SCN-GDW8RGXCDJ86]
- **GIVEN** a member who has a place at the event
- **WHEN** the member signs up again
- **THEN** the sign-up is refused
