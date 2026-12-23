# Waiting list [DELTA-GWDAYYDZQBCZ]
**Creates:** SPEC-XPHM72S8W144

## Purpose
What happens to members who sign up for an event of a club that has no free place.

## ADDED Requirements

### Requirement: Joining the waiting list [DELTA-J7FKWA601KGK]
**Creates:** REQ-ETGG0Q739JFK

The system SHALL put a member who signs up for an event without a free place, as Getting a place [REQ-56BKXS0WMXWZ] defines it, on the waiting list of that event.

#### Scenario: Member signs up for a full event [SCN-8YJ2S0N1K5QJ]
- **GIVEN** an event without a free place
- **WHEN** a member of the club signs up for it
- **THEN** the member is on the waiting list of the event

### Requirement: Place that becomes free [DELTA-K5DQSJHAP12X]
**Creates:** REQ-0S29C7D1Q8KS

When a place becomes free, the system SHALL give it to the member who has been on the waiting list longest and SHALL tell that member by email.

**Rationale:** Any other order would look like favouritism.

#### Scenario: Place becomes free [SCN-7C1NYR4ZDVRK]
- **GIVEN** an event with two members on its waiting list
- **WHEN** a place becomes free
- **THEN** the member who has waited longer has the place and is told by email
