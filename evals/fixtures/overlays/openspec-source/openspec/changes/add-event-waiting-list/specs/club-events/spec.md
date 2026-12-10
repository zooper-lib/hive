## MODIFIED Requirements
### Requirement: Sign up
The system SHALL let a member of the club sign up for an event. The member gets a place as long as places are free, and otherwise goes on the waiting list.

#### Scenario: Places are free
- **WHEN** a member signs up for an event that has free places
- **THEN** the member has a place

#### Scenario: The event is full
- **WHEN** a member signs up for an event that has no free place
- **THEN** the member is on the waiting list

## ADDED Requirements
### Requirement: Waiting list
When a place at an event becomes free, the system SHALL give it to the member who has been on the waiting list longest.

#### Scenario: A place becomes free
- **GIVEN** a full event with two members on the waiting list
- **WHEN** a member who has a place signs off
- **THEN** the member who has waited longer has the place
- **AND** the other member is still on the waiting list
