# Specifications [SPEC-7KE8DAHD7Z6P]

## Purpose
What a specification in Hive is and what its title and its Purpose have to say, which two kinds of intent the specifications state and what makes a statement a requirement, how the two collections in `specs/` are organized and grow, how their elements are identified and refer to each other, what a change to them has to state, and what a scenario and a rationale are for. It holds for every activity that writes specifications. What it says of intent and implementation, and of a requirement whose scope is materially unclear for the work at hand, holds for every activity. The specification of a single skill states only what is distinct to it.

## Requirements

### Requirement: Cohesive unit of intent [REQ-3M3XNB62EESP]
An activity that writes specifications SHALL make each one a cohesive unit of intent of one kind: organized around one meaningful subject and containing the requirements that define it.

#### Scenario: Subject that is not a capability [SCN-WABGWJ793NX5]
- **WHEN** the behavior to be specified concerns a business concept, a process, a lifecycle, a shared rule, or a cross-cutting or quality requirement such as accessibility or data retention
- **THEN** it can have a specification of that subject, and it is not put under a capability merely to have a place

#### Scenario: Quality the software has to have [SCN-Z1F2MC87HY77]
- **WHEN** a quality is required that the people using the software or the business rely on
- **THEN** it can be a requirement, and how it is achieved is not part of it

#### Scenario: Size [SCN-5CA6MJPCVS45]
- **WHEN** a specification is large or small, or holds many or few requirements
- **THEN** that alone is no reason to divide behavior differently: cohesion, a common purpose, clear responsibility and being found decide

#### Scenario: Technical subject [SCN-P4SYHJFXA0Z3]
- **WHEN** technical intent is specified
- **THEN** its specification can concern any cohesive technical subject, such as a concern that holds across the software, a single component of the system, or the technical realization of an area of the product
- **AND** these are examples, and no set of subjects is prescribed

### Requirement: Place of a new requirement [REQ-98SY483H9JNW]
An activity that writes specifications SHALL place a new requirement in the collection of its kind, and there by what it belongs to: in the existing specification whose subject covers it, or in a new one where no existing subject does.

#### Scenario: Subject that exists [SCN-4WTWVPEYF3FF]
- **WHEN** a living specification of the requirement's kind covers its subject
- **THEN** the requirement is added to that specification

#### Scenario: Subject of its own [SCN-T4TKH25266FB]
- **WHEN** no living specification of the requirement's kind covers its subject
- **THEN** a new specification is created for it in the collection of that kind

#### Scenario: Placement the user should know [SCN-EA6HVF97Q217]
- **WHEN** a placement means something to the user, such as a new specification or a place they would not expect
- **THEN** it is mentioned where it comes up, without a fixed announcement and without asking for approval

#### Scenario: Significant ambiguity [SCN-MYZGEAVZAPJA]
- **WHEN** several places are justified and the choice makes a material difference to how the behavior is understood or found
- **THEN** it is discussed with the user

### Requirement: Organization that grows [REQ-AHZZ8F6FNVJG]
The activities SHALL let each of the two collections grow from single files without any setup, and SHALL neither move, split nor merge existing specifications to make room.

#### Scenario: New project [SCN-7W0FD2WASRPY]
- **WHEN** the first specification of a project is written
- **THEN** the user is not asked to decide on an organization, and no configuration for it is created

#### Scenario: Directory [SCN-J2APBEE9D96B]
- **WHEN** specifications of one kind belong together and grouping them makes them easier to find
- **THEN** a new specification can be placed in a directory for them inside its collection, at any depth, and the directory has no definition file and no meaning of its own

#### Scenario: Specification that has become one of several [SCN-1RCVV238C60H]
- **GIVEN** the specification `specs/product/orders.md`
- **WHEN** fulfillment is specified and is a subject of its own
- **THEN** `specs/product/orders/fulfillment.md` can be created beside `specs/product/orders.md`
- **AND** `specs/product/orders.md` stays where it is, with its content

#### Scenario: Structure of the implementation [SCN-F1Z03YG00C9S]
- **WHEN** the modules, services or folders of the software are divided differently from the product's subjects
- **THEN** the product specifications follow the subjects
- **AND** a technical specification can follow an architectural boundary where that is its cohesive subject, such as a component of the system
- **AND** it does not mirror the codebase for its own sake, and does not become a description of how a module works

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
- **WHEN** a project's convention would change what the specification format or the integrity of the specifications requires, such as a normative statement with SHALL or MUST for every requirement
- **THEN** the format and the integrity requirements hold, and the convention applies only to organization

### Requirement: One authoritative definition of a rule [REQ-7VFAX02NVS7C]
An activity that writes specifications SHALL define a rule once, in a specification of its kind, and SHALL refer to that definition where other requirements rest on it.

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
- **THEN** it can be written as `**Rationale:** <reason>` after the statement and before the scenarios, where the requirement has any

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
An activity that writes specifications SHALL refer to another specification, requirement or scenario by its ID, SHALL make clear in the sentence around it whether the reference binds, and SHALL let a reference across the two kinds lead only from a technical specification to a product specification.

#### Scenario: Binding reference [SCN-R25T163C6D19]
- **WHEN** a requirement or a scenario incorporates a rule that is defined elsewhere
- **THEN** its sentence says how the rule applies and names the definition as `[REQ-…]`, with the title before it where that helps the reader

#### Scenario: Informative reference [SCN-5NCNYRM0RGRP]
- **WHEN** another element is only worth knowing about
- **THEN** it can stand in a list under `**References:**` or as a single reference in the sentences of the rationale, and nothing in it becomes part of the requirement

#### Scenario: Place of the list [SCN-QJTDESKF074R]
- **WHEN** a requirement has a `**References:**` list
- **THEN** the order is the statement, the list, the rationale where there is one, and then the scenarios where there are any
- **AND** a scenario and the Purpose have no such list, and can hold single references in their sentences
- **AND** a list found in another place is reported to the user and is not moved on the way

#### Scenario: ID inside a starting point [SCN-FR4H79EGGM3P]
- **WHEN** the `Before` of an operation holds the ID of another element
- **THEN** it shows what the operation started from and is not a reference: nothing depends on it, and it does not have to lead anywhere

#### Scenario: Reason of a removal [SCN-S45SA86RCQMQ]
- **WHEN** the reason of a removal names another element by its ID
- **THEN** it can name what the change removes, what the change builds on and what replaces it, and a replacement that only another pending change introduces makes the change depend on that one
- **AND** it can name an element of either kind: the direction of references across the kinds restricts every other reference, and not the reason of a removal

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

#### Scenario: Reference from technical to product [SCN-SZGSR5BF0NC5]
- **WHEN** a technical requirement incorporates a product requirement, or names it as what it serves
- **THEN** it refers to it by its ID, binding or informative as its sentence says

#### Scenario: Reference from product to technical [SCN-HT7YEHDNMSX6]
- **WHEN** a product specification would refer to an element of a technical specification, binding or informative
- **THEN** the reference is not written
- **AND** where a product requirement cannot say what the product provides without that rule, the rule is product intent and is defined as such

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

### Requirement: Two kinds of intent [REQ-DKZRSGSMY5SA]
An activity that writes specifications SHALL classify every requirement by what it defines, as product intent or as technical intent, and SHALL NOT classify it by who imposed it or who may change it.

#### Scenario: Product intent [SCN-V81FMXBAK0G0]
- **WHEN** a requirement says what the product provides, does, guarantees or requires of its surroundings
- **THEN** it is product intent

#### Scenario: Technical intent [SCN-PE0CZM42T2MA]
- **WHEN** a requirement says how the product is technically realized, or which technical property must be preserved
- **THEN** it is technical intent

#### Scenario: Guarantee and how it is met [SCN-73QJNYT86QRN]
- **WHEN** a guarantee, such as that customer data are stored only in the EU, is met by a technical arrangement, such as production running in one named region
- **THEN** the guarantee is a product requirement and the arrangement a technical requirement, each in a specification of its kind

#### Scenario: Technology that somebody outside requires [SCN-C8ZJCTDEYGXH]
- **WHEN** a customer, a contract or a regulation requires that the software is built with a named framework or uses a named algorithm
- **THEN** that is a technical requirement, as it would be had the project chosen it
- **AND** nothing marks a requirement as imposed or as chosen

#### Scenario: Technology that is the product's interface [SCN-2CES3751NKSG]
- **WHEN** a technology is what the recipient is handed or works against, such as a container image for a customer's operators, a plugin for a coding agent, compatibility with a named database that the product promises, or the published interface of a library
- **THEN** that is product intent
- **AND** how the team ships on its own infrastructure is technical intent

#### Scenario: What the product requires of its surroundings [SCN-2X6BHEWAJDRY]
- **WHEN** the software needs something of where it runs that its users have to provide, such as a runtime of a minimum version
- **THEN** that is product intent
- **AND** that the software uses no library beyond that runtime is technical intent

#### Scenario: Kind that is not evident [SCN-K5TEH2P765W7]
- **WHEN** it is not evident which kind a requirement is
- **THEN** it helps to ask whether it can be stated without saying how the software is made, which a product requirement can: this is guidance and no criterion
- **AND** where both kinds stay justified and the choice makes a material difference, it is discussed with the user as Significant ambiguity [SCN-MYZGEAVZAPJA] says

#### Scenario: Several things that are specified [SCN-DSNFYQCAQE72]
- **WHEN** a project specifies more than one product or capability, tooling that only the project itself uses included
- **THEN** a requirement is classified with regard to the one it specifies: what that one provides, does, guarantees or requires of its surroundings is product intent, and how that one is technically realized, or which technical property of it must be preserved, is technical intent
- **AND** nothing marks which of them a specification belongs to: its subject and its Purpose say it

#### Scenario: What is specified in its own right [SCN-AKNZ7K6X5G6J]
- **WHEN** it is asked whether something has product intent of its own, such as tooling a project builds or verifies its product with
- **THEN** that is the project's decision, and it follows neither from the wording of a requirement, nor from the code, nor from whether the project's users receive the thing
- **AND** it helps to ask whether the project has an independent interest in defining and preserving what the capability provides, beyond its role as a means of realizing another product: this is guidance and no criterion
- **AND** where that is not evident and the choice makes a material difference, it is discussed with the user as Significant ambiguity [SCN-MYZGEAVZAPJA] says

#### Scenario: Capability that also realizes another product [SCN-9QND882KYZME]
- **WHEN** a capability that is specified in its own right is also part of how another product is technically realized
- **THEN** it has its own product intent all the same
- **AND** a requirement that the other product is realized with it is technical intent of that other product

#### Scenario: Means that is not specified in its own right [SCN-4CFPG9C1S67X]
- **WHEN** something serves to build, verify or deliver a product, such as a deployment pipeline, and the project does not specify it in its own right
- **THEN** a requirement on it is technical intent of the product it serves, and only where the project established it as a lasting technical requirement, as What makes a statement a requirement [REQ-SWSTTPT2FRJC] says
- **AND** everything else about it is a detail of the implementation, and no requirement is written for it

### Requirement: What makes a statement a requirement [REQ-SWSTTPT2FRJC]
An activity that writes specifications SHALL write a statement as a requirement, of either kind, only when the software can fail to meet it and the project decided that it holds beyond the change that introduced it.

#### Scenario: What the software can fail to meet [SCN-HVJJQGA5T6VH]
- **WHEN** it is asked whether the software can fail to meet a statement
- **THEN** it can where closing a change could find the statement unmet, by a check or by reading
- **AND** the software is everything of it that matters for the statement: the code, the tests, the infrastructure, the deployment and the build configuration

#### Scenario: Rule about conduct [SCN-C7D7PNXD1YSW]
- **WHEN** a statement is an ordinary rule on how people or agents work on the project, such as when to run the checks, when to commit and when to ask
- **THEN** it is no requirement, and it belongs in the project's agent instructions

#### Scenario: Capability that instructions carry out [SCN-F16907GAXY7G]
- **WHEN** a project specifies a capability in its own right, as What is specified in its own right [SCN-AKNZ7K6X5G6J] says, and instructions are its implementation, such as a skill, a guide or a standard
- **THEN** a requirement can define what the capability has to achieve, whether a person or an agent carries it out
- **AND** the distinction from a rule about conduct depends on what is being specified, and neither on whether the one who carries it out is a person or an agent nor on whether a check can decide it automatically

#### Scenario: Description of how the system works [SCN-W4YSZKJMR39W]
- **WHEN** a statement describes how the system currently works and binds nothing
- **THEN** it is no requirement, and it belongs in the project's documentation

#### Scenario: Preference [SCN-RHTNJBDWYFME]
- **WHEN** a statement expresses a preference that the software cannot fail to meet
- **THEN** it is no requirement in either kind

#### Scenario: Something the code happens to do [SCN-N5GDBZT5V9C9]
- **WHEN** the code is so, and nobody decided that it stays so
- **THEN** no requirement is written from that alone, as Evidence is not authority [SCN-6X1VT8Z9ED8N] says

### Requirement: Two collections [REQ-KS3DKGFKJ9MG]
The living specifications SHALL stand in two collections, `specs/product/` for product intent and `specs/technical/` for technical intent. Every specification SHALL belong to exactly one of them, and its path alone SHALL say which. A change SHALL hold its deltas in the same two directories under its own `specs/`.

#### Scenario: Kind read from the path [SCN-NDJ63FDDMPSQ]
- **WHEN** a specification stands below `specs/product/` or `specs/technical/`
- **THEN** that first part of its path says its kind, and nothing else does: not its title, not its ID and not a marker in the file
- **AND** a directory named `product` or `technical` further down the path is an ordinary directory

#### Scenario: Collection that is not needed yet [SCN-02P801VBZP4D]
- **WHEN** a project has no specification of one kind
- **THEN** the directory of that kind need not exist, and it is created with the first specification of that kind

#### Scenario: Specification outside both collections [SCN-JZHX2V8ND8EN]
- **WHEN** a specification stands directly under `specs/`, or in another directory there
- **THEN** it has no kind: the user is told, and the activity does not move it on the way

#### Scenario: Delta and its specification [SCN-VS1VX7NZ2M3K]
- **WHEN** a delta is written for an existing specification
- **THEN** it stands in the collection of that specification: the ID says which specification it is, and the path says the kind
- **AND** where the two disagree, because the specification was moved to the other collection or stands outside both, the user is told and settles it: the delta does not take another kind on the way, and no ID is changed

#### Scenario: The only directories with a meaning [SCN-CYZPN9BNB97X]
- **WHEN** specifications are organized
- **THEN** what this specification says of organization, of growing and of conventions holds within each collection, and the two directories are the only ones that have a meaning of their own

#### Scenario: Convention about the two directories [SCN-MTKJCQP90XGC]
- **WHEN** a project's convention would rename or drop one of the two directories, or put a further one beside them
- **THEN** the format holds, as Convention that contradicts the format [SCN-3F3697MV2457] says, and the convention applies within each collection

### Requirement: Scope of a requirement [REQ-VSVHH38HVH9C]
An activity that writes specifications SHALL make the scope of every requirement sufficiently clear: what the requirement applies to, and where that ends.

#### Scenario: Scope narrower than the subject [SCN-FBQFR5P2V90Y]
- **WHEN** a requirement holds for a part of the software, such as SQLite for the storage of offline notes and not for all local persistence
- **THEN** the requirement says so

#### Scenario: Scope and place [SCN-KK2CG9XVEF7J]
- **WHEN** the scope of a requirement is read
- **THEN** it is read from what the requirement says, and does not follow from where its file lies
- **AND** no metadata for it is required, such as a pattern of file paths

#### Scenario: Requirement that exists already [SCN-H4CW5B33WVBN]
- **WHEN** a requirement was written earlier
- **THEN** this holds for it as well, and the existing requirements are not gone through for it

#### Scenario: Material ambiguity met during work [SCN-8Y5D2J5NXMAP]
- **WHEN** work comes across a requirement whose scope is materially unclear for that work
- **THEN** the ambiguity is addressed and not passed over: the user is told, and it is settled as an open point about that requirement and is not read one way silently

### Requirement: Intent and implementation [REQ-95RHT8WCPV5W]
An activity SHALL take the living specifications of both kinds as the authoritative statement of established intent, and the implementation as the actual state, which may depart from it.

#### Scenario: Implementation that departs [SCN-CXZMXX13R8PP]
- **WHEN** the software does not meet a living requirement
- **THEN** the requirement stands: the discrepancy does not invalidate it, and no specification is adjusted to what the software does without a decision to change the requirement

#### Scenario: What a living specification does not say [SCN-QR0RMXXVR9P8]
- **WHEN** a requirement stands in `specs/`
- **THEN** that says that it is established intent, and does not say that the software meets it

### Requirement: Scenarios of a requirement [REQ-QVXMRWYFWKF3]
An activity that writes specifications SHALL examine every requirement it writes or changes, of either kind, for the situations the requirement tells apart, SHALL write a scenario wherever one meaningfully captures an established case, condition, boundary or exception, and SHALL NOT invent anything so that a requirement has a scenario.

#### Scenario: Requirement that tells situations apart [SCN-KT2T9BEZSGDV]
- **WHEN** a requirement tells situations apart, such as who may do something and who may not, a state, a limit or an exception, and what holds in them is established
- **THEN** its scenarios capture them

#### Scenario: Requirement that tells no situations apart [SCN-PAE54MAPBXH2]
- **WHEN** a requirement holds without a condition across its scope, such as that customer data are stored only in the EU
- **THEN** it is written without a scenario and is complete so
- **AND** the user is not asked for a scenario merely to fill one in

#### Scenario: Scenario that would only repeat [SCN-3JC8AJC8MWKC]
- **WHEN** a scenario would only say the statement again for one instance
- **THEN** it is not written

#### Scenario: Scenario that would say more than the statement [SCN-0Q2V7XJNMAD6]
- **WHEN** a scenario would settle something the statement leaves open, such as where the rule ends
- **THEN** it is a decision and no illustration: where that is already agreed it is written, and otherwise it is an open question for the user
- **AND** no requirement, exception or constraint is introduced through a scenario silently

#### Scenario: Relevant situation that is not established [SCN-T61G1BZGTH12]
- **WHEN** the examination identifies a situation that may be relevant to a requirement, and what holds in it is not established
- **THEN** it is investigated, and a material uncertainty that remains is resolved during the activity, in the way the activity resolves what is undecided
- **AND** identifying the situation establishes no behavior for it, and that no scenario names it is by itself no gap in the specification

#### Scenario: Rule that the statement states [SCN-RJVPK5D5PC4X]
- **WHEN** the statement of a requirement states a rule explicitly
- **THEN** the rule is established, whether or not a scenario shows it
- **AND** a wording that could merely be read to include a rule establishes none, as Rule agreed in the idea and missing from the delta [SCN-EGH19874TMZS] says

#### Scenario: What a missing scenario does not say [SCN-FW7JCG2SDJCS]
- **WHEN** a requirement has no scenario
- **THEN** that does not say that it binds less or is exempt from verification: it is planned, built and verified against its statement, as The plan covers the change [REQ-AKT6D9HQQ0YC] requires for every requirement

#### Scenario: Requirements without a scenario in the report [SCN-APH14EAFD5ZV]
- **WHEN** an activity reports its result, and a requirement it wrote or changed has no scenario
- **THEN** the report names each such requirement and says why it tells no situations apart, concisely, with the requirements to which the same reasoning applies named together
- **AND** it is recorded nowhere else: the change keeps no list of them, and the format has no element for it
- **AND** the report does not take the place of the examination: every requirement was examined, and material uncertainties were resolved, before it

#### Scenario: Scenario that exists already [SCN-8TDF9G4QJVBJ]
- **WHEN** a requirement was written earlier
- **THEN** its scenarios stay: the existing requirements are not gone through for scenarios that only repeat, and none is removed on the way
- **AND** a scenario is removed only by a change that names it and gives the reason

#### Scenario: Behavior established from evidence [SCN-EPE6R347QNN8]
- **WHEN** existing behavior is written down from the code, the tests and the documentation
- **THEN** a scenario is written for a case the evidence establishes, and none to fill a requirement

#### Scenario: Specification converted from another format [SCN-ZZ6JD1KSHBRW]
- **WHEN** the source of a migration states a requirement without cases
- **THEN** it is converted without a scenario, and none is derived merely so that it has one
- **AND** where a rule of the source tells situations apart, a scenario derived from it says no more than the source, as Derived scenario [SCN-8JS2VW68DDQM] says

### Requirement: Title and Purpose of a specification [REQ-FCWG8AYVRQRG]
An activity that writes specifications SHALL give each specification, of either kind, a title and a Purpose that say what it covers and which work it bears on, so that a reader can tell from them whether work is concerned, and SHALL keep the Purpose accurate whenever it adds or modifies a requirement.

#### Scenario: Scope, not the requirements [SCN-8HKG45FR4AQY]
- **WHEN** a Purpose is written
- **THEN** it communicates the scope of the specification and does not duplicate its requirements

#### Scenario: Goal alone [SCN-1DNC26CQSA4Q]
- **WHEN** a Purpose would state only a goal, such as "Keep business modules independently maintainable"
- **THEN** it is not enough: a reader cannot tell from it whether a new screen is concerned, and the Purpose says what the specification covers

#### Scenario: Specification that holds beyond its subject [SCN-2A8AQV5JPGDY]
- **WHEN** requirements of a specification bind work beyond its subject, such as every activity or every screen
- **THEN** its Purpose says how far it reaches, and where only a part of the specification reaches that far, which part

#### Scenario: Requirement the Purpose does not cover [SCN-S7T13SQ9YAPX]
- **WHEN** a requirement is added, or an existing one is modified, so that it reaches further than the Purpose says
- **THEN** the Purpose is changed in the same change, or the requirement is placed where it belongs, as Place of a new requirement [REQ-98SY483H9JNW] says

#### Scenario: Purpose that exists already [SCN-08VTR9QA96S8]
- **WHEN** a Purpose was written earlier
- **THEN** this holds for it as well, and the existing Purposes are not gone through for it
