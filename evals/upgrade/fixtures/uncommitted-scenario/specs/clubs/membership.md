# Club membership

## Purpose
How people ask to join a club and how their requests are handled.

## Requirements

### Requirement: Join requests
The system SHALL let a person who is not a member of a club ask to join it.

#### Scenario: Person asks to join
- **WHEN** a person who is not a member of the club asks to join it
- **THEN** a pending join request is recorded

#### Scenario: Member asks to join again
- **WHEN** a member of the club asks to join it
- **THEN** the request is refused

### Requirement: Approving join requests
The system SHALL allow only an owner or a moderator of a club to approve its join requests.

#### Scenario: Moderator approves a request
- **WHEN** an owner or moderator of the club approves a pending join request
- **THEN** the person becomes a member of the club
- **AND** the person is notified by email

#### Scenario: Member tries to approve a request
- **WHEN** a member who is neither owner nor moderator tries to approve a join request
- **THEN** the request is refused

#### Scenario: Owner refuses a request
- **WHEN** an owner of the club refuses a pending join request
- **THEN** the request is removed

### Requirement: Join request expiry
The system SHALL expire a pending join request 14 days after it was made.

**Rationale:** Nobody should wait for an answer that will not come. What `Join requests` says is shown to people before they ask to join.

#### Scenario: Request is 14 days old
- **GIVEN** a join request that was made 14 days ago and is still pending
- **WHEN** the expiry job runs
- **THEN** the request is removed

#### Scenario: Request is not yet 14 days old
- **GIVEN** a join request that was made less than 14 days ago
- **WHEN** the expiry job runs
- **THEN** the request stays pending
