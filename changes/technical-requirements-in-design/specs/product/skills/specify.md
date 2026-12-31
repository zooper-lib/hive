# Product definition (specify) [SPEC-8F0J3WCGFZHR]

## MODIFIED Requirements

### Requirement: Effort in proportion to the change [REQ-X827YBQNY89Z]

#### MODIFIED Scenario: Change without a behavioral change [DELTA-W23P98ANTJ5Y]
**Target:** SCN-38HFZN7JNF38

**Before:**
> - **WHEN** the change only restores or preserves established behavior
> - **THEN** it gets no delta, and `idea.md` names the living specifications that define the behavior, where there are any

**After:**
- **WHEN** a change only restores or preserves established product behavior
- **THEN** it gets no product delta, and `idea.md` names the living specifications that define the behavior, where there are any
- **AND** where technical requirements have to change, Hive's `design` skill is needed even if every technical choice is settled, as Who writes specifications [SCN-A5SHAW35PERS] says

### Requirement: Fit with the specifications and the other changes [REQ-VMD1YGN4HE7D]

#### MODIFIED Scenario: Deltas fit [DELTA-0ZANGVSJAV1K]
**Target:** SCN-H2YJM03N4BSK

**Before:**
> - **WHEN** the product definition is complete
> - **THEN** every delta validates against the living specification it targets, with the deltas of declared prerequisites carried out

**After:**
- **WHEN** product definition is completed or completed again
- **THEN** the skill has run validation of the deltas against the living specifications with declared prerequisites carried out and checked the full resulting product specifications for completeness and consistency
- **AND** a validation problem can remain only where it is established that resolving it requires solely technical work, the user is told and that work is recorded for Hive's `design` skill in `design.md` as Decision that belongs to another activity [SCN-4RT0RSDQTPTF] requires
- **AND** uncertainty about that distinction or any gap in the product check keeps product definition open

#### ADDED Scenario: Product result shown for inspection only [DELTA-GB64PWFHZZ5B]
**Creates:** SCN-YCF89G71WHQH

- **WHEN** validation fails and the tooling shows the resulting product specifications for inspection only, as Problems that leave the product specifications untouched [SCN-SN4ASMXBZT1C] says, such as where removing a product element leaves a technical reference without a target
- **THEN** the skill checks that entire result as Deltas fit [SCN-H2YJM03N4BSK] requires, including the effects of the removal
- **AND** what is shown is neither a projected state nor a successful validation, and neither that it is shown nor a technical reference establishes by itself that every outstanding problem is technical
- **AND** a result the tooling withholds excuses no part of the check: neither the unchanged specification nor the operations alone suffice, and product definition stays open until the entire result is checked

### Requirement: Completion [DELTA-SNW258YFK52G]
**Target:** REQ-4T9K7Q2MMZBG

**Before:** The skill SHALL call a product definition complete only when nothing is undecided, the specifications hold everything that was agreed, and they fit.

**After:**
The skill SHALL call a product definition complete only when all product decisions are settled, the resulting product specifications hold all and only the agreed product intent for the change and the checks in Deltas fit [SCN-H2YJM03N4BSK] have succeeded.

#### MODIFIED Scenario: Complete definition [DELTA-X3PJ5424YNDQ]
**Target:** SCN-M90G31E6MSJ8

**Before:**
> - **WHEN** `Scope` and `Exclusions` are stated, every requirement was examined for its cases, every agreed behavior is in a delta or in a living specification, no delta holds behavior that was not agreed, every delta validates, and no question is open
> - **THEN** `None` is written under `Open Questions`

**After:**
- **WHEN** `Scope` and `Exclusions` are stated, every product requirement was examined for its cases, every agreed product behavior is in a delta or a living specification, no product delta holds behavior that was not agreed, Deltas fit [SCN-H2YJM03N4BSK] is satisfied and no product question is open
- **THEN** `None` is written under `Open Questions` in `idea.md`, even where technical work remains in `design.md`

#### MODIFIED Scenario: Agreed behavior that the deltas lack [DELTA-420EAJ26YEG2]
**Target:** SCN-1DA13YQXCDNZ

**Before:**
> - **WHEN** something was agreed that no delta and no living specification holds
> - **THEN** the definition is not complete, whatever `Open Questions` says

**After:**
- **WHEN** agreed product intent is missing from both the deltas and the living specifications
- **THEN** the definition is incomplete, whatever `Open Questions` says

### Requirement: Definition reopened after later work [REQ-5HQBHAECCB4E]

#### MODIFIED Scenario: Decision after the change was built in part [DELTA-5Z8HW5HXZ13V]
**Target:** SCN-F7RHC5BPWTNJ

**Before:**
> - **WHEN** a behavioral decision changes what `design.md`, `tasks.md`, implemented work or recorded evidence rests on
> - **THEN** a question is recorded where something has to be decided, only the tasks and evidence that no longer hold are reopened, and everything else stays as it is
> - **AND** nothing is redesigned or replanned here

**After:**
- **WHEN** a product decision changes what `design.md`, technical deltas, `tasks.md`, implemented work or recorded evidence rests on
- **THEN** a question is recorded where something has to be decided and any technical delta needing revision is handed back to design, even if its references still resolve
- **AND** only the tasks and evidence that no longer hold are reopened, everything else stays as it is and nothing is redesigned or replanned here

### Requirement: Behavior and nothing else [REQ-E2PAGCEX953B]

#### MODIFIED Scenario: Established constraint [DELTA-HDC53W3PB8ES]
**Target:** SCN-YJ9ZKAX62JPC

**Before:**
> - **WHEN** the user or the project's knowledge states a constraint that later work has to respect, a technical one included
> - **THEN** it is recorded in `idea.md`, so that later work does not have to find it out again

**After:**
- **WHEN** the user or the project's knowledge states a constraint that later work has to respect, a technical one included
- **THEN** `idea.md` records it with its established reach so later work can rely on it without asking again
- **AND** where a technical delta is needed, the skill hands that work to design as Who writes specifications [SCN-A5SHAW35PERS] requires and records any questions about permanence or scope in `design.md` as Decision that belongs to another activity [SCN-4RT0RSDQTPTF] requires

### Requirement: Cases beyond the expected path [DELTA-NK9SFWYN2SJ7]
**Target:** REQ-MMKYD6C7G7WY

**Before:** The skill SHALL examine each requirement of the change for the cases beyond its expected path, and each case SHALL end as a scenario, as a stated exclusion, or as an open question.

**After:**
The skill SHALL examine each product requirement of the change for the cases beyond its expected path, and each case SHALL end as a scenario, as a stated exclusion, or as an open question.
