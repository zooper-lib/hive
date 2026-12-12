## MODIFIED Purpose
The operations on Hive's artifacts that give the same result every time: validating a delta, the projected state, consolidation, reading the state of ideas and changes, and finding where the other pending changes name what a change alters. The format they work on is defined in `plugin/docs/specification-format.md`.

## ADDED Requirements

### Requirement: Related changes
The tooling SHALL list the places in the other pending changes that name what a change alters or a text it is given, SHALL change no file while doing so, and SHALL present what it lists as places to read, not as effects.

#### Scenario: What is searched for
- **WHEN** the related changes of a change are asked for
- **THEN** the search covers each capability the change has a delta for, the name of every requirement its deltas add, modify, rename or remove, the name of every scenario they add, modify, rename or remove, the new names of what is renamed, and every text given with `--term`
- **AND** the output lists what was searched for

#### Scenario: Where it is searched
- **WHEN** the search runs
- **THEN** it reads `idea.md`, `design.md`, `tasks.md` and the delta specifications of every other change in `changes/`, and no session log
- **AND** a line matches when it contains the text, whatever the case of the letters

#### Scenario: Change that names what is altered
- **WHEN** another change contains a matching line
- **THEN** the change is listed with the file, the line number, what matched and the line

#### Scenario: Relation that is declared or structural
- **WHEN** another change depends on the change, is a prerequisite of it, or has a delta for the same capability
- **THEN** that is listed for it, and for a delta of the same capability the requirements both deltas operate on are named
- **AND** the lines of that delta are listed only where they match a text given with `--term`

#### Scenario: Change that names nothing
- **WHEN** another change contains no match and has no declared or structural relation
- **THEN** it is listed by name among the changes in which nothing was found

#### Scenario: Search without a change
- **WHEN** only texts are given and no change
- **THEN** every change in `changes/` is searched for them

#### Scenario: Nothing to search for
- **WHEN** neither a change nor a text is given
- **THEN** the command says so and ends with the status for a command that could not be run

#### Scenario: Result
- **WHEN** the search has run
- **THEN** the command succeeds whether or not anything was found, and says that a change which relies on the altered behavior without naming it is not found
