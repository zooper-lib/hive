# Identify specification elements: design

## Given

- One script, `plugin/scripts/hive.py`, Python 3.8 and the standard library, no file beside it that keeps state (D67).
- A skill is complete for its usual path, with the template of a delta in `specify`; the complete grammar is in `plugin/docs/specification-format.md` (D73, D91). `specify` has 2 bytes left in its budget, `migrate` 7, `bootstrap` 12, `close` 28: what a skill says about the new format replaces what it says about the old one.
- The vocabulary: `Creates`, `Target`, `Before`, `After`, `Depends on`, `Reason`, and the ID of an operation in its heading (handover, sections 10 to 12 and 23). `Applied` follows in the third change and needs a place in the same metadata.
- Headings inside a quotation are not headings for the script today (`RE_HEADING` matches only a `#` at the beginning of a line).

## Decisions

### The form of a delta file

Approved by the owner on 2026-12-16 (D93). It holds beyond the change and belongs in `plugin/docs/specification-format.md`.

**Two kinds of heading.** A heading with a `DELTA-` ID is an operation. A heading with the ID of a living element only says where the operations below it belong, and has no text of its own.

**Below the heading of an operation,** in this order: the metadata, one per line and without a blank line between them (`Creates` or `Target`, then `Depends on` with one or more IDs separated by commas); `**Before:**` followed by a Markdown quotation; then `**After:**` with plain text up to the next heading, or `**Reason:**` for a removal. A short text can stand on the line of its label. `Applied` gets its line in the metadata in the third change.

| Change | Heading | Holds |
| --- | --- | --- |
| New specification | `# <Title>` with `DELTA-` | `Creates` a `SPEC-`; then `## Purpose` and `## ADDED Requirements` |
| Existing specification | `# <Title>` with `SPEC-` | Only says which one |
| Title | `## RENAMED Specification` | `Target`, `Before`, `After` |
| Purpose | `## MODIFIED Purpose` | `Target`, `Before`, `After` |
| Specification removed | `## REMOVED Specification` | `Target`, `Before` with the Purpose, `Reason`; every requirement under `## REMOVED Requirements` |
| Requirement added | `### Requirement:` under `## ADDED Requirements` | `Creates` a `REQ-`; then statement, rationale and scenarios as in a living specification, each scenario with its `SCN-` in the heading |
| Statement changed | `### Requirement:` under `## MODIFIED Requirements` | `Target`, `Before`, `After` |
| Requirement renamed or removed | the same under `## RENAMED` or `## REMOVED Requirements` | `Target`, `Before` with the name, `After`; or `Before` with everything below the heading, its scenarios included, and `Reason` |
| Rationale | `#### ADDED`, `MODIFIED` or `REMOVED Rationale` below the requirement | `Target` the requirement; `Before` unless added; `After`, or `Reason` |
| Scenario | `#### ADDED`, `MODIFIED`, `RENAMED` or `REMOVED Scenario: <name>` below the requirement | `Creates` a `SCN-` and the steps; or `Target`, `Before`, and `After` or `Reason` |

Requirements of a new specification are operations of their own, so that the third change can consolidate them in groups.

**Where statement and rationale part.** Below the heading of a requirement come the statement, the optional `**References:**` list and the optional `**Rationale:**`. The rationale reaches from its label to the first scenario, everything before it is the statement. A `References` list in another place is reported and never moved, and a delta that would put one there does not fit (owner, 2026-12-22; the deltas hold the rule).

### A draft is the same format without what the script fills in

The agent writes headings with names, `After`, `Reason` and `Depends on`. The script adds the IDs, `Creates`, `Target`, `Before`, and for an existing specification the title line. There is no second syntax to learn, and the template in the skills stays about as long as it is.

- A draft belongs to the specification at the same path in the state the change builds on. Where there is none, it introduces one and needs a title and a Purpose.
- `### Requirement:` under `## MODIFIED Requirements` is an operation when `After` follows, and otherwise only the place of what is nested below it.
- A delta in the earlier format is told apart by the marks under "What marks a delta of the earlier format". It is refused, not completed: nothing in it says what its author started from, and the present text as `Before` would make an outdated delta look current. An earlier delta that only adds is the same as a draft. Only `assign` completes a draft; `validate`, `project` and `consolidate` report it as not completed (owner, 2026-12-22).

### `Before` is compared as text

Exactly, except for the difference between LF and CRLF line endings and for blank lines at the beginning and the end. Spaces at the end of a line, indentation, blank lines inside the text and wrapped lines count. No normalizing of wording: whether two wordings mean the same is not for the script.

Revised by the owner on 2026-12-22. The proposal here ignored spaces at the end of a line, and they can carry meaning in Markdown.

IDs inside `Before` describe the past and are not references: they are not checked, not listed, and no dependency follows from them (owner, 2026-12-22).

### Everything is resolved over the whole collection

The script reads all of `specs/` and, as far as the command needs it, all pending deltas into memory on each run, finds elements by ID there, and writes no index. Projection carries whole changes out on the whole collection, not file by file as today: references and moved files cross files. Finding the specification for a delta goes by the ID in its title line.

The writing that puts everything back when it fails exists in `consolidate`. It becomes one function that `assign` uses too.

### Commands

| Command | New |
| --- | --- |
| `assign <change>` | Completes the deltas of a change |
| `assign <change> --renew <DELTA-…>` | Gives one operation the present content as `Before` and shows both |
| `assign --living` | Adds the missing IDs in `specs/`, and nothing else |
| `validate` without a change | Checks the whole collection |
| `related <ID>` | What refers to an element and what it refers to, in `specs/` and the pending changes |
| `validate <staged unit>` | Reports how much of the unit stands in `specs/`; see "How a staged unit is recognized and reported" |
| `withdraw <staged unit>` | Removes the written part of a unit that stands only in part (D143) |
| `consolidate <staged unit>` | Writes only the specifications of the unit that are missing (D144) |

Two new commands, `assign` and `withdraw`; the rest extends what is there. `status`, `project` and `consolidate` keep their form.

### The instructions

`specification-format.md` defines the grammar and what is checked. The skills that write deltas hold the template of a draft and the two commands, in place of what they say today about names as identity and about repeating a rationale. Skills that only read deltas need nothing about the syntax. "Where the script cannot be run" is removed from the format document, and the sentences that point to it are replaced.

The size budgets stay. A safeguard is not given up for them (D91); where a budget cannot be kept, the owner decides.

`migrate` has 7 bytes left, and the specifications now ask much of it for a unit that was interrupted. What is off its usual path goes into a reference of the skill, `plugin/skills/migrate/references/`, read only when a staging directory is found as a migration is taken up: finishing, withdrawing, giving a unit up, content that differs, and a unit that was written and has lost a specification. `specify` is built this way already, and the tests hold that every reference is named in its skill. The skill itself holds staging, the log with the paths and the entry, the writing and the cleanup, in place of what it says today about writing into `specs/`. Whether that fits the budget shows when it is written.

### Converting Hive's own files

- **Until the last step** the deltas of this change are checked with the script as it is committed before anything in `plugin/` changes, from a worktree outside this one. `plugin/` is unchanged since commit cf95651. The new script would refuse them.
- **Last step of the building, before the evaluation:** all of `specs/` gets its IDs with `assign --living`, the seven deltas of this change are rewritten into the new format, and `assign` completes them.
- **What each `Before` is compared with:** the specification as committed directly before that step. For the six specifications the first deltas target, `git diff cf95651` over their paths has to be empty at that moment, which shows that this is the state they were written against. `specs/tooling/evaluation-verdicts.md` was introduced after cf95651; its delta was written on 2026-12-22 against the file as committed then (D145), and `git log` over its path has to show no later commit that changes the scenario the delta targets. Where either check fails, the `Before` concerned is compared by hand with the state its delta was written against, and the difference is put to the owner.
- **Evaluation fixtures:** the base project first. Overlays that hold a copy of one of its specifications get the same IDs for the same elements, because a case puts them on top of each other. A throwaway script outside the repository does this; only its result is kept. Sources of a migration (`openspec/`) and the fixtures in `docs/research/` stay as they are.

### What the evaluation is run and graded with

Decided under the owner's instruction of 2026-12-22 to keep this small and use what the evaluation tooling has.

- **The earlier version is the worktree of the plan's first task:** its plugin, its runner and its fixtures. A case that exists there is set up and run there.
- **A new case that is run against both versions** is added to the catalog of that worktree as well, as an uncommitted change of that one file: the same request, brief of the user, interventions and assertions, word for word, with the files of the earlier-format fixtures in place of the converted ones. Nothing else in the worktree changes, and `git status` there shows it. The fixtures of the two versions hold the same text apart from the IDs, which the conversion of the fixtures establishes.
- **A run of the earlier version is checked from this repository,** with `check --kept` and `grades --kept`, which take the case as the run kept it. So the checks of today judge both versions.
- **The grader gets the requirements as they stand with the change carried out.** `evals/prepare.py` reads `specs/` of the repository it lies in. It is run from a copy of this repository, outside it, in which `consolidate identify-specification-elements` was carried out, for the runs of both versions. That needs the deltas of this change in the present format, so Hive's own files are converted before the evaluation. The copy is made again when a delta changes afterwards. Nothing is added to `prepare.py`.

### Migrated specifications are staged, completed and consolidated

Agreed by the owner in principle on 2026-12-22 (D132). It revises D27 and holds beyond the change.

`migrate` writes the specifications of one migration unit as drafts of new specifications into a temporary directory. `assign` completes them there, references between them are written once the IDs exist, the result is verified against the source and validated, `consolidate` writes the unit into `specs/`, and the directory is removed. `assign --living` stays as specified and is not limited to named files. A pending change of the source becomes an ordinary folder in `changes/` as before, and `assign` completes its deltas.

Where existing Hive specifications lack IDs, `assign` refuses (D129), and the migration waits for their conversion.

**The directory** (owner, 2026-12-22). `changes/.<name>.hive-migrate/`, beside the log `changes/<name>.hive-migrate.log.md`.

- `Project.folders` leaves out names that begin with a dot, and every list of pending changes comes from it: the status, the check of the whole collection, `related`, and what else changes the same specification. `change_dir` accepts the name, so `assign`, `validate`, `project` and `consolidate` work on the directory. This becomes specified and tested; today it is neither (see `Findings`). The search for IDs in use walks `changes/` with these folders.
- The log is written before the directory, names it, the unit and the path of every specification of the unit, and is deleted only after the directory is gone. What else it holds is under "What the migration log holds". The directory holds one unit and no `idea.md`.
- **Taken up again,** the script's report on the staged deltas says which of three situations it is:

  | Of the staged specifications | It is | Then |
  | --- | --- | --- |
  | none stands in `specs/` | an unfinished conversion | compared with the source again in full, then `validate` and `consolidate` |
  | each stands in `specs/` exactly as its delta gives it | a cleanup that is outstanding | the directory is removed when the other two conditions hold too |
  | anything else: a part stands, one differs | not established | directory and log stay, the user is told what stands where; what they can then decide is under "Withdrawing a unit that stands only in part" and "Finishing a unit that stands only in part" |

- **Removed automatically only when** the name is the one the log names, the directory holds nothing but the deltas of the unit, and each living specification is byte for byte what carrying out its staged delta gives, by the rendering `consolidate` writes with. The script makes that comparison and reports it; the same IDs in `specs/` do not show it. This also holds directly after `consolidate` in the same session.

What holds when the script is cut off is under "What writing several files guarantees".

### What writing several files guarantees

Decided by the owner on 2026-12-22 (D133). The one function `assign` and `consolidate` write through:

- writes and flushes every temporary file before the first one is renamed into place, and deletes files last;
- puts everything back on an ordinary error, on Ctrl-C and on the termination signals the platform lets a process catch, and then ends with the failure;
- removes its temporary files on each of these paths.

No journal, no transaction mechanism, and `consolidate` cannot generally be run again.

| Situation | `assign` and `consolidate` of an ordinary change | A migration unit |
| --- | --- | --- |
| The agent's session stops between two commands | Each command ran completely or not at all. The files say where the work stands | The same. Nothing of the unit is in `specs/` before `consolidate`, and the log names what is staged |
| A write fails with an ordinary error | Every file is put back, the temporary files are removed, the failure is reported | The same |
| Ctrl-C, or a termination signal that can be caught | The same as for an ordinary error | The same |
| The process is killed | Nothing is put back. Each file is the old one or the new one, never a mixture, and a part of the files can be new. Temporary files can stay. `assign` run again completes what is left, because it adds only what lacks. For `consolidate` only the reports of a later run show what happened: starting points that no longer match, places that are taken. Nothing records what the run intended | What is staged and the log are still there. The comparison of content says for each specification of the unit whether it stands in `specs/` exactly as its delta gives it. A part is reported, and nothing is repaired or discarded |
| The machine or the power fails | As when the process is killed. In addition a file that was put in place can be damaged or empty, and flushing does not exclude that on every system | As when the process is killed, and a damaged specification shows as one that differs. Where the staged files or the log are lost or damaged themselves, the state cannot be established |

**Not claimed:** that several files are written atomically without condition, that anything is recovered for certain after a loss of power, that nothing can be lost. **Also remaining:** a second interruption while files are being put back, and evidence somebody removed by hand.

### A migration unit that stands only in part

Decided by the owner on 2026-12-22 (D134). The script reads the directories `changes/.<name>.hive-migrate/` and compares, for each staged delta, the living specification with what carrying out the delta gives. A unit is **affected** when a part of its specifications stands in `specs/`, or one stands there and differs. A unit of which nothing stands, and one that stands completely, are not.

- `status`, for the project and for one change, and `validate` without a change name the affected unit, its directory, and for each specification whether it stands, differs or is missing.
- **The unit is everything staged:** the paths of all its deltas, written or not, and every ID they hold.
- A change does not fit while one of its deltas targets or refers to an ID of the unit, or introduces a specification at one of its paths. The report names the unit. Every other change is judged as usual, and a change that depends on one that does not fit has no projected state, as before.
- Nothing is written anywhere to mark the unit. When the directory is gone, the script knows nothing of it.

What an activity does with the report, reading on and not relying on the unit being complete, is for the specifications.

### Withdrawing a unit that stands only in part

Decided by the owner on 2026-12-22 (D143). It revises "One new command" and D132, which added no operation of the script for a migration. The specifications hold the behavior: `Withdrawing a migration unit`.

`withdraw <staged unit>` is a command of its own. The skill explains, offers and obtains the decision; the script checks and deletes.

- **One run, two passes,** like `assign`. First it reads every staged delta, builds what consolidating it would write, reads the file at that path in `specs/` as bytes and compares. Only when the unit is written in part, with every specification either standing exactly or missing, does it delete, through the function shared with `assign` and `consolidate`. So Ctrl-C and a termination signal that can be caught put the files back, and a killed process leaves fewer specifications of the unit standing, which is the same state or the one aimed at. Run again, it removes the rest, or refuses because nothing stands.
- **It refuses and changes nothing** when the name is not that of a staged unit, when a staged delta is not completed or does not introduce a specification, when a specification differs, and when nothing or all of the unit stands. All of it standing is a migration that was written, and is not reversed.
- **The unit is what is staged:** one specification for each delta in the directory, at the path of the delta. The script does not read the log (D141: only `migrate` reads it).
- **What the script establishes by itself, in the run that deletes:** that the folder is a staged unit by its name; that every staged delta is completed and gives a new specification; for each specification whether it stands exactly, differs or is missing; and so that the unit as staged is written in part and nothing of the written part differs.
- **What only the skill establishes, before it calls the command:** the user's explicit decision; that the directory is the one the log names; that it holds exactly the deltas whose paths the log lists, since the script cannot know of a staged delta somebody removed or added; and that the log holds no entry that the unit was written.
- **So "demonstrably interrupted" rests on both** (owner, 2026-12-22, D144). From the files alone, a unit that was written completely and has lost a specification since cannot be told from an interrupted one. Called directly, outside `migrate`, the command would remove the matching specifications of such a unit. What it removes is then still byte for byte what the migration wrote, and what is staged stays. No further state is kept to close this.
- **Deleted:** the specifications that matched, and a folder under `specs/` that this leaves empty. Nothing in `changes/`.
- **The report** names each specification removed and says that what is staged and the log were not touched.
- **Verification that is planned; no test is written or run yet:** a unit of three with one written is withdrawn; a planted difference in the written one, also one that cannot be seen, makes it refuse with the file still there; an ordinary change, a unit of which nothing stands and one that stands completely are refused; a failing deletion puts back what was deleted. A killed process is covered under "A killed process in a test".

### Finishing a unit that stands only in part

Decided by the owner on 2026-12-22 (D144). The specifications hold the behavior: the scenarios on a staged unit in `Consolidation`.

`consolidate <staged unit>` writes only what is missing. Nothing is withdrawn first.

- **It starts with the function that says where the unit stands.** A specification that differs: refused, nothing changed. Everything stands exactly: it reports that nothing remains to be consolidated, and changes nothing. Nothing stands: the consolidation as for any change.
- **A part stands exactly:** the resulting state is built in memory, the living specifications with the missing specifications of the unit added, and the unit is checked against it as a whole, as `consolidate` checks any change. That includes every reference of every specification of the unit, also of those that already stand: a specification that is byte for byte what its delta gives can still refer to an element outside the unit that has disappeared since, and then the unit is not consistent (owner, 2026-12-22; an earlier version of this design took the comparison of bytes for that check). A reference to an element that a missing specification of the unit supplies leads somewhere in the resulting state and is no fault. Only when the check holds is anything written; otherwise it is refused, with the reference, its file and its element, and nothing is changed.
- **The scope stays the usual one for everything else:** a reference to nothing in a living specification that is no part of the unit does not keep the unit from being finished, and is reported when the whole collection is checked.
- **Only the missing files are in what is written.** A specification that stands is never opened for writing, so a failure that is handled puts back exactly the state before the attempt: the part that stood stays, and what this run wrote is removed. The limits of "What writing several files guarantees" hold: after a killed process more of the unit can stand, which is again a unit written in part.
- **Only for a staged unit,** recognized by its name. For every other change `consolidate` does what it did: a specification that already stands at the path of a new one is reported, also when it is identical.
- **What the skill establishes before it calls it:** the user's decision to finish, the comparison of what is staged with the source, and that the directory holds what the log lists. The script does not know of any of these.
- **Verification that is planned; no test is written or run yet:** a unit of three with one written gets the other two, and the first file is unchanged in bytes and in its modification time; a planted difference makes it refuse with nothing written; a unit that stands completely is reported as such and nothing changes; with the second write made to fail, the file written first is gone again and the one that stood is still there; an ordinary change with an identical specification at the path is still refused.

**A unit the log records as written, of which a specification is missing now** is not an interrupted unit (owner, 2026-12-22, D144). The script reports it as written in part, because it does not read the log. `migrate` sees the entry, does not offer withdrawing, names the missing files, and puts one back only on the user's explicit decision and after a new verification against the source; it then uses the same `consolidate`. A removal that was intended stays. Nothing technical is added for this case.

### How a staged unit is recognized and reported

Decided under the owner's delegation of ordinary details, for D134 and D137.

- **A staged unit** is a folder directly in `changes/` whose name begins with a dot and ends with `.hive-migrate`. `validate <name>` and `withdraw <name>` take that name. Another folder that begins with a dot is worked on as a change, as specified, and is no unit.
- **One function says where a unit stands** and serves `validate <unit>`, `status`, `validate` without a change, the check that holds up a change, and `withdraw`. For each staged delta it gives: stands exactly, differs, missing, or cannot be said because the delta is not completed or does not fit as a new specification by itself. "Exactly" compares the bytes of the file with the UTF-8 bytes of the rendering `consolidate` writes with; the file is not decoded first, so line endings and a byte order mark count.
- **`validate <unit>`** prints that line for each specification and one of the four statements about the unit. Where nothing stands, it goes on to validate the deltas as for a change. Where all stands, it says so and judges nothing further, so nothing is reported as a place that is taken. It ends with status 0 for these two when nothing else is wrong, and with 1 for a unit written in part or with content that differs.
- **A specification that differs** is shown with the report made for a `Before` that no longer matches: both texts, and the kind and place of a difference that cannot be seen. In addition it names a difference in line endings, a byte order mark and bytes that are not UTF-8, which that report does not meet in a `Before`. Whether such a file holds the IDs of the unit, which `migrate` needs for a unit that was written completely and differs, the skill reads from the two files; the report does not say it.

### What the migration log holds

The paths were agreed by the owner on 2026-12-22 (D143); the rest is decided under the delegation of ordinary details, for D141.

- **Before the directory is created:** the name of the directory, what the unit is, and the path under `specs/` of every specification of the unit. The skill compares this list with the files in the directory wherever the specifications ask that the directory holds nothing but the deltas of the unit, and wherever they ask for every expected specification.
- **Directly after `consolidate` reported the unit as written, before the cleanup:** a dated entry that names the unit and repeats the lines the script printed for the files it created.
- Both are entries of the session log as `session-log.md` describes it. Nothing reads them but `migrate` when it takes the migration up again.

### The skill removes the staging directory

Decided under the same delegation. Removing the directory after a unit was written, on giving a unit up, and on discarding what is staged after a unit was written completely with a difference is done by the skill, as `close` deletes a change folder. The directory is not a living specification. Before it, the skill has the script's report on the unit from the same step and has compared the files in the directory with the list in the log. A file that is not on the list is named to the user and stays, and so does the directory.

### Where an ID stands, and when it is damaged

Decided by the owner on 2026-12-22 (D135), for what D131 left to the design.

The ID of a heading stands in square brackets at its end: `### Requirement: Order cancellation [REQ-4F8N2R6D7W3K]`. Two marks, tried in this order, say whether a heading holds an ID or the remains of one:

1. **The last word,** with square brackets around it taken off, begins with `SPEC-`, `REQ-`, `SCN-` or `DELTA-`, in any case of the letters.
2. **The heading ends with a bracketed expression** that holds a complete ID body: exactly 12 characters of uppercase Crockford Base32 in a row, with no letter or digit directly before or after them.

| The heading ends with | Is |
| --- | --- |
| `[REQ-4F8N2R6D7W3K]` on a requirement: brackets, the prefix of the right kind, a hyphen, 12 characters of the alphabet | identified |
| `[REQ-4F8N2R6D7W3]`, `[req-4f8n2r6d7w3k]`, `[REQ-4F8N2R6D7W3O]`, `REQ-4F8N2R6D7W3K`, `[REQ-4F8N2R6D7W3K`, `[SCN-4F8N2R6D7W3K]` on a requirement | damaged, by the first mark |
| `[4F8N2R6D7W3K]`, `[RQE-4F8N2R6D7W3K]`, `[REQ 4F8N2R6D7W3K]`, and also `[PAYMENTSTATE]` | damaged, by the second mark |
| `[EU]`, `[2024]`, `[HTTP-503]`, `[B2B]`, `PAYMENTSTATE`, `202612221430` | part of the name: without an ID |

The right kind is `SPEC-` for the title of a living specification, `REQ-` for a requirement, `SCN-` for a scenario, `DELTA-` for an operation, and in a delta the living kind for a heading that only says where operations belong.

Damaged is reported and left exactly as it is. Without an ID is what `assign --living` adds one to, and what stops the commands for a change (D129).

**What is not recognized,** and then reads as a heading without an ID: an ID damaged in its prefix and in its body (`[RQE-4F8N2R]`); one that lost its prefix and its brackets (`4F8N2R6D7W3K`), or its prefix and its upper case; one that is not at the end of the heading. Such a heading stops the commands for a change, and `assign --living` would add a new ID beside the remains. It lists every heading it adds to, and a reference to the old ID is then reported as leading to nothing. **Taken for damaged although it may be a name:** a bracketed ending of exactly 12 such characters. It has to be written differently.

In running text, brackets are a reference when what they hold begins with one of the four prefixes and a hyphen. It then has to be well-formed and name a specification, a requirement or a scenario. Other brackets, such as a Markdown link, are text. `Creates`, `Target` and `Depends on` hold IDs without brackets, well-formed and of the kind the line asks for.

### How `Before` is written and read

Decided under the owner's delegation of ordinary details, and by the owner where D136 is named.

- **Written:** each line of the text with `> ` before it, an empty line as `>` alone. **Read:** the `>` and one space after it, where there is one, are taken off, as CommonMark reads a quotation. So indentation, spaces at the end of a line and a line that holds only spaces come back character for character. The quotation ends at the first line that does not begin with `>`.
- The script writes a text on the line of its label only when it is one line and neither begins nor ends with a space; otherwise the quotation.
- **Nothing is done against an editor that removes spaces at the end of a line** (owner, 2026-12-22, D136): no encoding, no further metadata, no checksum, and the settings of an editor are neither inspected nor changed. When such an editor saves a delta, the starting point no longer matches and is reported with the kind of difference. The format document says, where `Before` is defined, that these spaces count and that an editor which removes them changes the starting point.
- **What a match shows:** that the two texts as they are now are equal by the agreed rules. It does not show that `Before` is still what it was when it was written. An editor that removes the same spaces from the living specification and from `Before` leaves two equal texts although the original text has changed. Accepted.
- **A difference in whitespace never renews a starting point.** `--renew` is asked for explicitly, for one operation, after the user has decided.
- **The report** shows both texts. For each pair of lines that differ, it adds the line and the column of the first difference when one of the two characters there is a space, a tab, the end of the line or a character that is not printed, and names it (`unicodedata`). A blank line that only one of the texts has is reported with the line it follows. Lines are paired with `difflib`.

### What marks a delta of the earlier format

Decided under the same delegation. An operation without a `DELTA-` ID is in the earlier format when it holds `**To**:` or `**Reason**:`, with the colon outside the bold as the earlier format wrote them, when it stands under `## REMOVED Capability`, or when text follows a heading under `MODIFIED` without `**After:**`. The present labels have the colon inside: `**Before:**`, `**After:**`, `**Reason:**`. This recognizes an earlier removal, which no other mark shows.

- An operation that has its `DELTA-` ID is in the present format, whatever its labels say; a wrong label there is a malformed operation.
- One such operation makes the file a delta of the earlier format (D129). The report names the mark and its line, so that somebody who has just written `**Reason**:` in a fresh draft sees the slip.
- The script cannot tell that slip from a delta written long ago. That an earlier delta is not rewritten to get past this stays with the activities, as the specifications say.

### One parser for a draft and a completed delta

Decided under the same delegation. The parser reads both and records for each operation what completing would add: the ID of the operation, `Creates` or `Target`, `Before`, the IDs of what it introduces, and the title line of an existing specification.

- `assign` adds what is recorded as lacking and nothing else. So a delta that was extended after it was completed gets only the new parts.
- `validate`, `project`, `consolidate` and `status` report a delta in which anything is lacking as not completed, with the operations and with `assign <change>` as what completes it. They do not carry the change out and judge nothing further in that delta. A change that depends on it has no projected state.
- An operation that lacks `After`, a reason or a normative statement is malformed and not a draft: `assign` cannot complete it and, as agreed, then changes no file.

### What the commands do before they judge or write

Decided under the same delegation, for D129.

- **One check at the start** of `assign <change>`, with or without `--renew`, of `validate <change>`, `project` and `consolidate`: when the change has delta files and a living specification lacks an ID, the specifications are listed and the command ends with status 1. `status`, `related`, `validate` without a change and `assign --living` do not run it; the first and the third say that the changes wait.
- **A living specification** is every `.md` file under `specs/`. It lacks an ID when its title, a requirement or a scenario is without one in the sense of the table above. A damaged ID does not count.
- **`assign` works in two passes.** It reads every delta of the change and collects every problem. With any problem it prints them all and writes nothing. Otherwise it builds every new file in memory and writes them through the function shared with `consolidate`, which puts everything back when writing fails.

### Which state a reference is resolved against

Settled by D130 and recorded here for the plan. A reference in the `Reason` of a removal is looked up in the IDs of two states together: what the change starts from, with its prerequisites carried out, and the projected state. Every other reference is looked up in the projected state only. In both cases the order is: well-formed and of the right kind, held by one element only in the whole collection, found, and where it is not found, whether a pending change that is not depended on introduces it.

### A killed process in a test

Decided by the owner on 2026-12-22 (D146). It corrects what this design said before, that a killed process cannot be brought about in a test.

- **A separate process and SIGKILL,** as `tests/tooling/test_eval_interventions.py` does for the runner. The test starts a second Python process that loads the script and calls its `main` for `consolidate <staged unit>`. In that process, and only there, the test's own code wraps `os.replace`: after the first file of the unit is in place it creates a marker file and waits. The test waits for the marker and kills the process. Nothing is added to the script for this: no hook, no environment variable, no option.
- **That it is deterministic rests on D133:** every temporary file is written before the first one is put in place, so the kill always falls after exactly one specification of the unit stands and before the others do.
- **Then a fresh process, with the script as it is,** reads the project: `validate <unit>` reports the unit as written in part with each specification as standing or missing, `status` and `validate` without a change name it, a change that touches the unit does not fit and an unrelated one does, the file that stands is byte for byte what its delta gives, temporary files that stayed are not taken for specifications, and both ways out work from the staged deltas alone: `consolidate <unit>` writes the rest, and in a second copy `withdraw <unit>` removes what stands.
- **Where signals of this kind do not exist** the test is skipped with that reason, and "skipped" is reported as not checked.
- **A failure of the machine or the power** cannot be brought about this way and stays not checked.

### The exception for the format document goes, the general rule stays

Decided by the owner on 2026-12-22 (D145).

- `format_reference` in `evals/checks.py` no longer looks for a failed call of the script. A read of the format document that the record shows is a violation, whatever came before it. An access that cannot be established, such as a shell command that may have read it, stays unknown.
- **The distinction it used becomes a function of its own** in `evals/checks.py`: whether a call of a tool could not be started, or ran and reported a problem (`START_FAILURE` and the empty output). It has a consumer in the evaluations: the check of the new `specify` case in which Python cannot be run (owner, 2026-12-22, who asked that the rule be covered by more than a function its own tests call). That case expects the draft to stay without IDs and the definition to stay open, and that is right only when the script could not be used. The check reads the calls of the script from the record: where one could not be started, the exception applies and the draft without IDs is what is expected; where every call ran, also one that reported a problem, the exception does not apply and a draft left without IDs fails the assertion; where the record shows no call, it cannot be established and the outcome is unknown. This is also the only evidence that the manual intervention of the case took effect, which the runner does not verify. The function is tested on both sides by itself as well, and the check against a planted record of each of the three kinds.
- **What this does not give:** the consumer lives in one case, and that case depends on a step carried out by hand. No other check has such an exception at present.
- The table of `evals/results.md` that names the tests for this scenario is brought in line.

## Findings

- Every heading becomes about 20 characters longer, and a delta holds the old text beside the new one. What agents read grows by that. It is measured with the evaluations.
- `Project.folders` leaves out a folder in `changes/` or `ideas/` whose name begins with a dot, while a command that names such a folder works on it. Tried on 2026-12-22 with the script as it is: `consolidate` carried out a folder `.unit.hive-migrate`, and `status` did not list it. No specification states this and no test holds it.
- `consolidate` puts the files back only when writing raises an ordinary error. Tried on 2026-12-22 with three new specifications and the second `os.replace` made to fail: with `OSError` nothing of them stayed in `specs/`, but the temporary file `.hive-….tmp` did; with `KeyboardInterrupt`, which `except Exception` does not catch, the first specification stayed and nothing was put back. A process that is killed puts nothing back either.

## Open Questions

None
