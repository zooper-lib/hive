## MODIFIED Requirements

### Requirement: Club deletion
The system SHALL allow only an owner of a club to delete it, only while the club is archived, and only after the owner has confirmed the deletion by typing the club's name exactly, upper and lower case included.

#### MODIFIED Scenario: Owner deletes an archived club
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it and types the club's name as confirmation
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### ADDED Scenario: Owner types a wrong name
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it and types something other than the club's name, for example the name in different upper and lower case
- **THEN** the deletion is refused
- **AND** the club stays `Archived`

#### ADDED Scenario: Owner gives no confirmation
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it without typing anything as confirmation
- **THEN** the deletion is refused
- **AND** the club stays `Archived`
