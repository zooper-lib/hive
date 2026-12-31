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

## Coverage of the handover

For the final check of the initiative against `handover.md`. A section counts as covered only once it was compared with the result, not because a change names it.

| Sections | Change |
| --- | --- |
| 6 architecture, 8 format and rationale, 9.5 shared rules | `broaden-specifications`, closed |
| 7 identities, 9.1 to 9.4, 9.6, 9.7 references, 10 and 11 deltas and starting state, 12.1 to 12.3 and 12.5 to 12.7 dependencies, 21 parallel development, 22 file organization, 23 delta format, 26 migration | `identify-specification-elements`, closed |
| 12.4 when a dependency is fulfilled, 13 development state, 14 incremental consolidation, 15 applied deltas, 16 artifact responsibilities, 17 session continuity, 18 review, 19 close, 20 discard | `consolidate-while-implementing` |
| 24 activities, 25 tooling, 27 tests and evaluations, 28 documentation, 29.9 inconsistencies, 31 technical questions | Each change for its part, the whole in the final check |
| 2, 5 principles, 30 settled decisions | Hold for every change |

## The cut

Decided by the owner on 2026-12-16: three changes, in this order.

1. **`broaden-specifications`**: what a specification is, how the collection is organized and grows, and the rationale of a requirement. Its result is in `specs/product/specifications.md` and `plugin/docs/specification-format.md`, its decisions in D91 (`docs/design/decisions.md`).
2. **`identify-specification-elements`**: closed on 2026-12-23. Its result is in `specs/product/specifications.md`, `specs/product/tooling/specification-tooling.md`, `specs/product/skills/migrate.md` and `plugin/docs/specification-format.md`, its decisions in D93, D128 to D146 and D164. Its folder as last committed is at `7b3a662`. Depended on nothing; after 1 because both edit the same passages. Consolidation still happens at closing.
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

## Scenarios where they capture something

Decided by the owner on 2026-12-30, while exploring [technical specifications](../technical-specifications/idea.md). It changes the shared specification model for product specifications and, should Hive introduce them, for technical specifications alike. It belongs to none of the three changes above and is not cut into a change yet.

- **Examining every requirement for relevant scenarios is mandatory.** Having at least one scenario is not. Which situations a requirement tells apart is asked for every requirement, and "none" is an allowed answer.
- **A scenario is included wherever it meaningfully captures an established case, condition, boundary or exception.**
- **Nothing is invented to populate a scenario:** no additional requirement, exception or constraint. Nobody is asked for a scenario merely to fill one in.
- **A requirement without scenarios remains subject to verification.**
- **Existing scenarios are not removed automatically.**

What led to it: a [trial on three simple requirements](../technical-specifications/idea.md#one-format-and-where-the-kinds-differ) found that a scenario which stays within the statement repeats it, and one that tells a reader something new settles where the rule ends, which is a decision. Two of the scenarios offered as faithful went beyond their statement, as the owner pointed out. This follows the shape of a requirement, not its kind: one that holds without a condition across its scope has no situations to tell apart.

What it touches, found on 2026-12-30 by searching for the wording of the present rule. Nothing beyond that search was examined.

- **Format:** `plugin/docs/specification-format.md` says that every requirement has at least one scenario and that a scenario for every requirement holds in every project.
- **Specifications:** `specs/product/specifications.md` names "a scenario for every requirement" as something a project's convention cannot change. `specs/product/tooling/evaluation-coverage.md` defines coverage for a scenario, so what is covered for a requirement without one has to be said.
- **Script:** `hive.py` reports "has no scenario" for a requirement, and "has no scenario left" when a delta removes the last one. `tests/tooling/test_hive.py` tests both.
- **Skills:** `specify`, `bootstrap` and `migrate` state that a requirement has at least one scenario. `specify` already walks every requirement and ends each case as a scenario, an exclusion or an answered question, which is the examination the decision makes mandatory. `plan` and `implement` tie checks to scenarios and have to hold for a requirement without one.
- **Evaluations:** assertions in `evals/specify/skill/evals.json` and `evals/migrate/skill/evals.json` expect at least one scenario for every requirement.
- **Existing files:** a specification in which every requirement has a scenario also meets the new rule, so nothing has to be converted. This is an inference from the rule, not a test.

## Open Questions

- For scenarios where they capture something: where does it show that a requirement without a scenario was examined, so that it is not taken for one nobody looked at? May a delta remove the last scenario of a requirement, which the script refuses today?

- For `consolidate-while-implementing`, to be settled in that change: does `bootstrap` ask the user before it writes into `specs/`? Today it writes clearly established behavior without asking for each requirement, and the user's decision to close the change is the only point at which they can stop it. Consolidating directly removes that point.
