# Migrating specifications (migrate) [SPEC-FDWWGR1WB7EA]

## MODIFIED Purpose [DELTA-MKGXNX7VSV5M]
**Target:** SPEC-FDWWGR1WB7EA

**Before:** What Hive's `migrate` skill reliably achieves beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: specifications a team already works by, and their pending changes with their actual progress, represented in Hive with the same meaning, and nothing converted that would need a new decision.

**After:**
What Hive's `migrate` skill reliably achieves beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: specifications a team already works by, the binding technical requirements written down in documents it works by, such as agent instructions, an architecture document or a decision record in force, and pending changes with their actual progress, represented in Hive with the same meaning, each requirement in the collection of its kind, and nothing converted that would need a new decision. It also covers what becomes of the passage of a source once the requirement it stated was transferred.

## ADDED Requirements

### Requirement: Statements of a source are sorted [DELTA-M74SS6KHER5Q]
**Creates:** REQ-J8NE8690FRK4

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

### Requirement: A transfer leaves no second definition [DELTA-QJEAXXC3YYM6]
**Creates:** REQ-P0HGPQD3PCV3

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

### Requirement: Lasting technical intent of a pending change [DELTA-9YN52ZGGNBXM]
**Creates:** REQ-0J801JNX64ZC
**Depends on:** DELTA-KJC8R67730YC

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

## MODIFIED Requirements

### Requirement: Only an authoritative source is migrated [REQ-DQE2QC6M00G7]

#### ADDED Scenario: Document that states technical rules [DELTA-399K69K23JDC]
**Creates:** SCN-0YHCS3AP3BEM

- **WHEN** a document the team works by states binding technical rules, such as the project's agent instructions, an architecture document, a guide or a decision record in force
- **THEN** it is a source of the migration, in a project that adopts Hive and in one that already uses it

#### ADDED Scenario: Technical property that is only evidenced [DELTA-VZ2FQFF3232A]
**Creates:** SCN-S3PNTZGVF4N8

- **WHEN** only the code, the configuration, a check or a document nobody works by shows a technical property
- **THEN** no requirement is transferred from it, as Evidence is not authority [SCN-6X1VT8Z9ED8N] says

### Requirement: Only verified conversions enter the specifications [REQ-QTWBZXFJ3933]

#### MODIFIED Scenario: Existing Hive specification or change [DELTA-JTZ8TMGX20AY]
**Target:** SCN-R4ZNXJZ7SSFX

**Before:**
> - **WHEN** Hive already holds a specification or change for what is migrated
> - **THEN** it is reported as already represented where it demonstrably means the same, and as a collision otherwise, and it is never overwritten or merged

**After:**
- **WHEN** Hive already holds a specification or a change for a whole source specification or a pending change that is migrated
- **THEN** it is reported as already represented where it demonstrably means the same, and as a collision otherwise, and it is never overwritten or merged

#### MODIFIED Scenario: Staged and written by the script [DELTA-YET3WDCHSGTH]
**Target:** SCN-EBJKPQ7EJEG6

**Before:**
> - **WHEN** the specifications of a migration unit, those that are converted, verified and written together, are converted
> - **THEN** each is written as a draft of a new specification into the temporary directory of the migration, `changes/.<name>.hive-migrate/`, the script assigns the IDs there, a reference between two of them is written once the ID it names exists, what is staged is compared with the source, and the script writes the unit into `specs/`
> - **AND** the skill writes and deletes no file in `specs/` itself
> - **AND** the directory is no pending change: it gets no product definition, plan or closing, and nothing a team already works by becomes a proposal

**After:**
- **WHEN** the specifications of a migration unit, those that are converted, verified and written together, are converted
- **THEN** each is written into the temporary directory of the migration, `changes/.<name>.hive-migrate/`, as a draft of a new specification or, where requirements are added to an existing one, as a delta that adds them, the script assigns the IDs there, a reference between two of them is written once the ID it names exists, what is staged is compared with the source, and the script writes the unit into `specs/`
- **AND** the skill writes and deletes no file in `specs/` itself
- **AND** the directory is no pending change: it gets no product definition, plan or closing, and nothing a team already works by becomes a proposal

#### ADDED Scenario: Independent requirement whose subject is already specified [DELTA-W88TSE3JJA6E]
**Creates:** SCN-4CHT0KWN6HA7

- **WHEN** a requirement of either kind is migrated by itself, such as a rule sorted out of a document, and a living specification of its kind already covers its subject, as Place of a new requirement [REQ-98SY483H9JNW] says
- **THEN** it is added to that specification where that changes nothing that stands there: every requirement, every scenario and every ID of the specification stays as it is
- **AND** this holds whatever the order in which the sources are migrated
- **AND** it is no merging: a whole source specification that meets an existing one is still settled as Existing Hive specification or change [SCN-R4ZNXJZ7SSFX] says

#### ADDED Scenario: Purpose that the added requirements outgrow [DELTA-PZSFPPXBAW8J]
**Creates:** SCN-4HTXW06CK3BR

- **WHEN** a requirement that is added to an existing specification reaches further than its Purpose says
- **THEN** the Purpose is changed solely to cover what was added, as Title and Purpose of a specification [REQ-FCWG8AYVRQRG] requires, and what it said before keeps its meaning
- **AND** nothing else of the specification is reworded, moved, split or merged
- **AND** the user sees the change: the Purpose as it will stand with the approval of the transfer where there is one, and otherwise the Purpose as it stood and as it stands in the account

#### ADDED Scenario: Requirement that a living one already states [DELTA-MJTW28FVVXWF]
**Creates:** SCN-2KRXTSS2B56C

- **WHEN** a living requirement demonstrably states the same as a rule that is migrated
- **THEN** the rule is reported as already represented and is not added again, as One authoritative definition of a rule [REQ-7VFAX02NVS7C] requires

#### ADDED Scenario: Requirement that needs standing text to change [DELTA-6W5ZB159SHZG]
**Creates:** SCN-EBRWH3701BB4

- **WHEN** a requirement could be added only by changing or removing a requirement or a scenario that stands
- **THEN** it is not added: where both cannot hold, it is a collision that the user decides, and otherwise it is reported as unmigrated, with a regular change as the way to settle it

#### ADDED Scenario: Unit that adds to an existing specification [DELTA-1FZ46GQN3D81]
**Creates:** SCN-EEBG17ES44T4

- **WHEN** a staged unit holds a delta that adds to an existing specification
- **THEN** everything this requirement says of a specification of a unit holds for what that delta adds: it stands where the specification holds what the delta adds exactly as staged, it is missing where the specification holds none of it, and it differs otherwise, as Delta that adds to an existing specification [SCN-FX54HHB0WWEP] says
- **AND** finishing writes what is missing, withdrawing removes what was added and puts the Purpose back, and both leave everything else in the specification as it is

### Requirement: A conversion keeps the meaning [DELTA-DK9SA7QC7DHC]
**Target:** REQ-1VAJ95PSSN9F

**Before:** The skill SHALL restructure and reformulate without introducing, removing or reinterpreting behavior.

**After:**
The skill SHALL restructure and reformulate without introducing, removing or reinterpreting behavior or technical intent.

#### MODIFIED Scenario: Ambiguity [DELTA-RCMWC8BV121E]
**Target:** SCN-F1PSE354FEXE

**Before:**
> - **WHEN** a statement cannot be converted without deciding something about behavior
> - **THEN** the user is asked, the specification concerned stays unmigrated while it is unclear, and an answer that would change established behavior goes to Hive's `specify` skill

**After:**
- **WHEN** a statement cannot be converted without deciding something about the behavior or the technical intent it states
- **THEN** the user is asked, and what is concerned stays unmigrated while it is unclear: the specification, or the requirement where it is migrated by itself
- **AND** an answer that would change established behavior goes to Hive's `specify` skill, and one that would change established technical intent is a new decision for a regular change

#### ADDED Scenario: Software that does not meet a transferred requirement [DELTA-5RE1BG5F3WV5]
**Creates:** SCN-32VARE0C1K4T

- **WHEN** the migration comes across software that does not meet a requirement it transfers
- **THEN** the requirement is transferred as the source states it: it was binding before, and the transfer changes only where it is defined
- **AND** the departure is a defect that is named in the account with Hive's `fix` skill, as Departure that has nothing to do with the work [SCN-J758XYD1TDW4] says, and it does not hold up the migration
- **AND** the software is not examined for such departures

### Requirement: The account of the migration [REQ-4W3QE5SZ3CSN]

#### ADDED Scenario: Why a source counts [DELTA-5CTWSPGECCFA]
**Creates:** SCN-E0S84HR5XEZJ

- **WHEN** the account names a source that was migrated, or one that was left out for lack of authority
- **THEN** it says what makes the source count as what the team works by, or why it does not, and for a decision record what shows that it is in force

#### ADDED Scenario: Statements that were not transferred [DELTA-V8K9KT00AX48]
**Creates:** SCN-VY05RGCYTPH0

- **WHEN** statements of a source were sorted as no requirement
- **THEN** the account says by group what stays and why, such as rules of conduct, description and superseded records, and names a recommendation one by one, as Recommendation [SCN-KZ306XW5ZRTZ] says
- **AND** grouping concerns the account only: every statement was examined

#### ADDED Scenario: Technical deltas of a migrated change [DELTA-5F3FNY44JTGE]
**Creates:** SCN-PGD6K8XPED71

- **WHEN** a migrated change holds technical deltas
- **THEN** the account names each, with what in the source establishes that the rule binds later work and where it applies

#### ADDED Scenario: Design that was complete in the source and stays open [DELTA-7JAVC5SD56H6]
**Creates:** SCN-1DCH3SRS5MBK
**Depends on:** DELTA-G7HATSRVRFWY

- **WHEN** the technical design of a pending change was complete in the source, and `design.md` of the migrated change has an open question
- **THEN** the account says what is missing and why it is required now, such as the record of what was examined in the existing implementation, which Technical delta with the choices settled [SCN-PEPCHF20JKTV] requires of a change with a technical delta
