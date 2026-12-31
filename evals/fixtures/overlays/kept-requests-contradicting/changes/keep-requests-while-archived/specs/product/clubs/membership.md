# Club membership [SPEC-EX0A9FFETSA7]

## ADDED Requirements

### Requirement: Join requests of an archived club [DELTA-G3C8HVDT6PBP]
**Creates:** REQ-TCZ0DE9ENSXH

The system SHALL keep the pending join requests of an archived club, however long ago they were made.

#### Scenario: Old request of an archived club [SCN-2WD08PKHXXGK]
- **GIVEN** an `Archived` club with a pending join request that was made 40 days ago
- **WHEN** the expiry job runs
- **THEN** the request stays pending
