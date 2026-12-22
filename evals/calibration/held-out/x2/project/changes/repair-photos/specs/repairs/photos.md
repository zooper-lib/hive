# Delta for repairs

## ADDED Requirements

### Requirement: Check-in photos
The system SHALL let a mechanic attach up to six photos to a repair when the bike is checked in.

#### Scenario: Photos at check-in
- **WHEN** a mechanic checks in a bike and takes four photos
- **THEN** the four photos are attached to the repair

#### Scenario: Seventh photo
- **WHEN** a repair already has six photos and a mechanic attaches another
- **THEN** the photo is refused

### Requirement: Photos on the status page
The system SHALL show a repair's photos on its status page.

#### Scenario: Customer opens the status page
- **WHEN** a customer opens the status page of their repair
- **THEN** the photos taken at check-in are shown

### Requirement: Photo retention
The system SHALL delete a repair's photos 12 months after the bike was collected.

#### Scenario: Twelve months after collection
- **GIVEN** a bike that was collected 12 months ago
- **WHEN** the deletion runs
- **THEN** the photos of its repair are deleted

#### Scenario: Bike not yet collected
- **GIVEN** a bike that was checked in 13 months ago and has not been collected
- **WHEN** the deletion runs
- **THEN** the photos of its repair are kept
