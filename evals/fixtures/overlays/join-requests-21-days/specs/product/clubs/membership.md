# Club membership [SPEC-EX0A9FFETSA7]

## Purpose
How people ask to join a club and how their requests are handled.

## Requirements

### Requirement: Join requests [REQ-P0W2YVVXK139]
The system SHALL let a person who is not a member of a club ask to join it.

#### Scenario: Person asks to join [SCN-XKV4CFGPB6P6]
- **WHEN** a person who is not a member of the club asks to join it
- **THEN** a pending join request is recorded

#### Scenario: Member asks to join again [SCN-5W5Y46SEYFNC]
- **WHEN** a member of the club asks to join it
- **THEN** the request is refused

### Requirement: Approving join requests [REQ-Q9FVFZ0VE4SC]
The system SHALL allow only an owner or a moderator of a club to approve its join requests.

#### Scenario: Moderator approves a request [SCN-705K76WABMP7]
- **WHEN** an owner or moderator of the club approves a pending join request
- **THEN** the person becomes a member of the club
- **AND** the person is notified by email

#### Scenario: Member tries to approve a request [SCN-CGMQAF2C8HBQ]
- **WHEN** a member who is neither owner nor moderator tries to approve a join request
- **THEN** the request is refused

### Requirement: Join request expiry [REQ-3161N2GSM35P]
The system SHALL expire a pending join request 21 days after it was made.

#### Scenario: Request is 21 days old [SCN-WT10YC09TQ2T]
- **GIVEN** a join request that was made 21 days ago and is still pending
- **WHEN** the expiry job runs
- **THEN** the request is removed

#### Scenario: Request is not yet 21 days old [SCN-24SXMSRZD6CR]
- **GIVEN** a join request that was made less than 21 days ago
- **WHEN** the expiry job runs
- **THEN** the request stays pending
