# Specification tooling [SPEC-PN8TC3SQHW79]

## MODIFIED Requirements

### Requirement: Status [REQ-9KJ4JBBBE7JV]

#### MODIFIED Scenario: Overview [DELTA-Q6KSVAVNKC0S]
**Target:** SCN-E24B8M12G3TG

**Before:**
> - **WHEN** the status of the project is asked for
> - **THEN** each idea and each change is listed with, per artifact, the state of its `Open Questions` (absent, empty, `None`, or the number of questions) and the number of findings
> - **AND** for `tasks.md` the ticked and total tasks, the reopened tasks, the tasks without a `Verify:` line and the ticked tasks without an `Evidence:` line
> - **AND** for each delta whether it fits, which other changes have a delta for the same specification, and which of its elements they alter as well
> - **AND** while a living specification lacks IDs, that is said in place of whether the deltas fit
> - **AND** where a living specification, or what a pending delta adds or rewrites, holds a reference by title and path, that is said with their number
> - **AND** what the change depends on, declared or derived, which changes need it, and the session logs found

**After:**
- **WHEN** the status of the project is asked for
- **THEN** each idea and each change is listed with, per artifact, the state of its `Open Questions` (absent, empty, `None`, or the number of questions) and the number of findings, which is the number of entries under `Findings` and counts no record that stands elsewhere
- **AND** for `tasks.md` the ticked and total tasks, the reopened tasks, which are the tasks that have a `Reopened:` line whether their box is ticked or not, the tasks without a `Verify:` line and the ticked tasks without an `Evidence:` line
- **AND** for each delta whether it fits, which other changes have a delta for the same specification, and which of its elements they alter as well
- **AND** while a living specification lacks IDs, that is said in place of whether the deltas fit
- **AND** where a living specification, or what a pending delta adds or rewrites, holds a reference by title and path, that is said with their number
- **AND** what the change depends on, declared or derived, which changes need it, and the session logs found
