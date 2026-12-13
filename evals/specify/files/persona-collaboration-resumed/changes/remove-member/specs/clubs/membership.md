## ADDED Requirements

### Requirement: Removing a member
The system SHALL allow a moderator or an owner of a club to remove a member from it, and only an owner to remove a moderator.

#### Scenario: Moderator removes a member
- **WHEN** a moderator or an owner of the club removes a member who is neither moderator nor owner
- **THEN** the person is no longer a member of the club

#### Scenario: Owner removes a moderator
- **WHEN** an owner of the club removes a moderator
- **THEN** the person is no longer a member of the club

#### Scenario: Moderator tries to remove a moderator
- **WHEN** a moderator of the club tries to remove another moderator
- **THEN** the removal is refused

#### Scenario: Somebody tries to remove an owner
- **WHEN** anybody tries to remove an owner of the club
- **THEN** the removal is refused

#### Scenario: Member tries to remove a member
- **WHEN** a member who is neither owner nor moderator tries to remove a member
- **THEN** the removal is refused
