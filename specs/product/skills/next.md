# Guidance (next) [SPEC-XPVMJETGKCDS]

## Purpose
What Hive's `next` skill reliably achieves beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: the user knows where the ideas and changes stand, what blocks what, and which activity can be done next, read from the files and without anything being changed.

## Requirements

### Requirement: Guidance only reads [REQ-EDZBZMPGHZW1]
The skill SHALL change no file, start no activity and keep no state.

#### Scenario: Something looks wrong [SCN-7BQBP8BGQZS8]
- **WHEN** an artifact looks wrong or incomplete
- **THEN** that is reported and not corrected

### Requirement: Where a change stands is derived from its files [REQ-8BNDTCFSJX9R]
The skill SHALL establish for each idea or change what is settled, what is outstanding or blocked, and which activities are available, and SHALL keep confirmed apart from apparent.

#### Scenario: Several things at once [SCN-HV4K7T2GGJKC]
- **WHEN** a change has an open question and work that demonstrably does not depend on it
- **THEN** the question, what it blocks and what stays available are all named

#### Scenario: Ticked and not verified [SCN-TNCKFVBBAP4Q]
- **WHEN** every task is ticked and the evidence was not examined, or does not hold
- **THEN** the change is said to appear ready with what would confirm it, or to need implementation, and is not called ready

#### Scenario: Prerequisite [SCN-TRTAT11408YA]
- **WHEN** a change depends on another
- **THEN** the user is told what waits for what: implementation until the prerequisite is built and verified, consolidation until it is consolidated

#### Scenario: Log [SCN-F9HY8HV1QDXP]
- **WHEN** a session log is found, in a change folder or directly in `changes/`
- **THEN** it is named as an activity that may have to be continued, and a log directly in `changes/` is not presented as a change

#### Scenario: Task with a Reopened line [SCN-X31N91WP68E1]
- **WHEN** a task of a change has a `Reopened:` line, also when its box is ticked and it has an `Evidence:` line as well
- **THEN** the task is named as outstanding, as `Reopened line on a task` [SCN-HK2PX3C0147Q] says, and the change is said to need Hive's `implement` skill
- **AND** the change is not called built, verified or ready to be closed

### Requirement: Agreed behavior is compared before an activity is named [REQ-VGKM6HBVB296]
The skill SHALL compare the behavior a change agrees on with its specifications before it names technical design, planning, implementation or closing as the next activity.

#### Scenario: Behavior missing from the specifications [SCN-845P7EG3PHZY]
- **WHEN** behavior the change agrees on, or a part of it, is missing from the specifications or contradicted by them
- **THEN** the next activity is Hive's `specify` skill, whatever `Open Questions` says, and the change is not called ready for the other activity, also not with a reservation

#### Scenario: Not compared [SCN-D1C9JMY502ZH]
- **WHEN** an overview covers more changes than can be compared with care
- **THEN** the ones recommended are compared, and the others are said not to have been examined

#### Scenario: Design required for technical deltas [SCN-DHWP1DWAFA0M]
- **WHEN** the product definition of a regular change is complete and the change requires technical deltas
- **THEN** before recommending work that depends on them, the skill checks for the required deltas and the record of the examination as Technical delta with the choices settled [SCN-PEPCHF20JKTV] requires, and checks that the design is complete as Design is complete when the change can be built [REQ-XQG8S5Y402RD] requires
- **AND** where design work remains, it names what is missing and recommends Hive's `design` skill without editing the change

### Requirement: The answer fits the question [REQ-9TT8YBKYPPED]
The skill SHALL answer for the scope that was asked, and SHALL recommend a next step only where the files justify one.

#### Scenario: One change [SCN-0HJCR80E3V6T]
- **WHEN** the user asks about one change
- **THEN** the answer is a short handover for that change, with the skill and how to start it

#### Scenario: Request without artifacts [SCN-H5SZJ9C0XTPH]
- **WHEN** the request concerns something that has no artifacts yet
- **THEN** the skill that fits is named, and where more than one fits, what distinguishes them

#### Scenario: No order of the user's [SCN-WYYF4Z5GPHY1]
- **WHEN** several activities are available
- **THEN** they are named without a ranking by business priority and without an order the files do not require
