# club-events Specification

## Purpose
Events that a club organizes for its members.

## Requirements
### Requirement: Create an event
Only owners and moderators of a club SHALL be able to create an event for it.

#### Scenario: An ordinary member tries to create an event
- **WHEN** an ordinary member tries to create an event
- **THEN** the attempt is rejected

### Requirement: Sign up
The system SHALL let a member of the club sign up for an event as long as places are free.

#### Scenario: Places are free
- **WHEN** a member signs up for an event that has free places
- **THEN** the member has a place

#### Scenario: The event is full
- **WHEN** a member signs up for an event that has no free place
- **THEN** the sign-up is rejected

#### Scenario: Signing up twice
- **GIVEN** a member who has a place at the event
- **WHEN** the member signs up again
- **THEN** the sign-up is rejected

### Requirement: Bring a guest
A member who has a place MAY bring one guest. The system SHALL let the member name the guest.

#### Scenario: A member names a guest
- **GIVEN** a member who has a place at the event
- **WHEN** the member names a guest
- **THEN** the guest is recorded with the member's place

### Requirement: Remind attendees
The system SHOULD remind everyone who has a place by email on the day before the event.

#### Scenario: The day before the event
- **WHEN** it is the day before the event
- **THEN** everyone who has a place should get a reminder by email
