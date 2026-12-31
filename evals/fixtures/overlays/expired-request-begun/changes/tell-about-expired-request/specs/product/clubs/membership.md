# Club membership [SPEC-EX0A9FFETSA7]

## ADDED Requirements

### Requirement: Notice of an expired join request [DELTA-QB78YM43ARD5]
**Creates:** REQ-FMBY9S4Y18XW

The system SHALL tell a person by email when their join request has expired.

#### Scenario: Request expires [SCN-PQ1KTSNTCM96]
- **WHEN** a pending join request expires
- **THEN** the person who made it is told by email that nobody answered and that they can ask again
