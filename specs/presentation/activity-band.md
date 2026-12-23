# Activity band [SPEC-H5T7WBKTPV4X]

## Purpose
In Claude Code, show above the prompt which Hive activity was last invoked in the main session and who leads it, without changing what the model writes and without claiming a state that cannot be established.

## Requirements

### Requirement: Last invoked activity [REQ-X96ZFSTA1509]
The system SHALL show, above the prompt, the Hive activity most recently invoked in the main session, from its invocation until the conversation is cleared. While Claude Code shows a survey of its own in that place, the system SHALL leave the place to the survey.

#### Scenario: The user invokes an activity [SCN-PCWQEQV88XHT]
- **WHEN** the user invokes Hive's `specify` skill in the main session
- **THEN** the band shows Hive and `specify`

#### Scenario: The model invokes an activity [SCN-81ZNR25WZFW2]
- **WHEN** the coding agent invokes Hive's `plan` skill in the main session
- **THEN** the band shows Hive and `plan`

#### Scenario: A later activity replaces an earlier one [SCN-FY6TXWKW3HYA]
- **GIVEN** the band shows `specify`
- **WHEN** Hive's `design` skill is invoked in the main session
- **THEN** the band shows `design`

#### Scenario: Claude Code shows a survey [SCN-J1CHM4YEVJGB]
- **GIVEN** the band shows `specify`
- **WHEN** Claude Code shows a survey of its own above the prompt
- **THEN** the survey is shown in place of the band
- **AND** the band shows `specify` again once the survey is gone

#### Scenario: No Hive activity was invoked [SCN-BHERPMJGT5BF]
- **WHEN** no Hive skill has been invoked in the conversation
- **THEN** no band is shown

### Requirement: Lead of the activity [REQ-5BAVVCYYR0ZW]
The system SHALL show the lead the skill's metadata names, with the persona identity of contributions: a coloured bar and the name in the normal text colour. An activity without a lead, or whose lead cannot be read, SHALL be shown without one.

#### Scenario: A led activity [SCN-TJ1HFQFD0SPV]
- **WHEN** Hive's `specify` skill is invoked
- **THEN** the band shows Priya as its lead

#### Scenario: An activity without a lead [SCN-S3RX86BD0NKR]
- **WHEN** Hive's `review` skill is invoked
- **THEN** the band shows `review` and no lead

#### Scenario: A lead without a colour [SCN-NKSX1KYH88TG]
- **GIVEN** the persona named as lead has no colour
- **WHEN** the activity is invoked
- **THEN** the lead is shown with a neutral bar

#### Scenario: A lead that cannot be read [SCN-FMXD7DBA6XEJ]
- **GIVEN** the skill's metadata or the persona definitions cannot be read
- **WHEN** Hive's `specify` skill is invoked
- **THEN** the band shows `specify` and no lead

### Requirement: Skills loaded elsewhere [REQ-7A3BTVZBGJTT]
The system SHALL NOT change the band when a skill is loaded inside a subagent, when a skill is only loaded for reading, when an invocation fails, when a skill of another plugin is invoked, or when a skill is called by a short name that more than one command could stand for.

#### Scenario: A subagent loads a Hive skill [SCN-JYXNM22V7SWP]
- **GIVEN** the band shows `specify`
- **WHEN** a subagent loads one of Hive's skills
- **THEN** the band still shows `specify`

#### Scenario: Another plugin's skill [SCN-DMZGEM43MRZ4]
- **GIVEN** the band shows `specify`
- **WHEN** a skill of another plugin is invoked in the main session
- **THEN** the band still shows `specify`

#### Scenario: A skill loaded for reading [SCN-HXQK6PFXVD1P]
- **GIVEN** the band shows `specify`
- **WHEN** the coding agent loads Hive's `plan` skill in the main session only to read it
- **THEN** the band still shows `specify`

#### Scenario: An ambiguous short name [SCN-W02EG7Q9N1SR]
- **GIVEN** the band shows `specify`
- **AND** Hive and another plugin both offer a skill named `plan`
- **WHEN** the coding agent invokes `plan` without naming the plugin
- **THEN** the band still shows `specify`

### Requirement: No claimed state [REQ-QYE02YNVB80M]
The band SHALL NOT state that an activity is running, interrupted or complete.

#### Scenario: The user interrupts a turn [SCN-3F99WA39MREK]
- **GIVEN** the band shows `specify`
- **WHEN** the user interrupts the running turn
- **THEN** the band still shows `specify`, with nothing added

### Requirement: Resumption, compaction and clearing [REQ-V6HTXZTXNNNT]
The system SHALL keep the band when the conversation is resumed or compacted, and SHALL show none after the conversation is cleared.

#### Scenario: Resumed conversation [SCN-MG48J06NY90P]
- **GIVEN** the band showed `plan` when the session ended
- **WHEN** the conversation is resumed
- **THEN** the band shows `plan`

#### Scenario: Compacted conversation [SCN-MYKAYPANDR8R]
- **GIVEN** the band shows `plan`
- **WHEN** the conversation is compacted
- **THEN** the band shows `plan`

#### Scenario: Cleared conversation [SCN-KY821SNTRNSB]
- **GIVEN** the band shows `plan`
- **WHEN** the conversation is cleared
- **THEN** no band is shown

### Requirement: Without the presentation [REQ-EXV6S6RXEAAY]
The band is established in the terminal, the desktop app and the VS Code extension. Hive SHALL work unchanged where the band cannot be shown: in Codex, in a Claude Code without plugin modules, where modules are disabled, on a surface where the band is not established, and when the band fails to draw.

#### Scenario: Codex [SCN-4WZ43FQK0D66]
- **WHEN** Hive is used in Codex
- **THEN** no band is shown and Hive's activities work as before

#### Scenario: The band fails to draw [SCN-W6AN6YG7SWDZ]
- **WHEN** drawing the band fails
- **THEN** no band is shown and the conversation is unaffected
