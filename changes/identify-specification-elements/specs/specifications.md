# Specifications [SPEC-7KE8DAHD7Z6P]

## MODIFIED Purpose [DELTA-RSA86XSVR06A]
**Target:** SPEC-7KE8DAHD7Z6P

**Before:** What a specification in Hive is, how the collection in `specs/` is organized and grows, and what a rationale is for. It holds for every activity that writes specifications; the specification of a single skill states only what is distinct to it.

**After:**
What a specification in Hive is, how the collection in `specs/` is organized and grows, how its elements are identified and refer to each other, what a change to them has to state, and what a rationale is for. It holds for every activity that writes specifications; the specification of a single skill states only what is distinct to it.

## ADDED Requirements

### Requirement: Permanent identity [DELTA-0ARAXXBDGG5G]
**Creates:** REQ-QD05E3ZDK2WD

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

### Requirement: References by identity [DELTA-GC1GEKH34S00]
**Creates:** REQ-D2R45Z1QF0CH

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

### Requirement: A change states what it starts from [DELTA-CJSDZ9DCQWAT]
**Creates:** REQ-RM7RM3E4WB3M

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

### Requirement: Dependency of a single operation [DELTA-6EWZXYAG4BPS]
**Creates:** REQ-GD5GNPNT9S36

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

## MODIFIED Requirements

### Requirement: One authoritative definition of a rule [REQ-7VFAX02NVS7C]

#### MODIFIED Scenario: Rule that is already defined [DELTA-59PM385WDP2C]
**Target:** SCN-J6HMFN8Q7SFF

**Before:**
> - **WHEN** new behavior rests on a rule a living specification defines
> - **THEN** the requirement says in plain words how the rule applies and names its definition by title and path, without repeating the rule

**After:**
- **WHEN** new behavior rests on a rule a living specification defines
- **THEN** the requirement says in plain words how the rule applies and refers to its definition by ID, without repeating the rule

### Requirement: Changing a requirement that has a rationale [REQ-078TYC1K3G4Y]

#### MODIFIED Scenario: Rationale that still applies [DELTA-3MR1YN3HJE6E]
**Target:** SCN-8R4Z4P4JHFD8

**Before:**
> - **WHEN** the statement of a requirement is modified and its rationale still applies
> - **THEN** the rationale is in the resulting requirement as well

**After:**
- **WHEN** the statement of a requirement is modified and nothing is said about its rationale
- **THEN** the rationale stays as it is

#### MODIFIED Scenario: Rationale that no longer applies [DELTA-XWEHPQH9DCTX]
**Target:** SCN-DDQHMB7P4Z4V

**Before:**
> - **WHEN** a modification takes away what the rationale says
> - **THEN** it is replaced by the established new reason or left out, and the user is told

**After:**
- **WHEN** a statement is modified
- **THEN** the activity checks whether the rationale still fits the new statement, and where it does not, the user is told and it is replaced by the established new reason or removed
