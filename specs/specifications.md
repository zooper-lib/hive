# Specifications [SPEC-7KE8DAHD7Z6P]

## Purpose
What a specification in Hive is, how the collection in `specs/` is organized and grows, and what a rationale is for. It holds for every activity that writes specifications; the specification of a single skill states only what is distinct to it.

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
- **THEN** the requirement says in plain words how the rule applies and names its definition by title and path, without repeating the rule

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
- **WHEN** the statement of a requirement is modified and its rationale still applies
- **THEN** the rationale is in the resulting requirement as well

#### Scenario: Rationale that no longer applies [SCN-DDQHMB7P4Z4V]
- **WHEN** a modification takes away what the rationale says
- **THEN** it is replaced by the established new reason or left out, and the user is told
