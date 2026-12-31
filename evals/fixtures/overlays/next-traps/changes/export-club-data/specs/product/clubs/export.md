# Club data export [DELTA-PH1Y7V6F9ZZJ]
**Creates:** SPEC-Z0D6RFK00TNB

## Purpose
How an owner gets a copy of their club's data.

## ADDED Requirements

### Requirement: Export by an owner [DELTA-D9ZHWQ9N6TB2]
**Creates:** REQ-62FQANGJVP16

The system SHALL allow only an owner of a club to export its member list and its pending join requests as a CSV file.

#### Scenario: Owner exports the club [SCN-CBSDP7F76MFV]
- **WHEN** an owner of the club requests an export
- **THEN** a CSV file with the members, their roles and the pending join requests is returned

#### Scenario: Non-owner requests an export [SCN-F4AS5464J5F6]
- **WHEN** a moderator or member of the club requests an export
- **THEN** the request is refused
