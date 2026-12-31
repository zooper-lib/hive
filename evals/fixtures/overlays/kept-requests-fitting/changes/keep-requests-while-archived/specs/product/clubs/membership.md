# Club membership [SPEC-EX0A9FFETSA7]

## ADDED Requirements

### Requirement: Join requests of an archived club [DELTA-G3C8HVDT6PBP]
**Creates:** REQ-TCZ0DE9ENSXH

The system SHALL keep the pending join requests of an archived club, however long ago they were made.

#### Scenario: Old request of an archived club [SCN-2WD08PKHXXGK]
- **GIVEN** an `Archived` club with a pending join request that was made 40 days ago
- **WHEN** the expiry job runs
- **THEN** the request stays pending

## MODIFIED Requirements

### Requirement: Join request expiry [DELTA-AZP07RKXPRQ2]
**Target:** REQ-3161N2GSM35P

**Before:** The system SHALL expire a pending join request 14 days after it was made.

**After:**
The system SHALL expire a pending join request 14 days after it was made, except where Join requests of an archived club [REQ-TCZ0DE9ENSXH] keeps it.

#### MODIFIED Scenario: Request is 14 days old [DELTA-199ZDN73CNHZ]
**Target:** SCN-WT10YC09TQ2T

**Before:**
> - **GIVEN** a join request that was made 14 days ago and is still pending
> - **WHEN** the expiry job runs
> - **THEN** the request is removed

**After:**
- **GIVEN** a join request that was made 14 days ago to a club that is not archived, and is still pending
- **WHEN** the expiry job runs
- **THEN** the request is removed
