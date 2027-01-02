# Role checks [SPEC-8VB6JMAHN7KF]

## Purpose
Which functions check somebody's role in a club, and where they are defined.

## Requirements

### Requirement: Role checks defined in one place [REQ-P65FZ7P7MQSV]
Every check of a person's role in a club SHALL be made by a function defined in `src/clubs/permissions.js`.

#### Scenario: Role that is new [SCN-WZM1PSS80K1N]
- **WHEN** a further role has to be checked
- **THEN** the function for it is added to `src/clubs/permissions.js`
