# Where the Python tool can be divided

[Investigation 18](README.md), 2027-01-02. Static reading of the 4,291-line version described there. The observations describe the existing code. The boundaries below are proposals for discussion.

## A projection crosses three apparent file boundaries

A request for the requirements of a change can involve a prerequisite, a partially written migration and a failed projection. Tracing this path reveals more about what belongs together than counting lines.

1. [Project.declared and depends_on](../../../plugin/scripts/hive.py#L1949) read the names in the change's `idea.md` and also look up the owners of delta IDs in `Depends on`. Reading one section is a document operation. Resolving the relationship requires the other changes.
2. [Project.base and carry_out](../../../plugin/scripts/hive.py#L2016) establish the starting state and apply prerequisite changes in order. [Carrying.run](../../../plugin/scripts/hive.py#L1238) resolves targets, compares prior text, applies operations and checks the result. It returns the resulting state only when no delta has problems. These checks and the calculation of the resulting text use the same interpretation of a delta.
3. [Carrying](../../../plugin/scripts/hive.py#L1225) asks the project about partial migration units. [check_units](../../../plugin/scripts/hive.py#L1613) uses their IDs, paths and changed purposes. In the other direction, [Unit.without](../../../plugin/scripts/hive.py#L1736) uses `Carrying.locate` and `Carrying.apply` to undo additions in memory. [Consolidation](../../../plugin/scripts/hive.py#L2671) can then check the entire unit against the reconstructed state. This is a two-way dependency between responsibilities. It is not evidence of an infinite call or an existing import error.
4. [Overview](../../../plugin/scripts/hive.py#L2470) can report the living collection with affected entries marked when projection fails. [Consolidation](../../../plugin/scripts/hive.py#L2661) refuses outstanding prerequisites and normally checks against living files alone. Neither is interchangeable with the state used for planning.

The practical split is between applying an operation to a known specification and deciding which state and constraints to use. Migration can reuse the former. A caller can supply the latter, including the facts about partial units. Splitting the current class names into three files without addressing who supplies those facts would preserve the coupling.

## What belongs to the project

[Project](../../../plugin/scripts/hive.py#L1835) currently locates files, reads exact or normalized text, overlays proposed contents, caches parsed state, indexes operations, resolves dependencies and computes projections. [Conversion](../../../plugin/scripts/hive.py#L3465) uses the overlay to inspect a proposed result before writing it. Treating every read as a fresh read from disk would lose that behavior. Reusing a cached view after a write could instead miss a changed source. A useful project view has a defined lifetime and identifies the inputs it represents. This does not require a permanent index or another copy of project state.

## A task read is smaller than a status report

[Status](../../../plugin/scripts/hive.py#L3986) examines living IDs, staged migrations and earlier references even for a named change. [describe](../../../plugin/scripts/hive.py#L3882) first extracts local facts, then combines them with dependencies, projections and overlaps with other changes. These are legitimate parts of [the status request](../../../specs/product/tooling/specification-tooling.md#L294). A request for the text of a task in a known file needs none of the cross-project comparison. A dedicated reader could supply both the local part of status and an exact extract. Filtering the final status JSON cannot recover text it discarded.

The same distinction matters for editing. [split_at](../../../plugin/scripts/hive.py#L140) keeps the position of each heading. [sections](../../../plugin/scripts/hive.py#L2052) collapses them into a dictionary by heading text. Two sections with the same heading would leave only the last one accessible there. [read_tasks](../../../plugin/scripts/hive.py#L3829) keeps flags and labels. A summary built this way cannot identify every position to preserve or flag an ambiguous edit. This is a static consequence of the representation. No incident involving duplicate sections was established.

For a task reopening, the activity chooses the affected task, reason and date. A task reader can retain the full source range, including extra checks and free notes. An edit can then target just the checkbox and evidence, preserving the other bytes. The [task template](../../../plugin/skills/plan/SKILL.md#3-write-the-tasks) shows an ordinal. Replanning can change which task occupies that position. The ordinal alone would be a weak basis for an edit prepared against an earlier version. A check against the earlier source could address that risk without assigning every task a permanent ID. The exact safeguard is open.

The [evaluation reader](../../../evals/checks.py#L454) has a different purpose. It indexes numbered tasks, retains indented lines and collects repeated values for three keys. It can help identify edge cases. Having an evaluation use the very parser whose omissions it is meant to detect would risk the same omission on both sides.

## What a safe write can and cannot do

[write_files](../../../plugin/scripts/hive.py#L417) stages replacement bytes, replaces files, deletes last, verifies the result and attempts restoration on caught failures. An uncatchable kill can leave partial work. Its input consists of paths and the requested new contents or deletions. It has no argument for the version on which the caller based a decision. Saving the current bytes before replacement cannot establish that they are the ones the agent reviewed.

[Conversion](../../../plugin/scripts/hive.py#L3762) checks its prepared inputs and approved result before asking for a write. [Putting a consolidation back](../../../plugin/scripts/hive.py#L2780) checks the current files against the consolidated result. [Withdrawal](../../../plugin/scripts/hive.py#L2837) concerns the part of a staged migration already present. Each operation knows what it can safely undo. A shared writer can provide file protection without deciding which changes are authorized. A pre-write comparison alone also leaves a window for concurrent edits. No guarantee of simultaneous writers follows from this reading.

## Candidate responsibilities

The following groups describe ownership. They do not prescribe a directory tree or a file per row.

| Responsibility | Owns | Consumers or examples |
| --- | --- | --- |
| Specification and delta text | Headings, IDs, statements, scenarios, rationale, references, original text and rendering | Exact requirement reads, completion of deltas, conversion |
| Work recorded in Markdown | Sections and entries in ideas, design and tasks, including source positions, checks and evidence | A single task, open questions, findings, selected edits, local facts for status |
| Project view | Locations, exact reads, optional proposed text, lifetime of cached inputs | Both document readers and checking a proposed conversion |
| Relationships and resulting specifications | Resolving references and prerequisites, selecting a base, applying changes with diagnostics | Validation, overview, projection, consolidation and the cross-project part of status |
| Operations that change files | What a particular edit, consolidation, migration recovery or format upgrade is allowed to change and how to verify it | Operations supply a precise change to a shared file writer. The writer owns replacement and mechanical recovery. |
| Command interface | Argument handling, calling the required operations, human or structured output and exit status | All nine commands and any future targeted reads |

An operation can consume several groups. Keeping related logic together means that `validate`, `project` and `consolidate` can ask the same calculation about different starting states. A question about a local task can stay local. A request for the best next activity still belongs to a skill.

## First boundary worth discussing

One public command with private Python modules fits both paths. The lowest-coupling candidate is reading work recorded in Markdown. The local facts inside `describe` can be separated from its project-wide calculations without first redesigning projection, migration or the CLI. A read of one entry could serve the skill and the existing summary. A separate decision would be required to expand what the CLI returns or edits. A wholesale rearrangement of all 4,291 lines is unnecessary to try this boundary.

The same separation would help step 6 only after the project can unambiguously express the fact being looked up. Preserving both questions in a mixed `idea.md` is a document concern. Which one belongs to `bootstrap`, what the user confirmed and whether work may continue are distinct questions. Moving code cannot settle them.
