## MODIFIED Requirements

### Requirement: Club deletion
The system SHALL allow only an owner of a club to delete it, at any time, after the owner has confirmed the deletion by typing the club's name.

#### MODIFIED Scenario: Owner deletes a club
- **WHEN** an owner of the club deletes it and types the club's name as confirmation
- **THEN** the club and its data are removed
- **AND** all members of the club are notified by email

#### ADDED Scenario: Owner types a wrong name
- **WHEN** an owner of the club deletes it and types something other than the club's name
- **THEN** the deletion is refused
- **AND** the club keeps its state
