# Redesign specify

## What and why

`specify` is rebuilt as the first skill in the new instruction architecture (`ideas/instruction-architecture/idea.md`). Today it asks for about 14,000 words to be read before the first action: itself, seven shared documents and three persona definitions. It mostly names what a product definition contains and leaves the way to a complete one to a review at the end. Hive's own records show where that fails: a natural reading of the user's words is written down as their decision, and agreed behavior is missing from the specifications while `Open Questions` says `None`.

The redesigned skill is complete for its main path, teaches a working method, and handles a small change in proportion. What it has to achieve is specified first, so that the rewrite can be judged against it.

## Scope

- A living specification of what `specify` reliably achieves and how it deals with the user: `specs/skills/specify.md`.
- `plugin/skills/specify/SKILL.md` rewritten to that specification, with its own working method, templates for `idea.md` and a delta, and references for the rare paths.
- A consistency test for the passages that are meant to be identical to passages elsewhere in `plugin/`, and structural checks of the skill.

Compared with today, the behavior changes in these points. Everything else in the specification is what `specify` is already meant to do.

| Point | Today | Redesigned |
| --- | --- | --- |
| Before the first action | Seven shared documents and three persona definitions are read in full | The skill alone. A reference is read at the step that needs it |
| How the definition is developed | Discussion, then the files; completeness is checked in a final review | The agent first says how it reads the request and what it would add, writes a draft, and walks each requirement through a fixed set of cases. What the walk leaves undecided is a question |
| Behavior the agent proposes | One question at a time by default | Straightforward proposals that are easy to understand can be put together and confirmed or changed in one answer. Whether a point may be grouped depends on its complexity, its consequences and how it relates to the others. A significant or complex decision is discussed alone |
| A small change | The same path as a large one | Can be done in one pass with one confirmation. That is the efficient path where it fits, not a limit on how much is discussed. A change without a behavioral change is settled without a delta, as today |
| When it is complete | A separate final review | The completion criteria of the method, checked against the files; `None` is written when they hold |
| After completion | Names the next activity and never starts it | Names the next activity, and goes on with it in the same session when the user says so |
| Session log | `hive-specify.log.md` is always kept | Optional: kept when a substantial definition is interrupted and working context that a later session needs is not in the artifacts. Never created to satisfy the process |
| Personas | Three definitions read up front, and the participants are named | The professional perspectives are part of the method. A persona's definition is read and the persona used where its particular expertise adds something. No participation for its own sake and no announcement that is required |

## Exclusions

- No other skill is redesigned. The shared documents stay as they are for the skills that still read them; where `specify` no longer reads one, nothing is removed from it.
- No guarantee about who decides behavior is weakened. A proposal that is confirmed together with others is still confirmed by the user.
- No build system and no generated files.
- No paid evaluation. How agents follow the redesigned skill is not measured by this change.

## Findings

- The mechanisms tested in the reliability investigation without sufficient benefit are not brought back: a check of the basis of a decision before or after writing, mandatory independent review, a clarifying sentence. Saying first how the request is read, and putting additions as proposals, changes the order of the work and is not a further check. That it reduces the failure it is aimed at is an expectation, not a result.
- The cases of `evals/specify` describe behavior the redesigned skill is meant to keep. Assertions that test a mechanism this change replaces on purpose (the separate final review, a session log that always exists, named participants) are reconsidered against the specification of this change, as the owner decided on 2026-12-12. Each such assertion is rewritten to the behavior that now holds, and the record in `evals/results.md` says which.
- Decided by the owner on 2026-12-12: proposals may be confirmed together, by complexity, consequences and relationships and not merely by whether the agent sees alternatives; session logs are optional in `specify`; persona definitions are not loaded up front, and personas are used where their expertise adds value.

## Open Questions

None
