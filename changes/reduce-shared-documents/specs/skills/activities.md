## MODIFIED Requirements

### Requirement: Moving between activities

#### ADDED Scenario: Section that is empty
- **WHEN** `Open Questions` of an artifact the activity builds on is absent, or present with nothing under it
- **THEN** the artifact is treated as incomplete, as if it listed a question

### Requirement: Each activity decides only what is its own

#### ADDED Scenario: Hive's own files
- **WHEN** the user asks an activity to change a file of Hive itself
- **THEN** it is not changed, and a report for Hive's repository is offered instead

### Requirement: Questions

#### ADDED Scenario: Answer that contradicts an earlier decision
- **WHEN** an answer contradicts something that was decided earlier
- **THEN** the user is told what both say before either is changed, and neither is overwritten silently

#### ADDED Scenario: Question tool
- **WHEN** the coding agent offers a tool for asking questions
- **THEN** it is used only for a question with real alternatives, and not to ask several questions at once, to invent alternatives or to turn a discussion into a questionnaire
