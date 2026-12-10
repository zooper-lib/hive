## MODIFIED Requirements
### Requirement: Delete a club
Only owners of a club SHALL be able to delete it, and only while it is archived.

#### Scenario: Deleted by an owner
- **GIVEN** an archived club
- **WHEN** an owner deletes the club
- **THEN** the club is removed together with its data
- **AND** an email goes to every member of the club

#### Scenario: Deleted by someone else
- **WHEN** a moderator or an ordinary member tries to delete the club
- **THEN** the attempt is rejected

#### Scenario: An owner tries to delete an active club
- **WHEN** an owner tries to delete a club that is active
- **THEN** the attempt is rejected and the club remains active
