## MODIFIED Requirements

### Requirement: Fit with the specifications and the other changes

#### MODIFIED Scenario: Conflict with another pending change
- **WHEN** the change contradicts another pending change, whether for the same specification or another
- **THEN** the conflict is recorded in the `idea.md` of both changes and is the user's to resolve

### Requirement: Effort in proportion to the change

#### MODIFIED Scenario: Small change
- **WHEN** a change concerns one specification and the request and the project's knowledge settle its behavior except for straightforward points
- **THEN** the definition can be written in one pass and be complete after one confirmation by the user

#### MODIFIED Scenario: Change that turns out larger
- **WHEN** the work on a change that looked small meets a decision with real alternatives, a further specification, or another pending change
- **THEN** the definition continues with that question, and nothing is settled silently to keep it small
