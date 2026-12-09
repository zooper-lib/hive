## MODIFIED Requirements

### Requirement: Club deletion
The system SHALL allow an owner of a club to delete it only while it is archived.

#### MODIFIED Scenario: Owner deletes a club
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed

#### ADDED Scenario: Owner tries to delete an active club
- **WHEN** an owner of the club tries to delete an `Active` club
- **THEN** the deletion is refused
- **AND** the club stays `Active`
