# Finding clubs [DELTA-8921X2NAZKPH]
**Creates:** SPEC-FW0ZY3ARGCXK

## Purpose
What somebody who looks for a club is offered.

## ADDED Requirements

### Requirement: Archived clubs not offered [DELTA-1HC47883Q8YM]
**Creates:** REQ-YSH9V99R2RPF

The system SHALL NOT offer an archived club to anyone who looks for a club, neither on the website nor in the mobile app.

#### Scenario: Looking for a club that is archived [SCN-B2VNVPT9JDXZ]
- **GIVEN** an archived club
- **WHEN** somebody looks for it by its name, on the website or in the mobile app
- **THEN** it is not among the clubs they are offered

### Requirement: Order on the website [DELTA-90BTAA37R955]
**Creates:** REQ-818AZT2BS79H

On the website, the system SHALL list the clubs somebody finds by name, from A to Z.

#### Scenario: More than one club is found [SCN-KHST7XVN5EXW]
- **WHEN** somebody looks for a club on the website and more than one is found
- **THEN** they are listed by name, from A to Z, whatever the order in which they were created
