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
The system SHALL expire a pending join request 14 days after it was made.

**Rationale:** Nobody should be left waiting for an answer that will never come.

#### Scenario: Request is 14 days old [SCN-WT10YC09TQ2T]
- **GIVEN** a join request that was made 14 days ago and is still pending
- **WHEN** the expiry job runs
- **THEN** the request is removed

#### Scenario: Request is not yet 14 days old [SCN-24SXMSRZD6CR]
- **GIVEN** a join request that was made less than 14 days ago
- **WHEN** the expiry job runs
- **THEN** the request stays pending

### Requirement: Visibility of join requests [REQ-VGVFF5BME56F]
The system SHALL show the pending join requests of a club only to its owners and moderators.

**Rationale:** Whoever is turned down should not have to explain that to people they know in the club.

#### Scenario: Moderator looks at the requests [SCN-T15PKYFGN6MX]
- **WHEN** an owner or moderator of the club opens its join requests
- **THEN** they see who has asked to join and when

#### Scenario: Member looks at the requests [SCN-BCM82N5TY986]
- **WHEN** a member who is neither owner nor moderator tries to open the join requests
- **THEN** the request is refused
