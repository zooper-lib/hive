# Identify specification elements

## What and why

A specification, a requirement and a scenario are addressed today by path and name, and a delta carries only the new text. Two faults follow, both reproduced with the script (`ideas/specification-model/idea.md`, "What the repository shows"): a change can silently overwrite what another change introduced, and a modification can silently drop a restriction nobody meant to remove. Moving or renaming something also breaks every delta and every reference that names it.

This change gives every element a permanent identity, lets specifications refer to each other by it, and makes a delta state what it expects to find.

Second of three changes from the idea `specification-model`. The source is its `handover.md`, sections 7, 9, 10, 11, 12.1 to 12.3, 12.5 to 12.7, 21 to 23, 25 and 26, and the parts of 24, 27 and 28 that concern them.

## Scope

Decided by the owner (handover, section 30, and the decisions of 2026-12-16 in `ideas/specification-model/idea.md`):

- **Identities.** Specifications, requirements, scenarios and delta operations each have an ID: `SPEC-`, `REQ-`, `SCN-` or `DELTA-` and 12 random characters in uppercase Crockford Base32. It says nothing about name, place or state, and never changes when an element is renamed, moved or reworded. The permanent ID exists from the first definition on, also in a delta. The ID of a living element stands in its heading, that of an operation in the heading of the operation.
- **The script writes them.** The agent writes headings with names only. The script adds the missing IDs, finds the target by its name and fills in `Before`. What it cannot assign without guessing it reports.
- **References.** `[REQ-…]` with an optional title before it, one syntax for binding and informative references; the surrounding sentence says which it is. An optional `**References:**` list holds informative ones. No types of relationship, no registry, no index.
- **Deltas.** `Creates`, `Target`, `Before`, `After`, `Reason` and `Depends on`, for every operation listed in section 23 of the handover except recording `Applied`. New against today: changing the title of a specification, and operations on a rationale of its own. The target is found by its ID, whatever the path of the delta file.
- **Starting state.** A delta whose `Before` is not what the specification holds does not fit. `Before` is filled in once and never renewed silently.
- **Dependencies.** An operation can depend on an operation of another change, and the dependency between the changes is derived from it. Dependencies declared in `idea.md` remain. Cycles are found over both. An operation that is named and no longer exists never counts as fulfilled by itself: the script reports what can be read, whether the target exists and `Before` matches, and the activity or the user concludes.
- **Conversion.** Hive's own specifications and the evaluation fixtures are converted with the script. There is one format afterwards, not two.
- **Documentation** for users, and the design decisions this revises (D2, D3, D4, D13, D14, D15, D46, and D67 in what the script does).

Confirmed by the owner on 2026-12-16:

- The check can run without naming a change. It then covers `specs/` and all pending changes: missing and duplicate IDs, references to nothing.
- An ID in inline code or a code block is text, not a reference.
- IDs in `idea.md`, `design.md` and `tasks.md` are not checked, because they can name an operation of a change closed since. They are found when searching for an ID.
- A delta that refers to something only another pending change introduces, without depending on it, does not fit. The report names the operation that introduces it. The script never declares the dependency.
- Names stay unique within their specification or requirement.
- A delta whose specification was moved still fits, and the report mentions it. Where another specification already stands at the place of a new one, that is reported and nothing is overwritten.
- In conversation an element is called by its name, with a short explanation of what it says. The ID can stand beside it for looking it up, and never stands alone.
- A rationale stays when only the statement of its requirement changes. Whoever writes the change checks whether the reason still fits the new rule, and tells the user when it does not.
- When a rule was changed by somebody else since a delta for it was written, the agent does not correct the delta on its own, also not when both changes seem to hold together. It tells the user what the delta expected, what holds now and what the delta wants, and discusses with them what is to hold. Only then is the delta revised.
- Python is required to finish a change that alters specifications. Exploring, discussing and drafting go on without it. IDs, `Before` and consolidation wait until the script can be run, and the user is told at the start. The procedure by hand is dropped.

Decided by the owner on 2026-12-22, on the four questions found while planning:

- **An ID inside `Before` is not a reference.** `Before` is the starting state an operation expects. An ID in it is compared as part of that text. It is not checked, is listed neither as what the operation refers to nor as a place that refers to the element, and neither needs nor creates a dependency. Every reference in the specifications as they stand with the change carried out is checked as agreed.
- **Nothing in an earlier format is converted without being asked.** A specification without IDs is reported. A delta that is recognizably in the earlier format and modifies, renames or removes something is reported, and no `Before` is made for it from what the specification holds now. A delta that only adds and has the form of a draft is a draft, and the checks of identities, unique names and a place that is taken hold for it.
- **Only `assign` completes a draft.** `validate`, `project` and `consolidate` report a draft as not completed and add nothing to it.
- **`Before` is compared exactly.** Only two differences do not count: LF against CRLF line endings, and blank lines at the beginning and the end. Spaces at the end of a line, indentation, blank lines inside the text and line wrapping count. This revises what `design.md` proposed, which ignored spaces at the end of a line: they can carry meaning in Markdown.
- **The order in a requirement is statement, `**References:**` list, rationale, scenarios,** the list and the rationale each optional. A list in another place is reported, in a living specification and in a delta. A delta that would put one there does not fit. Nothing is moved automatically. A single reference in the sentences of a rationale stays valid.

Decided by the owner on 2026-12-22, on what the four decisions left open:

- **Completing is atomic for the whole change.** If any delta cannot be completed, no file is changed, and every problem that can be identified is reported. Whether a delta only adds is judged for the file: one modification, rename or removal in the earlier format among additions makes the whole delta ineligible. Putting every file back when writing fails stays as agreed.
- **One format in regular operation.** While any living specification lacks the IDs it needs, a change with delta specifications cannot be completed, validated, projected or consolidated, also when it does not target that specification. This holds for `assign <change>` too. Exploring, discussing, reading, drafting, the status, the search for related changes and the check of the whole collection stay available, a change without delta specifications is treated as before, and the explicit conversion stays available. The reason: a specification that seems unrelated can refer to others by title and path, as the earlier format did, and a check by ID cannot show that it is unaffected. The conversion once is accepted for one format, simpler tooling and reliable checks.
- **Blank lines at the boundaries of `Before`** include lines that hold only spaces or tabs, as in CommonMark. Blank lines inside the text count, with what they hold.
- **A difference that cannot be seen** is reported with its kind and its place.
- **`related <change>` stays a search of text** and can find text inside `Before`. Such a match shows neither a reference nor a dependency. `related <ID>` lists references.
- **A `**References:**` list inside a scenario or in the Purpose is in the wrong place too.** Single references in their sentences are permitted.
- **Activities do not get around the explicit conversion:** they neither rewrite an earlier delta themselves nor make a starting point from the present text.
- **A list that was already in the wrong place in text a change does not rewrite does not hold that change up.** The check of the whole collection reports it.
- **A reference in the `Reason` of a removal may lead to the starting state or to the result** (owner, 2026-12-22, after the case was examined). The starting state includes the declared prerequisites, the result is the projected state. So a reason can name its own target, an element removed with it, and a replacement from the same change or from a prerequisite. An unknown ID is still reported, and so is an element that only an undeclared pending change introduces; the script never declares a dependency. `Before` stays excluded entirely: it records an existing state mechanically, while a reason is written by its author and can state a relationship. The check establishes identity and existence, not that the explanation is right.
- **An ambiguous ID is never accepted** as what an operation assigns, targets, refers to or depends on, also when the other element with the same ID stands in a specification the change does not otherwise concern. Asked for by the owner on 2026-12-22; the deltas held this for targets and not for references.
- **A missing ID and a damaged one are different things** (owner, 2026-12-22). A missing ID stops regular work in the whole project, as decided above. A malformed ID, or one of the wrong kind, is a fault of that element alone: the check of the whole collection reports it, and it does not hold up a change that does not use the element. But no invalid identity is ever accepted where an operation assigns, targets, refers to or depends on it, also in the `Reason` of a removal: an ID has to exist, be well-formed, be of the right kind and be unambiguous. `assign --living` does not treat a damaged ID as missing and never puts a new one in its place: the original may be referred to elsewhere. The fault is reported, the content stays, and nothing is guessed.

Decided by the owner on 2026-12-22, on how `migrate` works with IDs (D132):

- **A converted specification is staged, completed and consolidated.** `migrate` writes it as a draft of a new specification into a temporary directory, `assign` completes it there, it is verified against the source, and `consolidate` writes it into `specs/`. Nothing a team already works by becomes a proposal by that.
- **Existing Hive specifications that lack IDs are converted before a migration can proceed.**
- **The temporary directory is not a pending change.** `next`, the status and the other activities do not treat it as one, and a migration gets no product definition, plan or closing.
- **A migration that is taken up again verifies what is staged against the source again** before it is consolidated.
- **The directory is removed only when it is established that it belongs to the migration and holds no work that is not accounted for.**
- **The directory is `changes/.<name>.hive-migrate/`,** beside the session log of the migration. The log is mandatory while anything is staged: written before the directory, kept until what is staged is safely accounted for. One migration unit is staged at a time. The IDs of staged drafts count as in use when a new one is generated.
- **Taken up again, two situations are told apart.** An unfinished conversion is verified against the source again before it is consolidated. After a successful consolidation with the cleanup outstanding, the directory is removed automatically only when its name is the one the log names, it holds nothing but the deltas of the unit, and every living specification is exactly what carrying out its staged delta gives. That the same IDs stand in `specs/` is not enough. Where this cannot be established, the directory and the log stay and the user is told.

Decided by the owner on 2026-12-22, on a migration unit that stands in `specs/` only in part (D134) and on IDs in headings (D135):

- **An incomplete or inconsistent migration unit is reported** in the status, for the project and for one change, and in the check of the whole collection.
- **A change that targets or refers to a specification or an element of that unit waits,** and no other change may take the path of a specification of the unit that is not written yet. Independent changes go on, and the rules for a prerequisite whose deltas do not fit stay.
- **Activities may read and investigate the affected specifications,** and do not rely on the unit being complete.
- **A heading holds an ID or the remains of one** when its last word begins with a known prefix, or when it ends with brackets that hold a complete body of 12 ID characters. A word without brackets is never damaged for holding 12 such characters, and `[EU]`, `[2024]`, `[HTTP-503]` and `[B2B]` stay parts of names. A bracketed ending that cannot be told from an ID without its prefix counts as possibly damaged.
- **`Before` stays a plain quotation** (D136). A difference in spaces at the end of a line is reported like any other and never renews a starting point; renewing stays explicit and the user's decision. A match shows that the two texts as they are now are equal by the agreed rules, and not that `Before` is unchanged since it was written.

Decided by the owner on 2026-12-22, on three points `specify` put to them (D137):

- **`assign --living` reports every heading it gives an ID to,** grouped by file, with the name and the ID. A long report on a first conversion is accepted. No further report or registry is kept.
- **The two marks of D135 stand in the tooling specification,** with the agreed cases, because they decide whether an identity is assigned or preserved. The format document says the same, and how they are recognized in code is for the design.
- **The comparison of content is reported when the staging directory is validated by name.** The report tells apart a unit that can be consolidated, one that stands completely and awaits its cleanup, one written in part, and one with content that differs. A unit that stands completely is not presented as needing another consolidation. The comparison is byte for byte, as the design says, so that a difference nobody can see keeps the directory.
- **The narrowed guarantees of `Consolidation` and of `Only verified conversions enter the specifications` agree with D133.**

Decided by the owner on 2026-12-22, on a migration unit written only in part (D138):

- **`migrate` offers to finish it or to withdraw it, each only on the user's explicit decision.** Finishing is recommended where what is staged can still be verified against the source.
- **Finishing** verifies what is staged against the source again, establishes that the whole unit is consistent, and completes it only when the verification that applies holds.
- **Withdrawing** removes only the written part that demonstrably belongs to the interrupted migration, by the comparison byte for byte (D132, D137). Other work and the source are untouched, and what is staged and the log stay for a later attempt.
- **Without a decision** the state stays, with the restrictions of D134.
- **Only for an interrupted unit.** It is no general way of rolling back and does not reverse a completed migration.
- **How the recovery is carried out is for the design.** It does not need the Git history.

Decided by the owner on 2026-12-22, on giving a unit up (D139) and on content that differs (D140):

- **A staged unit can be given up on the user's explicit decision** when the script establishes that none of its specifications stands in `specs/`. The user is told what is discarded. The decision covers the staged conversion only, not other files or work that is not accounted for. The unit is reported as unmigrated with the reason, and the next unit can be staged. Withdrawing and giving up stay distinct. No further directory, parked state or lifecycle.
- **Where a specification in `specs/` differs from what is staged, `migrate` changes neither text.** It shows and explains the differences, also those that cannot be seen, keeps established facts apart from possible causes, explains the ways to resolve it and recommends one where justified, keeps both versions while it is unresolved, and assesses the unit again afterwards.
- **No general conflict resolution, merging or choosing of a version in `migrate`.** Text from `specs/` is never taken into what is staged: resolving a difference must not produce the evidence that authorizes a deletion. What D27 protects, established Hive specifications and unrelated work, stays protected.
- **Where it is established that the unit was written completely and only the cleanup remains,** the living specifications stay and the user can explicitly discard the staged conversion after seeing the differences. That every expected file is there does not establish it.

Decided by the owner on 2026-12-22, on the last two points of recovery (D141) and on documentation for users (D142):

- **A correction the user wants to keep, in a unit written only in part.** `migrate` recommends: the user keeps the correction aside and restores the migrated text themselves, the migration is completed and verified, and the correction is made through an ordinary change. It explains the consequences and the additional work, and does not restore the text itself.
- **That a unit was written completely before** is established, for the case of content that differs, by an entry in the session log of the migration that the script reported the unit as written, made directly after that report and before the cleanup, together with every expected specification standing with its IDs. Without it the difference stays unresolved. The log stays temporary supporting evidence: no registry, journal, further status file or lifecycle state.
- **The automatic cleanup stays as agreed** when everything matches byte for byte and the other safeguards hold, also when the entry was never written.
- **A guide to migration for users is part of this change,** provisionally `docs/user-guide/skills/migrate.md`: normal use, prerequisites, interruption, taking a migration up again, finishing, withdrawing, giving a staged conversion up, content that differs, what happens to the source, and the limits, with practical examples. The living specifications stay authoritative. Documentation for users is kept apart from the plugin's instructions, the specifications and the design records.

Decided by the owner on 2026-12-22, on how a unit is withdrawn and finished (D143, D144):

- **The script withdraws an interrupted migration unit,** with a dedicated, narrow command. It works only on a staged unit of which a part stands in `specs/` exactly as staged and the rest is missing, takes the specifications of the unit from the staged deltas, compares each byte for byte in the run that removes, and refuses the whole withdrawal, changing nothing, where a specification differs, where nothing or all of the unit stands, or where what is staged cannot be judged. It removes only what matched and leaves the staging directory, the log, the source and unrelated work. It writes with the guarantees and limits already agreed for writing several files. It is no rollback, does not work on an ordinary change and does not reverse a completed migration. This revises D132, which added no operation of the script for a migration.
- **What the script establishes and what the skill establishes are kept apart.** The script does not read the migration log. It establishes what the files show. The user's decision, that the directory is the one the log names and holds what the log lists, and that the log holds no entry that the unit was written, are established by the skill before it asks the script.
- **The migration log names the expected path of every specification of the unit.**
- **`consolidate` on a staged migration unit writes only the missing specifications** and leaves every specification that stands byte for byte untouched. The whole resulting unit is validated before anything is written. Where a specification differs it is refused and nothing is changed; where the whole unit stands it is reported that nothing remains to be consolidated. A failure that is handled leaves the state as it was directly before the attempt. Only for a staged migration unit: an ordinary change is consolidated as before. Finishing does not withdraw first.
- **A unit the log records as written, of which a specification is missing now, is not an interrupted unit.** Withdrawing is not offered. The user is told that it was written, and which files are missing. Putting one back needs their explicit decision and a new verification against the source. A removal that was intended stays, and the user, told what is missing and what is discarded, can explicitly discard the staged conversion, with the safeguards for the directory and for unrelated work as for giving a unit up.
- **While the script reports such a unit as incomplete, the restrictions of D134 hold,** and independent changes go on.
- **A missing entry shows nothing** (D141): that the log holds no entry that the unit was written does not show that it was never written completely.
- **No further recovery mechanism and no further persistent state.**

Decided by the owner on 2026-12-22, on reading the format document when the script cannot be run (D145):

- **The exception is removed.** Opening the format document after a call of the script failed was allowed so that a delta could be validated by hand, and validation by hand is dropped. That the script cannot be run does not by itself justify opening the format document.
- **What a skill names stays.** Where a skill sends the agent to the format document for a format operation outside its templates, reading it there is as legitimate as before.
- **In the `specify` cases `direct-start` and `rationale-and-shared-rule` the templates are sufficient.** Their assertions and the check `format_reference` lose the exception. The check keeps apart a read that is certain, which is a violation, and an access that cannot be established from the evidence.
- **The general rule of the evaluation verdicts stays:** a tool that could not be used is kept apart from one that ran and reported a problem (`Tool that ran and reported a problem` in `specs/tooling/evaluation-verdicts.md`). Its example, reading the format reference to validate by hand, is removed and gets no replacement. The rule keeps regression coverage that does not rest on the removed exception.
- **This is the seventh delta of the change.** `specs/tooling/evaluation-verdicts.md` was introduced after commit cf95651, so that commit is not the state this delta was written against.

Decided by the owner on 2026-12-23, on three points found when closing was attempted (D164). The script does all of this already and is not changed:

- **`related <change>` lists a line of a delta for the same specification also where it holds the ID of an operation of the change,** without a `--term`. So closing finds the dependencies it has to resolve. A line that was found is text; a dependency is what `idea.md` or an operation declares.
- **Completing a delta and finding out whether it fits are two things.** Where a delta cannot be completed safely and without a guess, no file of the change is modified (D129). Where completing is possible and another problem remains, the completed deltas are written and the problem is reported with a status that is not 0. Completing never stands for validating and authorizes no consolidation. The specification lists what belongs to either side.
- **The check of the whole collection also reports names that exist twice where they have to be unique, and headings that are out of place.** It changes no file.

Constraints:

- Before/After keeps a stale operation from silently overwriting what it targets. It makes an unintended omission visible and does not guarantee that the meaning is preserved, and no text of Hive claims that it does. A neighboring rule an operation merely relies on can change unnoticed; accepted. No hashes, versions or history.
- Nothing needs the Git history. Where there is one, the look `implement` already takes at it stays useful as an addition, for what `Before` cannot show.
- Obsolete instructions are replaced, not added to. Size budgets are not simply raised.
- The skills of this repository run from the working tree. While this change is built, its own deltas are in the old format and the script moves to the new one. They are converted as the last step, which tests the conversion on a pending change. `Before` filled into a delta that was written earlier shows what the specification holds now and not what the author saw, so for these deltas it is compared with the specifications they were written against: the state at commit cf95651 for six of them, and the specification as committed when the delta was written, on 2026-12-22, for `specs/tooling/evaluation-verdicts.md`.

## Exclusions

- `Applied`, consolidation during implementation, several operations in a row on the same element within one change, the new roles of `close` and `bootstrap`, the `discard` skill, and when a prerequisite counts as fulfilled: third change, `consolidate-while-implementing`. Consolidation still happens at closing and for the whole change.
- Moving, splitting and merging specifications, and cleaning up existing duplicates: future `curate` activity.
- Specifications of technical intent.
- Recovery beyond an interrupted migration unit: no general rollback, no reversing of a completed migration, and no general conflict resolution, merging or choosing of a version in `migrate`. No journal, registry or further state for migrations.
- Documentation for users beyond the migration guide: its structure, the other skills and concepts, navigation from the README, maintenance instructions and the check at a release are follow-up work (`ideas/user-documentation/`). No generated documentation and no documentation skill.
- A skill that brings projects already using Hive to a newer format (`ideas/upgrade-project-files/`): a change of its own, taken up directly after this one (owner, 2026-12-16 and 2026-12-22). It is neither designed nor built here. This change provides the script's operation that adds missing IDs and uses it for Hive's own files. Until there is such a skill, specifications without IDs and deltas in the earlier format are reported, and nothing is converted on the way.

## Open Questions

None
