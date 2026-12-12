# Add specification tooling

## What and why

A script that carries out the deterministic operations on Hive's artifacts: reading the state of ideas and changes, validating a delta, working out the projected specification state, and consolidating deltas into the living specifications. Today the skills carry these out by hand from prose, which is slow, can differ from run to run, and takes several hundred words of procedure in `specification-format.md`, `artifacts.md` and `close`.

Decided by the owner on 2026-12-12; see `ideas/instruction-architecture/idea.md`, "Settled" and "Actionable work", item 1.

## Scope

- One script in the plugin with the commands `status`, `validate`, `project` and `consolidate`, and its tests, which are in this repository and not distributed.
- The skills use it: `specify`, `bootstrap` and `migrate` validate through it; `implement` validates at every start; `design`, `plan` and `implement` read the specifications with the change carried out from `project`; `next` starts from `status`; `close` validates and consolidates through it.
- The hand procedures it replaces are removed: the stale check by Git history as the trigger for validating again, and in `close` the working out, noting, comparing and putting back of living specifications by hand.
- Where the script cannot be run, the operations are carried out by hand. That is described once, under "Tooling" in `plugin/docs/specification-format.md`, and the skills point to it.

## Exclusions

- The script judges nothing: not whether a change is ready, complete or correct, and not whether agreed behavior is in the specifications.
- It does not delete a change folder and does not modify other changes, their `Depends on` entries included. Those stay with `close`, and so does putting back what `close` modified by hand outside `specs/`.
- Looking at the Git history for a specification that changed around a delta that still fits stays, as a judgment and no longer as the trigger for validation.
- No other part of the skills is changed.

## Findings

- Hive's repository has no living specifications and no agent instructions of its own. This change adds the first capability specification; the skills themselves stay unspecified. `specify` and `design` were not run as activities: the behavior was taken from `plugin/docs/specification-format.md`, which already defines it, and the artifacts were written directly.
- `specification-format.md` did not say how the text of a living specification outside the operations is treated at consolidation, nor where added requirements and scenarios go. Both are now stated there and specified for the script.
- Using the script added more text to the skills than it removed: 51 lines added and 22 removed in `plugin/`. The procedures it replaces were short in the skills; the saving is in the work of each run, not in the instructions.
- That a skill finds the script through a relative link, and that Codex and Claude Code run it from an installed plugin, was tested only with a copy of the script outside the project. It is not verified in an installed plugin.

- `status` counted the research results of `ideas/instruction-architecture/idea.md` as 17 findings, because that file had used the heading `Findings` for them. The heading is reserved; the idea now says `What was found`. Nothing in `explore` warns of the reserved headings when it suggests further sections.

## Open Questions

None
