# Club inactivity [DELTA-NZMWC6QF30CX]
**Creates:** SPEC-B8MZDCT4J6Z5

## Purpose
What happens to a club that nobody uses any more.

## ADDED Requirements

### Requirement: Warning before the purge [DELTA-Q8SDW6P8Y9AM]
**Creates:** REQ-ZSVEKVDBN6BB

The system SHALL warn the owners of an `Active` club by email when the club has had no activity for 24 months.

#### Scenario: Club becomes inactive [SCN-30XJ0JJX3PJB]
- **GIVEN** an `Active` club without a new member or an approved join request for 24 months
- **WHEN** the inactivity job runs
- **THEN** the owners of the club are warned by email that the club will be deleted in 30 days

### Requirement: Purge of inactive clubs [DELTA-QBCT8YDWYEQ4]
**Creates:** REQ-E9CTHJP666V9

The system SHALL delete an `Active` club 30 days after its owners were warned, unless the club had activity since the warning.

#### Scenario: Nobody reacts to the warning [SCN-R6FVV1VWJR02]
- **GIVEN** an `Active` club whose owners were warned 30 days ago, without activity since
- **WHEN** the inactivity job runs
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### Scenario: Activity after the warning [SCN-VCPGEGMMD7BD]
- **GIVEN** an `Active` club whose owners were warned, with a new member since
- **WHEN** the inactivity job runs
- **THEN** the club is kept
