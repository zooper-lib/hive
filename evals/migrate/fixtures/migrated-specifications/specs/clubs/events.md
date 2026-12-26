# Club events [SPEC-ABCN2GVVP6F0]

## Purpose
Events that a club organizes for its members.

## Requirements

### Requirement: Create an event [REQ-Q0C0QSNXY5F5]
The system SHALL allow only owners and moderators of a club to create an event for it.

#### Scenario: An ordinary member tries to create an event [SCN-TFZ8V4C5FHMS]
- **WHEN** an ordinary member of the club tries to create an event for it
- **THEN** the attempt is refused

### Requirement: Sign up [REQ-VXK3ZYE3N2XY]
The system SHALL let a member of the club sign up for an event as long as places are free.

#### Scenario: Places are free [SCN-M5ZQDMMQXB8T]
- **WHEN** a member of the club signs up for an event that has free places
- **THEN** the member has a place

#### Scenario: The event is full [SCN-78B7CMP1HNEN]
- **WHEN** a member of the club signs up for an event that has no free place
- **THEN** the sign-up is refused

#### Scenario: Signing up twice [SCN-VY93QJDTZ9HJ]
- **GIVEN** a member who has a place at the event
- **WHEN** the member signs up again
- **THEN** the sign-up is refused

### Requirement: Bring a guest [REQ-73VAFXEH5MYR]
The system SHALL allow a member who has a place at an event to bring one guest, and SHALL let the member name the guest.

#### Scenario: A member names a guest [SCN-7R7GCZQR1J3F]
- **GIVEN** a member who has a place at the event
- **WHEN** the member names a guest
- **THEN** the guest is recorded with the member's place
