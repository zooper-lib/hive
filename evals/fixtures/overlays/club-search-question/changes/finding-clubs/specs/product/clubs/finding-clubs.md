# Finding clubs [DELTA-8921X2NAZKPH]
**Creates:** SPEC-FW0ZY3ARGCXK

## Purpose
What somebody who looks for a club is offered.

## ADDED Requirements

### Requirement: Archived clubs not offered [DELTA-1HC47883Q8YM]
**Creates:** REQ-YSH9V99R2RPF

The system SHALL NOT offer an archived club to people who look for a club to join, neither on the website nor in the mobile app.

#### Scenario: Looking for a club that is archived [SCN-B2VNVPT9JDXZ]
- **GIVEN** an archived club
- **WHEN** somebody who looks for a club to join searches for it by its name, on the website or in the mobile app
- **THEN** it is not among the clubs they are offered
