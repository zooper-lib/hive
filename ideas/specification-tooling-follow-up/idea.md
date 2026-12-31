# Follow-up to the specification tooling

## What and why

What the changes `identify-specification-elements` (2026-12-22 to 2026-12-23) and `upgrade-project-files` (closed 2026-12-24) left open about `plugin/scripts/hive.py`, and what later changes added. None of it is a known defect.

## What was found

- **Python 3.8 was not tried.** The script promises to run with it. The tests ran with Python 3.9.6, because no 3.8 was on the machine.
- **A failure of the machine or the power while files are written was not tried.** A test kills the process while it writes and shows that a unit that stands only in part is recognized. What a file system keeps after a loss of power is another matter.
- **Interrupting a conversion with Ctrl-C or a termination signal is not tested** (2026-12-24, change `upgrade-project-files`). `All or nothing` of `Conversion of an earlier format` in `specs/product/tooling/specification-tooling.md` says that every file is put back then. The shared `write_files` is tested for this through other commands. For a conversion itself, a file that cannot be written and a killed process are tested.
- **`--living` has two meanings.** `validate <change> --living` compares the deltas with the living specifications only. `assign --living` adds the missing IDs to `specs/`. Somebody who knows the one can misread the other, and the second writes files.
- **A name that exists twice is treated in two ways by `assign`** (2026-12-23). In a specification that stands already it prevents completing, and no file is changed. In one the change introduces, the draft is completed and the name reported. Both are specified (D164), and neither fits or is consolidated. The difference follows from how the script is built, and no reason for it was found.
- **A reference written in code formatting is not counted** (2026-12-23, found while defining `evaluation-run-independence`). `specify` shows its example of a reference in code formatting: `` `as Booking cancellation [REQ-…] allows` ``. The script leaves inline code out when it looks for references, so `related` listed nothing for four references that were written that way, and `validate` reported no problem. Written as plain text they were found. Whether the skill's example, the script or neither should change was not investigated.
- **"Completed and not fitting" does not list two problems** (2026-12-31, change `distinguish-product-and-technical-specifications`): a delta in the wrong place, and a reference from a product specification to a technical one. `assign` completes such a delta and reports that it does not fit. That follows from "What prevents completing" and "What the report on completing says" in the same requirement of [Specification tooling](../../specs/product/tooling/specification-tooling.md), and is tested for a delta outside both collections. Whether the list should name the two was left open.
- **A scenario written in a form the script does not read is no longer reported** (2026-12-31, change `scenarios-where-they-capture-something`). `##### Scenario: <name>` (five `#`) and `**Scenario: <name>**` (bold, no heading) are read as part of the statement. While every requirement needed a scenario, `validate` reported such a requirement as "has no scenario", but only where every scenario of it was written so: beside one well-formed scenario both forms passed already. Since a requirement without a scenario is valid, nothing is reported. A heading of four `#` that is no scenario, such as `#### Scenario <name>` without the colon, is still reported as an unexpected heading. Tried in a copy of `evals/fixtures/clubhouse-app/` with a delta that adds requirements, with the script before and after the two checks were removed. Reporting a line that looks like a scenario and is none would be new behavior of the tooling and was left out of that change. No instance in a run was looked for.

## Directions, not decided

- Run `tests/tooling` with Python 3.8 in CI.
- Give one of the two options another name before the first release.

## Open Questions

- Should a name that exists twice prevent completing in a new specification as well?
- Is Python 3.8 still worth promising, or is the oldest version that was tried the one to name?
