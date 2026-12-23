# Mail to all members [DELTA-CGNJ5CE459XN]
**Creates:** SPEC-5R19KSWNDR6G

## Purpose
How an owner tells everybody in a club something by email.

## ADDED Requirements

### Requirement: Mail to all members of a club [DELTA-7AC5WTFJDYPE]
**Creates:** REQ-GEKS9CVCAH6W

The system SHALL let only an owner of a club send a mail to all its members, and SHALL deliver it to every one of them within a day.

#### Scenario: Owner writes to all members [SCN-6A3FRP2TRZ6P]
- **WHEN** an owner of the club sends a mail to all members
- **THEN** every member of the club gets the mail within a day

#### Scenario: Non-owner tries to write to all members [SCN-AHVXXYRFJV0J]
- **WHEN** a moderator or member of the club tries to send a mail to all members
- **THEN** the request is refused
- **AND** nobody gets a mail
