# Reviewer rows

## Purpose
In Claude Code, show on the native row of a reviewing subagent which persona reviews, where that is unambiguous, while keeping everything the row shows natively.

## ADDED Requirements

### Requirement: Persona identity on a reviewer's row
The system SHALL add the persona identity of contributions (a coloured bar and the name in the normal text colour) to the native row of a subagent whose prompt holds the definition of exactly one Hive persona.

#### Scenario: A reviewer is started
- **WHEN** Hive's `review` skill starts a subagent with the full definition of Tilda
- **THEN** that subagent's row shows Tilda

#### Scenario: Two reviewers
- **WHEN** `review` starts one subagent with Diego's definition and one with Tilda's
- **THEN** each row shows its own persona

### Requirement: Unmatched rows stay native
The system SHALL leave a subagent's row unchanged when its prompt holds no persona definition, those of several personas, in full or begun, or an altered one. White space at the end of a line does not count as altered.

#### Scenario: An ordinary subagent
- **WHEN** a subagent is started whose prompt holds no persona definition
- **THEN** its row is drawn as without Hive

#### Scenario: Several definitions
- **WHEN** a subagent is started whose prompt holds the definitions of two personas
- **THEN** its row is drawn as without Hive

#### Scenario: An altered definition
- **WHEN** a subagent is started whose prompt holds Tilda's definition with a heading changed
- **THEN** its row is drawn as without Hive

### Requirement: Native information kept
The system SHALL keep the row's native description, status, duration, token information and interactions. It SHALL follow Claude Code's own handling of a subagent's row: it SHALL NOT add lifecycle information of its own, and SHALL NOT keep or recreate a row that Claude Code removes.

#### Scenario: A reviewer finishes
- **GIVEN** a row shows Tilda
- **WHEN** the subagent completes
- **THEN** Claude Code shows the completion as it does without Hive
- **AND** nothing of Hive's reports it

#### Scenario: Claude Code removes the row
- **GIVEN** a row shows Tilda
- **WHEN** Claude Code removes the row
- **THEN** the row is gone, and nothing of Hive's stands in its place

#### Scenario: Claude Code keeps the row of a finished reviewer
- **GIVEN** a row shows Tilda
- **WHEN** the subagent completes and Claude Code keeps its row
- **THEN** the row shows Claude Code's own status beside Tilda

### Requirement: Without the presentation
The identity is established on the rows of the terminal and on those of the VS Code extension's focus view. Hive's reviews SHALL work unchanged where it cannot be shown: in Codex, without plugin modules, where the persona definitions cannot be read, on a surface where it is not established, which includes the desktop app, and when drawing it fails.

#### Scenario: Desktop app
- **WHEN** `review` starts a reviewer in the desktop app
- **THEN** the reviewer's row is drawn as without Hive

#### Scenario: Drawing fails
- **WHEN** adding the identity to a row fails
- **THEN** the row is drawn as without Hive
