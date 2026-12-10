# club-fees Specification

## Purpose
What members pay for a club and what they get back.

## Requirements
### Requirement: Yearly fee
The system SHALL charge a member the yearly fee of the club on the day the member joins and on every anniversary of that day.

#### Scenario: A person joins a club with a fee
- **WHEN** a person becomes a member of a club with a yearly fee
- **THEN** the fee is charged on that day

### Requirement: Refund
A member who leaves the club during a year that is paid for SHALL get back the part of the fee for the rest of that year, unless the member leaves shortly before the end of it.

#### Scenario: A member leaves
- **WHEN** a member leaves in the middle of a year that is paid for
- **THEN** the part of the fee for the rest of the year is refunded
