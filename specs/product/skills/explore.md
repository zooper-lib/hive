# Discovery (explore) [SPEC-698RWHPZWHK3]

## Purpose
What Hive's `explore` skill reliably achieves for one idea beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: an idea understood well enough that the user can decide what happens to it, kept in `ideas/<name>/idea.md` so that it stands without the conversation.

## Requirements

### Requirement: Where an exploration starts [REQ-7YWEQSK2PKET]
The skill SHALL start from a new thought or from an idea in `ideas/`, and SHALL find out first whether the project already covers it.

#### Scenario: Thought that is already covered [SCN-1ZH3C5DAMAV3]
- **WHEN** an idea or a pending change already covers the thought
- **THEN** the user is told what exists and what it defines, and nothing is created

#### Scenario: Something that was taken up [SCN-7M1FQJ36WHYH]
- **WHEN** the user names something in `changes/`
- **THEN** the user is told that its questions belong to Hive's `specify` skill, and it is not explored as an idea

#### Scenario: Thought that is dismissed [SCN-RYRJK9RZAW82]
- **WHEN** a thought is dismissed after a short discussion
- **THEN** no folder is created for it

#### Scenario: What the project knows [SCN-9EMPCG8YTE8G]
- **WHEN** an idea is weighed
- **THEN** the living specifications, the pending changes and the project's knowledge that bear on it were looked at first, and the user hears early when the idea contradicts existing behavior

### Requirement: The discussion follows what the idea needs [REQ-E19TNSTG0C7N]
The skill SHALL follow the conversation between widening, researching, refining, challenging and checking feasibility, without the user choosing a technique.

#### Scenario: What the user knows comes first [SCN-GYP8BTJWCAYE]
- **WHEN** nobody knows yet what the problem is or why it occurs
- **THEN** the user is asked openly about it, and no set of causes or solutions is offered to choose from before that

#### Scenario: Approaches that differ in kind [SCN-GDMWHK08VS8G]
- **WHEN** approaches are looked for
- **THEN** they start from the problem and differ in what they change, for whom or at which moment, and doing much less or nothing in software is considered

#### Scenario: Idea that is attractive and untested [SCN-MG6KBJMZX3QX]
- **WHEN** the user favors an approach
- **THEN** it is taken seriously and examined: who has the problem and how often, what would make the approach fail, and what stands in its way are said, with the reason

#### Scenario: Claim that carries the idea [SCN-259CKCG0C8ZJ]
- **WHEN** a number, a claim or an assumption carries the idea and nobody knows whether it holds
- **THEN** it is looked up where that is possible, and otherwise recorded as what it is: the user's estimate, an assumption, or an open question

#### Scenario: Feasibility [SCN-TA6S4EB415Y8]
- **WHEN** it is unclear whether the idea can be built at all, or at what cost
- **THEN** that is looked into as far as the decision about the idea needs, and no technical decision is made

### Requirement: The idea is kept as it develops [REQ-QQRGAVR02J5S]
The skill SHALL keep `idea.md` current, so that the idea stands without the conversation at any point.

#### Scenario: Folder [SCN-AG79W2BYWPS1]
- **WHEN** there is something worth keeping
- **THEN** `ideas/<name>/idea.md` exists with `What and why` and `Open Questions`

#### Scenario: Decisions, findings and questions [SCN-6EHDC0EZA75Q]
- **WHEN** something is decided, found or left undecided
- **THEN** it is written into `idea.md` when it arises, and `What and why` says what the idea is now

#### Scenario: Reserved headings [SCN-SJ59J07EGG85]
- **WHEN** `idea.md` gets a further section, for example for research
- **THEN** it does not use `Scope`, `Exclusions`, `Depends on`, `Findings`, `Verification` or `Open Questions` for anything but what these sections are for

#### Scenario: Requirements that emerge [SCN-AWNBXETVW1AS]
- **WHEN** behavior is decided during the exploration
- **THEN** it is recorded in `idea.md` for product definition to start from, and no specification is written

#### Scenario: Questions stay open [SCN-S4B5XSS5C38Z]
- **WHEN** a question only matters once the idea is taken up
- **THEN** it stays under `Open Questions`, and `None` is never written there by this activity

### Requirement: The user decides what happens to the idea [REQ-S80Z664BGJ4V]
The skill SHALL end when the user has enough to decide whether the idea is pursued, parked or discarded, and SHALL carry out that decision without taking the idea up itself.

#### Scenario: Enough to decide [SCN-JP5P5A4PAWRH]
- **WHEN** the idea is understood well enough for that decision
- **THEN** the user is told what the idea is now, what speaks for and against it and what is uncertain, and the exploration does not go on for its own sake

#### Scenario: Pursued [SCN-CPV4M4M33H95]
- **WHEN** the user decides to pursue the idea
- **THEN** the folder stays in `ideas/`, and Hive's `specify` skill, which takes it up, is recommended

#### Scenario: Parked [SCN-1ZTXXNFWSHK6]
- **WHEN** the user decides to park the idea
- **THEN** the folder stays in `ideas/` as it is

#### Scenario: Discarded [SCN-G787EASY0NES]
- **WHEN** the user says explicitly that the idea is discarded
- **THEN** its folder is deleted
