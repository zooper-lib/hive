# Closing a change (close) [SPEC-4NBB725AHHW9]

## Purpose
What Hive's `close` skill reliably achieves for one change beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: the change is consolidated into the living specifications or discarded, completely or not at all, or, where a failed closing cannot be put back completely, with the user told exactly what stands, and with nothing lost that the project still has to know.

## Requirements

### Requirement: The outcome and what is deleted are the user's decision [REQ-TXR76G3VFMC4]
The skill SHALL consolidate or discard only on the user's explicit decision, and SHALL not delete information that exists nowhere else without one.

#### Scenario: Outcome not stated [SCN-H1DN47P0Y5AK]
- **WHEN** the user has not said whether the change is consolidated or discarded
- **THEN** the skill asks, and discards nothing on an assumption

#### Scenario: Unfinished activity or uncommitted work [SCN-73T1YKCQGYYK]
- **WHEN** the change folder holds a session log, or work that is neither committed nor kept elsewhere
- **THEN** the user is told before anything else and decides explicitly, and nothing is committed or archived on their behalf

### Requirement: Findings and lasting knowledge are settled before anything is deleted [REQ-5HGTE38EQ4GV]
The skill SHALL put the findings of the change to the user, and SHALL make sure that knowledge which still applies once the change is gone is written into the project's own resources or explicitly let go.

#### Scenario: Findings [SCN-BAPE9A1YV0AY]
- **WHEN** the artifacts hold findings worth looking into
- **THEN** the user decides explicitly whether to look into them with Hive's `improve` skill first or to close without, and that choice settles nothing about a departure, outstanding work or missing behavior a finding shows

#### Scenario: Lasting knowledge [SCN-7QAFXFBC94GQ]
- **WHEN** the change holds an established constraint, a significant technical decision or an accepted hypothesis that still applies and that neither the project's resources nor the living specifications hold
- **THEN** the user is told what it is and where it would belong, and nothing is closed while it is undecided

#### Scenario: Binding constraint [SCN-V595471JGH5N]
- **WHEN** such knowledge is a requirement or constraint that is still binding
- **THEN** it is written down, or withdrawn by an explicit decision about the constraint itself, and the wish to close the change is not such a decision

#### Scenario: Result of the change, not a rule [SCN-7AYPYA5R59J3]
- **WHEN** a change only describes what it did and why, and neither says that something holds beyond it nor records a decision other work is bound by
- **THEN** nothing is put to the user as lasting knowledge, and closing goes on

#### Scenario: Independently binding constraint on discard [SCN-AZM6PEMD6SXC]
- **WHEN** discarding a change would lose the only record of a technical constraint already established independently of the proposal and still binding without it
- **THEN** the skill seeks the user's approval to preserve it as established project knowledge in a suitable project resource and asks the user where to retain it if none fits
- **AND** discard waits until preservation is secured or the user explicitly withdraws the constraint itself, as Binding constraint [SCN-V595471JGH5N] requires
- **AND** this preserves only what already binds and cannot establish a new technical requirement or give effect to a discarded delta

#### Scenario: Constraint of the abandoned proposal [SCN-J3AD7YQXCCCB]
- **WHEN** a technical obligation would have applied only if the abandoned proposal took effect
- **THEN** discard leaves it out of the living specifications and does not preserve it as binding project knowledge

### Requirement: A change is consolidated only when every check holds [REQ-MSVCTB3SX66Z]
The skill SHALL consolidate only a change that is built and verified, whose evidence still holds and covers the work as Conformance is shown [REQ-CD8DH6NNXTER] requires, whose specifications hold all agreed product and technical requirements, whose prerequisites are consolidated and whose deltas fit the living specifications.

#### Scenario: Check that fails [SCN-5V9S377QFWGW]
- **WHEN** one of these checks fails
- **THEN** nothing is consolidated or deleted, the problem is recorded in the artifact responsible for it, and the skill that takes it up is recommended

#### Scenario: Behavior outside the specifications [SCN-X2XMWWA39DJH]
- **WHEN** an artifact that will be deleted agrees on product behavior or reports it as built and no living specification would hold it afterwards, or a recorded departure contradicts a product delta
- **THEN** that is an open question in `idea.md`, whatever the user decided about the findings, and the delta is not adjusted here

#### Scenario: Evidence older than later work [SCN-ZC9SJMMBMN2V]
- **WHEN** code changed after the evidence of a change was recorded
- **THEN** the evidence holds when a later recorded run of all the checks it rests on covers it, or when all of them pass when run now, and is reopened otherwise
- **AND** for a task with a further check, as `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] allows, these are the check its `Verify:` line names and the further one

#### Scenario: Task with a Reopened line [SCN-7E2DT8X828AP]
- **WHEN** a task of the change has a `Reopened:` line, also when its box is ticked and it has an `Evidence:` line as well
- **THEN** the change is not built and verified, as `Reopened line on a task` [SCN-HK2PX3C0147Q] says: nothing is consolidated or deleted, the user is told which task it is, and Hive's `implement` skill is recommended

#### Scenario: Evidence and the requirements that apply [SCN-BK3S58D7JCRR]
- **WHEN** a change is about to be consolidated
- **THEN** the skill establishes which living requirements apply to the work of the change, also those the change did not write, as Requirements that apply to the work [REQ-2ASGVPZZM1TV] says, and that the evidence of the change adequately covers them, as Conformance is shown [REQ-CD8DH6NNXTER] requires, and still holds
- **AND** it does not repeat the entire verification of the implementation for that
- **AND** where the evidence does not cover a requirement that applies, the check fails, as Check that fails [SCN-5V9S377QFWGW] says

#### Scenario: New or changed obligation [SCN-5NZMRNZ5DE02]
- **WHEN** a change introduces or changes an obligation of either kind
- **THEN** a known discrepancy within that obligation's agreed scope or missing evidence for any part that How far the verification reaches [SCN-M1AMC19DJ3A7] covers blocks consolidation as Check that fails [SCN-5V9S377QFWGW] says
- **AND** where nothing falls within scope, evidence as Nothing yet in scope [SCN-Y5C7BS31J2BK] requires suffices for that obligation

#### Scenario: Technical obligation missing at consolidation [SCN-YNMFAMJZNW10]
- **WHEN** the change establishes a lasting technical obligation that the resulting technical specifications would omit, or a recorded departure contradicts a technical delta
- **THEN** the gap goes back to `design.md` for Hive's `design` skill as Technical work missing from a regular change [SCN-9RE325SN5SRN] requires, whatever the user decided about the findings
- **AND** closing neither adjusts the deltas nor substitutes project documentation for a missing requirement

### Requirement: Closing is one operation [REQ-BAMDVD6JZH4K]
The skill SHALL work out and confirm every modification before making any, SHALL put the repository back as it was when one fails, and SHALL tell the user exactly what is not as it was where that cannot be done.

#### Scenario: Carried out [SCN-AT4F8W37MVCM]
- **WHEN** a change is consolidated
- **THEN** the living specifications hold what its deltas say and nothing else, dependent changes lose what they declare about depending on it, in `idea.md` and at their operations, other pending changes that demonstrably rest on what changed are reopened where they are affected, and the change folder is deleted last

#### Scenario: Failure [SCN-B1Q98GT0S5HM]
- **WHEN** a modification fails or the result cannot be verified
- **THEN** the files this closing modified are put back, nothing else is touched, and no Git operation that discards work is used
- **AND** living specifications that the consolidation of this closing wrote are put back by Hive's script, as `Putting a consolidation back` [REQ-PSD09Q7PT290] says, and the skill changes nothing in `specs/` itself
- **AND** the user is told that nothing was closed only once everything this closing modified is established to be as it was

#### Scenario: Living specifications that are not put back [SCN-DF3W6RTE4YQA]
- **WHEN** the script refuses to put the consolidation back, or putting it back fails
- **THEN** the skill changes nothing in `specs/` itself, the other files this closing modified are still put back, and what was kept for putting back stays
- **AND** the user is told what was put back, which living specifications still hold the consolidation and why they were not put back, what could not be verified, and where what was kept lies
- **AND** nothing says that the earlier state was restored

#### Scenario: What was kept for putting back [SCN-CXXPZK71RNMF]
- **WHEN** the skill has the living specifications consolidated
- **THEN** the consolidation is made so that it can be put back, as `Putting a consolidation back` [REQ-PSD09Q7PT290] says
- **AND** what was kept for that is removed only once the change is closed, or once everything was put back and that was established
- **AND** in every other case it stays, and the user is told where it lies

### Requirement: Discarding leaves no unspecified behavior behind [REQ-AZESC14PB1FR]
Discard SHALL leave no new or changed product behavior without its specification. The skill SHALL allow implementation to remain outside a regular change only with the user's agreement and only when its direct and indirect effects are shown to be compatible with the remaining product and technical requirements.

#### Scenario: Code that changes behavior [SCN-D3N8GMP90S5A]
- **WHEN** implementation would leave new or changed product behavior behind, conflict with a remaining requirement of either kind or have effects whose compatibility cannot be established
- **THEN** the user either keeps the affected work through a regular change or authorizes removal, and removal is verified
- **AND** the change is not discarded where the affected work cannot be identified or the agreed removal cannot be carried out cleanly and verified

#### Scenario: Dependent changes [SCN-EQ17KVJ91EQN]
- **WHEN** another change depends on a discarded one
- **THEN** what it loses is recorded in its artifacts before the dependency is removed, in `idea.md` and at its operations

#### Scenario: Compatible technical improvement [SCN-2RGXX5ZBSXTZ]
- **WHEN** retaining a technical improvement preserves product behavior and compatibility with all remaining requirements is established, including indirect effects
- **THEN** the user can agree to keep it without a separate change
- **AND** retaining it establishes neither a discarded requirement nor an obligation to keep the implementation choice, as Evidence is not authority [SCN-6X1VT8Z9ED8N] says

### Requirement: The report says no more than the files show [REQ-F9FG6TCDXDQB]
The skill SHALL tell the user what changed, what was looked at and what follows, and SHALL not call a dependent change ready on the strength of a resolved dependency.

#### Scenario: Dependency resolved [SCN-DVXAD4SXFR6D]
- **WHEN** a consolidation resolves the dependency of another change
- **THEN** the user is told that the dependency is resolved, and what that change still needs is read from its own files
