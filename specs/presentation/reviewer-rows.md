# Reviewer rows [SPEC-W2YTTA7WBABP]

## Purpose
In Claude Code, show on the native row of a reviewing subagent which persona reviews, where that is unambiguous, while keeping everything the row shows natively.

## Requirements

### Requirement: Persona identity on a reviewer's row [REQ-85KJZF9S0WE8]
The system SHALL add the persona identity of contributions (a coloured bar and the name in the normal text colour) to the native row of a subagent whose prompt holds the definition of exactly one Hive persona.

#### Scenario: A reviewer is started [SCN-REV35RJ95639]
- **WHEN** Hive's `review` skill starts a subagent with the full definition of Tilda
- **THEN** that subagent's row shows Tilda

#### Scenario: Two reviewers [SCN-K007AGAE03JD]
- **WHEN** `review` starts one subagent with Diego's definition and one with Tilda's
- **THEN** each row shows its own persona

### Requirement: Unmatched rows stay native [REQ-GDRTW6TZ8P8F]
The system SHALL leave a subagent's row unchanged when its prompt holds no persona definition, those of several personas, in full or begun, or an altered one. White space at the end of a line does not count as altered.

#### Scenario: An ordinary subagent [SCN-VB26ZX9DD86K]
- **WHEN** a subagent is started whose prompt holds no persona definition
- **THEN** its row is drawn as without Hive

#### Scenario: Several definitions [SCN-N003HZ5B8DZ2]
- **WHEN** a subagent is started whose prompt holds the definitions of two personas
- **THEN** its row is drawn as without Hive

#### Scenario: An altered definition [SCN-QQ6ZVDJWKMGN]
- **WHEN** a subagent is started whose prompt holds Tilda's definition with a heading changed
- **THEN** its row is drawn as without Hive

### Requirement: Native information kept [REQ-BR1ZMTKQZYK6]
The system SHALL keep the row's native description, status, duration, token information and interactions. It SHALL follow Claude Code's own handling of a subagent's row: it SHALL NOT add lifecycle information of its own, and SHALL NOT keep or recreate a row that Claude Code removes.

#### Scenario: A reviewer finishes [SCN-30XJ8CT7GPG0]
- **GIVEN** a row shows Tilda
- **WHEN** the subagent completes
- **THEN** Claude Code shows the completion as it does without Hive
- **AND** nothing of Hive's reports it

#### Scenario: Claude Code removes the row [SCN-PHBMRDXQAVYG]
- **GIVEN** a row shows Tilda
- **WHEN** Claude Code removes the row
- **THEN** the row is gone, and nothing of Hive's stands in its place

#### Scenario: Claude Code keeps the row of a finished reviewer [SCN-B3N4501EFTVB]
- **GIVEN** a row shows Tilda
- **WHEN** the subagent completes and Claude Code keeps its row
- **THEN** the row shows Claude Code's own status beside Tilda

### Requirement: Without the presentation [REQ-9THWBKGPJT8C]
The identity is established on the rows of the terminal and on those of the VS Code extension's focus view. Hive's reviews SHALL work unchanged where it cannot be shown: in Codex, without plugin modules, where the persona definitions cannot be read, on a surface where it is not established, which includes the desktop app, and when drawing it fails.

#### Scenario: Desktop app [SCN-TZZY59429MJ7]
- **WHEN** `review` starts a reviewer in the desktop app
- **THEN** the reviewer's row is drawn as without Hive

#### Scenario: Drawing fails [SCN-3EB73CBKZXVA]
- **WHEN** adding the identity to a row fails
- **THEN** the row is drawn as without Hive
