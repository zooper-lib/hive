# Closing a change (close) [SPEC-4NBB725AHHW9]

## MODIFIED Requirements

### Requirement: A change is consolidated only when every check holds [REQ-MSVCTB3SX66Z]

#### MODIFIED Scenario: Evidence older than later work [DELTA-08WSTW93FKXQ]
**Target:** SCN-ZC9SJMMBMN2V

**Before:**
> - **WHEN** code changed after the evidence of a change was recorded
> - **THEN** the evidence holds when a later recorded run of the same check covers it or the check passes when run now, and is reopened otherwise

**After:**
- **WHEN** code changed after the evidence of a change was recorded
- **THEN** the evidence holds when a later recorded run of all the checks it rests on covers it, or when all of them pass when run now, and is reopened otherwise
- **AND** for a task with a further check, as `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] allows, these are the check its `Verify:` line names and the further one
