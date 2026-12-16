# Specification model

## What and why

Give Hive's specifications stable identities, a delta format that states what it expects to find, and a lifecycle in which the living specifications follow the implementation instead of waiting for the end of a change.

Today a specification is addressed by its path and its names. A change carries only the new text, and everything is merged at closing. This has three consequences. The first two were reproduced with the current script; the third follows from consolidating only at closing:

- A change can silently overwrite what another change introduced.
- A modification can silently drop a restriction nobody meant to remove.
- While a change is being built, the living specifications describe behavior the branch no longer has.

The concept was worked out by the owner before this idea was written. [handover.md](handover.md) holds it in full and unchanged. Its section 30 lists what is settled and is not asked again. This file holds what the repository adds to it: what was checked, what follows, how the work is cut, and what is open.

Not part of it: the future `curate` activity, and specifications of technical intent.

## What the repository shows

Checked on 2026-12-16 at commit 0ac653e, the commit the handover's findings refer to. The 51 tooling tests pass.

Reproduced in a temporary project:

| Case | Result |
| --- | --- |
| An older change modifies a requirement another change has modified and consolidated since | Reported as fitting, and it overwrites the newer behavior |
| A new statement leaves out "unless the order has been shipped" | Reported as fitting, and the restriction is gone |
| A change with an open question and an unticked task is consolidated | The script does it; only the `close` skill prevents it |
| A consolidated delta stays in its change | Validation fails: the requirement would exist twice |
| The living specification is moved | The delta is read as one for a new capability and no longer fits |
| A prerequisite was closed on another branch | No projected state; the dependent change cannot be validated at all |

Differences from the handover:

- **Session logs for `implement` exist already** (handover, section 17): `hive-implement.log.md`, with the shared lifecycle. At most its wording needs a look.
- **The rule for prerequisites changes.** Today a built and verified prerequisite is enough, consolidated or not (D53). The script also refuses to consolidate while any entry stands under `Depends on`, even if that prerequisite is already consolidated and only not closed.
- **The script never touches a change folder today,** and its specification says so. Recording `Applied` ends that.

Decisions to be revised: D2, D3 and D14 (one file per capability, names as identity, title), D4, D46 and D53 (staleness through Git history, dependencies), D8 (state is only derived), D13 (renames), D15 (removing a capability), D23 (consolidation and discarding in `close`, no separate discard command), D26 and D27 (how `bootstrap` and `migrate` establish specifications), D67 (what the script does).

Size of the conversion: Hive's own 17 specifications with 98 requirements and 342 scenarios, and the specification files the 72 evaluation cases work with. No change is pending, so nothing half-built has to be converted.

Skill size: the tests hold each skill to a budget, and `close` (56 bytes left), `bootstrap` (67) and `migrate` (188) have no room. New rules there have to replace old ones or move into the script.

## What follows for the work

Recommendations of this exploration, for the design of the changes to take up or drop. What the owner decided since stands under "The cut":

- **The script writes identities and `Before`, not the agent.** An agent writes headings with names only; one operation of the script adds missing IDs, resolves the target by name and fills in `Before` from the state the change builds on. An agent that types random IDs will sooner or later invent one, and a well-formed invented ID cannot be recognized. `Before` is filled in once and never refreshed silently.
- **The same operation converts existing specifications.** A living specification without IDs and a delta without `Target` are the same case as a fresh draft. No second format has to be supported.
- **An ID in inline code or a code block is text, not a reference.** Hive's own specifications and documents show example IDs.
- **A prerequisite whose delta ID is gone** is never counted as fulfilled by itself. What can be checked is whether the living specifications hold what the operation expects: its `Before` matches, the elements it refers to exist. The script reports both facts; the activity or the user concludes.
- **The change that introduces the format converts its own deltas as its last step** and is then closed with the new script. This tests the conversion on a real pending change.

Known limit, accepted with the settled decision against hashes and stored history: `Before` protects only the element an operation modifies, renames or removes. An added requirement has no `Before`, and a neighboring rule an operation merely relies on can change unnoticed. References and the search of `related` make that easier to find. Where Git history is available, the look `implement` already takes at it remains useful, as an addition.

## The cut

Decided by the owner on 2026-12-16: three changes, in this order.

1. **`broaden-specifications`**: what a specification is, how the collection is organized and grows, and the rationale of a requirement. Its result is in `specs/specifications.md` and `plugin/docs/specification-format.md`, its decisions in D91 (`docs/design/decisions.md`).
2. **`identify-specification-elements`**: IDs for specifications, requirements, scenarios and delta operations; references; the new delta format with `Creates`, `Target`, `Before`, `After` and `Depends on`; explicit delta dependencies, derived change dependencies and the detection of cycles over both; operations on a rationale; conversion of everything that exists. Consolidation still happens at closing. Depends on nothing; after 1 because both edit the same passages.
3. **`consolidate-while-implementing`**: `Applied`, consolidation of single operations and groups in `implement` and `bootstrap`, the new role of `close`, the separate `discard` skill, and what incremental consolidation changes about when a dependency is fulfilled and how it ends. Depends on 2.

Why `discard` is not a change of its own: today's discarding assumes that nothing of the change is in the living specifications yet. From the moment `implement` consolidates, that is wrong, so both have to change together.

Why the IDs and the delta format are not separated: an intermediate delta format would have to be taught, tested and converted, and then replaced.

Until 2 is done, a release would put a format into use that the next version replaces.

Decided with it (owner, 2026-12-16):

- IDs are generated and the content of `Before` is captured by the script, not by the agent.
- Before/After keeps a stale operation from silently overwriting the content it targets. It makes an unintended omission reviewable and does not guarantee that the meaning is preserved.
- The limit of Before/After for neighboring requirements is accepted. No hashes and no other versioning.
- The session log `implement` already has is kept. Nothing new is introduced for it.
- Obsolete skill instructions are replaced rather than extended, and size budgets are not simply raised.

## Open Questions

- For `consolidate-while-implementing`, to be settled in that change: does `bootstrap` ask the user before it writes into `specs/`? Today it writes clearly established behavior without asking for each requirement, and the user's decision to close the change is the only point at which they can stop it. Consolidating directly removes that point.
