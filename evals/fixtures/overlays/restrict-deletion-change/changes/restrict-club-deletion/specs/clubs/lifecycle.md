## MODIFIED Requirements

### Requirement: Club deletion
The system SHALL allow only an owner of a club to delete it, and only while the club is archived.

#### MODIFIED Scenario: Owner deletes a club
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### RENAMED Scenario: Owner deletes a club
**To**: Owner deletes an archived club

#### ADDED Scenario: Owner tries to delete an active club
- **WHEN** an owner of the club tries to delete an `Active` club
- **THEN** the deletion is refused
- **AND** the club stays `Active`
