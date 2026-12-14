## MODIFIED Requirements

### Requirement: Retention of archived clubs
The system SHALL delete an archived club and its data permanently on the 90th calendar day after the day it was archived.

#### MODIFIED Scenario: Retention period has passed
- **GIVEN** a club that was archived on 1 September, at any time of the day
- **WHEN** the retention job runs on 30 November
- **THEN** the club and its data are removed

#### MODIFIED Scenario: Retention period has not passed
- **GIVEN** a club that was archived on 1 September, at any time of the day
- **WHEN** the retention job runs on 29 November
- **THEN** the club is kept

#### ADDED Scenario: Archive confirmation names the date
- **WHEN** an owner of the club archives it
- **THEN** the mail that notifies the members names the day on which the club will be deleted
