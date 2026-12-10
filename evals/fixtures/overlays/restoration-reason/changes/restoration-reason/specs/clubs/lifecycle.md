## MODIFIED Requirements

### Requirement: Club restoration

#### ADDED Scenario: Owner gives a reason
- **WHEN** an owner of the club restores an `Archived` club and gives a reason
- **THEN** the club transitions to `Active`
- **AND** the mail that notifies the members contains the reason

#### ADDED Scenario: Reason is too long
- **WHEN** an owner of the club restores an `Archived` club with a reason of more than 200 characters
- **THEN** the request is refused
- **AND** the club stays `Archived`
