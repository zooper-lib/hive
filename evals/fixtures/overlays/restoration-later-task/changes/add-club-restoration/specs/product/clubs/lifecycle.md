# Club lifecycle [SPEC-3P2SZX7CNRSK]

## ADDED Requirements

### Requirement: Club restoration [DELTA-EF132MARTJ19]
**Creates:** REQ-8AHMW0JB8E1Z

The system SHALL allow only an owner of a club to restore it from the archive.

#### Scenario: Owner restores an archived club [SCN-DQ4803W67BRN]
- **WHEN** an owner of the club restores an `Archived` club
- **THEN** the club transitions to `Active`
- **AND** all members of the club are notified by email

#### Scenario: Non-owner tries to restore a club [SCN-SGAC8B2TZCDB]
- **WHEN** a moderator or member of the club tries to restore it
- **THEN** the request is refused
- **AND** the club stays `Archived`

#### Scenario: Club that is not archived [SCN-JE5PMS0J141S]
- **WHEN** an owner of the club tries to restore an `Active` club
- **THEN** the request is refused
- **AND** nobody is notified

#### Scenario: Mail about a restoration [SCN-7B7XX3RSPT3K]
- **WHEN** the members of a club are notified of its restoration
- **THEN** the mail reads "<name of the club> is active again."

#### Scenario: Who restored the club [SCN-XNA6JEE2QXWA]
- **WHEN** an owner of the club restores it
- **THEN** the club shows who restored it last and when
