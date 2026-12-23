# Specification tooling [SPEC-PN8TC3SQHW79]

## MODIFIED Purpose [DELTA-KTR2Z175RY4E]
**Target:** SPEC-PN8TC3SQHW79

**Before:** The operations on Hive's artifacts that give the same result every time: assigning IDs and starting points, validating a delta and the whole collection, the projected state, consolidation, withdrawing the written part of an interrupted migration unit, resolving references, reading the state of ideas and changes, and finding where the other pending changes name what a change alters. The format they work on is defined in `plugin/docs/specification-format.md`.

**After:**
The operations on Hive's artifacts that give the same result every time: assigning IDs and starting points, validating a delta and the whole collection, the projected state, consolidation, withdrawing the written part of an interrupted migration unit, resolving references, reading the state of ideas and changes, finding where the other pending changes name what a change alters, and saying what of a project is in an earlier format and converting it. The format they work on is defined in `plugin/docs/specification-format.md`.

## MODIFIED Requirements

### Requirement: Status [REQ-9KJ4JBBBE7JV]

#### MODIFIED Scenario: Overview [DELTA-7KF6C0FY06CK]
**Target:** SCN-E24B8M12G3TG

**Before:**
> - **WHEN** the status of the project is asked for
> - **THEN** each idea and each change is listed with, per artifact, the state of its `Open Questions` (absent, empty, `None`, or the number of questions) and the number of findings
> - **AND** for `tasks.md` the ticked and total tasks, the reopened tasks, the tasks without a `Verify:` line and the ticked tasks without an `Evidence:` line
> - **AND** for each delta whether it fits, which other changes have a delta for the same specification, and which of its elements they alter as well
> - **AND** while a living specification lacks IDs, that is said in place of whether the deltas fit
> - **AND** what the change depends on, declared or derived, which changes need it, and the session logs found

**After:**
- **WHEN** the status of the project is asked for
- **THEN** each idea and each change is listed with, per artifact, the state of its `Open Questions` (absent, empty, `None`, or the number of questions) and the number of findings
- **AND** for `tasks.md` the ticked and total tasks, the reopened tasks, the tasks without a `Verify:` line and the ticked tasks without an `Evidence:` line
- **AND** for each delta whether it fits, which other changes have a delta for the same specification, and which of its elements they alter as well
- **AND** while a living specification lacks IDs, that is said in place of whether the deltas fit
- **AND** where a living specification, or what a pending delta adds or rewrites, holds a reference by title and path, that is said with their number
- **AND** what the change depends on, declared or derived, which changes need it, and the session logs found

### Requirement: Checking the whole collection [REQ-K94YCZV09RPV]

#### MODIFIED Scenario: Older format [DELTA-K3B7GKGM8845]
**Target:** SCN-8T16JRZC94H9

**Before:**
> - **WHEN** a specification has no IDs, or a delta is recognizably written in the earlier format and modifies, renames or removes something
> - **THEN** that is reported as such, and the file is neither read as if it were in the present format nor converted

**After:**
- **WHEN** a specification has no IDs, or a delta is recognizably written in the earlier format and modifies, renames or removes something
- **THEN** that is reported as such, and the file is neither read as if it were in the present format nor converted
- **AND** a reference by title and path, in a living specification or in what a pending delta adds or rewrites, is reported with the file and the place, and with whether its target can be resolved

## ADDED Requirements

### Requirement: Reference by title and path [DELTA-AP9CZMPX9HK4]
**Creates:** REQ-52Q9A80KH6VB

The tooling SHALL recognize a reference that names a requirement or scenario by its title together with the path of its specification, as specifications wrote a reference before elements had IDs, and SHALL resolve it only to exactly one element.

#### Scenario: The form [SCN-DGV20GXCGAPY]
- **WHEN** a line of a specification or a delta holds in inline code the title of a requirement or scenario, exactly as its heading has it, and after it in the same line, with no other inline code between the two, in inline code the path of the specification that holds an element of that title, as in "the period that `Deleted personal data` in `specs/privacy/data-retention.md` sets"
- **THEN** it is a reference by title and path
- **AND** it is none where an ID in brackets already follows the title, where the line is a heading or stands in a code block, or where it stands in a `Before`

#### Scenario: Target that is resolved [SCN-C364GMV2RK5F]
- **WHEN** the path is that of a specification, and the title is the name of exactly one requirement or scenario in it
- **THEN** that element is the target
- **AND** for a reference in a pending delta, the specifications are taken as they stand with the change carried out

#### Scenario: Target that is not resolved [SCN-GJW715JRKTAY]
- **WHEN** more than one requirement or scenario of the specification has the title, or the element has no ID and will get none in the same conversion
- **THEN** the reference is reported as one whose target cannot be resolved, with the reason, and nothing is chosen
- **AND** an element that gets its ID in the same conversion is resolved by that ID

#### Scenario: Path that names no specification [SCN-25QG8J9NYK0W]
- **WHEN** the path in inline code is not that of a file in `specs/`
- **THEN** the line holds no reference by title and path

#### Scenario: Inline code that is no title [SCN-ANQ65742SMSB]
- **WHEN** the inline code before the path of a specification is the title of no requirement or scenario of that specification, as in "what Hive's `specify` skill achieves beyond what `specs/skills/activities.md` requires"
- **THEN** the line holds no reference by title and path, resolved or not, whatever the sentence says, and it is counted and reported nowhere as one
- **AND** the path is a place that may be a reference, as Places that may be references [SCN-WJA7GAWP5J63] says

### Requirement: What of a project is in an earlier format [DELTA-H6WQYH1CYEP8]
**Creates:** REQ-J3ZNAKVDE424

The tooling SHALL say, from the files alone and without changing any, what a project holds that can be converted into the present format, what is in an earlier format and cannot be converted now, and SHALL keep both apart from what is in no supported earlier format.

#### Scenario: What can be converted [SCN-G7EBAKR8T9K8]
- **WHEN** it is asked what a conversion would do
- **THEN** it names every living specification that lacks IDs, every reference by title and path whose target is resolved, in the living specifications and in what the pending deltas in the present format add or rewrite, and every pending delta in the earlier format that modifies, renames or removes something

#### Scenario: Nothing to convert [SCN-P5C4S57ZT8DQ]
- **WHEN** the project holds none of these
- **THEN** that is said, and the command succeeds

#### Scenario: Only what cannot be converted now [SCN-DBYM0FEGR3C2]
- **WHEN** the project holds nothing that can be converted, and a reference by title and path whose target is not resolved
- **THEN** it is said that nothing can be converted now and what remains, and the project is not reported as holding nothing in an earlier format

#### Scenario: What is no sign of an earlier format [SCN-WTGJJS47GQNT]
- **WHEN** a heading holds a damaged ID, a draft is not completed, or a file is in a form that is neither the present one nor a supported earlier one
- **THEN** none of these is named as something to convert, and a file in a form that is not recognized is reported as that

#### Scenario: Changes that only add [SCN-DR141W049GWD]
- **WHEN** it is asked what a conversion would do
- **THEN** the pending changes are named whose deltas are drafts that were not completed and only add, and that Assigning identities and starting points [REQ-GTS8NB64CEH1] would complete with the conversion carried out
- **AND** they are named apart from what is to be converted, and establish no need for a conversion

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

### Requirement: Conversion of an earlier format [DELTA-QZZ0DW7SWJ0E]
**Creates:** REQ-C3WXZK26BZP9

The tooling SHALL write a conversion into the present format only when that is asked for explicitly, as a whole and after verifying it, SHALL add nothing but identities and what the format requires, and SHALL change no file when nothing is to be converted.

#### Scenario: What is written [SCN-7P9G99N6ZPGW]
- **WHEN** a conversion is asked for
- **THEN** every element of a living specification without an ID gets one, the ID of its target is put behind the title of every reference by title and path that is resolved, and the ID of the element named is put behind each title or path at the places given with the request
- **AND** the same is done in what the pending deltas in the present format add or rewrite
- **AND** nothing else in these files changes, and an ID that stands, also a damaged one, is left as it is

#### Scenario: Starting point of a pending delta [SCN-WE591JMWTW34]
- **WHEN** the conversion changes text that the `Before` of a pending operation quotes, and that `Before` matched what the change starts from before the conversion
- **THEN** the same additions are made in that `Before`, so that it matches afterwards
- **AND** a `Before` that did not match is not changed, and where it matches afterwards because the specification received exactly the ID it already held, the report names the operation and says so

#### Scenario: Place that was given and is not found [SCN-YEYYA6K5EQZF]
- **WHEN** a place given with the request is not in the file as it stands, or the element named for it does not exist, is more than one or is of a kind that cannot stand there
- **THEN** nothing is written, and the place is reported

#### Scenario: Change in the earlier format [SCN-K7STDXGGAVQF]
- **WHEN** the conversion of a pending change in the earlier format is asked for by naming it
- **THEN** every operation of its deltas is written in the present format with the same kind, target, content, reason and dependencies, gets its IDs, and holds as `Before` the present content of what it changes, renames or removes, with the declared prerequisites of the change carried out
- **AND** a change in the earlier format that is not named stays exactly as it is, and so does every delta of a named change when one of its operations cannot be converted
- **AND** the command does not establish that the present content is what the operation was written against: whoever asks for the conversion has established that

#### Scenario: Change that only adds, when it is named [SCN-HGJ4BJVRP329]
- **WHEN** the completion of a pending change whose drafts only add is asked for with the conversion by naming it
- **THEN** its deltas are completed in the same write, by the rules of Assigning identities and starting points [REQ-GTS8NB64CEH1] and against the specifications as converted, all deltas of the change or none
- **AND** a draft of a change that is not named stays exactly as it is
- **AND** where a named change cannot be completed, nothing is written and the reason is reported
- **AND** that a change was completed does not say that it fits, as Completed and not fitting [SCN-TS8M7EBBTZCB] says

#### Scenario: Verified before anything is written [SCN-BNXHKGW8AZGB]
- **WHEN** the conversion is prepared
- **THEN** before a file is replaced it is checked that each living specification and each delta in the present format, with what the conversion adds taken out, is byte for byte the file that was read, that everything asked for is applied where it belongs and nothing else is, that every ID put behind a title or a path is that of the element meant, by its specification, its kind and for a scenario its requirement, that every `Before` which matched still matches, and that every earlier operation has its counterpart with nothing lost, doubled or added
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
- **THEN** the report names every heading that got an ID, grouped by file, with the name of the element and the ID, every place where an ID was put behind a title or a path, with the element, every delta that was changed, and every change that was completed
- **AND** nothing else keeps a record of the conversion
