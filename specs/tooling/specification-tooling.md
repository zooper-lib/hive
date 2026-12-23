# Specification tooling [SPEC-PN8TC3SQHW79]

## Purpose
The operations on Hive's artifacts that give the same result every time: validating a delta, the projected state, consolidation, reading the state of ideas and changes, and finding where the other pending changes name what a change alters. The format they work on is defined in `plugin/docs/specification-format.md`.

## Requirements

### Requirement: Validation of a delta [REQ-XJQ6HMXGN59K]
The tooling SHALL report every way in which a delta specification of a change does not fit the specification it targets, and SHALL change no file while doing so.

#### Scenario: Delta that fits [SCN-SX00WQ1CC9QS]
- **WHEN** a change is validated whose deltas fit
- **THEN** each delta is reported as fitting
- **AND** the command succeeds

#### Scenario: Named item that does not exist [SCN-WWXZ76HNA1W9]
- **WHEN** a delta modifies, renames or removes a requirement or scenario that the targeted specification does not hold
- **THEN** the item is reported by name
- **AND** the command fails

#### Scenario: Contradicting operations [SCN-W5SDP5HFWQEJ]
- **WHEN** a delta removes a requirement and also modifies or renames it
- **THEN** the contradiction is reported

#### Scenario: Two items with the same name [SCN-7R9BH3P8XMV4]
- **WHEN** carrying out a delta would leave two requirements of a capability, or two scenarios of a requirement, with the same name
- **THEN** the name is reported

#### Scenario: Ambiguous reference [SCN-1T0EPR4YP31J]
- **WHEN** the targeted specification holds a requirement name more than once
- **THEN** the ambiguity is reported

#### Scenario: Plain Purpose for an existing capability [SCN-AZHV6CXTTVH8]
- **WHEN** a delta for an existing capability holds a plain `## Purpose`
- **THEN** this is reported

#### Scenario: Last requirement removed without removing the capability [SCN-60FFKZGCZKSR]
- **WHEN** a delta removes every requirement of a capability and holds no `## REMOVED Capability`
- **THEN** this is reported

#### Scenario: Incomplete capability removal [SCN-TFN3DTE9FZ9M]
- **WHEN** a delta with `## REMOVED Capability` does not list every requirement, holds other operations, or the specification holds content the delta does not account for
- **THEN** each of these is reported

#### Scenario: Malformed operation [SCN-V9HVN38EPGDJ]
- **WHEN** a scenario heading inside a modified requirement carries no operation, a removal gives no reason, a rename gives no new name, or an added requirement lacks a normative statement or a scenario
- **THEN** each of these is reported

### Requirement: Projected state [REQ-8PEBC2WXK94F]
The tooling SHALL validate a delta against the living specification with the deltas of the change's declared prerequisites carried out, each prerequisite's own prerequisites first, and SHALL count no other pending change.

#### Scenario: Delta builds on a declared prerequisite [SCN-VVXC4HZYC96Q]
- **GIVEN** a change that declares another change under `Depends on`
- **WHEN** its delta names a requirement that only the prerequisite's delta adds
- **THEN** the delta is reported as fitting

#### Scenario: Pending change that is not declared [SCN-EAZYKBN80W0M]
- **GIVEN** a change without `Depends on`
- **WHEN** its delta names a requirement that only another pending change adds
- **THEN** the requirement is reported as not existing

#### Scenario: Dependencies form a cycle [SCN-88DGMB5YMYPR]
- **WHEN** the declared dependencies lead back to the change itself
- **THEN** the cycle is reported, and no delta of the change is validated

#### Scenario: Prerequisite whose delta does not fit [SCN-7MVVA0Y2G8MT]
- **WHEN** the delta of a declared prerequisite does not fit
- **THEN** it is reported that there is no projected state

#### Scenario: Showing the specification with the change carried out [SCN-VAVA82VGJJ02]
- **WHEN** the projected specification of a change is asked for
- **THEN** each targeted specification is printed as it will stand with the prerequisites and the change carried out
- **AND** no file is written

### Requirement: Consolidation [REQ-7AK4BHSJ3KZC]
The tooling SHALL carry out every operation of a change's deltas on the living specifications, SHALL leave all other text of those files as it is, and SHALL either complete for all deltas of the change or leave every living specification as it was.

#### Scenario: Change is consolidated [SCN-0CJ52K4AHYZQ]
- **GIVEN** a change without an entry under `Depends on` whose deltas fit the living specifications
- **WHEN** it is consolidated
- **THEN** each targeted living specification holds the result of its delta, without operation keywords or reasons
- **AND** no other file of the project is changed, the change folder included

#### Scenario: New capability [SCN-6KTNVP6P8KP1]
- **WHEN** a consolidated delta is for a capability without a living specification
- **THEN** the file is created with the title, the Purpose and the added requirements

#### Scenario: Removed capability [SCN-1GW8XGAAV9RR]
- **WHEN** a consolidated delta removes a capability
- **THEN** the living specification file is deleted

#### Scenario: Prerequisite still declared [SCN-EESA18RYBH66]
- **WHEN** a change with an entry under `Depends on` is to be consolidated
- **THEN** it is refused, and nothing is changed

#### Scenario: One delta does not fit [SCN-AH44RT34YPF3]
- **WHEN** one of several deltas of a change does not fit the living specifications
- **THEN** the problem is reported, and no living specification is changed

#### Scenario: Writing fails midway [SCN-K6F16FH75DDZ]
- **WHEN** a file cannot be written after another was already written
- **THEN** every living specification is put back as it was, and the failure is reported

#### Scenario: Trial run [SCN-81RWNQVCY0Q2]
- **WHEN** a consolidation is run as a trial
- **THEN** the files that would be created, changed or deleted are named, and nothing is changed

### Requirement: Text that no operation targets [REQ-JPN7373V4ZTV]
The tooling SHALL write back unchanged every part of a living specification that no operation of the delta targets, and SHALL place what a delta adds in a defined position.

#### Scenario: Untargeted requirements and further sections [SCN-Q0JJPVNR5N70]
- **GIVEN** a living specification with requirements the delta does not name, text between `## Requirements` and the first requirement, and a further section
- **WHEN** the delta is carried out
- **THEN** each of these is in the result character for character

#### Scenario: Position of what is added [SCN-1985HJ6A8V3J]
- **WHEN** a delta adds requirements and adds scenarios to an existing requirement
- **THEN** the added requirements follow the last requirement of the specification, in the order the delta lists them
- **AND** the added scenarios follow the last scenario of their requirement, in the order the delta lists them

#### Scenario: Shape of what is rewritten [SCN-5N2H2YH1Y7B1]
- **WHEN** an operation rewrites a statement, the steps of a scenario or the Purpose, or adds a requirement or scenario
- **THEN** that block has no blank line at its beginning, is followed by exactly one blank line, and the file ends with exactly one line break

#### Scenario: Layout of a new capability [SCN-BVNHTWVE180J]
- **WHEN** a delta for a new capability is carried out
- **THEN** the file holds the title, `## Purpose` with the Purpose of the delta, and `## Requirements` with the added requirements, in this order

#### Scenario: Requirement that is renamed and changed [SCN-BCPTT3YY6D9Z]
- **WHEN** a delta renames a requirement and modifies it, naming it by its existing name both times
- **THEN** the result holds the requirement once, under the new name and with the changes

#### Scenario: Heading inside a code block [SCN-TDANJ61HRC19]
- **WHEN** a specification or a delta holds a line that looks like a heading inside a fenced code block
- **THEN** the line is treated as text, not as a section, requirement or scenario

### Requirement: Running a command [REQ-7VEV8KH66DS9]
The tooling SHALL work on the project in the current directory, or on the one named with `--root`, and SHALL say through its exit status whether it succeeded, found a problem, or could not run.

#### Scenario: Exit status [SCN-KC3HPFSQ17TF]
- **WHEN** a command ends
- **THEN** the status is 0 when the operation was done or everything fits, 1 when a problem was found and reported, and 2 when the command could not be run

#### Scenario: Change that does not exist [SCN-T09G2CEPPG0Q]
- **WHEN** a command names a change that has no folder in `changes/`
- **THEN** it says so and ends with status 2

#### Scenario: Change without delta specifications [SCN-SGPJTV419Z0E]
- **WHEN** a change without delta specifications is validated or consolidated
- **THEN** the command says that there are none, changes nothing and succeeds

#### Scenario: What identifies things [SCN-8S0B9R5ZX02G]
- **WHEN** the tooling reads a project
- **THEN** a capability is the path of its file below `specs/`, and the delta for it is the file at the same path below the change's `specs/` folder
- **AND** a prerequisite is the text of a bullet under `## Depends on` in `idea.md` up to the first colon
- **AND** a prerequisite that has no folder in `changes/` is reported, and there is then no projected state

### Requirement: Status [REQ-9KJ4JBBBE7JV]
The tooling SHALL report what the artifacts of ideas and changes say, without judging whether a change is ready for an activity, and SHALL change no file.

#### Scenario: Overview [SCN-E24B8M12G3TG]
- **WHEN** the status of the project is asked for
- **THEN** each idea and each change is listed with, per artifact, the state of its `Open Questions` (absent, empty, `None`, or the number of questions) and the number of findings
- **AND** for `tasks.md` the ticked and total tasks, the reopened tasks, the tasks without a `Verify:` line and the ticked tasks without an `Evidence:` line
- **AND** for each delta whether it fits, and which other changes have a delta for the same capability
- **AND** what the change depends on, which changes need it, and the session logs found

#### Scenario: Reading `Open Questions` [SCN-QJXBNBD0S7W2]
- **WHEN** an `Open Questions` section is read
- **THEN** it is `None` only when the word `None` is its whole content, empty when it has no content, and otherwise the number of its top-level bullets

#### Scenario: Activity without a folder [SCN-QD83S8M8XM3G]
- **WHEN** a session log lies directly in `changes/`
- **THEN** it is listed as an unfinished activity without a folder, not as a change

#### Scenario: One change [SCN-G2QK2KNF84YQ]
- **WHEN** the status of one change is asked for
- **THEN** only that change is reported

### Requirement: Related changes [REQ-0PTD9NAD417V]
The tooling SHALL list the places in the other pending changes that name what a change alters or a text it is given, SHALL change no file while doing so, and SHALL present what it lists as places to read, not as effects.

#### Scenario: What is searched for [SCN-ZRXDH5GG48JJ]
- **WHEN** the related changes of a change are asked for
- **THEN** the search covers each capability the change has a delta for, the name of every requirement its deltas add, modify, rename or remove, the name of every scenario they add, modify, rename or remove, the new names of what is renamed, and every text given with `--term`
- **AND** the output lists what was searched for

#### Scenario: Where it is searched [SCN-CXAY1R6QJX7K]
- **WHEN** the search runs
- **THEN** it reads `idea.md`, `design.md`, `tasks.md` and the delta specifications of every other change in `changes/`, and no session log
- **AND** a line matches when it contains the text, whatever the case of the letters

#### Scenario: Change that names what is altered [SCN-PXQHJVDA454F]
- **WHEN** another change contains a matching line
- **THEN** the change is listed with the file, the line number, what matched and the line

#### Scenario: Relation that is declared or structural [SCN-E4SXW70MYEXD]
- **WHEN** another change depends on the change, is a prerequisite of it, or has a delta for the same capability
- **THEN** that is listed for it, and for a delta of the same capability the requirements both deltas operate on are named
- **AND** the lines of that delta are listed only where they match a text given with `--term`

#### Scenario: Change that names nothing [SCN-RJM27XXPSHQB]
- **WHEN** another change contains no match and has no declared or structural relation
- **THEN** it is listed by name among the changes in which nothing was found

#### Scenario: Search without a change [SCN-H3927EKTEWWP]
- **WHEN** only texts are given and no change
- **THEN** every change in `changes/` is searched for them

#### Scenario: Nothing to search for [SCN-J2AC11D0QHSA]
- **WHEN** neither a change nor a text is given
- **THEN** the command says so and ends with the status for a command that could not be run

#### Scenario: Result [SCN-XCGZD43YWSG5]
- **WHEN** the search has run
- **THEN** the command succeeds whether or not anything was found, and says that a change which relies on the altered behavior without naming it is not found
