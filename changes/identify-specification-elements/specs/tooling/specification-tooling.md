## MODIFIED Purpose
The operations on Hive's artifacts that give the same result every time: assigning IDs and starting points, validating a delta and the whole collection, the projected state, consolidation, resolving references, reading the state of ideas and changes, and finding where the other pending changes name what a change alters. The format they work on is defined in `plugin/docs/specification-format.md`.

## ADDED Requirements

### Requirement: Assigning identities and starting points
The tooling SHALL complete the deltas of a change with the IDs, targets and starting points they lack, SHALL guess nothing, and SHALL leave what is already there as it is.

#### Scenario: Fresh draft
- **GIVEN** a delta whose headings hold names only
- **WHEN** it is completed
- **THEN** every operation has an ID, everything it introduces has its permanent ID, every operation on something existing names its target by ID, and every operation that changes, renames or removes something holds the present content as `Before`
- **AND** the present content is taken from the living specifications with the prerequisites of the change carried out

#### Scenario: Random and unique
- **WHEN** an ID is assigned
- **THEN** it comes from a secure random source and is used nowhere else in `specs/`, `changes/` and `ideas/`

#### Scenario: Name that cannot be resolved
- **WHEN** the name of a target is not in the specification, or could mean more than one element
- **THEN** it is reported with the delta and the heading, and no file is changed

#### Scenario: Run again
- **WHEN** a delta that is complete is completed again
- **THEN** nothing in it changes, also when a `Before` no longer matches: that is reported

#### Scenario: Renewing a starting point
- **WHEN** renewing `Before` is asked for explicitly, naming the operation
- **THEN** only that operation gets the present content, and what it held before and holds now is shown

#### Scenario: Living specifications without IDs
- **WHEN** adding the missing IDs to the living specifications is asked for explicitly
- **THEN** every specification, requirement and scenario without one gets an ID in its heading, and nothing else in the files changes
- **AND** no other command does this on the way

#### Scenario: All or nothing
- **WHEN** a file cannot be written after another was already written
- **THEN** every file is put back as it was, and the failure is reported

### Requirement: Checking the whole collection
The tooling SHALL check the living specifications and all pending changes together when no change is named, SHALL report every fault in their identities and references, and SHALL change no file.

#### Scenario: Identities
- **WHEN** an element of a specification has no ID, an ID is malformed or of the wrong kind for its element, or two elements have the same ID
- **THEN** each is reported with the file and the name of the element

#### Scenario: References
- **WHEN** a living specification refers to an ID that no living specification holds
- **THEN** the reference is reported, and where a pending change introduces the element that is said

#### Scenario: Pending changes
- **WHEN** the collection is checked
- **THEN** each pending change is validated as if it had been named

#### Scenario: Introduced and already established
- **WHEN** a pending delta introduces an element whose ID a living specification already holds, as after merging a branch on which the change was closed
- **THEN** it is reported that the element is already established

#### Scenario: Older format
- **WHEN** a specification has no IDs or a delta is written in the earlier format
- **THEN** that is reported as such, and the file is not read as if it were in the present format

### Requirement: References
The tooling SHALL resolve references by ID wherever the element stands, and SHALL list on request what an element refers to and where it is referred to.

#### Scenario: What counts as a reference
- **WHEN** an ID in brackets stands in the text of a specification or a delta
- **THEN** it is a reference, with or without a title before it
- **AND** an ID in inline code or a code block is text, and an ID in a heading or in the metadata of an operation is not a reference

#### Scenario: Reference in a delta
- **WHEN** a change is validated
- **THEN** every reference the deltas hold, and every reference in `specs/` to something the change removes, is checked against the specifications as they stand with the change carried out, and the change does not fit when one of them leads to nothing
- **AND** a reference to nothing that was there before and has nothing to do with the change does not keep it from fitting, and is reported when the whole collection is checked

#### Scenario: Element of a pending change that is not depended on
- **WHEN** a delta targets or refers to an element that only another pending change introduces, and does not depend on that change
- **THEN** it does not fit, the report names the change and the operation that introduces the element, and no dependency is written

#### Scenario: Listing references
- **WHEN** the references of an element are asked for by its ID
- **THEN** the element is named with its file, and every place in `specs/` and the pending changes that refers to it, and everything it refers to, is listed

#### Scenario: Other files
- **WHEN** `idea.md`, `design.md` or `tasks.md` names an ID
- **THEN** whether it exists is not checked, and the place is found when the ID is searched for

### Requirement: Dependencies of operations
The tooling SHALL derive that a change depends on another from the operations that depend on one another, and SHALL treat derived and declared dependencies alike.

#### Scenario: Derived dependency
- **GIVEN** an operation of one change that names an operation of another change under `Depends on`
- **WHEN** the dependencies of the change are determined
- **THEN** the change depends on the other change as a whole, without an entry in its `idea.md`

#### Scenario: Cycle
- **WHEN** declared and derived dependencies together lead back to a change
- **THEN** the cycle is reported with the changes on it, and no delta of them is validated

#### Scenario: Prerequisite that is not there
- **WHEN** an operation or a change that is depended on is not among the pending changes
- **THEN** the dependency is reported as unresolved and the change does not fit
- **AND** the report says for each operation that names it whether its target exists in the living specifications and its `Before` matches, without concluding that the dependency is fulfilled

#### Scenario: Operation of the same change
- **WHEN** an operation names an operation of its own change under `Depends on`
- **THEN** that is reported

## MODIFIED Requirements

### Requirement: Validation of a delta

#### MODIFIED Scenario: Named item that does not exist
- **WHEN** a delta modifies, renames or removes an element whose ID the targeted specification does not hold
- **THEN** the element is reported by its name and ID
- **AND** the command fails

#### MODIFIED Scenario: Two items with the same name
- **WHEN** carrying out a delta would leave two requirements of a specification, or two scenarios of a requirement, with the same name
- **THEN** the name is reported

#### RENAMED Scenario: Ambiguous reference
**To**: Identity that is not unique

#### MODIFIED Scenario: Ambiguous reference
- **WHEN** an ID a delta assigns or targets is held by more than one element
- **THEN** every place that holds it is reported

#### RENAMED Scenario: Plain Purpose for an existing capability
**To**: Plain Purpose for an existing specification

#### MODIFIED Scenario: Plain Purpose for an existing capability
- **WHEN** a delta for an existing specification holds the Purpose of a new one
- **THEN** this is reported

#### RENAMED Scenario: Last requirement removed without removing the capability
**To**: Last requirement removed without removing the specification

#### MODIFIED Scenario: Last requirement removed without removing the capability
- **WHEN** a delta removes every requirement of a specification without removing the specification
- **THEN** this is reported

#### RENAMED Scenario: Incomplete capability removal
**To**: Incomplete removal of a specification

#### MODIFIED Scenario: Incomplete capability removal
- **WHEN** a delta that removes a specification does not list every requirement, holds other operations, or the specification holds content the delta does not account for
- **THEN** each of these is reported

#### MODIFIED Scenario: Malformed operation
- **WHEN** an operation lacks its ID, its target, what it introduces, its `Before`, its `After` or the reason for a removal, whichever it needs, or an added requirement lacks a normative statement or a scenario
- **THEN** each of these is reported with the operation

#### ADDED Scenario: Starting point that no longer matches
- **WHEN** the `Before` of an operation differs from what the specification holds
- **THEN** the delta does not fit, and the report shows what was expected and what is there

#### ADDED Scenario: Scenario changed under a requirement that is removed
- **WHEN** a delta removes a requirement and one of its scenarios was added, changed or removed since
- **THEN** the starting point no longer matches

#### ADDED Scenario: Rationale that is there already
- **WHEN** a delta adds a rationale to a requirement that has one
- **THEN** the delta does not fit, and the present rationale is shown

#### ADDED Scenario: Two operations on the same content
- **WHEN** two operations of a change alter the same statement, rationale, name or steps, the same Purpose or the same title
- **THEN** this is reported, while a rename and a change of the content of the same element go together

#### ADDED Scenario: Specification that was moved
- **WHEN** the specification a delta targets stands at another path than the delta
- **THEN** the delta is validated against it, and the different path is mentioned and is no problem

#### ADDED Scenario: Place that is taken
- **WHEN** a delta introduces a specification at a path where a different one stands
- **THEN** this is reported

### Requirement: Projected state

#### MODIFIED Scenario: Delta builds on a declared prerequisite
- **GIVEN** a change that depends on another change
- **WHEN** its delta targets or refers to a requirement that only the prerequisite's delta adds
- **THEN** the delta is reported as fitting

#### MODIFIED Scenario: Pending change that is not declared
- **GIVEN** a change without a dependency
- **WHEN** its delta targets a requirement that only another pending change adds
- **THEN** the requirement is reported as not established, with the operation that introduces it

### Requirement: Consolidation

#### MODIFIED Scenario: Change is consolidated
- **GIVEN** a change without a dependency whose deltas fit the living specifications
- **WHEN** it is consolidated
- **THEN** each targeted living specification holds the result of its delta, with the permanent IDs of what was added, and without operation keywords, operation IDs, starting points or reasons
- **AND** no other file of the project is changed, the change folder included

#### RENAMED Scenario: New capability
**To**: New specification

#### MODIFIED Scenario: New capability
- **WHEN** a consolidated delta introduces a specification
- **THEN** the file is created at the path of the delta, with the title, the Purpose and the added requirements

#### RENAMED Scenario: Removed capability
**To**: Removed specification

#### MODIFIED Scenario: Removed capability
- **WHEN** a consolidated delta removes a specification
- **THEN** the living specification file is deleted

#### MODIFIED Scenario: Prerequisite still declared
- **WHEN** a change that still depends on another one, declared in `idea.md` or at an operation, is to be consolidated
- **THEN** it is refused, and nothing is changed

#### ADDED Scenario: Reference that would lead to nothing
- **WHEN** carrying out the change would leave a reference of its own, or one to something it removes, that leads to nothing
- **THEN** it is refused, and nothing is changed

### Requirement: Text that no operation targets

#### MODIFIED Scenario: Shape of what is rewritten
- **WHEN** an operation rewrites a statement, a rationale, the steps of a scenario or the Purpose, or adds a requirement or scenario
- **THEN** that block has no blank line at its beginning, is followed by exactly one blank line, and the file ends with exactly one line break

#### ADDED Scenario: Statement and rationale
- **WHEN** an operation alters the statement of a requirement and none alters its rationale, or the other way round
- **THEN** the one that is not altered stays character for character

#### RENAMED Scenario: Layout of a new capability
**To**: Layout of a new specification

#### MODIFIED Scenario: Layout of a new capability
- **WHEN** a delta that introduces a specification is carried out
- **THEN** the file holds the title, `## Purpose` with the Purpose of the delta, and `## Requirements` with the added requirements, in this order

#### MODIFIED Scenario: Requirement that is renamed and changed
- **WHEN** a delta renames a requirement and modifies it
- **THEN** the result holds the requirement once, with its ID, under the new name and with the changes

### Requirement: Running a command

#### MODIFIED Scenario: What identifies things
- **WHEN** the tooling reads a project
- **THEN** a specification, a requirement, a scenario and an operation are identified by their IDs, and the path of a file says only where it stands
- **AND** a delta for an existing specification stands at the path that specification had when the delta was written
- **AND** a declared prerequisite is the text of a bullet under `## Depends on` in `idea.md` up to the first colon

### Requirement: Status

#### MODIFIED Scenario: Overview
- **WHEN** the status of the project is asked for
- **THEN** each idea and each change is listed with, per artifact, the state of its `Open Questions` (absent, empty, `None`, or the number of questions) and the number of findings
- **AND** for `tasks.md` the ticked and total tasks, the reopened tasks, the tasks without a `Verify:` line and the ticked tasks without an `Evidence:` line
- **AND** for each delta whether it fits, which other changes have a delta for the same specification, and which of its elements they alter as well
- **AND** what the change depends on, declared or derived, which changes need it, and the session logs found

### Requirement: Related changes

#### MODIFIED Scenario: What is searched for
- **WHEN** the related changes of a change are asked for
- **THEN** the search covers each specification the change has a delta for, the name and the ID of every requirement and scenario its deltas add, modify, rename or remove, the new names of what is renamed, the IDs of its operations, and every text given with `--term`
- **AND** the output lists what was searched for

#### MODIFIED Scenario: Relation that is declared or structural
- **WHEN** another change depends on the change, is a prerequisite of it, or has a delta for the same specification
- **THEN** that is listed for it, and for a delta of the same specification the requirements both deltas operate on are named
- **AND** the lines of that delta are listed only where they match a text given with `--term`
