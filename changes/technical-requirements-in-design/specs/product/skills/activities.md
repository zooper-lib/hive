# Activities [SPEC-BW6MW5CPB96C]

## MODIFIED Requirements

### Requirement: Work within the requirements that apply [REQ-2P20VMBN8240]

#### MODIFIED Scenario: Conflict that only a changed requirement resolves [DELTA-M4Z2GYEZBAYK]
**Target:** SCN-Y175WSAGAR18
**Depends on:** DELTA-6TBK19GT7TZD

**Before:**
> - **WHEN** only a change to a living technical requirement would resolve the conflict
> - **THEN** the user is told exactly that, and the question stays open
> - **AND** the activity neither changes the requirement nor writes a delta for it

**After:**
- **WHEN** only a change to a living technical requirement would resolve the conflict
- **THEN** the user is told exactly that, and the question stays open for Hive's `design` skill until the change is authorized and carried through or the conflict falls away

#### MODIFIED Scenario: Change to a requirement that the user has authorized [DELTA-41KEFQ211TJJ]
**Target:** SCN-CNZ5469PWRD1
**Depends on:** DELTA-6TBK19GT7TZD

**Before:**
> - **WHEN** the user has explicitly authorized changing the requirement
> - **THEN** that decision is recorded with the question and kept: what remains open is carrying it through into the specification, and the user is not asked to decide it again
> - **AND** for a product requirement, Hive's `specify` skill carries it through, and for a technical one that stays open as Conflict that only a changed requirement resolves [SCN-Y175WSAGAR18] says

**After:**
- **WHEN** the user has authorized changing a requirement
- **THEN** that decision is recorded with the question and kept until it is carried through into the specification, without asking the user to decide it again
- **AND** in a regular change Hive's `specify` skill carries it through for a product requirement and Hive's `design` skill for a technical one

#### MODIFIED Scenario: The rest of the software [DELTA-KPV2BX355ASE]
**Target:** SCN-3Y4FWDC08WET
**Depends on:** DELTA-6TBK19GT7TZD

**Before:**
> - **WHEN** an activity holds work against the requirements that apply
> - **THEN** it holds its own work and what that work affects against them, and does not go through the rest of the software for departures

**After:**
- **WHEN** an activity holds work against the requirements that apply
- **THEN** it examines its work and what that work affects, including existing software wherever the change imposes a new or changed obligation, and does not search the rest of the software for departures

#### ADDED Scenario: Existing software conflicts with a proposed obligation [DELTA-RED0VEVJMX99]
**Creates:** SCN-K1HC6B8AGJ9V
**Depends on:** DELTA-6TBK19GT7TZD

- **WHEN** an activity proposes a new or changed obligation of either kind
- **THEN** it examines the existing implementation for discrepancies wherever that new or changed obligation would apply
- **AND** if a discrepancy is found then or later, the user is told what departs and where, and decides whether to address it in this change, introduce the obligation through a separate migration or agree on an explicitly narrower scope first
- **AND** leaving a known discrepancy within the agreed scope for later blocks consolidation as New or changed obligation [SCN-5NZMRNZ5DE02] says
- **AND** intent that existed before and that Hive's `bootstrap` skill establishes is no such proposal: where the software does not satisfy it, Intended behavior established, software differs [SCN-5KVN7REGXM1D] holds

#### ADDED Scenario: Separate migration [DELTA-4A6BWGJB6H4C]
**Creates:** SCN-DCA1R2AA4ARP
**Depends on:** DELTA-6TBK19GT7TZD

- **WHEN** the user chooses a separate migration to introduce the obligation
- **THEN** the current change leaves that obligation out of its deltas and the separate artifact preserves decisions already made, their intended scope, established rationale and known discrepancies
- **AND** where the migration is independent, the user chooses whether to defer it as an idea or start a separate change
- **AND** the current change may follow the intended architecture wherever existing requirements permit it, without making the proposed obligation binding before consolidation as [SCN-3EPK3CH96TH8] says
- **AND** where the current change relies on the migration, it needs a declared dependency on a change as Dependency of a single operation [REQ-GD5GNPNT9S36] requires, and an idea cannot provide it

#### ADDED Scenario: Discrepancy kept in the current change [DELTA-TRZARYX2DKKG]
**Creates:** SCN-ZQ40FP2NCSZ4
**Depends on:** DELTA-6TBK19GT7TZD, DELTA-HP13JPAQ7PR2

- **WHEN** the user chooses to resolve a discrepancy in the current change
- **THEN** the work and its verification are accounted for in the change, including when the discrepancy comes to light during implementation
- **AND** affected work stays outstanding until the discrepancy is resolved and conformance shown as [REQ-CD8DH6NNXTER] requires

#### ADDED Scenario: Narrower obligation first [DELTA-CZM9ED9QSK6N]
**Creates:** SCN-5KHS6WEY9JK8
**Depends on:** DELTA-6TBK19GT7TZD

- **WHEN** the user chooses to establish a narrower obligation first
- **THEN** the requirement itself states the agreed boundary as Scope of a requirement [REQ-VSVHH38HVH9C] requires, and the narrower scope must still be verified in full for the obligation being introduced

### Requirement: Each activity decides only what is its own [REQ-GME1ZCJ4RAB1]

#### ADDED Scenario: Changing an established requirement [DELTA-63B9NE3P93ET]
**Creates:** SCN-SN6FAX3M7VT5

- **WHEN** a product or technical requirement would be changed or removed
- **THEN** a general delegation leaves it in force, and the change needs authority covering that modification or removal
- **AND** where it follows necessarily from a decision the user made and needs no further choice, that decision is enough

#### ADDED Scenario: Reach of a technical decision [DELTA-4V8KJMPQQA25]
**Creates:** SCN-S7F1YJ13Q0AJ

- **WHEN** an activity determines what authority a technical decision needs
- **THEN** a general delegation of technical choices for a change covers how this change is built
- **AND** establishing a technical requirement needs authority covering both that it binds later changes and where it applies, which the user can also delegate

### Requirement: Specification integrity [REQ-YZ89X23WN9FP]

#### MODIFIED Scenario: Who writes specifications [DELTA-KJC8R67730YC]
**Target:** SCN-A5SHAW35PERS

**Before:**
> - **WHEN** an activity other than product definition finds that a delta has to change
> - **THEN** it does not change what the delta says about behavior, and the living specifications in `specs/` are changed only when a change is closed
> - **AND** the one exception is the format: Hive's `upgrade` skill, started explicitly by the user, has the script convert existing living specifications and deltas into the present format, and changes nothing they say about behavior

**After:**
- **WHEN** a regular change needs a delta written or revised
- **THEN** only Hive's `specify` skill writes or changes product intent and only Hive's `design` skill writes or changes technical intent in its deltas
- **AND** the living specifications in `specs/` change only at closing, when the deltas of both kinds are consolidated together
- **AND** the exception for format remains: Hive's `upgrade` skill, started explicitly by the user, has the script convert existing living specifications and deltas into the present format without changing either kind of intent

#### MODIFIED Scenario: What an activity builds on [DELTA-3V69FBEXGG1H]
**Target:** SCN-5DBM9HG2P6MG

**Before:**
> - **WHEN** an activity needs to know how the software is to behave
> - **THEN** it reads the living specifications with the deltas of the change and of its declared prerequisites carried out, and validates the deltas before it builds on them

**After:**
- **WHEN** an activity needs to know the intended result
- **THEN** it reads the living specifications with the deltas of the change and its declared prerequisites carried out and validates the deltas before building on them
- **AND** where only technical work prevents validation, product definition can finish under Deltas fit [SCN-H2YJM03N4BSK] and design can work from that fully checked product result to resolve the technical work as Delta that no longer fits [SCN-98Q1YN719Y3J] allows
- **AND** this does not establish that the whole change validates or that work depending on an unresolved issue can proceed

### Requirement: Moving between activities [REQ-ESZD2A8R177X]

#### ADDED Scenario: Technical work missing from a regular change [DELTA-A9P1161AZ14K]
**Creates:** SCN-9RE325SN5SRN

- **WHEN** an activity needs to establish that a regular change has the design it needs and a required technical delta is missing, cannot be met, no longer fits or needs revision, or the design record required by Technical delta with the choices settled [SCN-PEPCHF20JKTV] is missing or incomplete
- **THEN** the user is told what is missing and that Hive's `design` skill resolves it, and work that depends on it waits as Open question in an earlier artifact [SCN-5G2JQW7KH1V3] says
- **AND** an activity that records questions puts this one in `design.md`, creating it if necessary, and neither a task nor another artifact takes the place of a technical delta

### Requirement: Conformance is shown [DELTA-JG9FMBGES84K]
**Target:** REQ-CD8DH6NNXTER
**Depends on:** DELTA-HP13JPAQ7PR2

**Before:** The verification of work SHALL show that the work conforms to every living requirement that applies to it, also one the change did not write, and SHALL cover all effects of the work, including its indirect effects on components it does not change.

**After:**
Verification SHALL show conformance to every living requirement that applies to the work, including those the change did not write, and to every new or changed product or technical obligation wherever it applies. It SHALL cover all direct and indirect effects of the work, including effects on components the implementation leaves untouched.

#### MODIFIED Scenario: How far the verification reaches [DELTA-PTR00KH6SPRZ]
**Target:** SCN-M1AMC19DJ3A7
**Depends on:** DELTA-HP13JPAQ7PR2

**Before:**
> - **WHEN** the scope of a requirement reaches beyond the work
> - **THEN** the verification covers everything of the work that lies within the scope, and the effects of the work on components it does not change, and not the rest of the software
> - **AND** one case does not show a requirement that holds for everything the work adds: two new screens are both shown to be accessible
> - **AND** this holds as well where the work is the first to put something into the scope of the requirement

**After:**
- **WHEN** a requirement reaches beyond the implementation work
- **THEN** verification covers every part of the software subject to a new or changed obligation, together with all effects of the implementation under the requirements that apply
- **AND** unaffected software under unchanged obligations needs no further verification
- **AND** one case does not show a requirement that holds for everything the work adds: two new screens are both shown to be accessible
- **AND** this holds as well where the work is the first to put something into the scope of the requirement

#### ADDED Scenario: Meaning changes through a scenario or a reference [DELTA-48NYT2TC2GCH]
**Creates:** SCN-JZA3ABGNEPCW
**Depends on:** DELTA-HP13JPAQ7PR2

- **WHEN** an activity assesses the effects of a change to a requirement, including through a scenario or a rule incorporated by a binding reference
- **THEN** verification follows the change in meaning even where the requirement's own statement is untouched, across both kinds of intent
- **AND** where the affected scope cannot reliably be narrowed, verification covers the entire potentially affected scope

#### ADDED Scenario: Editorial change [DELTA-RY1GXZF13YPG]
**Creates:** SCN-G4QXC0H0C97T
**Depends on:** DELTA-HP13JPAQ7PR2

- **WHEN** only the wording changes and every obligation keeps its meaning
- **THEN** the edit alone calls for no additional verification of the implementation

#### ADDED Scenario: Relaxation or removal [DELTA-YP96QHXDN3GS]
**Creates:** SCN-YQP8XHMT1P55
**Depends on:** DELTA-HP13JPAQ7PR2

- **WHEN** a change relaxes or removes an obligation
- **THEN** its actual consequences and the obligations that remain determine what needs verification, and no check demands conformance to the part that ceased to apply

#### ADDED Scenario: Nothing yet in scope [DELTA-64M3NC4TM746]
**Creates:** SCN-Y5C7BS31J2BK
**Depends on:** DELTA-HP13JPAQ7PR2

- **WHEN** a change introduces or changes an obligation
- **THEN** its evidence says what fell within scope and what was examined
- **AND** where nothing fell within scope, the evidence establishes that absence and claims no demonstrated conformance of the implementation

### Requirement: Requirements that apply to the work [REQ-2ASGVPZZM1TV]

#### MODIFIED Scenario: State that is read [DELTA-HKND65T3H617]
**Target:** SCN-T3GTSDSNFG2X
**Depends on:** DELTA-5HW41SWKY2Z9, DELTA-J3VMJ0JM8V10

**Before:**
> - **WHEN** a specification is read for a change after it was found
> - **THEN** it is read in the state in which it was found: with the deltas of the change and of its declared prerequisites carried out, as What an activity builds on [SCN-5DBM9HG2P6MG] says, also where only a prerequisite alters it, which Specification that the change does not target [SCN-Z2XFFVJK5ZSY] makes available

**After:**
- **WHEN** a specification is read for a change after it was found
- **THEN** it is read in the state in which it was found: with the deltas of the change and of its declared prerequisites carried out, as What an activity builds on [SCN-5DBM9HG2P6MG] says, also where only a prerequisite alters it, which Specification that the change does not target [SCN-Z2XFFVJK5ZSY] makes available
- **AND** to assess what may remain after discard as Discarding leaves no unspecified behavior behind [REQ-AZESC14PB1FR] requires, the activity uses the requirements that will remain in force, without counting the discarded deltas or treating pending work as established
