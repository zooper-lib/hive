# Migrating specifications (migrate) [SPEC-FDWWGR1WB7EA]

## Purpose
What Hive's `migrate` skill reliably achieves beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: specifications a team already works by, the binding technical requirements written down in documents it works by, such as agent instructions, an architecture document or a decision record in force, and pending changes with their actual progress, represented in Hive with the same meaning, each requirement in the collection of its kind, and nothing converted that would need a new decision. It also covers what becomes of the passage of a source once the requirement it stated was transferred.

## Requirements

### Requirement: Only an authoritative source is migrated [REQ-DQE2QC6M00G7]
The skill SHALL migrate what the team works by, and SHALL send behavior that is only evidenced to Hive's `bootstrap` skill.

#### Scenario: Authority unclear [SCN-9E9NYJVQX551]
- **WHEN** it is not evident whether a source is authoritative
- **THEN** the user says which it is

#### Scenario: Document that states technical rules [SCN-0YHCS3AP3BEM]
- **WHEN** a document the team works by states binding technical rules, such as the project's agent instructions, an architecture document, a guide or a decision record in force
- **THEN** it is a source of the migration, in a project that adopts Hive and in one that already uses it

#### Scenario: Technical property that is only evidenced [SCN-S3PNTZGVF4N8]
- **WHEN** only the code, the configuration, a check or a document nobody works by shows a technical property
- **THEN** no requirement is transferred from it, as Evidence is not authority [SCN-6X1VT8Z9ED8N] says

### Requirement: A conversion keeps the meaning [REQ-1VAJ95PSSN9F]
The skill SHALL restructure and reformulate without introducing, removing or reinterpreting behavior or technical intent.

#### Scenario: Derived scenario [SCN-8JS2VW68DDQM]
- **WHEN** a scenario is derived from a rule of the source
- **THEN** it says what the source says and no more: a necessary condition does not become a sufficient one, and no error message, code or condition is added

#### Scenario: Recommendation [SCN-KZ306XW5ZRTZ]
- **WHEN** the source only recommends something
- **THEN** it is neither made an obligation nor dropped silently: it stays in the source, and the report names it

#### Scenario: Ambiguity [SCN-F1PSE354FEXE]
- **WHEN** a statement cannot be converted without deciding something about the behavior or the technical intent it states
- **THEN** the user is asked, and what is concerned stays unmigrated while it is unclear: the specification, or the requirement where it is migrated by itself
- **AND** an answer that would change established behavior goes to Hive's `specify` skill, and one that would change established technical intent is a new decision for a regular change

#### Scenario: Source leaves something unsaid [SCN-GZ27GJW217TT]
- **WHEN** a statement can be written as the source says it, and the source leaves a neighbouring point open
- **THEN** it is converted in the source's own words, the open point is named in the account, and nothing is asked

#### Scenario: Migration run again [SCN-GN2DBKT30XED]
- **WHEN** a migration is run again and source content is not in Hive
- **THEN** it is not reported as missed, only what is still needed to convert it is asked, and the removal of the source is not raised again unless something new was migrated

#### Scenario: Removal [SCN-04DYY3KB24EV]
- **WHEN** a source delta leaves something out and it is unclear whether that is meant as a removal
- **THEN** it is not read as one, and it is an open question in the migrated change

#### Scenario: Software that does not meet a transferred requirement [SCN-32VARE0C1K4T]
- **WHEN** the migration comes across software that does not meet a requirement it transfers
- **THEN** the requirement is transferred as the source states it: it was binding before, and the transfer changes only where it is defined
- **AND** the departure is a defect that is named in the account with Hive's `fix` skill, as Departure that has nothing to do with the work [SCN-J758XYD1TDW4] says, and it does not hold up the migration
- **AND** the software is not examined for such departures

### Requirement: Only verified conversions enter the specifications [REQ-QTWBZXFJ3933]
The skill SHALL stage a conversion outside `specs/`, SHALL have Hive's script write it into `specs/` only when every requirement, scenario and constraint of the source was compared with what is staged, and SHALL neither leave a partial conversion in `specs/` unreported nor repair or discard one on its own.

#### Scenario: Existing Hive specification or change [SCN-R4ZNXJZ7SSFX]
- **WHEN** Hive already holds a specification or a change for a whole source specification or a pending change that is migrated
- **THEN** it is reported as already represented where it demonstrably means the same, and as a collision otherwise, and it is never overwritten or merged

#### Scenario: Specifications that depend on each other [SCN-TT04KDZXPXCJ]
- **WHEN** specifications keep their meaning only together
- **THEN** they are converted, verified and written together

#### Scenario: Staged and written by the script [SCN-EBJKPQ7EJEG6]
- **WHEN** the specifications of a migration unit, those that are converted, verified and written together, are converted
- **THEN** each is written into the temporary directory of the migration, `changes/.<name>.hive-migrate/`, as a draft of a new specification or, where requirements are added to an existing one, as a delta that adds them, the script assigns the IDs there, a reference between two of them is written once the ID it names exists, what is staged is compared with the source, and the script writes the unit into `specs/`
- **AND** the skill writes and deletes no file in `specs/` itself
- **AND** the directory is no pending change: it gets no product definition, plan or closing, and nothing a team already works by becomes a proposal

#### Scenario: Hive specifications that lack IDs [SCN-25HYWPQ1B7BM]
- **WHEN** living specifications of the project lack IDs
- **THEN** the migration takes stock and lays out its mapping, stages and writes nothing, and the user is told that the specifications have to be converted first, on an explicit request

#### Scenario: Log while anything is staged [SCN-9ZZTD8W93PJG]
- **WHEN** a unit is staged
- **THEN** the session log of the migration is written before the directory is created, names the directory, the unit and the path of every specification of the unit, and is kept at least until the directory is gone

#### Scenario: One unit at a time [SCN-TAZWPZ0QXVJR]
- **WHEN** a unit is staged
- **THEN** no other unit is staged until its directory is gone

#### Scenario: Unfinished conversion taken up again [SCN-W9V45W2WMM7X]
- **WHEN** a migration is taken up again and no specification of the staged unit stands in `specs/`
- **THEN** what is staged is compared with the source again in full before it is written

#### Scenario: Directory removed [SCN-AKJC2GGJDJFH]
- **WHEN** the unit was written, in the same session or an earlier one
- **THEN** the directory is removed without asking only when three things are established: its name is the one the log names, it holds nothing but the deltas of the unit, by the paths the log lists, and the script reports for every specification of the unit that it stands in `specs/` exactly as its staged delta gives it
- **AND** the same IDs standing in `specs/` do not establish the third
- **AND** no new comparison with the source is needed for it, and neither is the entry in the log that the unit was written

#### Scenario: State that is not established [SCN-TF5D1K8VZHT4]
- **WHEN** one of the three cannot be established, or a specification stands in `specs/` and differs from what is staged
- **THEN** the directory and the log stay, the user is told what stands where, and nothing is repaired or discarded without them

#### Scenario: Unit written only in part [SCN-FZNAV4N1NW63]
- **WHEN** a migration is taken up again, a part of the staged unit stands in `specs/` exactly as staged while the rest is missing, and the log holds no entry that the unit was written
- **THEN** the user is told what stands and what is missing, and is offered to finish the unit or to withdraw it
- **AND** finishing is recommended where what is staged can still be verified against the source
- **AND** neither is begun without their explicit decision

#### Scenario: Finishing [SCN-DENZ0SR1QX0K]
- **WHEN** the user decides to finish a unit written only in part
- **THEN** what is staged is compared with the source again in full, and only when that holds does the skill have the script write the unit: the script checks the unit as a whole, writes the specifications that are missing and leaves the ones that stand untouched, so that the whole unit stands
- **AND** nothing is withdrawn first
- **AND** where the comparison or the check does not hold, nothing more is written and the user is told

#### Scenario: Withdrawing [SCN-VK48ZT0HM26Z]
- **WHEN** the user decides to withdraw a unit written only in part
- **THEN** the skill has the script remove them: only the specifications that stand in `specs/` byte for byte as their staged deltas give them are removed from it, and the unit is unmigrated as before it was written
- **AND** before that the skill has established what the script cannot: that the directory is the one the log names, that it holds the deltas of the unit by the paths the log lists and nothing else, and that the log holds no entry that the unit was written
- **AND** the skill deletes no file in `specs/` itself
- **AND** nothing else in `specs/`, no other work and nothing of the source is changed
- **AND** what is staged and the log stay for a later attempt

#### Scenario: No decision [SCN-JDHBWM8PFH0A]
- **WHEN** the user decides neither
- **THEN** everything stays as it is, and the changes that touch the unit go on waiting

#### Scenario: Only an interrupted unit [SCN-7NDHQ7ZTC7B1]
- **WHEN** a unit stands in `specs/` completely, or a migration was concluded
- **THEN** neither is offered: there is no way to take back a migration that was completed

#### Scenario: Giving a unit up [SCN-7MJRQEFJ63CM]
- **WHEN** the script establishes that no specification of a staged unit stands in `specs/`, and the user, told what the directory holds and that the staged conversion is discarded with it, explicitly decides to give the unit up
- **THEN** the directory is removed, the unit is reported as unmigrated with the reason, and the next unit can be staged
- **AND** the decision covers the staged deltas of the unit in the directory the log names and nothing else: a file there that is not one of them is named to the user and is not removed under it
- **AND** it is not offered while a part of the unit stands in `specs/`, and is a decision of its own: withdrawing keeps what is staged, giving up discards it

#### Scenario: Specification that differs [SCN-QZHFAFWTE1KC]
- **WHEN** a specification of a staged unit stands in `specs/` and differs from what is staged
- **THEN** the skill changes neither text, and both stay while the difference is unresolved
- **AND** the user is shown the difference, with a difference that cannot be seen, such as line endings or spaces at the end of a line, named by its kind and its place
- **AND** they are told what is established and what is only a possible cause, which ways there are to resolve it, and which one is recommended where there are grounds for one
- **AND** the unit is neither finished nor withdrawn while the difference remains, and is assessed again from the script's report once the user has resolved it

#### Scenario: No merging and no choosing [SCN-S4648W108V93]
- **WHEN** a difference is to be resolved
- **THEN** the skill does not merge the two texts, does not put one in the place of the other, and never takes text from `specs/` into what is staged: a match made that way would let withdrawing remove work that did not come from the migration

#### Scenario: Difference the user wants to keep [SCN-HQCCXWTQXJPK]
- **WHEN** the difference in `specs/` is a correction the user wants to keep, in a unit written only in part
- **THEN** the skill recommends this order: the user keeps their version aside and puts the specification back to the staged text themselves, the unit is finished and verified, and the correction is then made as an ordinary change
- **AND** it says what that costs them, and does not put the text back itself

#### Scenario: Entry that the unit was written [SCN-N1CG464VCMSZ]
- **WHEN** the script reports that a unit was written into `specs/`
- **THEN** the skill records that report for this unit in the session log of the migration, directly after it and before the cleanup
- **AND** the entry is supporting evidence for this migration while it lasts, and goes with the log

#### Scenario: Written completely, with a difference [SCN-TJ4VQXTAZ20R]
- **WHEN** the log holds the entry that the unit was written, every specification of the unit stands in `specs/` with the IDs of the unit, and one of them differs from what is staged
- **THEN** the unit counts as written completely, the living specifications stay as they are, and the user, having seen the differences, can explicitly decide to discard the staged conversion, with the limits that hold for giving a unit up
- **AND** without the entry the difference stays unresolved, also when every expected file is there

#### Scenario: Written before, with a specification missing now [SCN-69PWPHC6X5KY]
- **WHEN** the log holds the entry that the unit was written, and a specification of the unit is missing from `specs/` now
- **THEN** the unit is not treated as an interrupted one: withdrawing is not offered, and the user is told that the unit was written completely before, which specifications are missing now, and that a specification may have been removed on purpose
- **AND** a missing specification is put back only on the user's explicit decision, by the script and from what is staged, after what is staged was compared with the source again
- **AND** where the removal was intended it stays, and the user, told what is missing and what is discarded, can explicitly decide to discard the staged conversion, with the limits that hold for giving a unit up
- **AND** until one of the two is done, a change that touches the unit waits, as for a unit that stands only in part, and other changes go on

#### Scenario: No entry that the unit was written [SCN-8Q9HNJPVZ0EQ]
- **WHEN** a part of a unit stands and the log holds no entry that the unit was written
- **THEN** the missing entry shows nothing: the unit is handled as one written only in part, and the user is not told that it was never written completely

#### Scenario: Writing that is stopped [SCN-9G84VM30XF1M]
- **WHEN** the session stops, a write fails, or the writing is interrupted in a way the script can catch
- **THEN** the unit stands in `specs/` completely or not at all, and what is staged and the log are still there

#### Scenario: Writing that is cut off [SCN-6EZ8KY02PVSQ]
- **WHEN** the script is killed while it writes, or the machine or the power fails
- **THEN** a part of the unit can stand in `specs/`, and this is not claimed otherwise
- **AND** when the migration is taken up again, the state is established from what is staged, the log and the script's comparison of content, and reported to the user
- **AND** where what is staged or the log is lost or damaged itself, the user is told that the state cannot be established

#### Scenario: Independent requirement whose subject is already specified [SCN-4CHT0KWN6HA7]
- **WHEN** a requirement of either kind is migrated by itself, such as a rule sorted out of a document, and a living specification of its kind already covers its subject, as Place of a new requirement [REQ-98SY483H9JNW] says
- **THEN** it is added to that specification where that changes nothing that stands there: every requirement, every scenario and every ID of the specification stays as it is
- **AND** this holds whatever the order in which the sources are migrated
- **AND** it is no merging: a whole source specification that meets an existing one is still settled as Existing Hive specification or change [SCN-R4ZNXJZ7SSFX] says

#### Scenario: Purpose that the added requirements outgrow [SCN-4HTXW06CK3BR]
- **WHEN** a requirement that is added to an existing specification reaches further than its Purpose says
- **THEN** the Purpose is changed solely to cover what was added, as Title and Purpose of a specification [REQ-FCWG8AYVRQRG] requires, and what it said before keeps its meaning
- **AND** nothing else of the specification is reworded, moved, split or merged
- **AND** the user sees the change: the Purpose as it will stand with the approval of the transfer where there is one, and otherwise the Purpose as it stood and as it stands in the account

#### Scenario: Requirement that a living one already states [SCN-2KRXTSS2B56C]
- **WHEN** a living requirement demonstrably states the same as a rule that is migrated
- **THEN** the rule is reported as already represented and is not added again, as One authoritative definition of a rule [REQ-7VFAX02NVS7C] requires

#### Scenario: Requirement that needs standing text to change [SCN-EBRWH3701BB4]
- **WHEN** a requirement could be added only by changing or removing a requirement or a scenario that stands
- **THEN** it is not added: where both cannot hold, it is a collision that the user decides, and otherwise it is reported as unmigrated, with a regular change as the way to settle it

#### Scenario: Unit that adds to an existing specification [SCN-EEBG17ES44T4]
- **WHEN** a staged unit holds a delta that adds to an existing specification
- **THEN** everything this requirement says of a specification of a unit holds for what that delta adds: it stands where the specification holds what the delta adds exactly as staged, it is missing where the specification holds none of it, and it differs otherwise, as Delta that adds to an existing specification [SCN-FX54HHB0WWEP] says
- **AND** finishing writes what is missing, withdrawing removes what was added and puts the Purpose back, and both leave everything else in the specification as it is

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

#### Scenario: Why a source counts [SCN-E0S84HR5XEZJ]
- **WHEN** the account names a source that was migrated, or one that was left out for lack of authority
- **THEN** it says what makes the source count as what the team works by, or why it does not, and for a decision record what shows that it is in force

#### Scenario: Statements that were not transferred [SCN-VY05RGCYTPH0]
- **WHEN** statements of a source were sorted as no requirement
- **THEN** the account says by group what stays and why, such as rules of conduct, description and superseded records, and names a recommendation one by one, as Recommendation [SCN-KZ306XW5ZRTZ] says
- **AND** grouping concerns the account only: every statement was examined

#### Scenario: Technical deltas of a migrated change [SCN-PGD6K8XPED71]
- **WHEN** a migrated change holds technical deltas
- **THEN** the account names each, with what in the source establishes that the rule binds later work and where it applies

#### Scenario: Design that was complete in the source and stays open [SCN-1DCH3SRS5MBK]
- **WHEN** the technical design of a pending change was complete in the source, and `design.md` of the migrated change has an open question
- **THEN** the account says what is missing and why it is required now, such as the record of what was examined in the existing implementation, which Technical delta with the choices settled [SCN-PEPCHF20JKTV] requires of a change with a technical delta

### Requirement: Statements of a source are sorted [REQ-J8NE8690FRK4]
The skill SHALL examine every statement of a source that states requirements among other content, such as agent instructions, an architecture document, a guide or a decision record, and SHALL transfer as a requirement only what is one, into the collection of its kind.

#### Scenario: Technical requirement [SCN-PWKXKDAJKX2G]
- **WHEN** a statement is binding and says how the product is technically realized or which technical property must be preserved, as Technical intent [SCN-PE0CZM42T2MA] and What makes a statement a requirement [REQ-SWSTTPT2FRJC] say
- **THEN** it is transferred to a specification in `specs/technical/`

#### Scenario: Product requirement [SCN-XB5GPPCHDM24]
- **WHEN** a statement is binding and says what the product provides, does, guarantees or requires of its surroundings, such as a runtime of a minimum version
- **THEN** it is transferred to a specification in `specs/product/`

#### Scenario: Statement that is no requirement [SCN-QB64QDCRF1DD]
- **WHEN** a statement is a rule on how people or agents work on the project, a description or an explanation
- **THEN** it stays where it is, as Rule about conduct [SCN-C7D7PNXD1YSW] and Description of how the system works [SCN-W4YSZKJMR39W] say, and no requirement is written from it

#### Scenario: Record that no longer holds [SCN-20SCMKQZ014W]
- **WHEN** a decision record was superseded or withdrawn
- **THEN** it is not transferred: what holds now is transferred, and not the history

#### Scenario: Scope the source establishes [SCN-X1Q4FG2EWX77]
- **WHEN** the source establishes what a rule applies to, by its words or by its context, such as a heading for one directory or an instructions file that holds for a part of the project
- **THEN** the requirement states that scope itself, as Scope and place [SCN-KK2CG9XVEF7J] requires, and no wider one: a scope is not widened to make a statement fit

#### Scenario: Statement that cannot be sorted [SCN-D8C7TN1RX9DT]
- **WHEN** it is not established whether a statement binds or describes, whether it still holds, which kind of intent it is, or, materially, what it applies to
- **THEN** the user is asked, and the statement stays untransferred and its passage unchanged while that is unclear
- **AND** an answer that would make binding now what the team had not established is a new decision for a regular change, and nothing is transferred from it

#### Scenario: Sources that state different rules [SCN-BV1BJF6PP8QR]
- **WHEN** two sources in scope state rules that cannot both hold
- **THEN** neither is transferred until the user has said which one the team works by

### Requirement: A transfer leaves no second definition [REQ-P0HGPQD3PCV3]
For every technical requirement that it transfers from such a source or finds already stated by a living requirement, and for every product requirement of the same source likewise, the skill SHALL settle with the user what becomes of each passage in the sources in scope that states it, and SHALL write no such requirement into `specs/` before that is settled.

#### Scenario: What can become of a passage [SCN-MYH9SKSJBNRV]
- **WHEN** the transfer of a requirement is prepared
- **THEN** one of three is prepared for its passage: it is removed, it is replaced by a reference to the requirement, or it is kept as a record that no longer defines the rule

#### Scenario: Passage that is kept [SCN-CQ2EZW9H6V79]
- **WHEN** a passage is kept and its file can be edited
- **THEN** it gets a note that names the requirement which defines the rule now

#### Scenario: Source that cannot be edited [SCN-V4T7GDEYDDER]
- **WHEN** the source cannot be edited, such as records the project keeps read-only
- **THEN** its passages are kept as they are, without a note, and the account names the source

#### Scenario: Approved together [SCN-N0E7XKF63GXG]
- **WHEN** the transfer is prepared
- **THEN** the user is shown, before anything is written, for each rule the requirement as it will stand, the specification it goes to and what becomes of its passage, and nothing is written without their approval of what was shown
- **AND** a requirement whose passage the user has not settled is not written into `specs/`, and the activity is not concluded without their decision about it, as Item left unmigrated [SCN-5XT507V6P74Z] says
- **AND** where the Purpose of an existing specification changes with it, as Purpose that the added requirements outgrow [SCN-4HTXW06CK3BR] says, that Purpose as it will stand is part of what is shown
- **AND** this approval belongs to these transfers: where a migration transfers no requirement from such a source, nothing is approved beyond what was approved before

#### Scenario: Source edited last [SCN-0V82VFC9M5C9]
- **WHEN** the transfer was approved
- **THEN** the requirements are written into `specs/` first, as Staged and written by the script [SCN-EBJKPQ7EJEG6] says, and a passage is changed only when its requirement stands in `specs/` as approved
- **AND** where the work stops in between, the session log of the migration holds which passages are outstanding

#### Scenario: Source that changed after the approval [SCN-R1EX21X7YYRK]
- **WHEN** a passage, or context that gives it its meaning or its scope, such as the heading above it, no longer reads as it did when it was shown
- **THEN** the approvals that this affects are assessed again before they are carried out: on the earlier approval neither is the requirement written nor the passage changed
- **AND** the user is told what changed and what it affects, and decides again where the approval no longer covers what stands

#### Scenario: Rule that a living requirement already states [SCN-P3Z0XVA1VDEY]
- **WHEN** a living requirement demonstrably states the same as a rule of a source in scope, and the source still states the rule
- **THEN** nothing is written into `specs/` for it, and its passage is settled like that of a transferred rule, with the same approval

#### Scenario: Passage that is settled already [SCN-PV8KRGJR138E]
- **WHEN** a passage already is a reference to the requirement that defines the rule, carries the note that names it, or stands in a source that cannot be edited
- **THEN** it is settled, and a later migration does not put the same decision to the user again

#### Scenario: Pointer in the agent instructions [SCN-7B0VY6E68NBY]
- **WHEN** technical requirements are transferred out of the project's agent instructions
- **THEN** the agent instructions keep a pointer to `specs/technical/` for orientation, and not the rules

### Requirement: Lasting technical intent of a pending change [REQ-0J801JNX64ZC]
The skill SHALL convert a change to lasting technical intent that a pending change of the source holds into technical deltas of the migrated change, SHALL keep the decisions that concern only that change in its `design.md`, and SHALL neither infer that a decision lasts or where it applies nor write pending intent into `specs/`.

#### Scenario: Rule the pending change establishes, changes or removes [SCN-0WZ9AR024R79]
- **WHEN** the source establishes that a pending change adds a technical rule that binds later work, or changes or removes one the team works by, and where that rule applies
- **THEN** it is converted into technical deltas of the migrated change, with that scope and no wider one
- **AND** a delta that changes or removes a rule starts from the requirement as it stands with the declared prerequisites of the migrated change carried out, also where one of them introduces it
- **AND** it stands in no living specification before the migrated change is closed

#### Scenario: Decision for the change alone [SCN-VYRW7DX8XNQ2]
- **WHEN** the source does not establish that a technical decision of a pending change holds beyond that change, or where it applies
- **THEN** it stays a decision in `design.md` of the migrated change, and no delta is written from it
- **AND** that the source says nothing about permanence is alone no reason to ask: an ordinary implementation decision is not put to the user

#### Scenario: Permanence or scope that is materially ambiguous [SCN-XKVH7EBYX34C]
- **WHEN** the source leaves it materially ambiguous whether a technical decision of a pending change was meant to bind later work, or where it applies
- **THEN** the user is asked what the team had established, and what they say was established is converted
- **AND** what would be decided only now is no conversion: the decision stays in `design.md` of the migrated change, with the question under its `Open Questions`

#### Scenario: Rule that the change builds on and that is not there [SCN-56THGA6RJN8Z]
- **WHEN** a pending change changes or removes a technical rule that neither a living specification nor a declared prerequisite of the migrated change holds, because what states it was not migrated
- **THEN** the change is left unmigrated or migrated with the gap as an open question, and never shown as ready, as Baseline [SCN-GEK8JM95Z10X] says
