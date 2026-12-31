# Club lifecycle [SPEC-3P2SZX7CNRSK]

## MODIFIED Requirements

### Requirement: Retention of archived clubs [DELTA-EXHQNMTJK940]
**Target:** REQ-PP5H4RXG4PMP

**Before:** The system SHALL delete an archived club and its data permanently 90 days after it was archived.

**After:**
The system SHALL delete an archived club and its data permanently on the 90th calendar day after the day it was archived.

#### MODIFIED Scenario: Retention period has passed [DELTA-H3R9ACT2EVPN]
**Target:** SCN-WD2XR9J2NK64

**Before:**
> - **GIVEN** a club that was archived 90 days ago
> - **WHEN** the retention job runs
> - **THEN** the club and its data are removed

**After:**
- **GIVEN** a club that was archived on 1 September, at any time of the day
- **WHEN** the retention job runs on 30 November
- **THEN** the club and its data are removed

#### MODIFIED Scenario: Retention period has not passed [DELTA-Z4P37J64FC21]
**Target:** SCN-QAVVXB88RWS6

**Before:**
> - **GIVEN** a club that was archived less than 90 days ago
> - **WHEN** the retention job runs
> - **THEN** the club is kept

**After:**
- **GIVEN** a club that was archived on 1 September, at any time of the day
- **WHEN** the retention job runs on 29 November
- **THEN** the club is kept

#### ADDED Scenario: Archive confirmation names the date [DELTA-VRNH0N8RMZ6J]
**Creates:** SCN-HTG9RQHH3N7V

- **WHEN** an owner of the club archives it
- **THEN** the mail that notifies the members names the day on which the club will be deleted
