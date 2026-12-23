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

### Requirement: Record of restorations [DELTA-1AD6ZFJ6QHGY]
**Creates:** REQ-CA4BVNAE7CX4

The system SHALL keep a record of who restored which club and when.

#### Scenario: Restart of the system [SCN-3YMY7TFXBVZX]
- **GIVEN** an owner restored a club
- **WHEN** the system is restarted
- **THEN** the record still shows who restored the club and when
