# Specification tooling [SPEC-PN8TC3SQHW79]

## Purpose
The operations on Hive's artifacts that give the same result every time: assigning IDs and starting points, validating a delta and the whole collection, the projected state, an overview of the specifications with their titles, their Purposes and the names of their requirements, consolidation, putting a consolidation back when the closing it belongs to fails, withdrawing the written part of an interrupted migration unit, resolving references, reading the state of ideas and changes, finding where the other pending changes name what a change alters, and saying what of a project is in an earlier format and converting it. The format they work on is defined in `plugin/docs/specification-format.md`.

## Requirements

### Requirement: Validation of a delta [REQ-XJQ6HMXGN59K]
The tooling SHALL report every way in which a delta specification of a change does not fit the specification it targets, and SHALL change no file while doing so.

#### Scenario: Delta that fits [SCN-SX00WQ1CC9QS]
- **WHEN** a change is validated whose deltas fit
- **THEN** each delta is reported as fitting
- **AND** the command succeeds

#### Scenario: Named item that does not exist [SCN-WWXZ76HNA1W9]
- **WHEN** a delta modifies, renames or removes an element whose ID the targeted specification does not hold
- **THEN** the element is reported by its name and ID
- **AND** the command fails

#### Scenario: Contradicting operations [SCN-W5SDP5HFWQEJ]
- **WHEN** a delta removes a requirement and also modifies or renames it
- **THEN** the contradiction is reported

#### Scenario: Two items with the same name [SCN-7R9BH3P8XMV4]
- **WHEN** carrying out a delta would leave two requirements of a specification, or two scenarios of a requirement, with the same name
- **THEN** the name is reported

#### Scenario: Identity that is not unique [SCN-1T0EPR4YP31J]
- **WHEN** an ID a delta assigns, targets, refers to or names under `Depends on` is held by more than one element in what the change is validated against, also when the other one stands in a specification the change does not otherwise concern
- **THEN** every place that holds it is reported, and the delta does not fit

#### Scenario: Plain Purpose for an existing specification [SCN-AZHV6CXTTVH8]
- **WHEN** a delta for an existing specification holds the Purpose of a new one
- **THEN** this is reported

#### Scenario: Last requirement removed without removing the specification [SCN-60FFKZGCZKSR]
- **WHEN** a delta removes every requirement of a specification without removing the specification
- **THEN** this is reported

#### Scenario: Incomplete removal of a specification [SCN-TFN3DTE9FZ9M]
- **WHEN** a delta that removes a specification does not list every requirement, holds other operations, or the specification holds content the delta does not account for
- **THEN** each of these is reported

#### Scenario: Malformed operation [SCN-V9HVN38EPGDJ]
- **WHEN** an operation lacks its ID, its target, what it introduces, its `Before`, its `After` or the reason for a removal, whichever it needs, or an added requirement lacks a normative statement
- **THEN** each of these is reported with the operation

#### Scenario: Identity that is not valid [SCN-W076QBAMTSW6]
- **WHEN** an ID a delta assigns, targets, refers to or names under `Depends on` is malformed, or is of the wrong kind for the place where it stands or for the element that holds it
- **THEN** it is reported with the operation and the delta does not fit, also when an element with that ID exists
- **AND** this holds for a reference in the reason of a removal as well

#### Scenario: Starting point that no longer matches [SCN-S5XYSHZFMYWS]
- **WHEN** the `Before` of an operation differs from what the specification holds
- **THEN** the delta does not fit, and the report shows what was expected and what is there
- **AND** where the difference could not be seen in the two texts as shown, such as spaces at the end of a line, the report says what kind of difference it is and where it is

#### Scenario: What a starting point is compared by [SCN-V1314R6VTHCP]
- **WHEN** the `Before` of an operation is compared with what the specification holds
- **THEN** the two texts are compared exactly: spaces at the end of a line, indentation, blank lines inside the text and the places where lines break all count
- **AND** only two differences do not count: line endings that are LF in the one and CRLF in the other, and blank lines at the beginning and at the end, where a line that holds only spaces or tabs is a blank line
- **AND** a blank line inside the text counts, with the spaces or tabs it holds

#### Scenario: Scenario changed under a requirement that is removed [SCN-D1TW6TRS6PRS]
- **WHEN** a delta removes a requirement and one of its scenarios was added, changed or removed since
- **THEN** the starting point no longer matches

#### Scenario: Rationale that is there already [SCN-JNVENAGXHYDT]
- **WHEN** a delta adds a rationale to a requirement that has one
- **THEN** the delta does not fit, and the present rationale is shown

#### Scenario: Two operations on the same content [SCN-0FB6Q5RAZCPE]
- **WHEN** two operations of a change alter the same statement, rationale, name or steps, the same Purpose or the same title
- **THEN** this is reported, while a rename and a change of the content of the same element go together

#### Scenario: Specification that was moved [SCN-AZ0NJW2S5B4M]
- **WHEN** the specification a delta targets stands at another path than the delta, within the same collection
- **THEN** the delta is validated against it, and the different path is mentioned and is no problem

#### Scenario: Place that is taken [SCN-FJT9S68H74DT]
- **WHEN** a delta introduces a specification at a path where a different one stands
- **THEN** this is reported

#### Scenario: Earlier format [SCN-8KXSRMPEMR6W]
- **WHEN** a change is validated, projected or consolidated, and one of its deltas is recognizably written in the earlier format and modifies, renames or removes something
- **THEN** that is reported as such and the delta does not fit
- **AND** the delta is not read as if it were in the present format, and is not converted

#### Scenario: Draft that is not completed [SCN-9FVZ53TSH5ZN]
- **WHEN** a change is validated, projected or consolidated while one of its operations still lacks what completing it adds
- **THEN** it is reported that the delta is not completed, and the delta does not fit
- **AND** nothing is added to it, in the file or for the run: only completing it, asked for explicitly, does that

#### Scenario: References list that would stand in the wrong place [SCN-SKPHM300MV0M]
- **WHEN** what a delta adds or rewrites holds a `**References:**` list anywhere but after the statement of its requirement and before the rationale and the scenarios, also inside a scenario or in the Purpose
- **THEN** the delta does not fit, the place is reported with the operation, and nothing is moved
- **AND** a single reference in the sentences of a rationale, a scenario or the Purpose is no list and is valid
- **AND** a list in the wrong place that was there before, in text the delta does not rewrite, does not keep it from fitting and is reported when the whole collection is checked

#### Scenario: Delta outside both collections [SCN-9X0EN2XTJS6F]
- **WHEN** a delta stands in its change at a path that lies neither below `specs/product/` nor below `specs/technical/`, whether it introduces a specification or targets one
- **THEN** the delta does not fit, this is reported with the path, and nothing is moved

#### Scenario: Delta and target in different collections [SCN-WVYWRY621BAV]
- **WHEN** the specification a delta targets stands in the other collection than the delta
- **THEN** the delta does not fit, and the report names both paths and the kind each of them says
- **AND** the delta does not take the kind of its target, nothing is moved and no ID is changed: settling it is left to the user

#### Scenario: Target outside both collections [SCN-QMTK0VHNZM1M]
- **WHEN** a delta targets a specification that stands neither below `specs/product/` nor below `specs/technical/`
- **THEN** the delta does not fit, the specification is reported with its path as one without a kind, and nothing is moved

#### Scenario: Reference from a product specification to a technical one [SCN-S57T0K6G6B93]
- **WHEN** what a delta adds or rewrites in a product specification refers to an element of a technical specification, in the specifications as they stand with the change carried out
- **THEN** the delta does not fit, and the reference is reported with the operation and the element it leads to
- **AND** a reference in the `Reason` of a removal is not judged by this, and is checked as Reference in the reason of a removal [SCN-M1SSMGE74CHM] says, with nothing left out
- **AND** such a reference that was there before, in text the delta does not rewrite, does not keep it from fitting and is reported when the whole collection is checked

#### Scenario: Requirement without a scenario [SCN-2D821HF8KZKV]
- **WHEN** a delta adds a requirement that has no scenario, removes the last scenario of a requirement, or alters a requirement that has none
- **THEN** that is a valid state, as Scenarios of a requirement [REQ-QVXMRWYFWKF3] allows: it is neither reported as a problem nor mentioned, and the delta fits where nothing else keeps it from fitting

### Requirement: Projected state [REQ-8PEBC2WXK94F]
The tooling SHALL validate a delta against the living specification with the deltas of the change's declared prerequisites carried out, each prerequisite's own prerequisites first, and SHALL count no other pending change.

#### Scenario: Delta builds on a declared prerequisite [SCN-VVXC4HZYC96Q]
- **GIVEN** a change that depends on another change
- **WHEN** its delta targets or refers to a requirement that only the prerequisite's delta adds
- **THEN** the delta is reported as fitting

#### Scenario: Pending change that is not declared [SCN-EAZYKBN80W0M]
- **GIVEN** a change without a dependency
- **WHEN** its delta targets a requirement that only another pending change adds
- **THEN** the requirement is reported as not established, with the operation that introduces it

#### Scenario: Dependencies form a cycle [SCN-88DGMB5YMYPR]
- **WHEN** the declared dependencies lead back to the change itself
- **THEN** the cycle is reported, and no delta of the change is validated

#### Scenario: Prerequisite whose delta does not fit [SCN-7MVVA0Y2G8MT]
- **WHEN** the delta of a declared prerequisite does not fit
- **THEN** it is reported that there is no projected state

#### Scenario: Showing the specification with the change carried out [SCN-VAVA82VGJJ02]
- **WHEN** the projected specification of a change is asked for and every delta of the change fits
- **THEN** each targeted specification is printed as it will stand with the prerequisites and the change carried out
- **AND** no file is written

#### Scenario: Specification that the change does not target [SCN-Z2XFFVJK5ZSY]
- **WHEN** the content of a specification is asked for with a change named, and the change does not target it
- **THEN** it is printed as it stands with the deltas of the declared prerequisites carried out, also where only a prerequisite alters it, and as the living specification where none does
- **AND** no file is written

### Requirement: Consolidation [REQ-7AK4BHSJ3KZC]
The tooling SHALL carry out every operation of a change's deltas on the living specifications, SHALL leave all other text of those files as it is, and SHALL either complete for all deltas of the change or, when a delta does not fit, writing fails or it is interrupted in a way the process can catch, leave every living specification as it was.

#### Scenario: Change is consolidated [SCN-0CJ52K4AHYZQ]
- **GIVEN** a change without a dependency whose deltas fit the living specifications
- **WHEN** it is consolidated
- **THEN** each targeted living specification holds the result of its delta, with the permanent IDs of what was added, and without operation keywords, operation IDs, starting points or reasons
- **AND** no other file of the project is changed, the change folder included

#### Scenario: New specification [SCN-6KTNVP6P8KP1]
- **WHEN** a consolidated delta introduces a specification
- **THEN** the file is created at the path of the delta, with the title, the Purpose and the added requirements

#### Scenario: Removed specification [SCN-1GW8XGAAV9RR]
- **WHEN** a consolidated delta removes a specification
- **THEN** the living specification file is deleted

#### Scenario: Prerequisite still declared [SCN-EESA18RYBH66]
- **WHEN** a change that still depends on another one, declared in `idea.md` or at an operation, is to be consolidated
- **THEN** it is refused, and nothing is changed

#### Scenario: One delta does not fit [SCN-AH44RT34YPF3]
- **WHEN** one of several deltas of a change does not fit the living specifications
- **THEN** the problem is reported, and no living specification is changed

#### Scenario: Writing fails midway [SCN-K6F16FH75DDZ]
- **WHEN** a file cannot be written after another was already written, or the writing is interrupted in a way the process can catch, such as Ctrl-C or a termination signal
- **THEN** every living specification is put back as it was, the temporary files are removed, and the failure is reported

#### Scenario: Trial run [SCN-81RWNQVCY0Q2]
- **WHEN** a consolidation is run as a trial
- **THEN** the files that would be created, changed or deleted are named, and nothing is changed

#### Scenario: Writing that cannot be put back [SCN-QHZ6H2WDVFQS]
- **WHEN** the process is killed, or the machine or the power fails, while a change is consolidated
- **THEN** nothing is put back, and nothing else is claimed: a part of the living specifications can hold the result, and temporary files can stay
- **AND** after a killed process each file is the earlier one or the new one; after a failure of the machine or the power a file can also be damaged or empty
- **AND** nothing records what the run intended: a later run reports what it finds, such as starting points that no longer match and places that are taken

#### Scenario: Reference that would lead to nothing [SCN-W24171V2P84E]
- **WHEN** carrying out the change would leave a reference of its own, or one to something it removes, that leads to nothing
- **THEN** it is refused, and nothing is changed

#### Scenario: Staged unit of which a part stands [SCN-S9HQHTDC7V6Z]
- **WHEN** a staged migration unit is consolidated, and a part of its specifications stands in `specs/` exactly as its deltas give it while the rest is missing
- **THEN** the unit is validated as a whole before anything is written, the missing specifications are written, and every specification that stands is left untouched
- **AND** when writing fails, or is interrupted in a way the process can catch, every file is as it was directly before this run: what stood still stands, and nothing of what this run wrote remains

#### Scenario: Staged unit with a specification that differs [SCN-VZMCDZDC6R73]
- **WHEN** a staged migration unit is consolidated, and a specification of it stands in `specs/` and differs from what is staged
- **THEN** it is refused, and nothing is changed

#### Scenario: Staged unit that stands completely [SCN-D639P2TMEWBZ]
- **WHEN** a staged migration unit is consolidated, and every specification of it stands in `specs/` exactly as its delta gives it
- **THEN** it is reported that nothing remains to be consolidated, and nothing is changed

#### Scenario: Only a staged unit is completed this way [SCN-R35ZVWVZ2TN6]
- **WHEN** a change that is not a staged migration unit is consolidated
- **THEN** none of these three applies: what stands at the path of a specification it introduces is judged as for any change, also when it is identical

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
- **AND** where the requirement has no scenario, they follow its statement, its `**References:**` list and its rationale

#### Scenario: Shape of what is rewritten [SCN-5N2H2YH1Y7B1]
- **WHEN** an operation rewrites a statement, a rationale, the steps of a scenario or the Purpose, or adds a requirement or scenario
- **THEN** that block has no blank line at its beginning, is followed by exactly one blank line, and the file ends with exactly one line break

#### Scenario: Layout of a new specification [SCN-BVNHTWVE180J]
- **WHEN** a delta that introduces a specification is carried out
- **THEN** the file holds the title, `## Purpose` with the Purpose of the delta, and `## Requirements` with the added requirements, in this order

#### Scenario: Requirement that is renamed and changed [SCN-BCPTT3YY6D9Z]
- **WHEN** a delta renames a requirement and modifies it
- **THEN** the result holds the requirement once, with its ID, under the new name and with the changes

#### Scenario: Heading inside a code block [SCN-TDANJ61HRC19]
- **WHEN** a specification or a delta holds a line that looks like a heading inside a fenced code block
- **THEN** the line is treated as text, not as a section, requirement or scenario

#### Scenario: Statement and rationale [SCN-53M4W9E7D09H]
- **WHEN** an operation alters the statement of a requirement and none alters its rationale, or the other way round
- **THEN** the one that is not altered stays character for character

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
- **THEN** a specification, a requirement, a scenario and an operation are identified by their IDs
- **AND** the path of a file says where it stands, and the first part of that path below `specs/`, in the project and in a change alike, says the kind, `product` or `technical`: nothing else in a path has a meaning, a directory of one of these names further down included
- **AND** a delta for an existing specification stands at the path that specification had when the delta was written, and the ID it targets and the kind its path says have to agree: neither is taken from the other
- **AND** a declared prerequisite is the text of a bullet under `## Depends on` in `idea.md` up to the first colon

#### Scenario: Living specification without IDs [SCN-FCX70RREXSZ2]
- **WHEN** the deltas of a change are to be completed, validated, projected or consolidated, or a starting point renewed, while any living specification lacks an ID it needs, also one the change does not target or refer to
- **THEN** each such specification is reported and nothing else is done: no delta is completed or judged, nothing is projected, and no file is changed
- **AND** a change without delta specifications is treated as before
- **AND** an ID that is there and is malformed or of the wrong kind is not a missing one, and does not stop these commands
- **AND** the status, the search for related changes, the check of the whole collection, adding the missing IDs when that is asked for explicitly, saying what is in an earlier format and converting it stay available
- **AND** where a staged migration unit is validated by naming its directory, the comparison of content is reported all the same, as Comparison of content [SCN-V98GR59HJQSQ] and What is said of the unit [SCN-G112NVCY5YPP] say, differences that cannot be seen included: it needs no IDs
- **AND** that report names the specifications that lack IDs and says that whether the deltas of the unit fit was not judged, and the status is the one for a problem that was found: a comparison that shows no difference is not a validation that succeeded

#### Scenario: Folder whose name begins with a dot [SCN-C5A7W5PYXQ6C]
- **WHEN** `changes/` or `ideas/` holds a folder whose name begins with a dot
- **THEN** it is neither a pending change nor an idea: the status, the check of the whole collection, the search for related changes and the dependencies do not count it among them
- **AND** a command that names it works on it as on a change

#### Scenario: Heading that holds an ID or the remains of one [SCN-YEF3KEWWBDCP]
- **WHEN** the tooling reads a heading of a specification or a delta
- **THEN** the heading is identified when it ends with a well-formed ID of the right kind in square brackets, as in `[REQ-4F8N2R6D7W3K]` on a requirement
- **AND** it holds a damaged ID when its last word, with brackets around it taken off, begins with `SPEC-`, `REQ-`, `SCN-` or `DELTA-` in any case of the letters and is not that: `[REQ-4F8N2R6D7W3]`, `[req-4f8n2r6d7w3k]`, `REQ-4F8N2R6D7W3K` without brackets, `[SCN-4F8N2R6D7W3K]` on a requirement
- **AND** it holds a possibly damaged ID when it ends with brackets that hold a complete body of exactly 12 ID characters: `[4F8N2R6D7W3K]`, `[RQE-4F8N2R6D7W3K]`, and also `[PAYMENTSTATE]`
- **AND** every other heading is without an ID, and what it ends with is part of its name: `[EU]`, `[2024]`, `[HTTP-503]`, `[B2B]`, and a word without brackets such as `PAYMENTSTATE` or `202612221430`
- **AND** a damaged or possibly damaged ID is reported and left as it is, and only a heading without an ID gets one or counts as lacking one
- **AND** remains that neither mark recognizes, such as `[RQE-4F8N2R]`, read as a heading without an ID

### Requirement: Status [REQ-9KJ4JBBBE7JV]
The tooling SHALL report what the artifacts of ideas and changes say, without judging whether a change is ready for an activity, and SHALL change no file.

#### Scenario: Overview [SCN-E24B8M12G3TG]
- **WHEN** the status of the project is asked for
- **THEN** each idea and each change is listed with, per artifact, the state of its `Open Questions` (absent, empty, `None`, or the number of questions) and the number of findings, which is the number of entries under `Findings` and counts no record that stands elsewhere
- **AND** for `tasks.md` the ticked and total tasks, the reopened tasks, which are the tasks that have a `Reopened:` line whether their box is ticked or not, the tasks without a `Verify:` line and the ticked tasks without an `Evidence:` line
- **AND** for each delta whether it fits, which other changes have a delta for the same specification, and which of its elements they alter as well
- **AND** while a living specification lacks IDs, that is said in place of whether the deltas fit
- **AND** where a living specification, or what a pending delta adds or rewrites, holds a reference by title and path, that is said with their number
- **AND** what the change depends on, declared or derived, which changes need it, and the session logs found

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
- **THEN** the search covers each specification the change has a delta for, the name and the ID of every requirement and scenario its deltas add, modify, rename or remove, the new names of what is renamed, the IDs of its operations, and every text given with `--term`
- **AND** the output lists what was searched for
- **AND** a match is text that was found, also inside a `Before`, and says nothing about a reference or a dependency: what refers to an element is listed only when asked for by its ID

#### Scenario: Where it is searched [SCN-CXAY1R6QJX7K]
- **WHEN** the search runs
- **THEN** it reads `idea.md`, `design.md`, `tasks.md` and the delta specifications of every other change in `changes/`, and no session log
- **AND** a line matches when it contains the text, whatever the case of the letters

#### Scenario: Change that names what is altered [SCN-PXQHJVDA454F]
- **WHEN** another change contains a matching line
- **THEN** the change is listed with the file, the line number, what matched and the line

#### Scenario: Relation that is declared or structural [SCN-E4SXW70MYEXD]
- **WHEN** another change depends on the change, is a prerequisite of it, or has a delta for the same specification
- **THEN** that is listed for it, and for a delta of the same specification the requirements both deltas operate on are named
- **AND** the lines of that delta are listed only where they match a text given with `--term` or hold the ID of an operation of the change, so that a dependency declared at an operation is found
- **AND** such a line is text that was found, also where it stands outside `Depends on`: that the other change depends on this one is listed only where its `idea.md` or one of its operations declares it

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

### Requirement: Assigning identities and starting points [REQ-GTS8NB64CEH1]
The tooling SHALL complete the deltas of a change with the IDs, targets and starting points they lack, SHALL guess nothing, and SHALL leave what is already there as it is.

#### Scenario: Fresh draft [SCN-BM5S7CVMC8J6]
- **GIVEN** a delta whose headings hold names only
- **WHEN** it is completed
- **THEN** every operation has an ID, everything it introduces has its permanent ID, every operation on something existing names its target by ID, and every operation that changes, renames or removes something holds the present content as `Before`
- **AND** the present content is taken from the living specifications with the prerequisites of the change carried out

#### Scenario: Random and unique [SCN-7Z6Z0VCD188M]
- **WHEN** an ID is assigned
- **THEN** it comes from a secure random source and is used nowhere else in `specs/`, `changes/` and `ideas/`
- **AND** the IDs in a folder there whose name begins with a dot, such as a staged migration unit, count as in use

#### Scenario: Name that cannot be resolved [SCN-KQ06QQ238BTA]
- **WHEN** the name of a target is not in the specification, or could mean more than one element
- **THEN** it is reported with the delta and the heading, and no file is changed

#### Scenario: Run again [SCN-VFJTK6FNKZWS]
- **WHEN** a delta that is complete is completed again
- **THEN** nothing in it changes, also when a `Before` no longer matches: that is reported

#### Scenario: Renewing a starting point [SCN-M21NV1YDSHTV]
- **WHEN** renewing `Before` is asked for explicitly, naming the operation
- **THEN** only that operation gets the present content, and what it held before and holds now is shown

#### Scenario: Living specifications without IDs [SCN-SZH4R8H1QWXS]
- **WHEN** adding the missing IDs to the living specifications is asked for explicitly
- **THEN** every specification, requirement and scenario without one gets an ID in its heading, and nothing else in the files changes
- **AND** the report names every heading that got an ID, grouped by file, with the name of the element and the ID it got, and nothing else keeps a record of it
- **AND** no other command does this on the way
- **AND** an element whose heading holds a malformed ID, or one of the wrong kind, does not count as lacking one: it is reported and left exactly as it is, and gets no new ID

#### Scenario: Delta in the earlier format [SCN-4624BP29MW32]
- **WHEN** a delta to be completed is recognizably written in the earlier format and modifies, renames or removes something
- **THEN** it is reported as such and is not completed, and no `Before` is made for it from what the specification holds now

#### Scenario: Earlier delta that only adds [SCN-9FR366PR9WFE]
- **WHEN** a delta only adds, and what it holds has the form of a draft
- **THEN** it is completed like any other draft, whenever it was written, and the checks of identities, of unique names and of a place that is taken hold for it as well
- **AND** whether a delta only adds is judged for the file as a whole: one modification, rename or removal in the earlier format among additions makes the whole delta one in the earlier format

#### Scenario: One delta cannot be completed [SCN-6KW0RX8AJ1RW]
- **WHEN** any delta of the change cannot be completed, whatever the reason
- **THEN** no file is changed, also not the deltas that could have been completed
- **AND** every problem that can be identified is reported, not only the first

#### Scenario: What prevents completing [SCN-DX5WVSS7SM8M]
- **WHEN** a delta is to be completed, and completing it would need a guess, or one of these holds for any delta of the change:
  - it is malformed, or is written in the earlier format and modifies, renames or removes something
  - there is no state to take starting points from, because a prerequisite is not there, does not fit or leads back to the change
  - the specification, requirement or scenario an operation is for is not found or could be more than one, or the title of the delta is not that of the specification at its path
  - an operation lacks its `Before`, and the element holds nothing it could start from
  - an ID that an operation assigns, targets or depends on, or its own ID, is malformed, of the wrong kind, held more than once or, where it is assigned, already established
  - it introduces a specification where one stands
  - carrying it out would give two requirements of a specification that stands already, or two scenarios of one of its requirements, the same name
- **THEN** the delta cannot be completed, and no file of the change is changed

#### Scenario: Completed and not fitting [SCN-TS8M7EBBTZCB]
- **WHEN** nothing prevents completing, and validating the completed deltas finds one of these:
  - a `Before` that was there already and no longer matches, or a rationale to be added where there is one
  - a reference that leads to nothing or whose ID is not valid or not unique, or one that something the change removes would leave leading to nothing
  - operations that contradict each other, alter the same content or do not go with the specification they are for
  - a removal of a specification that is incomplete, or a requirement or a specification left without what it needs
  - two requirements of a specification the change itself introduces, or two scenarios of one of them, with the same name
  - a fault that was in the targeted specification before, or a migration unit that stands only in part
- **THEN** the completed deltas are written, each problem is reported, and the status is the one for a problem that was found

#### Scenario: What the report on completing says [SCN-RY31JTHSRYN0]
- **WHEN** completing the deltas of a change was asked for
- **THEN** the report names every delta that was completed, or says that no file was changed
- **AND** where the completed deltas do not fit, it says that they are complete and do not fit, with each problem, and the command succeeds only when every delta is complete and fits
- **AND** that a delta was completed never means that it fits, and neither consolidates the change nor takes the place of the validation that consolidating it needs

#### Scenario: All or nothing [SCN-7PJGJQHV8DP3]
- **WHEN** a file cannot be written after another was already written, or the writing is interrupted in a way the process can catch, such as Ctrl-C or a termination signal
- **THEN** every file is put back as it was, the temporary files are removed, and the failure is reported

#### Scenario: Writing that cannot be put back [SCN-3EGYCV6TPBAR]
- **WHEN** the process is killed, or the machine or the power fails, while files are written
- **THEN** nothing is put back, and nothing else is claimed: a part of the files can be new, and temporary files can stay
- **AND** after a killed process each file is the earlier one or the new one; after a failure of the machine or the power a file can also be damaged or empty
- **AND** completing the change again adds what is still lacking

### Requirement: Checking the whole collection [REQ-K94YCZV09RPV]
The tooling SHALL check the living specifications and all pending changes together when no change is named, SHALL report every fault in their identities and references, specifications that stand outside the two collections, names that exist twice and headings that are out of place, and SHALL change no file.

#### Scenario: Identities [SCN-WNJK1BSDN9AD]
- **WHEN** an element of a specification has no ID, an ID is malformed or of the wrong kind for its element, or two elements have the same ID
- **THEN** each is reported with the file and the name of the element
- **AND** a malformed ID and one of the wrong kind are faults of that element alone: they hold up no change that does not use the element, and nothing is put in their place

#### Scenario: References [SCN-R32VFXDSGDPY]
- **WHEN** a living specification refers to an ID that no living specification holds
- **THEN** the reference is reported, and where a pending change introduces the element that is said

#### Scenario: Name that exists twice [SCN-JTS0H30BYSAX]
- **WHEN** two requirements of a living specification, or two scenarios of one requirement, have the same name
- **THEN** the name is reported with the file and, for a scenario, its requirement
- **AND** the same name in another specification, or for a scenario under another requirement, is no fault

#### Scenario: Heading that is out of place [SCN-D3PRPT4YN1VZ]
- **WHEN** a heading at the level of a requirement stands under `## Requirements` of a living specification and is none, or a heading at the level of a scenario stands below a requirement and is none
- **THEN** it is reported with the file and, below a requirement, that requirement, and nothing is moved
- **AND** a further section of the specification and a line inside a code block are no such heading

#### Scenario: Pending changes [SCN-39P9YMG8RJQF]
- **WHEN** the collection is checked
- **THEN** each pending change is validated as if it had been named
- **AND** while a living specification lacks IDs, each such specification is reported, and the pending changes with deltas are reported as waiting for that and not as fitting or not fitting

#### Scenario: Introduced and already established [SCN-Y9QDPWSVF81G]
- **WHEN** a pending delta introduces an element whose ID a living specification already holds, as after merging a branch on which the change was closed
- **THEN** it is reported that the element is already established

#### Scenario: Older format [SCN-8T16JRZC94H9]
- **WHEN** a specification has no IDs, or a delta is recognizably written in the earlier format and modifies, renames or removes something
- **THEN** that is reported as such, and the file is neither read as if it were in the present format nor converted
- **AND** a reference by title and path, in a living specification or in what a pending delta adds or rewrites, is reported with the file and the place, and with whether its target can be resolved

#### Scenario: References list in the wrong place [SCN-W84T22VY0QJR]
- **WHEN** a living specification holds a `**References:**` list anywhere but after the statement of a requirement and before its rationale and its scenarios, also inside a scenario or in the Purpose
- **THEN** that is reported with the file and the place, and nothing is moved

#### Scenario: Specification without a kind [SCN-RXRPXQKBQC6S]
- **WHEN** a living specification stands neither below `specs/product/` nor below `specs/technical/`
- **THEN** it is reported with its path as a specification without a kind, and nothing is moved
- **AND** it holds up no change that does not concern it

#### Scenario: Reference from a product specification to a technical one [SCN-9534AVN4D79R]
- **WHEN** a living specification below `specs/product/` refers to an element that stands below `specs/technical/`
- **THEN** the reference is reported with the file, the place and the element it leads to

#### Scenario: Requirement without a scenario [SCN-SSSVYAKNH4KS]
- **WHEN** a requirement of a living specification has no scenario
- **THEN** that is a valid state, as Scenarios of a requirement [REQ-QVXMRWYFWKF3] allows: it is neither reported as a fault nor mentioned, and it holds up no change

### Requirement: References [REQ-MP1NB599D9WK]
The tooling SHALL resolve references by ID wherever the element stands, and SHALL list on request what an element refers to and where it is referred to.

#### Scenario: What counts as a reference [SCN-0H3CXNKSXQWX]
- **WHEN** an ID in brackets stands in the text of a specification or a delta
- **THEN** it is a reference, with or without a title before it
- **AND** an ID in inline code or a code block is text, and an ID in a heading or in the metadata of an operation is not a reference

#### Scenario: ID inside a starting point [SCN-80WADN6QE58Z]
- **WHEN** the `Before` of an operation holds an ID in brackets
- **THEN** it is compared as part of the text of `Before`, and is not a reference: it is not checked, it is listed neither for the operation nor for the element it names, and it neither needs nor creates a dependency
- **AND** every reference in the specifications as they stand with the change carried out is checked as before

#### Scenario: Reference in a delta [SCN-VPKXJPAEH9Z1]
- **WHEN** a change is validated
- **THEN** every reference the deltas hold outside the reason of a removal, and every reference in `specs/` to something the change removes, is checked against the specifications as they stand with the change carried out, and the change does not fit when one of them leads to nothing
- **AND** a reference to nothing that was there before and has nothing to do with the change does not keep it from fitting, and is reported when the whole collection is checked

#### Scenario: Reference in the reason of a removal [SCN-M1SSMGE74CHM]
- **WHEN** the `Reason` of a removal holds a reference
- **THEN** it may lead to an element in the state the change starts from, with its prerequisites carried out, or in the specifications as they stand with the change carried out: a reason can name what it removes, what the change removes with it, and what replaces it
- **AND** a reference that leads to neither, such as an unknown ID, keeps the change from fitting
- **AND** a reference to an element that only another pending change introduces, on which the change does not depend, is reported like any other such reference, and no dependency is written
- **AND** the ID has to be well-formed, of the right kind and held by one element only, as for every other reference
- **AND** the check shows that the element exists, and not that the reason is right

#### Scenario: Element of a pending change that is not depended on [SCN-YP8ER7Y4ZCTZ]
- **WHEN** a delta targets or refers to an element that only another pending change introduces, and does not depend on that change
- **THEN** it does not fit, the report names the change and the operation that introduces the element, and no dependency is written

#### Scenario: Listing references [SCN-3RJDP5BMSC13]
- **WHEN** the references of an element are asked for by its ID
- **THEN** the element is named with its file, and every place in `specs/` and the pending changes that refers to it, and everything it refers to, is listed

#### Scenario: Other files [SCN-ZVH8W3DM1A5Q]
- **WHEN** `idea.md`, `design.md` or `tasks.md` names an ID
- **THEN** whether it exists is not checked, and the place is found when the ID is searched for

### Requirement: Dependencies of operations [REQ-64XQ1HJ5ME7Y]
The tooling SHALL derive that a change depends on another from the operations that depend on one another, and SHALL treat derived and declared dependencies alike.

#### Scenario: Derived dependency [SCN-8ZYQKJRKPCPN]
- **GIVEN** an operation of one change that names an operation of another change under `Depends on`
- **WHEN** the dependencies of the change are determined
- **THEN** the change depends on the other change as a whole, without an entry in its `idea.md`

#### Scenario: Cycle [SCN-9MNCR0NTXR9X]
- **WHEN** declared and derived dependencies together lead back to a change
- **THEN** the cycle is reported with the changes on it, and no delta of them is validated

#### Scenario: Prerequisite that is not there [SCN-3XZW39H5B0RR]
- **WHEN** an operation or a change that is depended on is not among the pending changes
- **THEN** the dependency is reported as unresolved and the change does not fit
- **AND** the report says for each operation that names it whether its target exists in the living specifications and its `Before` matches, without concluding that the dependency is fulfilled

#### Scenario: Operation of the same change [SCN-1CQ2M9PHP822]
- **WHEN** an operation names an operation of its own change under `Depends on`
- **THEN** that is reported

### Requirement: Staged migration unit [REQ-WFF4YTSAC00A]
The tooling SHALL say for a migration unit staged in `changes/.<name>.hive-migrate/` how much of it stands in `specs/`, by comparing content, SHALL hold up a change that touches a unit standing there only in part, and no other change, and SHALL change no file while doing so.

#### Scenario: Comparison of content [SCN-V98GR59HJQSQ]
- **WHEN** a staged unit is validated by naming its directory
- **THEN** the report says for each of its deltas whether the specification it introduces stands in `specs/` exactly as carrying out the delta gives it, stands there and differs, or is missing
- **AND** exactly means byte for byte the file that consolidating the delta would write: the same IDs standing in `specs/` do not show it, and a difference that cannot be seen, such as in the line endings, is a difference
- **AND** for a specification that differs the report shows where, and names a difference that cannot be seen by its kind and its place

#### Scenario: What is said of the unit [SCN-G112NVCY5YPP]
- **WHEN** a staged unit is validated by naming its directory
- **THEN** the report says which of four it is: nothing of it stands in `specs/` and it can be consolidated where its deltas fit; all of it stands exactly and only the cleanup is outstanding; a part of it stands exactly and the rest is missing; or a specification stands and differs, with the ones that do and the ones that are missing
- **AND** a unit that stands completely is reported as established: not as a delta that does not fit, not as a place that is taken, and not as something to be consolidated

#### Scenario: Unit that stands only in part [SCN-VS3RNYYA8XXA]
- **WHEN** a part of the specifications of a staged unit stands in `specs/`, or one stands there and differs
- **THEN** the status, of the project and of one change, and the check of the whole collection name the unit and its directory, say whether it is written in part or holds content that differs, and say for each of its specifications whether it stands, differs or is missing

#### Scenario: Unit of which nothing stands, or all of it [SCN-AXDSGNK2GT9A]
- **WHEN** no specification of a staged unit stands in `specs/`, or each stands exactly as its delta gives it
- **THEN** the unit holds up no change and is not reported as standing in part

#### Scenario: Change that touches the unit [SCN-7JDXBE099Z8B]
- **WHEN** a unit stands only in part, and a delta of a change targets or refers to an ID the unit holds, or introduces a specification at the path of one of its deltas, also one that is not written yet
- **THEN** the change does not fit, and the report names the unit
- **AND** a change that depends on it has no projected state, as with any prerequisite that does not fit

#### Scenario: Change that does not touch the unit [SCN-Y8CW7NZQ6W46]
- **WHEN** a unit stands only in part, and a change neither targets nor refers to anything of it and takes none of its paths
- **THEN** the change is judged as without the unit

#### Scenario: Directory that is gone [SCN-ME3BMQ0TDSBS]
- **WHEN** the directory of a unit no longer exists
- **THEN** nothing is reported of the unit: what is staged is the only record of it the tooling reads

#### Scenario: Unit that was written and has lost a specification [SCN-D43NVPCZT864]
- **WHEN** a unit was written completely before, and one of its specifications was removed from `specs/` since
- **THEN** the tooling reports it as a unit of which a part stands, like any other: it reads what is staged and `specs/`, and not the log of the migration
- **AND** a change that touches the unit waits and every other change goes on, as for any unit that stands only in part

#### Scenario: Delta that adds to an existing specification [SCN-FX54HHB0WWEP]
- **WHEN** a delta of a staged unit adds requirements to a living specification, with or without changing its Purpose
- **THEN** what is said of a specification that a unit introduces, here and where a staged unit is consolidated, as Staged unit of which a part stands [SCN-S9HQHTDC7V6Z], Staged unit with a specification that differs [SCN-VZMCDZDC6R73] and Staged unit that stands completely [SCN-D639P2TMEWBZ] say, holds for what this delta adds: it stands exactly where the specification holds every requirement the delta adds, and the Purpose the delta gives where it changes it, byte for byte as consolidating the delta writes them, it is missing where the specification holds none of that, and it differs otherwise
- **AND** what else the specification holds is not compared
- **AND** a change touches the unit where it targets or refers to an ID the delta adds, or changes the Purpose the delta changes

### Requirement: Withdrawing a migration unit [REQ-P7F8HGFKF1PX]
The tooling SHALL remove from `specs/`, when that is asked for explicitly by naming a staged migration unit, the part of the unit that stands there, SHALL remove only what it found in the same run to be exactly what was staged, and SHALL change nothing unless a part of the unit stands exactly as staged and the rest is missing.

#### Scenario: Unit written in part [SCN-AD292PGFEQ9J]
- **WHEN** withdrawing is asked for a staged unit of which a part stands in `specs/` exactly as its deltas give it and the rest is missing
- **THEN** each specification of the unit that stands is removed from `specs/`, and the report names each
- **AND** the staging directory with what is staged, the log of the migration and every other file of the project stay as they are

#### Scenario: Compared in the same run [SCN-QCJX9212HF5Q]
- **WHEN** a unit is withdrawn
- **THEN** which specifications belong to the unit is taken from its staged deltas, and each is compared, in the run that removes, byte for byte with the file that consolidating its delta would write
- **AND** no earlier report is relied on

#### Scenario: Specification that differs [SCN-5VZC5C0MXES7]
- **WHEN** a specification of the unit stands in `specs/` and differs from what is staged, also in a way that cannot be seen
- **THEN** the whole withdrawal is refused, nothing is changed, and the report says which specification differs

#### Scenario: Unit of which nothing stands, or all of it [SCN-NX4R8V8R1FW9]
- **WHEN** withdrawing is asked for a unit of which no specification stands in `specs/`, or of which every specification stands exactly
- **THEN** it is refused and nothing is changed: there is nothing to withdraw, and a unit that was written is not taken back

#### Scenario: Staged delta that cannot be judged [SCN-W3F5X6FJ6QB5]
- **WHEN** a staged delta of the unit is not completed, or does anything other than introduce a specification, add requirements to an existing one or change the Purpose of one it adds to
- **THEN** the withdrawal is refused and nothing is changed

#### Scenario: Not a staged unit [SCN-S3CWYFVJRTGG]
- **WHEN** withdrawing is asked for a pending change, or for any folder that is not the staging directory of a migration unit
- **THEN** it is refused and nothing is changed

#### Scenario: What the command does not establish [SCN-X1SX6VMT8G13]
- **WHEN** a unit is withdrawn
- **THEN** the tooling has established what the files show: that the folder is a staging directory, which of its specifications stand exactly, and that none differs
- **AND** it has not established what only the log of the migration or the user can show: that the user decided it, that the directory holds what the migration staged, and that the unit was never written completely before. A unit that was written and has lost a specification since reads to it as one written in part

#### Scenario: Removing fails midway [SCN-AJ24FZZTJ804]
- **WHEN** a file cannot be removed after another was already removed, or the run is interrupted in a way the process can catch, such as Ctrl-C or a termination signal
- **THEN** every specification is put back as it was, and the failure is reported

#### Scenario: Removing that cannot be put back [SCN-QY8TSKYWSP9M]
- **WHEN** the process is killed, or the machine or the power fails, while a unit is withdrawn
- **THEN** nothing is put back, and nothing else is claimed: a part of the specifications that stood can be removed
- **AND** withdrawing again removes what still stands, or is refused because nothing stands any more

#### Scenario: Unit that added to an existing specification [SCN-1BS6W0PWH5NV]
- **WHEN** a unit is withdrawn, and a delta of it that stands added requirements to an existing specification
- **THEN** the requirements it added are removed from that specification, its Purpose is put back to what it was before the unit changed it, and everything else in the specification stays byte for byte as it is
- **AND** the report names the specification and what was removed from it

### Requirement: Reference by title and path [REQ-52Q9A80KH6VB]
The tooling SHALL recognize a reference that names a requirement or scenario by its title together with the path of its specification, as specifications wrote a reference before elements had IDs, and SHALL resolve it only to exactly one element.

#### Scenario: The form [SCN-DGV20GXCGAPY]
- **WHEN** a line of a specification or a delta holds in inline code the title of a requirement or scenario, exactly as its heading has it, and after it in the same line, with no other inline code between the two, in inline code the path of the specification that holds an element of that title, as in "the period that `Deleted personal data` in `specs/privacy/data-retention.md` sets"
- **THEN** it is a reference by title and path
- **AND** it is none where an ID in brackets already follows the title, where the line is a heading or stands in a code block, or where it stands in a `Before`

#### Scenario: Target that is resolved [SCN-C364GMV2RK5F]
- **WHEN** the path is that of a specification, and the title is the name of exactly one requirement or scenario in it
- **THEN** that element is the target
- **AND** for a reference in a pending delta, the specifications are taken as they stand with the change carried out
- **AND** where the change cannot be carried out, because it is a draft that was not completed or does not fit, they are taken as the change starts from them together with what its deltas add, and only where no operation of the change renames or removes anything in the specification named
- **AND** in a draft that was not completed, an element that only the draft adds has no ID, and a reference to it is not resolved

#### Scenario: Target that is not resolved [SCN-GJW715JRKTAY]
- **WHEN** more than one requirement or scenario of the specification has the title, or the element has no valid ID and will get none in the same conversion, a damaged ID included
- **THEN** the reference is reported as one whose target cannot be resolved, with the reason, and nothing is chosen
- **AND** an element that gets its ID in the same conversion is resolved by that ID, and in a conversion, whether a change can be carried out is judged with everything the conversion puts in, as What is written [SCN-7P9G99N6ZPGW] says
- **AND** a reference in a pending change that cannot be carried out is not resolved either, where an operation of the change renames or removes something in the specification named, also something else than the element, where its delta for that specification cannot be read, or where there is no state the change starts from
- **AND** whether the title names an element is then judged by the specification as the change starts from it, or as it stands in `specs/` where there is no such state, and by what the change adds: a title found in neither establishes no reference, as Inline code that is no title [SCN-ANQ65742SMSB] says

#### Scenario: Path that names no specification [SCN-25QG8J9NYK0W]
- **WHEN** the path in inline code is not that of a file in `specs/`
- **THEN** the line holds no reference by title and path

#### Scenario: Inline code that is no title [SCN-ANQ65742SMSB]
- **WHEN** the inline code before the path of a specification is the title of no requirement or scenario of that specification, as in "what Hive's `specify` skill achieves beyond what `specs/skills/activities.md` requires"
- **THEN** the line holds no reference by title and path, resolved or not, whatever the sentence says, and it is counted and reported nowhere as one
- **AND** the path is a place that may be a reference, as Places that may be references [SCN-WJA7GAWP5J63] says

### Requirement: What of a project is in an earlier format [REQ-J3ZNAKVDE424]
The tooling SHALL say, from the files alone and without changing any, what a project holds that can be converted into the present format, what is in an earlier format and cannot be converted now, and SHALL keep both apart from what is in no supported earlier format.

#### Scenario: What can be converted [SCN-G7EBAKR8T9K8]
- **WHEN** it is asked what a conversion would do
- **THEN** it names every living specification that lacks IDs, every reference by title and path whose target is resolved, in the living specifications and in what the pending deltas in the present format add or rewrite, drafts that were not completed included
- **AND** a pending delta in the earlier format that modifies, renames or removes something is named apart with its change, as one that no conversion changes, and establishes no need

#### Scenario: Nothing to convert [SCN-P5C4S57ZT8DQ]
- **WHEN** the project holds none of these
- **THEN** that is said, and the command succeeds

#### Scenario: Only what cannot be converted now [SCN-DBYM0FEGR3C2]
- **WHEN** the project holds nothing that can be converted, and a reference by title and path whose target is not resolved, or a pending delta in the earlier format that modifies, renames or removes something
- **THEN** it is said that nothing can be converted now and what remains, and the project is not reported as holding nothing in an earlier format

#### Scenario: What is no sign of an earlier format [SCN-WTGJJS47GQNT]
- **WHEN** a heading holds a damaged ID, a draft is not completed, or a file is in a form that is neither the present one nor a supported earlier one
- **THEN** none of these is named as something to convert, and a file in a form that is not recognized is reported as that

#### Scenario: Specification of a staged migration unit [SCN-X2TQNZCVVGQN]
- **WHEN** a living specification stands at the path of a delta of a staged migration unit while its directory `changes/.<name>.hive-migrate/` exists, whether the unit stands in `specs/` completely or in part
- **THEN** nothing of it is named as something to convert, also where it lacks IDs or holds a reference by title and path, and no place in it is listed as one that may be a reference
- **AND** it is named apart, with the unit and with what it holds in an earlier form, as left until the migration has settled the unit
- **AND** where such specifications are all that remains, it is said that nothing can be converted now and what remains, and the project is not reported as holding nothing in an earlier format
- **AND** the status and the check of the whole collection go on reporting its missing IDs and its references by title and path as for any other specification

#### Scenario: Places that may be references [SCN-WJA7GAWP5J63]
- **WHEN** the places that may hold a reference are asked for
- **THEN** each place is listed, in the living specifications and in what the pending deltas in the present format add or rewrite, where the name of a requirement or scenario of the same specification stands in inline code without an ID behind it, or the path of an existing specification stands in inline code without an ID behind it, and the place is no reference by title and path
- **AND** each is listed with its file, its line and the elements that have the name or stand at the path
- **AND** headings, code blocks and every `Before` are left out, and so is a name that only a requirement or scenario of another specification has
- **AND** the status and the validation of a change or of the whole collection do not list these places

#### Scenario: Links that may be affected [SCN-G9DZ96YJMMHB]
- **WHEN** it is asked which documents link to headings a conversion would change
- **THEN** the Markdown files of the project that hold a link with an anchor into a living specification whose headings would get IDs are listed with the number of such links, and what was searched is said
- **AND** they are listed as links that may be affected: whether a link still reaches its heading afterwards is not established
- **AND** no file is changed, and no other command lists them

### Requirement: Conversion of an earlier format [REQ-C3WXZK26BZP9]
The tooling SHALL write a conversion into the present format only when that is asked for explicitly, as a whole and after verifying it, SHALL add nothing but identities and what the format requires, and SHALL change no file when nothing is to be converted.

#### Scenario: What is written [SCN-7P9G99N6ZPGW]
- **WHEN** a conversion is asked for
- **THEN** every element of a living specification without an ID gets one, as Random and unique [SCN-7Z6Z0VCD188M] says, the ID of its target is put behind the title of every reference by title and path that is resolved, and the ID of the element named is put behind each title or path at the places given with the request
- **AND** the same is done in what the pending deltas in the present format add or rewrite, also in a draft that was not completed: putting an ID behind a title or a path there does not complete the draft
- **AND** a reference by title and path whose target is resolved only with what the conversion puts in, because a change can then be carried out that could not before, is part of the same conversion and of what is shown before it is written, except as Answer that a resolved reference contradicts [SCN-M98M4J8H243P] says
- **AND** nothing else in these files changes, and an ID that stands, also a damaged one, is left as it is
- **AND** no draft is completed and no delta in the earlier format is changed
- **AND** no living specification that Specification of a staged migration unit [SCN-X2TQNZCVVGQN] leaves out is changed

#### Scenario: Starting point of a pending delta [SCN-WE591JMWTW34]
- **WHEN** the conversion changes text that the `Before` of a pending operation quotes, and that `Before` matched what the change starts from before the conversion
- **THEN** the same additions are made in that `Before`, so that it matches afterwards
- **AND** a `Before` that did not match is not changed, and where it matches afterwards because the specification received exactly the ID it already held, the report names the operation and says so

#### Scenario: Place that was given and is not found [SCN-YEYYA6K5EQZF]
- **WHEN** a place given with the request is not in the file as it stands, or the element named for it does not exist, is more than one or is of a kind that cannot stand there
- **THEN** nothing is written, and the place is reported

#### Scenario: Answer that a resolved reference contradicts [SCN-M98M4J8H243P]
- **GIVEN** a place that may be a reference and offered at least one element that can be used, and a request that says it stays as written
- **WHEN** what the conversion puts in makes a reference by title and path resolvable at that place
- **THEN** nothing is written, and the place, the answer and the element that was found are reported
- **AND** when the request then names that element for the place, it is converted, and it is shown by itself among the places given with the request
- **AND** a place that offered no element that can be used was decided by nobody, and is converted as What is written [SCN-7P9G99N6ZPGW] says

#### Scenario: Verified before anything is written [SCN-BNXHKGW8AZGB]
- **WHEN** the conversion is prepared
- **THEN** before a file is replaced it is checked that each living specification and each delta in the present format, with what the conversion adds taken out, is byte for byte the file that was read, that everything asked for is applied where it belongs and nothing else is, that every ID put behind a title or a path is that of the element meant, by its specification, its kind and for a scenario its requirement, that every `Before` which matched still matches, and that afterwards nothing is left that What can be converted [SCN-G7EBAKR8T9K8] names
- **AND** where one of these does not hold, nothing is written and the fault is reported

#### Scenario: File that changed since it was read [SCN-S0HN7F8ZCMBZ]
- **WHEN** a file the conversion would replace is no longer what the request was prepared from
- **THEN** nothing is written, and the file is reported

#### Scenario: Nothing to convert [SCN-SYY56YVPYXBJ]
- **WHEN** a conversion is asked for and the project holds nothing that can be converted
- **THEN** that is said, no file is changed, and the command succeeds
- **AND** this is what a conversion run again on unchanged files gives

#### Scenario: All or nothing [SCN-2M99QRTKSZ13]
- **WHEN** a file cannot be written after another was already written, or the writing is interrupted in a way the process can catch, such as Ctrl-C or a termination signal
- **THEN** every file is put back as it was, the temporary files are removed, and the failure is reported

#### Scenario: Writing that cannot be put back [SCN-86PSTWQG1R9Q]
- **WHEN** the process is killed, or the machine or the power fails, while the conversion is written
- **THEN** nothing is put back, and nothing else is claimed: a part of the files can be converted, and temporary files can stay
- **AND** a conversion asked for again converts what the tooling can still find, and does not find a place that was only given with the earlier request

#### Scenario: Report [SCN-0KH0GQ35P1G8]
- **WHEN** a conversion was written
- **THEN** the report names every heading that got an ID, grouped by file, with the name of the element and the ID, every place where an ID was put behind a title or a path, with the element, and every delta that was changed
- **AND** nothing else keeps a record of the conversion

### Requirement: Putting a consolidation back [REQ-PSD09Q7PT290]
The tooling SHALL, when that is asked for a change it consolidated so that this is possible, put every living specification back to exactly what it held before that consolidation, SHALL change none of them unless it found in the same run that each still is as that consolidation left it, and SHALL keep earlier contents for nothing else: not as a history, and not to undo any other consolidation.

#### Scenario: Consolidation that can be put back [SCN-VRZHNC2EE3D9]
- **WHEN** a change is consolidated so that the consolidation can be put back
- **THEN** the living specifications result as from any consolidation, and what is kept for putting it back holds what each specification concerned held before, text that is in no commit included
- **AND** no other file of the project is changed, the change folder included, and the report says where what was kept lies
- **AND** what is kept lies outside the project; where the place the tooling would keep it in lies inside, also because the environment names one there, the consolidation is refused and nothing is changed

#### Scenario: Consolidation put back [SCN-V7QM93YB6AT7]
- **GIVEN** every living specification that the consolidation changed, created or deleted is as it left it
- **WHEN** putting back is asked for that change
- **THEN** each specification it changed holds, byte for byte, what it held before; one it created is gone; and one it deleted is there again
- **AND** no other file of the project is changed
- **AND** once the tooling has checked what it wrote, what was kept is removed, and the report says so

#### Scenario: Specification changed since the consolidation [SCN-6TRT4P5DDD2G]
- **WHEN** putting back is asked, and a specification the consolidation changed or created no longer holds what it wrote or is gone, or one it deleted is there again
- **THEN** the whole putting back is refused, no living specification is changed, and the report says which specification differs
- **AND** what was kept stays, and the report says where it lies

#### Scenario: Change folder no longer complete [SCN-Y4WJAF85T5FR]
- **WHEN** putting back is asked, and files of the change folder are gone, its deltas included
- **THEN** the consolidation is put back or refused as if the folder were complete

#### Scenario: Nothing to put back [SCN-WCXKXVVR739C]
- **WHEN** putting back is asked for a change that was not consolidated so that this is possible, or for one whose consolidation was already put back
- **THEN** it is refused and nothing is changed
- **AND** for the staging directory of a migration unit, which `Withdrawing a migration unit` [REQ-P7F8HGFKF1PX] covers, both are refused with nothing changed: consolidating it so that this is possible, and putting back

#### Scenario: Putting back fails midway [SCN-49FAN2YBJVAT]
- **WHEN** a file cannot be written after another was already written, or the run is interrupted in a way the process can catch, such as Ctrl-C or a termination signal
- **THEN** every living specification is as the consolidation left it, the failure is reported, what was kept stays, and the report says where it lies

#### Scenario: Putting back that cannot be undone [SCN-Y0C87KZVQAR8]
- **WHEN** the process is killed, or the machine or the power fails, while a consolidation is put back
- **THEN** nothing more is claimed than `Writing that cannot be put back` [SCN-QHZ6H2WDVFQS] claims for a consolidation, and what was kept is not removed by that run

### Requirement: Overview of the specifications [REQ-CF2E56Q8GF9D]
The tooling SHALL list every specification of the collections that are asked for, each with its kind, its path, its title and its Purpose, SHALL give the names of the requirements of selected specifications on demand, and SHALL change no file.

#### Scenario: Every specification [SCN-WCKQRBJSZ0YF]
- **WHEN** the overview is asked for
- **THEN** every living specification of both collections is listed, at any depth of directories, with its kind, its path, its title, its ID where it has one, and its Purpose
- **AND** it holds no names of requirements unless they are asked for

#### Scenario: One collection [SCN-ZVYZK6ZE5NJV]
- **WHEN** the overview is asked for one of the two collections
- **THEN** only the specifications of that collection are listed

#### Scenario: Without a change [SCN-1RF2S2XZZA6H]
- **WHEN** no change is named
- **THEN** the specifications are listed as they stand in `specs/`

#### Scenario: With a change [SCN-R68YYWEVYF59]
- **WHEN** a change is named
- **THEN** the specifications are listed as they stand with the deltas of the change and of its declared prerequisites carried out, as Projected state [REQ-8PEBC2WXK94F] says: a specification they create is listed, one they remove is not, and a changed title or Purpose appears as changed
- **AND** no other pending change counts

#### Scenario: Projection that is not available [SCN-0DAB04NYJ4TA]
- **WHEN** a change is named and there is no projected state for a specification, such as where a delta does not fit
- **THEN** the output says explicitly which specifications it shows without the projection and why
- **AND** the living state is never presented as the state with the change carried out

#### Scenario: Names of requirements [SCN-7WM2B6RCHVK4]
- **WHEN** the names of the requirements are asked for one specification or for several together
- **THEN** each selected specification is given with the names and IDs of its requirements, in the same state as the overview shows it
- **AND** the overview goes no further: statements, scenarios and references are read in the specification

#### Scenario: Selected specification that does not exist [SCN-M0B764PQ37GS]
- **WHEN** a specification that is selected does not exist in that state
- **THEN** that is reported, and the others are given

#### Scenario: Specification without a Purpose [SCN-JZSFJVTP1MQ7]
- **WHEN** a specification has no Purpose, or an empty one
- **THEN** it is listed all the same, and the output says that it has none

#### Scenario: Specification outside both collections [SCN-5Q8D9D7KW9Y3]
- **WHEN** a specification stands under `specs/` outside the two collections
- **THEN** it is reported as having no kind, as Specification without a kind [SCN-RXRPXQKBQC6S] reports it, whichever collection was asked for, and is not passed over

### Requirement: Showing a change that does not fit [REQ-HX9JRB9T04DK]
The tooling SHALL print no specification as standing with a change carried out while a delta of that change does not fit, SHALL print the resulting product specifications for inspection only where it is established that no problem of the change bears on them, and SHALL answer a request for the state before the change, or for a specification the change does not target as Specification that the change does not target [SCN-Z2XFFVJK5ZSY] says, in the same way and with the same exit status whether or not the deltas of the change fit.

#### Scenario: Problems that leave the product specifications untouched [SCN-SN4ASMXBZT1C]
- **WHEN** the projected specification of a change is asked for, a delta of the change does not fit, the declared prerequisites leave a state to build on, every operation on a product specification is carried out, and it is established that no problem alters a product specification or what a reference in a product specification leads to, such as where a technical specification still refers to a product element the change removes, or where the starting point of an operation on a technical specification no longer matches
- **THEN** each product specification the change targets is printed in full as the change leaves it, and one that the change removes is named as removed
- **AND** the output says that this is shown for inspection only and is not the projected state, every problem is reported, and the command ends with status 1
- **AND** no technical specification the change targets is printed, neither with the change carried out nor for inspection
- **AND** nothing else follows from it: the change does not fit, validation reports the same problems, consolidation is refused as One delta does not fit [SCN-AH44RT34YPF3] says, the overview stays as Projection that is not available [SCN-0DAB04NYJ4TA] says, and no file is written

#### Scenario: Product result that is not established [SCN-FKX0BNFTCEDY]
- **WHEN** a delta of the change does not fit and it is not established that every problem leaves the product specifications untouched, such as where an operation on a product specification is not carried out, a reference in a product specification leads to nothing, a delta in the technical collection targets an element of a product specification, an operation that failed or was not carried out could alter a product specification or what a reference in one leads to, or it is not known what a problem bears on
- **THEN** no specification the change targets is printed, neither with the change carried out nor for inspection, every problem is reported, and the command ends with status 1
- **AND** the same holds where the declared prerequisites leave no state to build on, as Prerequisite whose delta does not fit [SCN-7MVVA0Y2G8MT] says
- **AND** a reference that was there before and has nothing to do with the change is no problem of the change and withholds nothing: it is treated as Reference in a delta [SCN-VPKXJPAEH9Z1] and Reference from a product specification to a technical one [SCN-S57T0K6G6B93] say

#### Scenario: One specification of a change that does not fit [SCN-D0T1NS7Z89XX]
- **WHEN** one specification the change targets is asked for and a delta of the change does not fit, also where the delta for that specification has no problem
- **THEN** it gets the answer the whole change gets: a product specification is printed for inspection only where Problems that leave the product specifications untouched [SCN-SN4ASMXBZT1C] applies, nothing is printed otherwise, the problems of the change are reported, and the command ends with status 1

#### Scenario: State before the change [SCN-VJX11ZX82VDX]
- **WHEN** the specifications are asked for as they stand before the change
- **THEN** each specification the change targets, or the one asked for, is printed as it stands with the deltas of the declared prerequisites carried out and without those of the change, and one that the change creates is said not to exist yet
- **AND** the output says that it shows the state before the change, and no file is written
- **AND** the answer and its exit status are the same whether or not the deltas of the change fit, wherever the declared prerequisites leave a state to build on and it can be told which specification a delta is for, and where it cannot, that is reported
