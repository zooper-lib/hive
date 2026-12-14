# Rebuild the deciding activities

## What and why

`explore`, `design` and `plan` are rebuilt in the shape `specify` has had since D69 to D71, and what every skill in that shape has to do is written down once, as a living specification of its own.

Practical use of `specify` on Movie Night showed that the shape works: a lead with a judgment of her own, colleagues who change what is put to the user, questions that follow the answers, consequences followed through, and work that continues from the files. The same sessions showed the old complaint in `design`, which is still in the previous shape. The three skills taken here are the ones that, like `specify`, develop an artifact in a conversation with the user under a lead with usual colleagues. They are the first of four families (D72); the approach for all of them is in `ideas/instruction-architecture/idea.md`.

## Scope

- A new living specification `specs/skills/activities.md`: the behavior common to every skill in the new shape. It names the skills it holds for; a later family adds its skills to that list.
- New living specifications `specs/skills/explore.md`, `design.md` and `plan.md`, each with what is distinct to that skill.
- `plugin/skills/explore/SKILL.md`, `design/SKILL.md` and `plan/SKILL.md` rebuilt: complete for the usual path, a working method in steps that end on a criterion, the personas working on what is put to the user, completion criteria in place of the separate final review, an optional session log.
- Each skill keeps its responsibility and its established decisions. Which decision each previous text carried out, and what becomes of it, is listed in `design.md` before a skill is written.
- Evaluation: the existing cases of the three skills are run before and after, on the same cases. Assertions are added to existing cases where a common behavior has no asserting case: the lead and collaboration and the quality of a decision put to the user in `design`, the strength of the checks in `plan`. Assertions that test a mechanism this change replaces are rewritten to the behavior.
- A runner for evaluation cases, `evals/run.py`, which also reports what a run consumed.
- Footprint: a test records for each rebuilt skill the bytes read before its first action and fails when they grow.
- Established constraint: the shared documents in `plugin/docs/` stay as they are, because eight skills still read them.

## Exclusions

- `specify` is not changed, and its specification is not rewritten to refer to the common one. Until then the two overlap.
- The other eight skills. They are the families that follow.
- The decision-authority problem recorded in `docs/findings/decision-authority-reliability.md`. `design` keeps its rule that behavior goes back to product definition, in the place it has today, and no further rule or check is added for it. The case that shows the failure is run before and after and reported; it is not tuned.
- The persona definitions.
- Shortening or removing shared documents.

## Findings

- The specification of `specify` and the new common specification state the same behavior twice. When the last family is rebuilt, `specs/skills/specify.md` should keep only what is distinct to `specify`.
- `plugin/docs/personas.md`, `questioning.md`, `communication.md` and `artifacts.md` stay the authority for the eight skills in the previous shape and are restated in the rebuilt ones in their own words. The two can drift; no test compares them. That ends when the last family is rebuilt and the documents are reduced to what a reference is read for.

## Open Questions

None
