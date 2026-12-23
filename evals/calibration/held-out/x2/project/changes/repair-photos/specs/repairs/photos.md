# Delta for repairs [DELTA-4QDQKGRDPMMW]
**Creates:** SPEC-R8BM2T3VQ7BW

## ADDED Requirements

### Requirement: Check-in photos [DELTA-VYY68NZVEPT8]
**Creates:** REQ-S6WPZ6CMYNJW

The system SHALL let a mechanic attach up to six photos to a repair when the bike is checked in.

#### Scenario: Photos at check-in [SCN-M02E9C5GVK1R]
- **WHEN** a mechanic checks in a bike and takes four photos
- **THEN** the four photos are attached to the repair

#### Scenario: Seventh photo [SCN-XCCBH8BXY5H3]
- **WHEN** a repair already has six photos and a mechanic attaches another
- **THEN** the photo is refused

### Requirement: Photos on the status page [DELTA-49VSVS2FYG0K]
**Creates:** REQ-5SK8A71P8Q8R

The system SHALL show a repair's photos on its status page.

#### Scenario: Customer opens the status page [SCN-QF49CFPS4WNP]
- **WHEN** a customer opens the status page of their repair
- **THEN** the photos taken at check-in are shown

### Requirement: Photo retention [DELTA-2S8ZKHRM3C40]
**Creates:** REQ-AEVSM9VG80AG

The system SHALL delete a repair's photos 12 months after the bike was collected.

#### Scenario: Twelve months after collection [SCN-1ANA6FKSSZXZ]
- **GIVEN** a bike that was collected 12 months ago
- **WHEN** the deletion runs
- **THEN** the photos of its repair are deleted

#### Scenario: Bike not yet collected [SCN-A14GD2GMFPFA]
- **GIVEN** a bike that was checked in 13 months ago and has not been collected
- **WHEN** the deletion runs
- **THEN** the photos of its repair are kept
