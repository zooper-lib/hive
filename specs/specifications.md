# Specifications [SPEC-7KE8DAHD7Z6P]

## Purpose
What a specification in Hive is, how the collection in `specs/` is organized and grows, how its elements are identified and refer to each other, what a change to them has to state, and what a rationale is for. It holds for every activity that writes specifications; the specification of a single skill states only what is distinct to it.

## Requirements

### Requirement: Cohesive unit of product intent [REQ-3M3XNB62EESP]
An activity that writes specifications SHALL make each one a cohesive unit of product intent: organized around one meaningful subject and containing the requirements that define it.

#### Scenario: Subject that is not a capability [SCN-WABGWJ793NX5]
- **WHEN** the behavior to be specified concerns a business concept, a process, a lifecycle, a shared rule, or a cross-cutting or quality requirement such as accessibility or data retention
- **THEN** it can have a specification of that subject, and it is not put under a capability merely to have a place

#### Scenario: Quality the software has to have [SCN-Z1F2MC87HY77]
- **WHEN** a quality is required that the people using the software or the business rely on
- **THEN** it can be a requirement, and how it is achieved is not part of it

#### Scenario: Size [SCN-5CA6MJPCVS45]
- **WHEN** a specification is large or small, or holds many or few requirements
- **THEN** that alone is no reason to divide behavior differently: cohesion, a common purpose, clear responsibility and being found decide

### Requirement: Place of new behavior [REQ-98SY483H9JNW]
An activity that writes specifications SHALL place new behavior by what it belongs to: in the existing specification whose subject covers it, or in a new one where no existing subject does.

#### Scenario: Subject that exists [SCN-4WTWVPEYF3FF]
- **WHEN** a living specification covers the subject of the new behavior
- **THEN** the behavior is added to that specification

#### Scenario: Subject of its own [SCN-T4TKH25266FB]
- **WHEN** no living specification covers the subject
- **THEN** a new specification is created for it

#### Scenario: Placement the user should know [SCN-EA6HVF97Q217]
- **WHEN** a placement means something to the user, such as a new specification or a place they would not expect
- **THEN** it is mentioned where it comes up, without a fixed announcement and without asking for approval

#### Scenario: Significant ambiguity [SCN-MYZGEAVZAPJA]
- **WHEN** several places are justified and the choice makes a material difference to how the behavior is understood or found
- **THEN** it is discussed with the user

### Requirement: Organization that grows [REQ-AHZZ8F6FNVJG]
The activities SHALL let the collection grow from single files without any setup, and SHALL neither move, split nor merge existing specifications to make room.

#### Scenario: New project [SCN-7W0FD2WASRPY]
- **WHEN** the first specification of a project is written
- **THEN** the user is not asked to decide on an organization, and no configuration for it is created

#### Scenario: Directory [SCN-J2APBEE9D96B]
- **WHEN** specifications belong together and grouping them makes them easier to find
- **THEN** a new specification can be placed in a directory for them, at any depth, and the directory has no definition file

#### Scenario: Specification that has become one of several [SCN-1RCVV238C60H]
- **GIVEN** the specification `specs/orders.md`
- **WHEN** fulfillment is specified and is a subject of its own
- **THEN** `specs/orders/fulfillment.md` can be created beside `specs/orders.md`
- **AND** `specs/orders.md` stays where it is, with its content

#### Scenario: Structure of the implementation [SCN-F1Z03YG00C9S]
- **WHEN** the modules, services or folders of the software are divided differently from the product's subjects
- **THEN** the specifications follow the subjects

### Requirement: Organizational conventions [REQ-PJ93D5MY7ST9]
The activities SHALL follow Hive's default conventions for names and titles, unless the project explicitly states its own, and SHALL respect an existing structure that is coherent.

#### Scenario: Names of files and directories [SCN-GHS4427222RC]
- **WHEN** a specification or a directory is created
- **THEN** its name is lowercase kebab-case and does not repeat what its path already says: `orders/lifecycle.md`, not `orders/order-lifecycle.md`

#### Scenario: Titles [SCN-K18PKXQH9PW4]
- **WHEN** a specification, a requirement or a scenario is written
- **THEN** the specification has a meaningful title in natural language, the requirement a short descriptive one, and the title of the scenario names the concrete situation

#### Scenario: Language [SCN-WQWPNB9XNPEJ]
- **WHEN** a project already has specifications
- **THEN** new ones are written in the same language

#### Scenario: Convention of the project [SCN-YEWG3RHJ8A5Z]
- **WHEN** the project's agent instructions, or a document they refer to, state a convention for organizing specifications
- **THEN** it applies in place of the default it overrides

#### Scenario: Coherent structure without a stated convention [SCN-ADEKDZ4JWPJE]
- **WHEN** the project states no convention and its existing specifications follow a coherent structure
- **THEN** new specifications fit into that structure

#### Scenario: Inconsistent structure [SCN-GRPCY1D4A5ER]
- **WHEN** the project states no convention and its existing specifications follow no coherent structure
- **THEN** the inconsistency is not taken for a convention, new specifications follow Hive's defaults, and the existing ones stay as they are

#### Scenario: Convention that contradicts the format [SCN-3F3697MV2457]
- **WHEN** a project's convention would change what the specification format or the integrity of the specifications requires, such as a scenario for every requirement
- **THEN** the format and the integrity requirements hold, and the convention applies only to organization

### Requirement: One authoritative definition of a rule [REQ-7VFAX02NVS7C]
An activity that writes specifications SHALL define a product rule once, and SHALL refer to that definition where other behavior rests on it.

#### Scenario: Rule that is already defined [SCN-J6HMFN8Q7SFF]
- **WHEN** new behavior rests on a rule a living specification defines
- **THEN** the requirement says in plain words how the rule applies and refers to its definition by ID, without repeating the rule

#### Scenario: New rule that several subjects share [SCN-7SRW9FC9Y89N]
- **WHEN** a new rule applies to several subjects
- **THEN** it is defined in the specification whose subject it is, and the others refer to it

#### Scenario: Duplicate that already exists [SCN-B4P5CH316QVD]
- **WHEN** an existing rule is found defined in more than one place
- **THEN** it can be reported to the user, and the existing definitions are not cleaned up on the way

### Requirement: Rationale of a requirement [REQ-E034WZATFPMQ]
An activity that writes specifications SHALL give a requirement a rationale only where an established reason has lasting value for whoever changes the requirement later, and SHALL treat a rationale as explanation, never as a requirement.

#### Scenario: Established reason [SCN-CCFEXQB6ASTJ]
- **WHEN** the user or the project's knowledge states why a requirement exists, and that helps later changes to keep its intent
- **THEN** it can be written as `**Rationale:** <reason>` after the statement and before the first scenario

#### Scenario: No established reason [SCN-DB57RDNFE85N]
- **WHEN** no reason is established, or it would only repeat the requirement
- **THEN** the requirement has no rationale, and the user is not asked for one merely to fill it in

#### Scenario: Something binding in a reason [SCN-ZGNEMPZ45EE5]
- **WHEN** a stated reason implies something the software has to do beyond the requirement
- **THEN** it is not left in the rationale: where it is already agreed behavior it is written as a requirement, and otherwise it is an open question for the user, and no requirement is introduced silently

#### Scenario: Reason for a change [SCN-WNJKM8BSM0X7]
- **WHEN** a reason explains why something is changed or removed now, and not why the behavior exists
- **THEN** it stays with the change and does not become a rationale

#### Scenario: Behavior established from code [SCN-SP2HQX55RYZ0]
- **WHEN** existing behavior is written down from what the implementation does
- **THEN** no rationale is inferred from the implementation

#### Scenario: Specification converted from another format [SCN-8V0K98H2SMFM]
- **WHEN** the source of a migration establishes the reason for a requirement
- **THEN** the reason is preserved as its rationale

### Requirement: Changing a requirement that has a rationale [REQ-078TYC1K3G4Y]
An activity that writes specifications SHALL make it visible when a change conflicts with the rationale of a requirement, and SHALL not let a rationale disappear silently.

#### Scenario: Change that conflicts with the rationale [SCN-78FCMN661MNY]
- **WHEN** a proposed change to a requirement goes against its rationale
- **THEN** the user is told, and where the intent is not resolved it is discussed before the change is written

#### Scenario: Conflict the user has decided [SCN-XW7E7Z88NZ5B]
- **WHEN** the user decides on the change with the conflict in view
- **THEN** the rationale does not stand in its way

#### Scenario: Rationale that still applies [SCN-8R4Z4P4JHFD8]
- **WHEN** the statement of a requirement is modified and nothing is said about its rationale
- **THEN** the rationale stays as it is

#### Scenario: Rationale that no longer applies [SCN-DDQHMB7P4Z4V]
- **WHEN** a statement is modified
- **THEN** the activity checks whether the rationale still fits the new statement, and where it does not, the user is told and it is replaced by the established new reason or removed

### Requirement: Permanent identity [REQ-QD05E3ZDK2WD]
Every specification, requirement and scenario, and every operation of a delta, SHALL have an ID of its own that is assigned by Hive's script when the element is first written down and never changes.

#### Scenario: New element [SCN-2HK1Z00HCHSB]
- **WHEN** a specification, a requirement or a scenario is first written down, also in a delta of a change that is not built
- **THEN** it gets its permanent ID then, and keeps it when the change is consolidated

#### Scenario: Form [SCN-02FQMET9Q4R8]
- **WHEN** an ID is assigned
- **THEN** it consists of `SPEC-`, `REQ-`, `SCN-` or `DELTA-` and 12 random characters in uppercase Crockford Base32, and says nothing about the name, the place or the state of the element

#### Scenario: Element that is renamed, moved or reworded [SCN-NHCKTC9HAQCQ]
- **WHEN** the name, the place or the content of an element changes
- **THEN** its ID stays the same

#### Scenario: Element that is replaced by a different one [SCN-17CVW97K6T3E]
- **WHEN** a change gives up a requirement or a scenario and introduces a different one in its place
- **THEN** the old one is removed and the new one added with an ID of its own

#### Scenario: Who assigns [SCN-E8P0T5JEBJP1]
- **WHEN** an element needs an ID
- **THEN** the activity writes its heading without one and lets the script assign it, and never makes one up

#### Scenario: ID that is damaged [SCN-Y7F3B5N6SHKG]
- **WHEN** an element carries an ID that is malformed or of the wrong kind
- **THEN** the user is told, and the activity neither replaces it nor guesses which ID was meant: the original one may be referred to elsewhere

#### Scenario: Not a statement about the state [SCN-3EPK3CH96TH8]
- **WHEN** an element has an ID
- **THEN** that does not say that it is established, built or verified: what stands in `specs/` is established, and what only a delta introduces is planned

#### Scenario: Script that cannot be run [SCN-YW979KXXJ4XC]
- **WHEN** Hive's script cannot be run
- **THEN** the specifications can be discussed and drafted, the draft has no IDs, and the definition is not complete until the script has assigned them

### Requirement: References by identity [REQ-D2R45Z1QF0CH]
An activity that writes specifications SHALL refer to another specification, requirement or scenario by its ID, and SHALL make clear in the sentence around it whether the reference binds.

#### Scenario: Binding reference [SCN-R25T163C6D19]
- **WHEN** a requirement or a scenario incorporates a rule that is defined elsewhere
- **THEN** its sentence says how the rule applies and names the definition as `[REQ-…]`, with the title before it where that helps the reader

#### Scenario: Informative reference [SCN-5NCNYRM0RGRP]
- **WHEN** another element is only worth knowing about
- **THEN** it can stand in a list under `**References:**` or as a single reference in the sentences of the rationale, and nothing in it becomes part of the requirement

#### Scenario: Place of the list [SCN-QJTDESKF074R]
- **WHEN** a requirement has a `**References:**` list
- **THEN** the order is the statement, the list, the rationale where there is one, and then the scenarios
- **AND** a scenario and the Purpose have no such list, and can hold single references in their sentences
- **AND** a list found in another place is reported to the user and is not moved on the way

#### Scenario: ID inside a starting point [SCN-FR4H79EGGM3P]
- **WHEN** the `Before` of an operation holds the ID of another element
- **THEN** it shows what the operation started from and is not a reference: nothing depends on it, and it does not have to lead anywhere

#### Scenario: Reason of a removal [SCN-S45SA86RCQMQ]
- **WHEN** the reason of a removal names another element by its ID
- **THEN** it can name what the change removes, what the change builds on and what replaces it, and a replacement that only another pending change introduces makes the change depend on that one

#### Scenario: Element that was moved or renamed [SCN-5FAS5SRWCERA]
- **WHEN** an element that others refer to gets another name or place
- **THEN** the references stay valid without being changed

#### Scenario: Element that is removed [SCN-ZT69NVZRSGQW]
- **WHEN** a change removes an element that others refer to
- **THEN** the same change settles what becomes of each of them, and no reference to nothing is left in `specs/`

#### Scenario: Shared rule that changes [SCN-CPH9KYKQM54D]
- **WHEN** a change alters an element that others refer to
- **THEN** those are read for whether they still say what is meant, the user is told of an effect, and the references are not taken for a complete list of what is affected

#### Scenario: Behavior that is only planned [SCN-VDSKMR68JQNM]
- **WHEN** a delta refers to an element that only another pending change introduces
- **THEN** it depends on that change, and no living specification refers to behavior that is only planned

### Requirement: A change states what it starts from [REQ-RM7RM3E4WB3M]
An activity that writes a delta SHALL state for everything the delta changes, renames or removes what the specification holds now, and SHALL settle with the user what is to hold when that has changed since.

#### Scenario: Starting point [SCN-D6750C2WG1KZ]
- **WHEN** a delta alters the title or the Purpose of a specification, a statement, a rationale, the steps or the name of a scenario, or the name of a requirement, or removes an element
- **THEN** it holds the present content as `Before`, filled in by the script from the specification the change builds on as soon as the operation is written, and the intended content as `After`, or the reason for a removal

#### Scenario: Only what is affected [SCN-RR5BW3A5Q7Q0]
- **WHEN** one part of a requirement changes, such as one scenario
- **THEN** the delta holds the present content of that part, and not of the whole requirement or specification

#### Scenario: What falls away [SCN-G164ADQ9XD4J]
- **WHEN** an operation is written
- **THEN** `Before` and `After` are compared, and something that is in the one and not in the other was agreed or is put back

#### Scenario: Starting point that has changed [SCN-CJ5ENE5HY79S]
- **WHEN** the specification no longer holds what `Before` says
- **THEN** the delta is not corrected without the user, also not when both changes seem to hold together: they are told what the delta expected, what holds now and what the delta wants, and settle with the activity what is to hold
- **AND** only then is the delta revised

#### Scenario: Specification or delta in an earlier format [SCN-A1T4V089GF5R]
- **WHEN** the script reports a specification without IDs, or a delta in the earlier format that modifies, renames or removes something
- **THEN** the user is told, and the activity converts neither on the way: it does not rewrite such a delta in the present format, and writes no starting point for it from what the specification holds now
- **AND** only Hive's `upgrade` skill, started explicitly by the user, converts a specification without IDs, and nothing converts such a delta: Hive's `specify` skill defines its change again from what the specifications hold now

#### Scenario: Living specifications that have to be converted first [SCN-EB9T0G4WDTK6]
- **WHEN** any living specification lacks IDs
- **THEN** a change to specifications can be discussed and drafted, and is not completed until the specifications were converted on an explicit request
- **AND** the user is told so at the start, also when the change does not concern the specification that lacks them

#### Scenario: Draft [SCN-D5WY0EVNBS2M]
- **WHEN** a delta is written or extended
- **THEN** it is completed by asking the script for exactly that, and no other step is relied on to complete it

#### Scenario: What it does not show [SCN-N7TAFJP54S4D]
- **WHEN** `Before` matches
- **THEN** that shows that the targeted content is what the delta was written for, and is not taken as proof that nothing was left out by mistake or that no neighboring rule has changed
- **AND** it shows that the two texts as they are now are equal, and not that `Before` is unchanged since it was written: an editor that removes the same spaces at the ends of lines from the specification and from `Before` leaves two equal texts

### Requirement: Dependency of a single operation [REQ-GD5GNPNT9S36]
An activity that writes a delta SHALL name the operation of another change that one of its operations builds on, and SHALL treat the dependency between the two changes as following from it.

#### Scenario: Operation that builds on another one [SCN-GKRFH9RZZ0MZ]
- **WHEN** an operation builds on what an operation of another pending change introduces or alters
- **THEN** it names that operation under `Depends on`, and the change depends on the other change without an entry in `idea.md`

#### Scenario: Dependency that no operation shows [SCN-K4G53B9Q7195]
- **WHEN** a change needs another one for a reason no operation shows, such as a technical preparation
- **THEN** it is declared in `idea.md`

#### Scenario: Same element, no dependency [SCN-YDSRCB55DFP6]
- **WHEN** two changes alter the same element and neither needs the result of the other
- **THEN** no dependency is declared for that reason alone

#### Scenario: Named operation that no longer exists [SCN-4P8SSC2X12NB]
- **WHEN** the operation or the change that is depended on is not among the pending changes
- **THEN** the dependency is not taken for fulfilled: whether the behavior it stands for is established is read from the living specifications, and where they do not show it the user decides
