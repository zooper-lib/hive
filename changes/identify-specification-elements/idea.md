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

Constraints:

- Before/After keeps a stale operation from silently overwriting what it targets. It makes an unintended omission visible and does not guarantee that the meaning is preserved, and no text of Hive claims that it does. A neighboring rule an operation merely relies on can change unnoticed; accepted. No hashes, versions or history.
- Nothing needs the Git history. Where there is one, the look `implement` already takes at it stays useful as an addition, for what `Before` cannot show.
- Obsolete instructions are replaced, not added to. Size budgets are not simply raised.
- The skills of this repository run from the working tree. While this change is built, its own deltas are in the old format and the script moves to the new one. They are converted as the last step, which tests the conversion on a pending change. `Before` filled into a delta that was written earlier shows what the specification holds now and not what the author saw, so for these deltas it is compared with the specifications they were written against.

## Exclusions

- `Applied`, consolidation during implementation, several operations in a row on the same element within one change, the new roles of `close` and `bootstrap`, the `discard` skill, and when a prerequisite counts as fulfilled: third change, `consolidate-while-implementing`. Consolidation still happens at closing and for the whole change.
- Moving, splitting and merging specifications, and cleaning up existing duplicates: future `curate` activity.
- Specifications of technical intent.
- A skill that brings projects already using Hive to a newer format (`ideas/upgrade-project-files/`): discussed separately (owner, 2026-12-16). This change provides the script's operation that adds missing IDs and uses it for Hive's own files. Until there is such a skill, specifications without IDs are reported, and nothing is converted on the way.

## Open Questions

Found while planning on 2026-12-16: `design.md` states these rules, and the deltas do not hold them or say something else. All concern `specs/tooling/specification-tooling.md`.

- **Does an ID inside `Before` count as a reference?** Example: a change removes the rule on deletion periods and takes the reference to it out of `Account deletion`. `Before` still shows the old sentence with the ID of the removed rule. `design.md` says that IDs in `Before` describe the past and are not references. The requirement `References` makes no such exception: by `What counts as a reference` and `Reference in a delta` this change would not fit, and no wording of it could. Recommendation: `Before` is excepted, for the check and for the list of what refers to an element.
- **What happens to a delta in the earlier format, or a specification without IDs, when a command names the change?** `Older format` stands under `Checking the whole collection`, which applies when no change is named. `design.md` says that completing such a delta is refused, so that today's text as `Before` does not make an outdated delta look current, and that an earlier delta which only adds is treated as a draft. By the scenario `Fresh draft`, a delta whose headings hold names only is completed. Recommendation: every command that names a change reports both and goes no further with them, with the exception for a delta that only adds.
- **Which differences between `Before` and the specification do not count?** `Starting point that no longer matches` says "differs". `design.md` ignores spaces at the end of a line and blank lines at the beginning and the end, and nothing else. Recommendation: take that over into the scenario.
- **Is a `**References:**` list in the wrong place reported?** `design.md` says that a list after the rationale is. No scenario names it, and none says whether the delta then does not fit, or whether it is also reported in a living specification. Recommendation: reported in both, and a delta that writes it there does not fit, because the list would otherwise be read as part of the rationale.
