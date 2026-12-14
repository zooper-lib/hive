## MODIFIED Requirements
### Requirement: Waiting list
When a place at an event becomes free, the system SHALL give it to the member who has been on the waiting list longest, and SHALL tell that member by email.

#### Scenario: A place becomes free
- **GIVEN** a full event with two members on the waiting list
- **WHEN** a member who has a place signs off
- **THEN** the member who has waited longer has the place
- **AND** that member is told by email
- **AND** the other member is still on the waiting list
