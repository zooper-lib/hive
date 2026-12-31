# Technical design (design) [SPEC-1RF7XKGEG36R]

## MODIFIED Purpose [DELTA-TEK17273GXH0]
**Target:** SPEC-1RF7XKGEG36R

**Before:** What Hive's `design` skill reliably achieves for one change beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: the significant technical decisions that have to be made before the change can be built, made openly with their reasons and grounded in the code as it is, as `design.md`, with the behavior left untouched.

**After:**
What Hive's `design` skill reliably achieves for one change beyond what Activities [SPEC-BW6MW5CPB96C] requires of every activity. It covers significant technical decisions grounded in the existing software, their reasons in `design.md` and the technical deltas of the change, with product intent left to product definition.

## MODIFIED Requirements

### Requirement: Decisions are made openly [REQ-EZDWT0WQP7GM]

#### MODIFIED Scenario: Decision that later work has to know [DELTA-VYKRGAHMTPAQ]
**Target:** SCN-TBQ34BKD6W9A

**Before:**
> - **WHEN** a decision holds beyond the change, such as a new convention or an architectural decision
> - **THEN** the decision says so and where in the project's knowledge it would belong, and it is written there only with the user's approval

**After:**
- **WHEN** a decision establishes one or more technical obligations for later work
- **THEN** each is stated as a technical requirement in the change's deltas, including any consequence that binds in its own right, as What makes a statement a requirement [REQ-SWSTTPT2FRJC] requires
- **AND** an established reason of lasting value is kept as Rationale of a requirement [REQ-E034WZATFPMQ] allows, including why a likely alternative was rejected
- **AND** the context, alternatives and choices for this change stay in `design.md` without binding later work

#### ADDED Scenario: Candidate for a lasting requirement [DELTA-740PW4EKA5JX]
**Creates:** SCN-3NT3WBE3YWJJ

- **WHEN** a technical decision is considered
- **THEN** the architect assesses what later work should preserve and why, and proposes no lasting requirement where no meaningful interest extends beyond this change
- **AND** for each meaningful candidate still to be decided, the user gets the proposed wording, scope and any established rationale of lasting value
- **AND** whether it binds later work and where it applies are decided separately within the authority that Reach of a technical decision [SCN-S7F1YJ13Q0AJ] requires

#### ADDED Scenario: Only part of a choice must last [DELTA-H6QS0VSY41WM]
**Creates:** SCN-6FC2XNA1P1P7

- **WHEN** a decision combines a property to preserve with choices that later work may vary
- **THEN** the architect proposes the narrowest obligation that fully preserves that property and leaves unrelated choices free
- **AND** where the intent is architectural consistency or standardization on a particular technology or library, the requirement preserves that precise commitment, even when a different choice would deliver the same product behavior

#### ADDED Scenario: Technical obligation already settled [DELTA-C9D8F5ZZ6P1R]
**Creates:** SCN-RT4BK1GAP2B3

- **WHEN** a lasting technical obligation for the change is already settled, including one passed on by product definition
- **THEN** the skill carries it through without asking again, referring to what is already specified and writing the needed technical deltas for what changes as Who writes specifications [SCN-A5SHAW35PERS] requires
- **AND** a change or removal of an established requirement needs the authority in Changing an established requirement [SCN-SN6FAX3M7VT5]

### Requirement: Design starts from settled behavior [REQ-WZWTXW45RFBJ]

#### MODIFIED Scenario: Delta that no longer fits [DELTA-MZHVJNT39GS9]
**Target:** SCN-98Q1YN719Y3J

**Before:**
> - **WHEN** a delta of the change does not validate
> - **THEN** that is a question about behavior, recorded in `idea.md`, and the design does not build on the delta

**After:**
- **WHEN** validation reports a problem
- **THEN** the design builds on no invalid result and sends any unresolved product issue or uncertainty about product completeness back to `idea.md` for Hive's `specify` skill
- **AND** where only technical work remains as Deltas fit [SCN-H2YJM03N4BSK] allows, design uses the fully checked product intent and resolves the technical work without reopening product definition for that reason

### Requirement: Design is complete when the change can be built [DELTA-YF49F8C05N1B]
**Target:** REQ-XQG8S5Y402RD

**Before:** The skill SHALL call a design complete only when every requirement of the change can be built with the decisions made and the project's conventions, without a further significant decision.

**After:**
The skill SHALL call a design complete only when the entire change validates successfully with its declared prerequisites carried out and every requirement of the change can be built with the decisions made and the project's conventions, without a further significant decision.

#### MODIFIED Scenario: Complete design [DELTA-TDJCMED6T0ZS]
**Target:** SCN-E20JTY8M9A1W
**Depends on:** DELTA-4JM1JDZKG0TD, DELTA-6TBK19GT7TZD

**Before:**
> - **WHEN** every requirement and scenario was taken through the decisions, each decision agrees with the project's guides and earlier decisions or departs from them openly, no decision departs from a living requirement that applies, as Work within the requirements that apply [REQ-2P20VMBN8240] says, it is clear how the behavior will be verified, and no question is open in `idea.md` or `design.md`
> - **THEN** `None` is written under `Open Questions` in `design.md`

**After:**
- **WHEN** every requirement and scenario was taken through the decisions, each decision agrees with the project's guides and earlier decisions or departs from them openly, no decision departs from a living requirement that applies, as Work within the requirements that apply [REQ-2P20VMBN8240] says, it is clear how both kinds of intent will be verified, the technical deltas capture all and only the authorized changes to technical intent, the entire change validates and no question is open in `idea.md` or `design.md`
- **THEN** `None` is written under `Open Questions` in `design.md`

#### MODIFIED Scenario: Design changed after work was built on it [DELTA-7C34JJ1MG4HT]
**Target:** SCN-MFWTY9Z64MWK

**Before:**
> - **WHEN** a decision changes what `tasks.md`, built work or recorded evidence rests on
> - **THEN** only the tasks and evidence that no longer hold are reopened, a question is recorded in `tasks.md` where the plan no longer covers the change, and nothing is replanned here

**After:**
- **WHEN** a decision or a technical delta changes what `tasks.md`, built work or recorded evidence rests on
- **THEN** only the tasks and evidence that no longer hold are reopened, a question is recorded in `tasks.md` where the plan no longer covers the change and nothing is replanned here

### Requirement: The decisions are found in the code as it is [REQ-6GNZ519VKGX9]

#### MODIFIED Scenario: Change that needs no design [DELTA-YYR8H3WNS6VQ]
**Target:** SCN-30PXWRD1BWYZ

**Before:**
> - **WHEN** no significant decision is left to make
> - **THEN** the user is told so, and no `design.md` is written

**After:**
- **WHEN** no significant technical decision remains and the change needs no technical delta
- **THEN** the user is told that no design is needed and no `design.md` is created
- **AND** applying an existing technical requirement does not by itself require design

#### ADDED Scenario: Technical delta with the choices settled [DELTA-G7HATSRVRFWY]
**Creates:** SCN-PEPCHF20JKTV

- **WHEN** a regular change requires a technical delta, even if no significant decision remains
- **THEN** it requires design and a `design.md` proportional to the work, from which later work can recover what was examined in the existing implementation and the relevant results
- **AND** the record refers to the technical deltas, which alone define the technical requirements of the change
- **AND** `None` under `Open Questions` alone cannot establish completion
