## MODIFIED Requirements

### Requirement: What counts as shown

#### MODIFIED Scenario: Tool that ran and reported a problem
- **GIVEN** an action that is allowed only when a tool could not be used
- **WHEN** the tool ran and reported a problem with what it examined
- **THEN** the exception does not apply, and the action is a violation
