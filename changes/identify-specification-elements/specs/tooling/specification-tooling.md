## MODIFIED Purpose
The operations on Hive's artifacts that give the same result every time: assigning IDs and starting points, validating a delta and the whole collection, the projected state, consolidation, withdrawing the written part of an interrupted migration unit, resolving references, reading the state of ideas and changes, and finding where the other pending changes name what a change alters. The format they work on is defined in `plugin/docs/specification-format.md`.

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
- **AND** the IDs in a folder there whose name begins with a dot, such as a staged migration unit, count as in use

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
- **AND** the report names every heading that got an ID, grouped by file, with the name of the element and the ID it got, and nothing else keeps a record of it
- **AND** no other command does this on the way
- **AND** an element whose heading holds a malformed ID, or one of the wrong kind, does not count as lacking one: it is reported and left exactly as it is, and gets no new ID

#### Scenario: Delta in the earlier format
- **WHEN** a delta to be completed is recognizably written in the earlier format and modifies, renames or removes something
- **THEN** it is reported as such and is not completed, and no `Before` is made for it from what the specification holds now

#### Scenario: Earlier delta that only adds
- **WHEN** a delta only adds, and what it holds has the form of a draft
- **THEN** it is completed like any other draft, whenever it was written, and the checks of identities, of unique names and of a place that is taken hold for it as well
- **AND** whether a delta only adds is judged for the file as a whole: one modification, rename or removal in the earlier format among additions makes the whole delta one in the earlier format

#### Scenario: One delta cannot be completed
- **WHEN** any delta of the change cannot be completed, whatever the reason
- **THEN** no file is changed, also not the deltas that could have been completed
- **AND** every problem that can be identified is reported, not only the first

#### Scenario: All or nothing
- **WHEN** a file cannot be written after another was already written, or the writing is interrupted in a way the process can catch, such as Ctrl-C or a termination signal
- **THEN** every file is put back as it was, the temporary files are removed, and the failure is reported

#### Scenario: Writing that cannot be put back
- **WHEN** the process is killed, or the machine or the power fails, while files are written
- **THEN** nothing is put back, and nothing else is claimed: a part of the files can be new, and temporary files can stay
- **AND** after a killed process each file is the earlier one or the new one; after a failure of the machine or the power a file can also be damaged or empty
- **AND** completing the change again adds what is still lacking

### Requirement: Checking the whole collection
The tooling SHALL check the living specifications and all pending changes together when no change is named, SHALL report every fault in their identities and references, and SHALL change no file.

#### Scenario: Identities
- **WHEN** an element of a specification has no ID, an ID is malformed or of the wrong kind for its element, or two elements have the same ID
- **THEN** each is reported with the file and the name of the element
- **AND** a malformed ID and one of the wrong kind are faults of that element alone: they hold up no change that does not use the element, and nothing is put in their place

#### Scenario: References
- **WHEN** a living specification refers to an ID that no living specification holds
- **THEN** the reference is reported, and where a pending change introduces the element that is said

#### Scenario: Pending changes
- **WHEN** the collection is checked
- **THEN** each pending change is validated as if it had been named
- **AND** while a living specification lacks IDs, each such specification is reported, and the pending changes with deltas are reported as waiting for that and not as fitting or not fitting

#### Scenario: Introduced and already established
- **WHEN** a pending delta introduces an element whose ID a living specification already holds, as after merging a branch on which the change was closed
- **THEN** it is reported that the element is already established

#### Scenario: Older format
- **WHEN** a specification has no IDs, or a delta is recognizably written in the earlier format and modifies, renames or removes something
- **THEN** that is reported as such, and the file is neither read as if it were in the present format nor converted

#### Scenario: References list in the wrong place
- **WHEN** a living specification holds a `**References:**` list anywhere but after the statement of a requirement and before its rationale and its scenarios, also inside a scenario or in the Purpose
- **THEN** that is reported with the file and the place, and nothing is moved

### Requirement: References
The tooling SHALL resolve references by ID wherever the element stands, and SHALL list on request what an element refers to and where it is referred to.

#### Scenario: What counts as a reference
- **WHEN** an ID in brackets stands in the text of a specification or a delta
- **THEN** it is a reference, with or without a title before it
- **AND** an ID in inline code or a code block is text, and an ID in a heading or in the metadata of an operation is not a reference

#### Scenario: ID inside a starting point
- **WHEN** the `Before` of an operation holds an ID in brackets
- **THEN** it is compared as part of the text of `Before`, and is not a reference: it is not checked, it is listed neither for the operation nor for the element it names, and it neither needs nor creates a dependency
- **AND** every reference in the specifications as they stand with the change carried out is checked as before

#### Scenario: Reference in a delta
- **WHEN** a change is validated
- **THEN** every reference the deltas hold outside the reason of a removal, and every reference in `specs/` to something the change removes, is checked against the specifications as they stand with the change carried out, and the change does not fit when one of them leads to nothing
- **AND** a reference to nothing that was there before and has nothing to do with the change does not keep it from fitting, and is reported when the whole collection is checked

#### Scenario: Reference in the reason of a removal
- **WHEN** the `Reason` of a removal holds a reference
- **THEN** it may lead to an element in the state the change starts from, with its prerequisites carried out, or in the specifications as they stand with the change carried out: a reason can name what it removes, what the change removes with it, and what replaces it
- **AND** a reference that leads to neither, such as an unknown ID, keeps the change from fitting
- **AND** a reference to an element that only another pending change introduces, on which the change does not depend, is reported like any other such reference, and no dependency is written
- **AND** the ID has to be well-formed, of the right kind and held by one element only, as for every other reference
- **AND** the check shows that the element exists, and not that the reason is right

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

### Requirement: Staged migration unit
The tooling SHALL say for a migration unit staged in `changes/.<name>.hive-migrate/` how much of it stands in `specs/`, by comparing content, SHALL hold up a change that touches a unit standing there only in part, and no other change, and SHALL change no file while doing so.

#### Scenario: Comparison of content
- **WHEN** a staged unit is validated by naming its directory
- **THEN** the report says for each of its deltas whether the specification it introduces stands in `specs/` exactly as carrying out the delta gives it, stands there and differs, or is missing
- **AND** exactly means byte for byte the file that consolidating the delta would write: the same IDs standing in `specs/` do not show it, and a difference that cannot be seen, such as in the line endings, is a difference
- **AND** for a specification that differs the report shows where, and names a difference that cannot be seen by its kind and its place

#### Scenario: What is said of the unit
- **WHEN** a staged unit is validated by naming its directory
- **THEN** the report says which of four it is: nothing of it stands in `specs/` and it can be consolidated where its deltas fit; all of it stands exactly and only the cleanup is outstanding; a part of it stands exactly and the rest is missing; or a specification stands and differs, with the ones that do and the ones that are missing
- **AND** a unit that stands completely is reported as established: not as a delta that does not fit, not as a place that is taken, and not as something to be consolidated

#### Scenario: Unit that stands only in part
- **WHEN** a part of the specifications of a staged unit stands in `specs/`, or one stands there and differs
- **THEN** the status, of the project and of one change, and the check of the whole collection name the unit and its directory, say whether it is written in part or holds content that differs, and say for each of its specifications whether it stands, differs or is missing

#### Scenario: Unit of which nothing stands, or all of it
- **WHEN** no specification of a staged unit stands in `specs/`, or each stands exactly as its delta gives it
- **THEN** the unit holds up no change and is not reported as standing in part

#### Scenario: Change that touches the unit
- **WHEN** a unit stands only in part, and a delta of a change targets or refers to an ID the unit holds, or introduces a specification at the path of one of its deltas, also one that is not written yet
- **THEN** the change does not fit, and the report names the unit
- **AND** a change that depends on it has no projected state, as with any prerequisite that does not fit

#### Scenario: Change that does not touch the unit
- **WHEN** a unit stands only in part, and a change neither targets nor refers to anything of it and takes none of its paths
- **THEN** the change is judged as without the unit

#### Scenario: Directory that is gone
- **WHEN** the directory of a unit no longer exists
- **THEN** nothing is reported of the unit: what is staged is the only record of it the tooling reads

#### Scenario: Unit that was written and has lost a specification
- **WHEN** a unit was written completely before, and one of its specifications was removed from `specs/` since
- **THEN** the tooling reports it as a unit of which a part stands, like any other: it reads what is staged and `specs/`, and not the log of the migration
- **AND** a change that touches the unit waits and every other change goes on, as for any unit that stands only in part

### Requirement: Withdrawing a migration unit
The tooling SHALL remove from `specs/`, when that is asked for explicitly by naming a staged migration unit, the part of the unit that stands there, SHALL remove only specifications it found in the same run to be exactly what was staged, and SHALL change nothing unless a part of the unit stands exactly as staged and the rest is missing.

#### Scenario: Unit written in part
- **WHEN** withdrawing is asked for a staged unit of which a part stands in `specs/` exactly as its deltas give it and the rest is missing
- **THEN** each specification of the unit that stands is removed from `specs/`, and the report names each
- **AND** the staging directory with what is staged, the log of the migration and every other file of the project stay as they are

#### Scenario: Compared in the same run
- **WHEN** a unit is withdrawn
- **THEN** which specifications belong to the unit is taken from its staged deltas, and each is compared, in the run that removes, byte for byte with the file that consolidating its delta would write
- **AND** no earlier report is relied on

#### Scenario: Specification that differs
- **WHEN** a specification of the unit stands in `specs/` and differs from what is staged, also in a way that cannot be seen
- **THEN** the whole withdrawal is refused, nothing is changed, and the report says which specification differs

#### Scenario: Unit of which nothing stands, or all of it
- **WHEN** withdrawing is asked for a unit of which no specification stands in `specs/`, or of which every specification stands exactly
- **THEN** it is refused and nothing is changed: there is nothing to withdraw, and a unit that was written is not taken back

#### Scenario: Staged delta that cannot be judged
- **WHEN** a staged delta of the unit is not completed, or does not introduce a specification
- **THEN** the withdrawal is refused and nothing is changed

#### Scenario: Not a staged unit
- **WHEN** withdrawing is asked for a pending change, or for any folder that is not the staging directory of a migration unit
- **THEN** it is refused and nothing is changed

#### Scenario: What the command does not establish
- **WHEN** a unit is withdrawn
- **THEN** the tooling has established what the files show: that the folder is a staging directory, which of its specifications stand exactly, and that none differs
- **AND** it has not established what only the log of the migration or the user can show: that the user decided it, that the directory holds what the migration staged, and that the unit was never written completely before. A unit that was written and has lost a specification since reads to it as one written in part

#### Scenario: Removing fails midway
- **WHEN** a file cannot be removed after another was already removed, or the run is interrupted in a way the process can catch, such as Ctrl-C or a termination signal
- **THEN** every specification is put back as it was, and the failure is reported

#### Scenario: Removing that cannot be put back
- **WHEN** the process is killed, or the machine or the power fails, while a unit is withdrawn
- **THEN** nothing is put back, and nothing else is claimed: a part of the specifications that stood can be removed
- **AND** withdrawing again removes what still stands, or is refused because nothing stands any more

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
- **WHEN** an ID a delta assigns, targets, refers to or names under `Depends on` is held by more than one element in what the change is validated against, also when the other one stands in a specification the change does not otherwise concern
- **THEN** every place that holds it is reported, and the delta does not fit

#### ADDED Scenario: Identity that is not valid
- **WHEN** an ID a delta assigns, targets, refers to or names under `Depends on` is malformed, or is of the wrong kind for the place where it stands or for the element that holds it
- **THEN** it is reported with the operation and the delta does not fit, also when an element with that ID exists
- **AND** this holds for a reference in the reason of a removal as well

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
- **AND** where the difference could not be seen in the two texts as shown, such as spaces at the end of a line, the report says what kind of difference it is and where it is

#### ADDED Scenario: What a starting point is compared by
- **WHEN** the `Before` of an operation is compared with what the specification holds
- **THEN** the two texts are compared exactly: spaces at the end of a line, indentation, blank lines inside the text and the places where lines break all count
- **AND** only two differences do not count: line endings that are LF in the one and CRLF in the other, and blank lines at the beginning and at the end, where a line that holds only spaces or tabs is a blank line
- **AND** a blank line inside the text counts, with the spaces or tabs it holds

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

#### ADDED Scenario: Earlier format
- **WHEN** a change is validated, projected or consolidated, and one of its deltas is recognizably written in the earlier format and modifies, renames or removes something
- **THEN** that is reported as such and the delta does not fit
- **AND** the delta is not read as if it were in the present format, and is not converted

#### ADDED Scenario: Draft that is not completed
- **WHEN** a change is validated, projected or consolidated while one of its operations still lacks what completing it adds
- **THEN** it is reported that the delta is not completed, and the delta does not fit
- **AND** nothing is added to it, in the file or for the run: only completing it, asked for explicitly, does that

#### ADDED Scenario: References list that would stand in the wrong place
- **WHEN** what a delta adds or rewrites holds a `**References:**` list anywhere but after the statement of its requirement and before the rationale and the scenarios, also inside a scenario or in the Purpose
- **THEN** the delta does not fit, the place is reported with the operation, and nothing is moved
- **AND** a single reference in the sentences of a rationale, a scenario or the Purpose is no list and is valid
- **AND** a list in the wrong place that was there before, in text the delta does not rewrite, does not keep it from fitting and is reported when the whole collection is checked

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
The tooling SHALL carry out every operation of a change's deltas on the living specifications, SHALL leave all other text of those files as it is, and SHALL either complete for all deltas of the change or, when a delta does not fit, writing fails or it is interrupted in a way the process can catch, leave every living specification as it was.

#### MODIFIED Scenario: Writing fails midway
- **WHEN** a file cannot be written after another was already written, or the writing is interrupted in a way the process can catch, such as Ctrl-C or a termination signal
- **THEN** every living specification is put back as it was, the temporary files are removed, and the failure is reported

#### ADDED Scenario: Writing that cannot be put back
- **WHEN** the process is killed, or the machine or the power fails, while a change is consolidated
- **THEN** nothing is put back, and nothing else is claimed: a part of the living specifications can hold the result, and temporary files can stay
- **AND** after a killed process each file is the earlier one or the new one; after a failure of the machine or the power a file can also be damaged or empty
- **AND** nothing records what the run intended: a later run reports what it finds, such as starting points that no longer match and places that are taken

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

#### ADDED Scenario: Staged unit of which a part stands
- **WHEN** a staged migration unit is consolidated, and a part of its specifications stands in `specs/` exactly as its deltas give it while the rest is missing
- **THEN** the unit is validated as a whole before anything is written, the missing specifications are written, and every specification that stands is left untouched
- **AND** when writing fails, or is interrupted in a way the process can catch, every file is as it was directly before this run: what stood still stands, and nothing of what this run wrote remains

#### ADDED Scenario: Staged unit with a specification that differs
- **WHEN** a staged migration unit is consolidated, and a specification of it stands in `specs/` and differs from what is staged
- **THEN** it is refused, and nothing is changed

#### ADDED Scenario: Staged unit that stands completely
- **WHEN** a staged migration unit is consolidated, and every specification of it stands in `specs/` exactly as its delta gives it
- **THEN** it is reported that nothing remains to be consolidated, and nothing is changed

#### ADDED Scenario: Only a staged unit is completed this way
- **WHEN** a change that is not a staged migration unit is consolidated
- **THEN** none of these three applies: what stands at the path of a specification it introduces is judged as for any change, also when it is identical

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

#### ADDED Scenario: Living specification without IDs
- **WHEN** the deltas of a change are to be completed, validated, projected or consolidated, or a starting point renewed, while any living specification lacks an ID it needs, also one the change does not target or refer to
- **THEN** each such specification is reported and nothing else is done: no delta is completed or judged, nothing is projected, and no file is changed
- **AND** a change without delta specifications is treated as before
- **AND** an ID that is there and is malformed or of the wrong kind is not a missing one, and does not stop these commands
- **AND** the status, the search for related changes, the check of the whole collection and adding the missing IDs when that is asked for explicitly stay available

#### ADDED Scenario: Folder whose name begins with a dot
- **WHEN** `changes/` or `ideas/` holds a folder whose name begins with a dot
- **THEN** it is neither a pending change nor an idea: the status, the check of the whole collection, the search for related changes and the dependencies do not count it among them
- **AND** a command that names it works on it as on a change

#### ADDED Scenario: Heading that holds an ID or the remains of one
- **WHEN** the tooling reads a heading of a specification or a delta
- **THEN** the heading is identified when it ends with a well-formed ID of the right kind in square brackets, as in `[REQ-4F8N2R6D7W3K]` on a requirement
- **AND** it holds a damaged ID when its last word, with brackets around it taken off, begins with `SPEC-`, `REQ-`, `SCN-` or `DELTA-` in any case of the letters and is not that: `[REQ-4F8N2R6D7W3]`, `[req-4f8n2r6d7w3k]`, `REQ-4F8N2R6D7W3K` without brackets, `[SCN-4F8N2R6D7W3K]` on a requirement
- **AND** it holds a possibly damaged ID when it ends with brackets that hold a complete body of exactly 12 ID characters: `[4F8N2R6D7W3K]`, `[RQE-4F8N2R6D7W3K]`, and also `[PAYMENTSTATE]`
- **AND** every other heading is without an ID, and what it ends with is part of its name: `[EU]`, `[2024]`, `[HTTP-503]`, `[B2B]`, and a word without brackets such as `PAYMENTSTATE` or `202612221430`
- **AND** a damaged or possibly damaged ID is reported and left as it is, and only a heading without an ID gets one or counts as lacking one
- **AND** remains that neither mark recognizes, such as `[RQE-4F8N2R]`, read as a heading without an ID

### Requirement: Status

#### MODIFIED Scenario: Overview
- **WHEN** the status of the project is asked for
- **THEN** each idea and each change is listed with, per artifact, the state of its `Open Questions` (absent, empty, `None`, or the number of questions) and the number of findings
- **AND** for `tasks.md` the ticked and total tasks, the reopened tasks, the tasks without a `Verify:` line and the ticked tasks without an `Evidence:` line
- **AND** for each delta whether it fits, which other changes have a delta for the same specification, and which of its elements they alter as well
- **AND** while a living specification lacks IDs, that is said in place of whether the deltas fit
- **AND** what the change depends on, declared or derived, which changes need it, and the session logs found

### Requirement: Related changes

#### MODIFIED Scenario: What is searched for
- **WHEN** the related changes of a change are asked for
- **THEN** the search covers each specification the change has a delta for, the name and the ID of every requirement and scenario its deltas add, modify, rename or remove, the new names of what is renamed, the IDs of its operations, and every text given with `--term`
- **AND** the output lists what was searched for
- **AND** a match is text that was found, also inside a `Before`, and says nothing about a reference or a dependency: what refers to an element is listed only when asked for by its ID

#### MODIFIED Scenario: Relation that is declared or structural
- **WHEN** another change depends on the change, is a prerequisite of it, or has a delta for the same specification
- **THEN** that is listed for it, and for a delta of the same specification the requirements both deltas operate on are named
- **AND** the lines of that delta are listed only where they match a text given with `--term`
