# Specifications [SPEC-7KE8DAHD7Z6P]

## MODIFIED Purpose [DELTA-2B9R8JMRAKKQ]
**Target:** SPEC-7KE8DAHD7Z6P

**Before:** What a specification in Hive is, how the collection in `specs/` is organized and grows, how its elements are identified and refer to each other, what a change to them has to state, and what a rationale is for. It holds for every activity that writes specifications; the specification of a single skill states only what is distinct to it.

**After:**
What a specification in Hive is, which two kinds of intent the specifications state and what makes a statement a requirement, how the two collections in `specs/` are organized and grow, how their elements are identified and refer to each other, what a change to them has to state, and what a rationale is for. It holds for every activity that writes specifications; the specification of a single skill states only what is distinct to it.

## ADDED Requirements

### Requirement: Two kinds of intent [DELTA-PS8QTW0FY2NY]
**Creates:** REQ-DKZRSGSMY5SA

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

### Requirement: What makes a statement a requirement [DELTA-ADX7M9QB4EM2]
**Creates:** REQ-SWSTTPT2FRJC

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

### Requirement: Two collections [DELTA-G2Y32H4TXGTZ]
**Creates:** REQ-KS3DKGFKJ9MG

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

### Requirement: Scope of a requirement [DELTA-FDRZXJEV8BCY]
**Creates:** REQ-VSVHH38HVH9C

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

### Requirement: Intent and implementation [DELTA-2NYDZP1VR0H0]
**Creates:** REQ-95RHT8WCPV5W

An activity SHALL take the living specifications of both kinds as the authoritative statement of established intent, and the implementation as the actual state, which may depart from it.

#### Scenario: Implementation that departs [SCN-CXZMXX13R8PP]
- **WHEN** the software does not meet a living requirement
- **THEN** the requirement stands: the discrepancy does not invalidate it, and no specification is adjusted to what the software does without a decision to change the requirement

#### Scenario: What a living specification does not say [SCN-QR0RMXXVR9P8]
- **WHEN** a requirement stands in `specs/`
- **THEN** that says that it is established intent, and does not say that the software meets it

## MODIFIED Requirements

### Requirement: Cohesive unit of product intent [DELTA-VWYKFTYQ6JF8]
**Target:** REQ-3M3XNB62EESP

**Before:** An activity that writes specifications SHALL make each one a cohesive unit of product intent: organized around one meaningful subject and containing the requirements that define it.

**After:**
An activity that writes specifications SHALL make each one a cohesive unit of intent of one kind: organized around one meaningful subject and containing the requirements that define it.

#### ADDED Scenario: Technical subject [DELTA-VRFXVS73W777]
**Creates:** SCN-P4SYHJFXA0Z3

- **WHEN** technical intent is specified
- **THEN** its specification can concern any cohesive technical subject, such as a concern that holds across the software, a single component of the system, or the technical realization of an area of the product
- **AND** these are examples, and no set of subjects is prescribed

### Requirement: Place of new behavior [DELTA-PZ9FYDYEXB8N]
**Target:** REQ-98SY483H9JNW

**Before:** An activity that writes specifications SHALL place new behavior by what it belongs to: in the existing specification whose subject covers it, or in a new one where no existing subject does.

**After:**
An activity that writes specifications SHALL place a new requirement in the collection of its kind, and there by what it belongs to: in the existing specification whose subject covers it, or in a new one where no existing subject does.

#### MODIFIED Scenario: Subject that exists [DELTA-NE1KN6WXGE40]
**Target:** SCN-4WTWVPEYF3FF

**Before:**
> - **WHEN** a living specification covers the subject of the new behavior
> - **THEN** the behavior is added to that specification

**After:**
- **WHEN** a living specification of the requirement's kind covers its subject
- **THEN** the requirement is added to that specification

#### MODIFIED Scenario: Subject of its own [DELTA-G5XQ21RP2GVF]
**Target:** SCN-T4TKH25266FB

**Before:**
> - **WHEN** no living specification covers the subject
> - **THEN** a new specification is created for it

**After:**
- **WHEN** no living specification of the requirement's kind covers its subject
- **THEN** a new specification is created for it in the collection of that kind

### Requirement: Organization that grows [DELTA-1VWPXP4S7407]
**Target:** REQ-AHZZ8F6FNVJG

**Before:** The activities SHALL let the collection grow from single files without any setup, and SHALL neither move, split nor merge existing specifications to make room.

**After:**
The activities SHALL let each of the two collections grow from single files without any setup, and SHALL neither move, split nor merge existing specifications to make room.

#### MODIFIED Scenario: Directory [DELTA-M229GRM464HX]
**Target:** SCN-J2APBEE9D96B

**Before:**
> - **WHEN** specifications belong together and grouping them makes them easier to find
> - **THEN** a new specification can be placed in a directory for them, at any depth, and the directory has no definition file

**After:**
- **WHEN** specifications of one kind belong together and grouping them makes them easier to find
- **THEN** a new specification can be placed in a directory for them inside its collection, at any depth, and the directory has no definition file and no meaning of its own

#### MODIFIED Scenario: Specification that has become one of several [DELTA-QFKXWA99H9DP]
**Target:** SCN-1RCVV238C60H

**Before:**
> - **GIVEN** the specification `specs/orders.md`
> - **WHEN** fulfillment is specified and is a subject of its own
> - **THEN** `specs/orders/fulfillment.md` can be created beside `specs/orders.md`
> - **AND** `specs/orders.md` stays where it is, with its content

**After:**
- **GIVEN** the specification `specs/product/orders.md`
- **WHEN** fulfillment is specified and is a subject of its own
- **THEN** `specs/product/orders/fulfillment.md` can be created beside `specs/product/orders.md`
- **AND** `specs/product/orders.md` stays where it is, with its content

#### MODIFIED Scenario: Structure of the implementation [DELTA-YP7VQWQ2TPKR]
**Target:** SCN-F1Z03YG00C9S

**Before:**
> - **WHEN** the modules, services or folders of the software are divided differently from the product's subjects
> - **THEN** the specifications follow the subjects

**After:**
- **WHEN** the modules, services or folders of the software are divided differently from the product's subjects
- **THEN** the product specifications follow the subjects
- **AND** a technical specification can follow an architectural boundary where that is its cohesive subject, such as a component of the system
- **AND** it does not mirror the codebase for its own sake, and does not become a description of how a module works

### Requirement: One authoritative definition of a rule [DELTA-2N6N56HRT175]
**Target:** REQ-7VFAX02NVS7C

**Before:** An activity that writes specifications SHALL define a product rule once, and SHALL refer to that definition where other behavior rests on it.

**After:**
An activity that writes specifications SHALL define a rule once, in a specification of its kind, and SHALL refer to that definition where other requirements rest on it.

### Requirement: References by identity [DELTA-XWCJAZ21G37A]
**Target:** REQ-D2R45Z1QF0CH

**Before:** An activity that writes specifications SHALL refer to another specification, requirement or scenario by its ID, and SHALL make clear in the sentence around it whether the reference binds.

**After:**
An activity that writes specifications SHALL refer to another specification, requirement or scenario by its ID, SHALL make clear in the sentence around it whether the reference binds, and SHALL let a reference across the two kinds lead only from a technical specification to a product specification.

#### ADDED Scenario: Reference from technical to product [DELTA-7AJTJQDWTR45]
**Creates:** SCN-SZGSR5BF0NC5

- **WHEN** a technical requirement incorporates a product requirement, or names it as what it serves
- **THEN** it refers to it by its ID, binding or informative as its sentence says

#### ADDED Scenario: Reference from product to technical [DELTA-JRGQJEXDC6YJ]
**Creates:** SCN-HT7YEHDNMSX6

- **WHEN** a product specification would refer to an element of a technical specification, binding or informative
- **THEN** the reference is not written
- **AND** where a product requirement cannot say what the product provides without that rule, the rule is product intent and is defined as such

#### MODIFIED Scenario: Reason of a removal [DELTA-97YNAHXCHDW6]
**Target:** SCN-S45SA86RCQMQ

**Before:**
> - **WHEN** the reason of a removal names another element by its ID
> - **THEN** it can name what the change removes, what the change builds on and what replaces it, and a replacement that only another pending change introduces makes the change depend on that one

**After:**
- **WHEN** the reason of a removal names another element by its ID
- **THEN** it can name what the change removes, what the change builds on and what replaces it, and a replacement that only another pending change introduces makes the change depend on that one
- **AND** it can name an element of either kind: the direction of references across the kinds restricts every other reference, and not the reason of a removal

## RENAMED Requirements

### Requirement: Cohesive unit of product intent [DELTA-F55T2BBJAJ8H]
**Target:** REQ-3M3XNB62EESP

**Before:** Cohesive unit of product intent

**After:** Cohesive unit of intent

### Requirement: Place of new behavior [DELTA-VPDNR83XXAQN]
**Target:** REQ-98SY483H9JNW

**Before:** Place of new behavior

**After:** Place of a new requirement
