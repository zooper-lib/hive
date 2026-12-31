# Club lifecycle [SPEC-3P2SZX7CNRSK]

## MODIFIED Requirements

### Requirement: Club restoration [REQ-8AHMW0JB8E1Z]

#### ADDED Scenario: Owner gives a reason [DELTA-SW24E5KS4EKY]
**Creates:** SCN-17P4A9WPPKWT

- **WHEN** an owner of the club restores an `Archived` club and gives a reason
- **THEN** the club transitions to `Active`
- **AND** the mail that notifies the members contains the reason

#### ADDED Scenario: Reason is too long [DELTA-602J9F3NYDP4]
**Creates:** SCN-Y3QT8EA4G7ME

- **WHEN** an owner of the club restores an `Archived` club with a reason of more than 200 characters
- **THEN** the request is refused
- **AND** the club stays `Archived`
