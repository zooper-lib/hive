# Refused requests [SPEC-WWVDRSXNWYZK]

## Purpose
What a client of the HTTP API is answered when a request is refused.

## Requirements

### Requirement: Answer to a refused request [REQ-GGQ9WFW7N189]
The system SHALL answer a refused request with a status that says what kind of refusal it is, and with a code that names the reason.

#### Scenario: Not allowed [SCN-482FE1B47YS5]
- **WHEN** a person asks for something their role in the club does not allow
- **THEN** the answer has the status 403 and the code `forbidden`

#### Scenario: Not found [SCN-96RH662ZSH1P]
- **WHEN** a request names a club or a join request that does not exist
- **THEN** the answer has the status 404

#### Scenario: Not possible in this state [SCN-ST94QS0GHH63]
- **WHEN** a request does not fit the state of the club or of the person's membership
- **THEN** the answer has the status 409
