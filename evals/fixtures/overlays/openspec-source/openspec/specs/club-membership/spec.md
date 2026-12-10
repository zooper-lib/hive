# club-membership Specification

## Purpose
Joining a club.

## Requirements
### Requirement: Ask to join
The system SHALL let anyone who is not yet a member ask to join a club.

#### Scenario: Someone asks to join
- **WHEN** a person who is not a member asks to join the club
- **THEN** a pending request is stored

#### Scenario: A member asks to join
- **WHEN** a member of the club asks to join it
- **THEN** the request is rejected

### Requirement: Approve a request
Only owners and moderators SHALL be able to approve a request.

#### Scenario: Approved by a moderator
- **WHEN** an owner or a moderator approves a pending request
- **THEN** the person is a member of the club and is told by email

#### Scenario: Approved by an ordinary member
- **WHEN** an ordinary member tries to approve a request
- **THEN** the attempt is rejected

### Requirement: Requests expire
The system SHALL drop a request that has been pending for 30 days.

#### Scenario: Pending for 30 days
- **GIVEN** a request made 30 days ago that is still pending
- **WHEN** the expiry job runs
- **THEN** the request is gone

#### Scenario: Pending for less than 30 days
- **GIVEN** a request made less than 30 days ago
- **WHEN** the expiry job runs
- **THEN** the request is still pending
