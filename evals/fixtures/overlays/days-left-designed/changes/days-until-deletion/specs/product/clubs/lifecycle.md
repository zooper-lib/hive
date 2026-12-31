# Club lifecycle [SPEC-3P2SZX7CNRSK]

## ADDED Requirements

### Requirement: Days until deletion [DELTA-W0Q5WVEYDBQP]
**Creates:** REQ-C5Y0RXBNXHG1

The system SHALL tell an owner of an archived club how many full days are left until the club is deleted, and nobody else.

#### Scenario: Owner looks right after the archiving [SCN-WRMH2RPSPVMP]
- **GIVEN** a club that was archived this moment
- **WHEN** an owner of the club asks how many days are left
- **THEN** the answer is 90

#### Scenario: A day has begun [SCN-SZWT82R8968V]
- **GIVEN** a club that was archived ten hours ago
- **WHEN** an owner of the club asks how many days are left
- **THEN** the answer is 89

#### Scenario: Non-owner asks [SCN-XWP47723BMND]
- **WHEN** a moderator or member of the club asks how many days are left
- **THEN** the request is refused

#### Scenario: Club is not archived [SCN-G7CBK2Y64AEW]
- **WHEN** an owner asks how many days are left for an `Active` club
- **THEN** the request is refused
