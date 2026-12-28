# Implementation (implement) [SPEC-W6YJMQ3KM33D]

## MODIFIED Requirements

### Requirement: A task is done when its check succeeded [REQ-BN4MDNDHEZ9W]

#### MODIFIED Scenario: Check that does not succeed or cannot show the result [DELTA-ZCV2C97BTNGV]
**Target:** SCN-D3MWTJBRFA3M

**Before:**
> - **WHEN** the check fails, is partial or cannot be run, or it succeeds and cannot show what the task should achieve
> - **THEN** the task is not ticked on it, no other check takes the place of the named one, and what is in the way becomes a finding or an open question
> - **AND** the task stays unticked, unless the check succeeded and a further check is added as `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] allows

**After:**
- **WHEN** the check fails, is partial or cannot be run, or it succeeds and cannot show what the task should achieve
- **THEN** the task is not ticked on it, no other check takes the place of the named one, and what is in the way becomes a finding or an open question
- **AND** the task stays unticked, unless the check succeeded and a further check is added as `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] allows
- **AND** what is in the way is an open question where it needs a decision, and otherwise a finding that stands under the task itself, or under `Findings` with an unambiguous reference to the task
- **AND** the record makes clear what prevents the task from being completed, and keeps a cause that is established apart from what is not known, as `What is known, how it is known and what remains uncertain` [REQ-5QS9328CZXZ8] requires of what is recorded

#### ADDED Scenario: Reopened line on a task [DELTA-AWQ4P632SMD2]
**Creates:** SCN-HK2PX3C0147Q

- **WHEN** a task has a `Reopened:` line, also when its box is ticked and it has an `Evidence:` line as well
- **THEN** work or verification of that task is outstanding: the task does not count as done, and an `Evidence:` line beside the `Reopened:` line does not show it to be done
- **AND** while the line stands, the implementation is not complete and the change is not built and verified
- **AND** the task counts as done again only as `Reopened task verified again` [SCN-90JYC1683G0J] says

#### ADDED Scenario: Reopened task verified again [DELTA-6ATAXE4S187B]
**Creates:** SCN-90JYC1683G0J

- **GIVEN** a task with a `Reopened:` line
- **WHEN** what is outstanding was done, and every check the task names was then carried out completely and succeeded
- **THEN** the box is ticked, and the task has one `Evidence:` line, which stands in place of the `Reopened:` line and of an `Evidence:` line that stood beside it
- **AND** that line says what was run, when and what was observed, as for every task, and with it what had reopened the task since it was last verified
- **AND** no earlier reopening is listed, and no `Reopened:` line is left on the task
- **AND** until then the `Reopened:` line stays on the task

#### ADDED Scenario: Completed task whose verification cannot show its result [DELTA-ZKVB1MD37CK5]
**Creates:** SCN-TZ6J35ZJDSXK

- **GIVEN** a ticked task of the change
- **WHEN** it is shown during implementation that the verification of the task, taken as a whole, cannot show a result that was agreed for it: one that a requirement or scenario of the specifications states for this task, or a technical decision that was recorded before the task was built
- **THEN** the task is reopened before the work goes on: it is unticked with a `Reopened:` line that says which result its verification cannot show
- **AND** from there it is a task whose check cannot show the result: `Check that does not succeed or cannot show the result` [SCN-D3MWTJBRFA3M], `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] and `Reopened task verified again` [SCN-90JYC1683G0J] apply to it
- **AND** the verification taken as a whole is the check the `Verify:` line names together with every further check already named under the task: a named check that is not enough by itself does not reopen the task when such a further check covers what it leaves out
- **AND** a test that could be improved, a weakness that is only supposed, and an expectation that no requirement, scenario or recorded technical decision holds reopen no task
- **AND** completed tasks do not have to be gone through in search of such a gap, and neither do tests of the project that no task of the change names

### Requirement: Departures and additions are recorded when they happen [REQ-3Q2KFVZ5RAA1]

#### MODIFIED Scenario: Unrelated defect [DELTA-33JA2J53HT9V]
**Target:** SCN-P4TVR13FNVPJ

**Before:**
> - **WHEN** an existing defect comes to light that has nothing to do with the change
> - **THEN** it is not corrected and not recorded in the change, and the user is told in the report with Hive's `fix` skill as the activity that fits

**After:**
- **WHEN** an existing defect comes to light that has nothing to do with the change
- **THEN** it is not corrected, correcting it does not become part of the change, and the user is told in the report with Hive's `fix` skill as the activity that fits
- **AND** where it stands in the way of no task, it is not recorded in the change
- **AND** where it stands in the way of a task, that task stays unticked and what the defect means for the task is recorded, as `Check that does not succeed or cannot show the result` [SCN-D3MWTJBRFA3M] says

### Requirement: Completion and report [REQ-2ASCV5XDKR2D]

#### MODIFIED Scenario: Not complete [DELTA-M2XAW4T6MGKD]
**Target:** SCN-KJ1ACK5HPDS5

**Before:**
> - **WHEN** a question was sent back or a task is unticked
> - **THEN** the final task is not ticked as the proof of the whole change, and the change is not presented as built

**After:**
- **WHEN** a question was sent back, a task is unticked, or a task has a `Reopened:` line, as `Reopened line on a task` [SCN-HK2PX3C0147Q] says
- **THEN** the final task is not ticked as the proof of the whole change, and the change is not presented as built
