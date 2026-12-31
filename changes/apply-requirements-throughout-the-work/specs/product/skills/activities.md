# Activities [SPEC-BW6MW5CPB96C]

## MODIFIED Purpose [DELTA-G9NTRT44VSWD]
**Target:** SPEC-BW6MW5CPB96C

**Before:** What every Hive skill in the new shape reliably does, whatever its activity: who decides, how the lead and the other personas work, how questions are put, how what the user is told is organized so that they can understand and use it, where the state of the work is, how work moves between activities, how completion and correctness are established, what its statements of fact rest on, and what the instructions may cost. The specification of a single skill states only what is distinct to it.

**After:**
What every Hive skill in the new shape reliably does, whatever its activity: who decides, how the lead and the other personas work, how questions are put, how what the user is told is organized so that they can understand and use it, where the state of the work is, how work moves between activities, which living requirements bind the work and how they are found, kept to and shown to be met, how completion and correctness are established, what its statements of fact rest on, and what the instructions may cost. The specification of a single skill states only what is distinct to it.

## ADDED Requirements

### Requirement: Requirements that apply to the work [DELTA-5HW41SWKY2Z9]
**Creates:** REQ-2ASGVPZZM1TV

An activity SHALL establish for itself which living requirements, of either kind, apply to the work it is responsible for, also those the change did not write and those the work affects only indirectly, and SHALL exclude a specification or a requirement only when it is reasonably established that it does not apply.

#### Scenario: Responsibility decides [SCN-TJEKB0WPVQWZ]
- **WHEN** it is asked whether an activity has to establish which requirements apply
- **THEN** what the activity is responsible for decides: wherever its result has to agree with living requirements, or it has to judge whether something agrees with them, it establishes which apply
- **AND** no list of activities says who has to, and whether the work needs a technical design makes no difference

#### Scenario: Mechanical conversion [SCN-EW1CGB5Y91XG]
- **WHEN** the work is a purely mechanical conversion of the format of files, such as the upgrade of a project's Hive files
- **THEN** no general discovery of requirements is made for it

#### Scenario: At the start [SCN-GSRDGQ2QXFS4]
- **WHEN** an activity starts work that living requirements can apply to
- **THEN** it establishes which apply before it decides, plans, builds or judges anything they could govern

#### Scenario: First level [SCN-65MG9JY9DP2V]
- **WHEN** an activity establishes which requirements apply
- **THEN** it starts from the title and the Purpose of every specification of the collections it has to consider, taken from the overview that Hive's script prints, as Overview of the specifications [REQ-CF2E56Q8GF9D] says
- **AND** the overview makes the list complete and assesses nothing: whether a specification is relevant remains for the activity to judge
- **AND** where the script cannot be run, titles and Purposes are read from the files, as Script that cannot be run [SCN-7ENFSHA8DN2Z] says

#### Scenario: Activity that decides product intent [SCN-D5RPPAB4R761]
- **WHEN** an activity explores an idea or defines product behavior
- **THEN** it considers the product collection and can leave the technical collection aside
- **AND** it turns to the technical collection when a product decision depends on feasibility or cost, when the user states a technical constraint, or when a product requirement that is changed or removed is one that technical requirements refer to

#### Scenario: Activity that works within both kinds [SCN-4CTHG6KDV3DC]
- **WHEN** an activity does anything else that requirements apply to, such as a technical design, a plan, an implementation, the correction of a defect, a review or a closing
- **THEN** it considers both collections, as far as requirements of each apply to its work
- **AND** nothing restricts what an activity may read

#### Scenario: Requirement outside the subject of the change [SCN-MZ0TNCHAAJEC]
- **WHEN** the work builds or handles something that a requirement outside the subject of the change governs, such as a screen and accessibility, personal data and data retention, or a view and a rule on who owns state
- **THEN** that requirement applies, whether or not the change names its specification

#### Scenario: Uncertainty that lies in the work [SCN-QDB60A2EQGBY]
- **WHEN** a Purpose is clear and it is uncertain whether the work is concerned, such as whether a change handles personal data
- **THEN** the work and the code are looked at
- **AND** where the work cannot say yet, the specification stays in view and is assessed again when new information emerges

#### Scenario: Uncertainty that lies in the specification [SCN-S16NC646ZEQ5]
- **WHEN** title and Purpose do not settle whether a specification is relevant
- **THEN** the investigation goes into it progressively: the names of its requirements, which the script gives on demand as Names of requirements [SCN-7WM2B6RCHVK4] says, then the statements of those that could apply, and where necessary their scenarios and the rules they incorporate by a binding reference
- **AND** it stops for each requirement as soon as it is reasonably established that the requirement applies or does not apply, and no level is the last one by rule
- **AND** a name excludes a requirement only where it reasonably establishes that

#### Scenario: Uncertainty that remains [SCN-V99QB8Q77MA1]
- **WHEN** it stays materially unclear after that investigation whether a requirement applies to the work
- **THEN** the user is told, as Material ambiguity met during work [SCN-8Y5D2J5NXMAP] says, and the requirement is neither excluded nor read one way silently

#### Scenario: Requirement that applies [SCN-74XDCPA5KM9W]
- **WHEN** a requirement applies
- **THEN** everything needed to apply it correctly is considered: its statement, its scenarios and the rules it incorporates by a binding reference

#### Scenario: State that is read [SCN-T3GTSDSNFG2X]
- **WHEN** a specification is read for a change after it was found
- **THEN** it is read in the state in which it was found: with the deltas of the change and of its declared prerequisites carried out, as What an activity builds on [SCN-5DBM9HG2P6MG] says, also where only a prerequisite alters it, which Specification that the change does not target [SCN-Z2XFFVJK5ZSY] makes available

#### Scenario: Continuation and new information [SCN-0SN8WBVX4NQH]
- **WHEN** an activity is continued, or new information emerges during the work, such as an implementation that reaches into payments
- **THEN** applicability is assessed again as far as what is new can change it, and the whole discovery does not have to be repeated
- **AND** what is found to apply late reopens only what no longer holds, as Only what is invalidated [SCN-B6ZMJSFBW3M7] says

#### Scenario: Purpose that says little [SCN-P0D2V90ZQN67]
- **WHEN** a Purpose is present and says so little that it excludes nothing
- **THEN** the specification is gone into as Uncertainty that lies in the specification [SCN-S16NC646ZEQ5] says, and nothing is repaired on the way
- **AND** it can be mentioned when the activity reports, where it made finding notably harder, and does not have to be

### Requirement: Work within the requirements that apply [DELTA-6TBK19GT7TZD]
**Creates:** REQ-2P20VMBN8240

An activity SHALL keep its work within every living requirement that applies to it, and SHALL NOT depart from one, also not under a delegation and not by stating the departure openly.

#### Scenario: Requirement the work can keep to [SCN-ZQPCC3AFC8MS]
- **WHEN** a requirement applies and the work can keep to it
- **THEN** it does, and the user is not asked about the requirement again, as Established constraint [SCN-CSEXJTJAWHP0] says

#### Scenario: Conforming alternative [SCN-1YEQMG3YYT6J]
- **WHEN** the way that was first intended would depart from a requirement, and an alternative keeps to it without a significant technical decision
- **THEN** the alternative is adopted within the authority of the current activity
- **AND** meeting a constraint does not by itself make a technical design necessary

#### Scenario: Genuine conflict [SCN-3C1KPNDR1BDW]
- **WHEN** the work cannot keep to a requirement that applies, and no such alternative exists
- **THEN** nothing is decided or built against the requirement: the conflict is recorded as an open question, in `idea.md` where it is a product requirement and in `design.md` where it is a technical one, which is created for it if the change has none, and the user is told
- **AND** only the work that depends on it waits, as Open question in an earlier artifact [SCN-5G2JQW7KH1V3] says
- **AND** where the work has no change, the activity's own rule holds: an exploration records it in the idea, and the correction of a defect is handed over as Expected behavior unclear, or the correction changes specified behavior [SCN-NWR2V3FBP488] says

#### Scenario: Conflict that only a changed requirement resolves [SCN-Y175WSAGAR18]
- **WHEN** only a change to a living technical requirement would resolve the conflict
- **THEN** the user is told exactly that, and the question stays open
- **AND** the activity neither changes the requirement nor writes a delta for it

#### Scenario: Change to a requirement that the user has authorized [SCN-CNZ5469PWRD1]
- **WHEN** the user has explicitly authorized changing the requirement
- **THEN** that decision is recorded with the question and kept: what remains open is carrying it through into the specification, and the user is not asked to decide it again
- **AND** for a product requirement, Hive's `specify` skill carries it through, and for a technical one that stays open as Conflict that only a changed requirement resolves [SCN-Y175WSAGAR18] says

#### Scenario: Product requirement and technical requirement that cannot both hold [SCN-XV04PB71CRJP]
- **WHEN** a product requirement and a technical requirement cannot both hold
- **THEN** neither outranks the other: the user decides which one is to change, and the question is recorded for that one as Genuine conflict [SCN-3C1KPNDR1BDW] says

#### Scenario: Existing code that departs [SCN-5ZWF5CXWRJ1M]
- **WHEN** existing code departs from a requirement that applies to new work, such as screens that own state which a rule gives to another part
- **THEN** it is no model for the new work, which keeps to the requirement: that the code is so establishes nothing, as Evidence is not authority [SCN-6X1VT8Z9ED8N] says

#### Scenario: The rest of the software [SCN-3Y4FWDC08WET]
- **WHEN** an activity holds work against the requirements that apply
- **THEN** it holds its own work and what that work affects against them, and does not go through the rest of the software for departures

#### Scenario: Departure that has nothing to do with the work [SCN-J758XYD1TDW4]
- **WHEN** an activity comes across software that departs from a living requirement, of either kind, and the departure has nothing to do with the work at hand
- **THEN** it is a defect, and the requirement stands, as Implementation that departs [SCN-CXZMXX13R8PP] says: the user is told when the activity reports, with what departs, where, and that Hive's `fix` skill fits
- **AND** it is neither corrected nor recorded, and the work at hand does not grow

#### Scenario: Departure the work rests on [SCN-ZFMPE1128VAZ]
- **WHEN** the work at hand rests on such a departure, or the departure affects its assumptions, its evidence or its correctness
- **THEN** it is not incidental: it is recorded where it belongs, as a finding or an open question in the responsible artifact, with what it means for the work

### Requirement: Conformance is shown [DELTA-HP13JPAQ7PR2]
**Creates:** REQ-CD8DH6NNXTER

The verification of work SHALL show that the work conforms to every living requirement that applies to it, also one the change did not write, and SHALL cover all effects of the work, including its indirect effects on components it does not change.

#### Scenario: Requirement the change did not write [SCN-9YGNFQWV3DPS]
- **WHEN** a living requirement applies to the work of a change that did not write it
- **THEN** the verification of the change holds a check that would fail if the work, or what it affects, departed from the requirement
- **AND** for a change that is built without tasks, the evidence under `Verification` covers it, as Change without tasks [SCN-2ZJ76P69YE97] says

#### Scenario: How far the verification reaches [SCN-M1AMC19DJ3A7]
- **WHEN** the scope of a requirement reaches beyond the work
- **THEN** the verification covers everything of the work that lies within the scope, and the effects of the work on components it does not change, and not the rest of the software
- **AND** one case does not show a requirement that holds for everything the work adds: two new screens are both shown to be accessible
- **AND** this holds as well where the work is the first to put something into the scope of the requirement

#### Scenario: Verification by inspection [SCN-6JXZQGEVSZGE]
- **WHEN** no check can be run that would show conformance
- **THEN** an inspection can show it: it is named as one, and it actually establishes the property
- **AND** it does not take the place of an executable check that is required, as Required verification [SCN-BNSJKV82TGBF] says
- **AND** no automated check of the architecture is required for its own sake
