# Closing a change (close) [SPEC-4NBB725AHHW9]

## MODIFIED Requirements

### Requirement: A change is consolidated only when every check holds [DELTA-8FXG7SJFFDV3]
**Target:** REQ-MSVCTB3SX66Z
**Depends on:** DELTA-XXNHGZQP8DW8, DELTA-HP13JPAQ7PR2

**Before:** The skill SHALL consolidate only a change that is built and verified, whose evidence still holds and adequately covers the living requirements that apply to its work, whose specifications hold the behavior it agrees on, whose prerequisites are consolidated and whose deltas fit the living specifications.

**After:**
The skill SHALL consolidate only a change that is built and verified, whose evidence still holds and covers the work as Conformance is shown [REQ-CD8DH6NNXTER] requires, whose specifications hold all agreed product and technical requirements, whose prerequisites are consolidated and whose deltas fit the living specifications.

#### ADDED Scenario: New or changed obligation [DELTA-EWHT0SXD6W58]
**Creates:** SCN-5NZMRNZ5DE02
**Depends on:** DELTA-HP13JPAQ7PR2

- **WHEN** a change introduces or changes an obligation of either kind
- **THEN** a known discrepancy within that obligation's agreed scope or missing evidence for any part that How far the verification reaches [SCN-M1AMC19DJ3A7] covers blocks consolidation as Check that fails [SCN-5V9S377QFWGW] says
- **AND** where nothing falls within scope, evidence as Nothing yet in scope [SCN-Y5C7BS31J2BK] requires suffices for that obligation

#### MODIFIED Scenario: Behavior outside the specifications [DELTA-N0ZM034ZDPN6]
**Target:** SCN-X2XMWWA39DJH

**Before:**
> - **WHEN** an artifact that will be deleted agrees on business behavior, or reports it as built, and no living specification would hold it afterwards, or a recorded departure contradicts a delta
> - **THEN** that is an open question in `idea.md`, whatever the user decided about the findings, and the delta is not adjusted here

**After:**
- **WHEN** an artifact that will be deleted agrees on product behavior or reports it as built and no living specification would hold it afterwards, or a recorded departure contradicts a product delta
- **THEN** that is an open question in `idea.md`, whatever the user decided about the findings, and the delta is not adjusted here

#### ADDED Scenario: Technical obligation missing at consolidation [DELTA-S75AAD3QMBZB]
**Creates:** SCN-YNMFAMJZNW10

- **WHEN** the change establishes a lasting technical obligation that the resulting technical specifications would omit, or a recorded departure contradicts a technical delta
- **THEN** the gap goes back to `design.md` for Hive's `design` skill as Technical work missing from a regular change [SCN-9RE325SN5SRN] requires, whatever the user decided about the findings
- **AND** closing neither adjusts the deltas nor substitutes project documentation for a missing requirement

### Requirement: Discarding leaves no unspecified behavior behind [DELTA-BGC8HMW060FC]
**Target:** REQ-AZESC14PB1FR

**Before:** The skill SHALL not let code that introduces or changes business behavior stay in the software once its delta is gone.

**After:**
Discard SHALL leave no new or changed product behavior without its specification. The skill SHALL allow implementation to remain outside a regular change only with the user's agreement and only when its direct and indirect effects are shown to be compatible with the remaining product and technical requirements.

#### MODIFIED Scenario: Code that changes behavior [DELTA-CQWEQ1ESEW39]
**Target:** SCN-D3N8GMP90S5A

**Before:**
> - **WHEN** a discarded change has code that introduces or changes business behavior
> - **THEN** the user either keeps the behavior through a regular change or authorizes its removal, the removal is verified, and the change is not discarded where the code cannot be identified or taken back cleanly

**After:**
- **WHEN** implementation would leave new or changed product behavior behind, conflict with a remaining requirement of either kind or have effects whose compatibility cannot be established
- **THEN** the user either keeps the affected work through a regular change or authorizes removal, and removal is verified
- **AND** the change is not discarded where the affected work cannot be identified or the agreed removal cannot be carried out cleanly and verified

#### ADDED Scenario: Compatible technical improvement [DELTA-NC6FAGCJZD75]
**Creates:** SCN-2RGXX5ZBSXTZ

- **WHEN** retaining a technical improvement preserves product behavior and compatibility with all remaining requirements is established, including indirect effects
- **THEN** the user can agree to keep it without a separate change
- **AND** retaining it establishes neither a discarded requirement nor an obligation to keep the implementation choice, as Evidence is not authority [SCN-6X1VT8Z9ED8N] says

### Requirement: Findings and lasting knowledge are settled before anything is deleted [REQ-5HGTE38EQ4GV]

#### ADDED Scenario: Independently binding constraint on discard [DELTA-EWA0DT2YVF8D]
**Creates:** SCN-AZM6PEMD6SXC

- **WHEN** discarding a change would lose the only record of a technical constraint already established independently of the proposal and still binding without it
- **THEN** the skill seeks the user's approval to preserve it as established project knowledge in a suitable project resource and asks the user where to retain it if none fits
- **AND** discard waits until preservation is secured or the user explicitly withdraws the constraint itself, as Binding constraint [SCN-V595471JGH5N] requires
- **AND** this preserves only what already binds and cannot establish a new technical requirement or give effect to a discarded delta

#### ADDED Scenario: Constraint of the abandoned proposal [DELTA-Q8GQTC0YSC7G]
**Creates:** SCN-J3AD7YQXCCCB

- **WHEN** a technical obligation would have applied only if the abandoned proposal took effect
- **THEN** discard leaves it out of the living specifications and does not preserve it as binding project knowledge
