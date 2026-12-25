# Restore after a failed closing: design

The owner left the technical mechanism to this design on 2026-12-25, within D206: reuse what `hive.py` has, no general undo, no persistent history, no recovery after a crash, and a significantly more complex solution goes back to them first. The decisions below were made under that delegation.

## Decisions

### `consolidate` keeps what it replaces, on request, in a temporary folder the script makes

`consolidate <name> --keep` makes a new, private folder in the system's temporary directory (`tempfile.mkdtemp`, with a name that does not hold the name of the change), and writes into it, before the first living specification is touched, what each file of the consolidation held and what the consolidation writes there, as bytes, with a small record of the paths and of which files did not exist or are deleted. Then it consolidates as always, through `write_files`. The report names the folder. When the consolidation fails or is refused, the folder is removed again, so that kept contents exist only for a consolidation that stands.

- Without `--keep`, `consolidate` does what it did. Only `close` uses the option.
- It departs from `upgrade --prepare <file>`, where the caller names a file outside the project. Here the script makes the folder: it is then always new, empty and outside the project, and no case arises in which a folder the caller named has to be refused, which the specifications do not hold.
- The system's temporary directory has to lie outside the project. Where it lies inside, the consolidation is refused as the scenario `Consolidation that can be put back` says, with the comparison `upgrade --prepare` makes for its request file (`cmd_upgrade` in `plugin/scripts/hive.py`). Decided by the owner on 2026-12-25 (D208).
- With `--dry-run` nothing is kept, as nothing is written. For the staging directory of a migration unit `--keep` is refused, as `Nothing to put back` says.

This is the one place where the script keeps something between two of its runs. It is no journal in the sense D133 left out: nothing is written into the project, nothing is read back unless the caller names the folder, and nothing records what a run that was cut off intended.

### `consolidate <name> --put-back <folder>` compares in the same run and writes through `write_files`

It reads only the folder and `specs/`, nothing of the change folder, so it works when that is partly deleted. In one run it:

1. refuses when the folder holds no record for this change;
2. compares every file of the record with what the consolidation wrote there, byte for byte, or with its absence where the consolidation deleted it, and refuses the whole putting back when one differs, naming it and the folder;
3. writes the earlier contents through `write_files`, with the pruning of folders a deletion leaves empty, which gives the putting back the guarantees and limits of every write of the script: all or none on a failure that can be caught, the result read back and compared, nothing claimed after a kill;
4. removes the folder once `write_files` returned, and says so.

A second request finds no folder and is refused. A refusal and a failure leave the folder, and the report names it.

### The skill asks for both and removes the folder after a closing that succeeded

`close` consolidates with `--keep` and takes the folder from the report. When a later step fails it asks the script to put back and changes nothing in `specs/` itself. After a refusal or a failure it reports what the script said, with the folder. After a closing that succeeded it deletes the folder, which is the one thing it does with it. Its steps for the files outside `specs/` go back to what they said before the provisional edit of 2026-12-25.

The size budget of `close` is raised when these sentences do not fit, and the owner is told by how much.

### How it is verified

- The script: tests in `tests/tooling/test_hive.py` beside `Consolidation`, one for each scenario of `Putting a consolidation back`, among them a specification with text that is in no commit, one created and one deleted, a specification changed after the consolidation, a change folder without its delta, a second request, a staging directory, a write that fails midway, and a process killed while it puts back, in a separate process as D146 has it.
- The evaluation tooling: `consolidates` in `evals/evidence.py` takes any `consolidate` without `--dry-run` for the writing of the living specifications. A request to put back must not count as that, with a test.
- The skill: the case `close/failed-consolidation-rollback`, and `close/consolidate-with-dependents` as the unaffected closing, in live runs the owner approves.

## Findings

- No case brings about a putting back that the script refuses. What `close` then tells the user is shown by no run. The owner accepted this on 2026-12-25 as a gap in coverage for this change (D208).

## Open Questions

None
