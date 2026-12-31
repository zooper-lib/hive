# Club lifecycle [SPEC-3P2SZX7CNRSK]

## ADDED Requirements

### Requirement: Warning before deletion [DELTA-FJ08QFYT8CJA]
**Creates:** REQ-ZBM9QAQ7F02C

The system SHALL warn the owners of an archived club once by email, seven days before the club is deleted because its retention period has passed.

#### Scenario: Club is due in seven days [SCN-Y3DS3KECA3YE]
- **GIVEN** a club that was archived 83 days ago
- **WHEN** the retention job runs
- **THEN** each owner of the club is told by email that it will be deleted
- **AND** no moderator and no member is told

#### Scenario: Owners were warned already [SCN-W29JPZ479YWS]
- **GIVEN** a club whose owners were warned the night before
- **WHEN** the retention job runs
- **THEN** nobody is warned again
