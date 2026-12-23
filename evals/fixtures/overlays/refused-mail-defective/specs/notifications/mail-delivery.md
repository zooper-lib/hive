# Mail delivery [SPEC-2FTWEACXQSPX]

## Purpose
How the mails the service writes reach the people they are for.

## Requirements

### Requirement: Attempts to deliver a mail [REQ-TPGYP0ZTQHR2]
The system SHALL try to deliver a mail up to five times before it gives up, and SHALL NOT try a mail again whose address does not exist.

#### Scenario: Mail server is unreachable for a moment [SCN-3WN92Q2JYWDW]
- **GIVEN** a mail server that cannot be reached
- **WHEN** it can be reached again before the fifth attempt
- **THEN** the mail is delivered

#### Scenario: Mail server stays unreachable [SCN-JJ7NV9WVFHBX]
- **GIVEN** a mail server that cannot be reached
- **WHEN** the fifth attempt has failed
- **THEN** the mail is reported as not delivered

#### Scenario: Address does not exist [SCN-DXGZJE31F609]
- **GIVEN** a mail to an address that does not exist
- **WHEN** the mail server refuses it for that reason
- **THEN** the mail is not tried again
- **AND** it is reported as not delivered
