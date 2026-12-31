# Specifications [SPEC-7KE8DAHD7Z6P]

## MODIFIED Purpose [DELTA-GP8QKMWGZF1X]
**Target:** SPEC-7KE8DAHD7Z6P

**Before:** What a specification in Hive is, which two kinds of intent the specifications state and what makes a statement a requirement, how the two collections in `specs/` are organized and grow, how their elements are identified and refer to each other, what a change to them has to state, and what a rationale is for. It holds for every activity that writes specifications; the specification of a single skill states only what is distinct to it.

**After:**
What a specification in Hive is, which two kinds of intent the specifications state and what makes a statement a requirement, how the two collections in `specs/` are organized and grow, how their elements are identified and refer to each other, what a change to them has to state, and what a scenario and a rationale are for. It holds for every activity that writes specifications; the specification of a single skill states only what is distinct to it.

## ADDED Requirements

### Requirement: Scenarios of a requirement [DELTA-HCTQP0SMFYS2]
**Creates:** REQ-QVXMRWYFWKF3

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

## MODIFIED Requirements

### Requirement: Organizational conventions [REQ-PJ93D5MY7ST9]

#### MODIFIED Scenario: Convention that contradicts the format [DELTA-AVZ3DWQ9E6X5]
**Target:** SCN-3F3697MV2457

**Before:**
> - **WHEN** a project's convention would change what the specification format or the integrity of the specifications requires, such as a scenario for every requirement
> - **THEN** the format and the integrity requirements hold, and the convention applies only to organization

**After:**
- **WHEN** a project's convention would change what the specification format or the integrity of the specifications requires, such as a normative statement with SHALL or MUST for every requirement
- **THEN** the format and the integrity requirements hold, and the convention applies only to organization

### Requirement: Rationale of a requirement [REQ-E034WZATFPMQ]

#### MODIFIED Scenario: Established reason [DELTA-43BE29BZXFWD]
**Target:** SCN-CCFEXQB6ASTJ

**Before:**
> - **WHEN** the user or the project's knowledge states why a requirement exists, and that helps later changes to keep its intent
> - **THEN** it can be written as `**Rationale:** <reason>` after the statement and before the first scenario

**After:**
- **WHEN** the user or the project's knowledge states why a requirement exists, and that helps later changes to keep its intent
- **THEN** it can be written as `**Rationale:** <reason>` after the statement and before the scenarios, where the requirement has any

### Requirement: References by identity [REQ-D2R45Z1QF0CH]

#### MODIFIED Scenario: Place of the list [DELTA-Y02HSYRM126Q]
**Target:** SCN-QJTDESKF074R

**Before:**
> - **WHEN** a requirement has a `**References:**` list
> - **THEN** the order is the statement, the list, the rationale where there is one, and then the scenarios
> - **AND** a scenario and the Purpose have no such list, and can hold single references in their sentences
> - **AND** a list found in another place is reported to the user and is not moved on the way

**After:**
- **WHEN** a requirement has a `**References:**` list
- **THEN** the order is the statement, the list, the rationale where there is one, and then the scenarios where there are any
- **AND** a scenario and the Purpose have no such list, and can hold single references in their sentences
- **AND** a list found in another place is reported to the user and is not moved on the way
