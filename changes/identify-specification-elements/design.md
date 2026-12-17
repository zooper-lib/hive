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

**Where statement and rationale part.** Below the heading of a requirement come the statement, the optional `**References:**` list and the optional `**Rationale:**`. The rationale reaches from its label to the first scenario, everything before it is the statement. A `References` list after the rationale is reported.

### A draft is the same format without what the script fills in

The agent writes headings with names, `After`, `Reason` and `Depends on`. The script adds the IDs, `Creates`, `Target`, `Before`, and for an existing specification the title line. There is no second syntax to learn, and the template in the skills stays about as long as it is.

- A draft belongs to the specification at the same path in the state the change builds on. Where there is none, it introduces one and needs a title and a Purpose.
- `### Requirement:` under `## MODIFIED Requirements` is an operation when `After` follows, and otherwise only the place of what is nested below it.
- A delta in the earlier format is told apart by `**To**:`, `## REMOVED Capability` or new text without `After`. It is refused, not completed: nothing in it says what its author started from, and the present text as `Before` would make an outdated delta look current. An earlier delta that only adds is the same as a draft.

### `Before` is compared as text

Exactly, except for spaces at the end of a line and blank lines at the beginning and the end. No normalizing of wrapped lines or wording: whether two wordings mean the same is not for the script.

IDs inside `Before` describe the past and are not references.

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

One new command; the rest extends what is there. `status`, `project` and `consolidate` keep their form.

### The instructions

`specification-format.md` defines the grammar and what is checked. The skills that write deltas hold the template of a draft and the two commands, in place of what they say today about names as identity and about repeating a rationale. Skills that only read deltas need nothing about the syntax. "Where the script cannot be run" is removed from the format document, and the sentences that point to it are replaced.

The size budgets stay. A safeguard is not given up for them (D91); where a budget cannot be kept, the owner decides.

### Converting Hive's own files

- **Until the last step** the deltas of this change are checked with the script as it was at commit cf95651, from a copy outside the repository. The new script would refuse them.
- **Last step:** `specs/` gets its IDs with `assign --living`, the deltas of this change are rewritten into the new format, and `assign` completes them. Their `Before` is compared with `specs/` at cf95651, the state they were written against.
- **Evaluation fixtures:** the base project first. Overlays that hold a copy of one of its specifications get the same IDs for the same elements, because a case puts them on top of each other. A throwaway script outside the repository does this; only its result is kept. Sources of a migration (`openspec/`) and the fixtures in `docs/research/` stay as they are.

## Findings

- Every heading becomes about 20 characters longer, and a delta holds the old text beside the new one. What agents read grows by that. It is measured with the evaluations.

## Open Questions

- **How do specifications that `migrate` converts get their IDs?** The instructions above cover the skills that write deltas. `migrate` writes finished specifications straight into `specs/`, and only `assign --living` gives IDs there. It adds them to every specification that lacks them, so in a project that already has Hive specifications without IDs, a migration would convert those on the way. `idea.md` excludes that. Possible: `assign --living` can be limited to named files, which also changes the scenario `Living specifications without IDs`; or `migrate` stops and tells the user when `specs/` already holds specifications without IDs, which needs no change to the command and holds up the migration until they are converted. Recommendation: limit it to named files. It is a small addition, and `migrate` then touches only what it wrote.
