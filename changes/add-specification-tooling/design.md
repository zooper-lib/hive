# Add specification tooling: design

## Decisions

### Python 3, standard library only

The script is one Python file that needs Python 3.8 or later and nothing else. Neither Claude Code nor Codex guarantees an interpreter. Python 3 comes with nearly every Linux system and, on macOS, with the same developer tools that provide Git, which Hive already relies on. Node would serve a similar share of users; a shell script would run wherever Git does, Windows included, but parsing and rewriting Markdown in shell is hard to keep correct. Maintaining the script in several languages, as Spec Kit does, was not considered worth it.

Where Python 3 is missing, a skill carries the operation out by hand from `specification-format.md` and says so. That document stays the definition of the format, so this costs a skill one sentence. This is not validated on Windows.

Holds beyond this change: Hive's supporting scripts are Python 3 with the standard library only. To be written into `docs/design/decisions.md`.

### Location and interface

`plugin/scripts/hive.py`, inside the installed directory, reached from a skill the same way the shared documents are. It is run from the root of the project (`--root` otherwise) with a command: `status [change] [--json]`, `validate <change> [--living]`, `project <change> [capability] [--base]`, `consolidate <change> [--dry-run]`. Exit status 0 means done or fitting, 1 that a problem was found and reported, 2 that the command could not run.

### Text outside the operations is kept as it is

A living specification is read into requirement and scenario blocks that keep their original lines. Only the blocks an operation targets are rewritten; everything else, further sections included, is written back unchanged. A file ends with exactly one newline. Reason: `close` has to show that nothing else in a file changed, and a diff that holds only the intended change is what makes a consolidation reviewable.

### The script carries out and reports; the skills judge

`status` states facts and says that it judges no readiness. `consolidate` writes only below `specs/`: new content goes to a temporary file that replaces the target, and on any failure the original contents are written back. Deleting the change folder, the entries of dependent changes, lasting knowledge and the comparison of agreed behavior with the specifications stay with the skills, because each needs judgment or the user.

## Findings

## Open Questions

None
