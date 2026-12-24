# Implementation (implement) [SPEC-W6YJMQ3KM33D]

## MODIFIED Requirements

### Requirement: A task is done when its check succeeded [DELTA-8XYW9VNBTV3Q]
**Target:** REQ-BN4MDNDHEZ9W

**Before:** The skill SHALL tick a task only after the check its `Verify:` line names was carried out completely and succeeded, and SHALL record what was run, when, and what was observed.

**After:**
The skill SHALL tick a task only after the check its `Verify:` line names was carried out completely and succeeded and the task's result is shown, by that check or by a further check added beside it, and SHALL record what was run, when, and what was observed.

#### MODIFIED Scenario: Check that does not succeed or cannot show the result [DELTA-SXE0GRS46X67]
**Target:** SCN-D3MWTJBRFA3M

**Before:**
> - **WHEN** the check fails, is partial, cannot be run, or cannot show what the task should achieve
> - **THEN** the task stays unticked, and what is in the way becomes a finding or an open question

**After:**
- **WHEN** the check fails, is partial or cannot be run, or it succeeds and cannot show what the task should achieve
- **THEN** the task is not ticked on it, no other check takes the place of the named one, and what is in the way becomes a finding or an open question
- **AND** the task stays unticked, unless the check succeeded and a further check is added as `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] allows

#### ADDED Scenario: Further check beside one that cannot show the result [DELTA-ERTZ90WFG7T7]
**Creates:** SCN-S2MKF795EYKV

- **GIVEN** the check a task's `Verify:` line names was carried out completely and succeeded, and it cannot show what the task should achieve
- **WHEN** the developer adds a further check that expects what a requirement or scenario of the specifications states for this task, or a technical decision that was recorded before the task was built
- **THEN** the `Verify:` line stays as it is, and so does a test or script it names that existed before the task: neither is changed or removed
- **AND** the further check is named under the task beside it, so that whoever verifies the task again carries out both, and the task is ticked once the further check was shown to detect the missing result, as `Further check shown to detect the missing result` [SCN-RNGSXX0QNRPK] says, and both were then carried out completely and succeeded
- **AND** the evidence says what was run, when and what was observed for each of the two
- **AND** which check could not show the result, why, and what was added is recorded under `Findings` when it happens, as `Departures and additions are recorded when they happen` [REQ-3Q2KFVZ5RAA1] requires, and the user is told when the result is reported

#### ADDED Scenario: Further check that would need a decision [DELTA-ZMDQMYHCS7HY]
**Creates:** SCN-E45FRTD242NP

- **WHEN** showing the result needs an expectation that no requirement, scenario or recorded technical decision holds, or a significant technical decision nothing records
- **THEN** no check is added for it and the task stays unticked, and the question goes back as `Behavior stated only by a task, the design or the idea` [SCN-SKZT1J1W08Z6] and `Technical decision that is missing or does not hold` [SCN-2J3H9HN3E3V0] say
- **AND** what the code does as it was built establishes no such expectation, as `Evidence is not authority` [SCN-6X1VT8Z9ED8N] says, and neither does a sentence the developer added to an artifact while building

#### ADDED Scenario: Further check shown to detect the missing result [DELTA-XCHZ3NHBGNZD]
**Creates:** SCN-RNGSXX0QNRPK

- **WHEN** a further check is added as `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] allows
- **THEN** the task is ticked only after that check was seen to fail on a state of the code in which the agreed result is missing, and for that reason
- **AND** a failure of that check which was already observed and meets this is enough, and no further failure is brought about
- **AND** where a failure has to be brought about, neither existing work nor an unrelated change is put at risk
- **AND** where no such failure can be shown, the task stays unticked
- **AND** the evidence says what was run, when and what was observed for the failure as well
