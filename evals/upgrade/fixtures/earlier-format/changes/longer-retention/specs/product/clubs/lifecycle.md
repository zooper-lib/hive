# Club lifecycle

## MODIFIED Requirements

### Requirement: Retention of archived clubs
The system SHALL delete an archived club and its data permanently 180 days after it was archived.

#### Scenario: Retention period has passed
- **GIVEN** a club that was archived 180 days ago
- **WHEN** the retention job runs
- **THEN** the club and its data are removed

#### Scenario: Retention period has not passed
- **GIVEN** a club that was archived less than 180 days ago
- **WHEN** the retention job runs
- **THEN** the club is kept
