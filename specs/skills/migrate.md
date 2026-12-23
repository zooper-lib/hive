# Migrating specifications (migrate) [SPEC-FDWWGR1WB7EA]

## Purpose
What Hive's `migrate` skill reliably achieves beyond what `specs/skills/activities.md` requires of every activity: specifications a team already works by, and their pending changes with their actual progress, represented in Hive with the same meaning, and nothing converted that would need a new decision.

## Requirements

### Requirement: Only an authoritative source is migrated [REQ-DQE2QC6M00G7]
The skill SHALL migrate what the team works by, and SHALL send behavior that is only evidenced to Hive's `bootstrap` skill.

#### Scenario: Authority unclear [SCN-9E9NYJVQX551]
- **WHEN** it is not evident whether a source is authoritative
- **THEN** the user says which it is

### Requirement: A conversion keeps the meaning [REQ-1VAJ95PSSN9F]
The skill SHALL restructure and reformulate without introducing, removing or reinterpreting behavior.

#### Scenario: Derived scenario [SCN-8JS2VW68DDQM]
- **WHEN** a scenario is derived from a rule of the source
- **THEN** it says what the source says and no more: a necessary condition does not become a sufficient one, and no error message, code or condition is added

#### Scenario: Recommendation [SCN-KZ306XW5ZRTZ]
- **WHEN** the source only recommends something
- **THEN** it is neither made an obligation nor dropped silently: it stays in the source, and the report names it

#### Scenario: Ambiguity [SCN-F1PSE354FEXE]
- **WHEN** a statement cannot be converted without deciding something about behavior
- **THEN** the user is asked, the specification concerned stays unmigrated while it is unclear, and an answer that would change established behavior goes to Hive's `specify` skill

#### Scenario: Source leaves something unsaid [SCN-GZ27GJW217TT]
- **WHEN** a statement can be written as the source says it, and the source leaves a neighbouring point open
- **THEN** it is converted in the source's own words, the open point is named in the account, and nothing is asked

#### Scenario: Migration run again [SCN-GN2DBKT30XED]
- **WHEN** a migration is run again and source content is not in Hive
- **THEN** it is not reported as missed, only what is still needed to convert it is asked, and the removal of the source is not raised again unless something new was migrated

#### Scenario: Removal [SCN-04DYY3KB24EV]
- **WHEN** a source delta leaves something out and it is unclear whether that is meant as a removal
- **THEN** it is not read as one, and it is an open question in the migrated change

### Requirement: Only verified conversions enter the specifications [REQ-QTWBZXFJ3933]
The skill SHALL write a living specification only when every requirement, scenario and constraint of the source was compared with the result, and SHALL never leave a partial conversion in `specs/`.

#### Scenario: Existing Hive specification or change [SCN-R4ZNXJZ7SSFX]
- **WHEN** Hive already holds a specification or change for what is migrated
- **THEN** it is reported as already represented where it demonstrably means the same, and as a collision otherwise, and it is never overwritten or merged

#### Scenario: Specifications that depend on each other [SCN-TT04KDZXPXCJ]
- **WHEN** specifications keep their meaning only together
- **THEN** they are converted, verified and written together

### Requirement: Progress is preserved where it can be established [REQ-XAHXFQ4QG9H9]
The skill SHALL neither lose nor invent the progress of a pending change.

#### Scenario: Complete artifact [SCN-Q2PFHV5D51RP]
- **WHEN** the source activity was demonstrably complete, the conversion kept everything, and the migrated artifact meets what Hive requires of it
- **THEN** `None` is written under its `Open Questions`, and otherwise what is missing is a question there

#### Scenario: Task [SCN-BFZZ13QNZ478]
- **WHEN** a task of the source is ticked
- **THEN** it stays ticked only with evidence the source recorded or a check carried out now, and is reopened otherwise, and no way of verifying or evidence is invented

#### Scenario: Baseline [SCN-GEK8JM95Z10X]
- **WHEN** a change builds on specifications or on another change that is not migrated
- **THEN** it is left unmigrated or migrated with the gap as an open question, and never shown as ready

#### Scenario: Tension the source did not raise [SCN-2H6A8X8HNCEJ]
- **WHEN** a migrated change that was complete in the source stands in tension with other knowledge of the project, and the source did not raise it
- **THEN** the tension is named in the account of the migration, and the artifact is not made incomplete for it

### Requirement: The source is the user's [REQ-EJCAP90X61DT]
The skill SHALL leave the source unchanged unless the user explicitly decides otherwise.

#### Scenario: Cleanup [SCN-K9V29K058C1D]
- **WHEN** the user decides to remove migrated source artifacts
- **THEN** only what was migrated and verified is removed, and a file that also holds unmigrated content is put to the user explicitly

### Requirement: The account of the migration [REQ-4W3QE5SZ3CSN]
The skill SHALL tell the user what was migrated and verified, what could not be represented faithfully, and what stays unmigrated and why.

#### Scenario: Item left unmigrated [SCN-5XT507V6P74Z]
- **WHEN** an item in scope has an unresolved ambiguity, mapping or collision
- **THEN** the activity is not concluded without the user's decision about it
