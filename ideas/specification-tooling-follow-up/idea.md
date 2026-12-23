# Follow-up to the specification tooling

## What and why

What the change `identify-specification-elements` (2026-12-22 to 2026-12-23) left open about `plugin/scripts/hive.py`. None of it is a known defect.

## What was found

- **Python 3.8 was not tried.** The script promises to run with it. The tests ran with Python 3.9.6, because no 3.8 was on the machine.
- **A failure of the machine or the power while files are written was not tried.** A test kills the process while it writes and shows that a unit that stands only in part is recognized. What a file system keeps after a loss of power is another matter.
- **`--living` has two meanings.** `validate <change> --living` compares the deltas with the living specifications only. `assign --living` adds the missing IDs to `specs/`. Somebody who knows the one can misread the other, and the second writes files.
- **A name that exists twice is treated in two ways by `assign`** (2026-12-23). In a specification that stands already it prevents completing, and no file is changed. In one the change introduces, the draft is completed and the name reported. Both are specified (D164), and neither fits or is consolidated. The difference follows from how the script is built, and no reason for it was found.
- **A reference written in code formatting is not counted** (2026-12-23, found while defining `evaluation-run-independence`). `specify` shows its example of a reference in code formatting: `` `as Booking cancellation [REQ-…] allows` ``. The script leaves inline code out when it looks for references, so `related` listed nothing for four references that were written that way, and `validate` reported no problem. Written as plain text they were found. Whether the skill's example, the script or neither should change was not investigated.

## Directions, not decided

- Run `tests/tooling` with Python 3.8 in CI.
- Give one of the two options another name before the first release.

## Open Questions

- Should a name that exists twice prevent completing in a new specification as well?
- Is Python 3.8 still worth promising, or is the oldest version that was tried the one to name?
