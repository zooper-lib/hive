# Rebuild the building activities

## What and why

`implement` and `fix` are rebuilt in the shape that `specify`, `explore`, `design` and `plan` have (D69 to D72). They are the two activities that change code under a lead and show by evidence that the result holds. Second of the four families of D72.

Both still read 86,000 to 89,000 bytes of shared documents before their first action. Their existing cases pass; the rebuild is to keep that behavior, carry the method in the skill itself, and cut what the instructions cost.

## Scope

- `plugin/skills/implement/SKILL.md` and `plugin/skills/fix/SKILL.md` rebuilt: complete for the usual path, steps that end on a criterion, completion criteria, an optional session log.
- `specs/skills/activities.md`: the common requirements hold for `implement` and `fix` as well.
- New living specifications `specs/skills/implement.md` and `specs/skills/fix.md`, each with what is distinct to that skill.
- Who works stays as it is: Diego leads both; Tilda works with him on every defect; in `implement` Tilda and Anders are brought in for a difficulty of their kind.
- The method of investigating a failure stands in `fix`, where it is the usual path. `implement` names `debugging.md` for a failure whose cause is not evident.
- What counts as evidence stands in both skills in short.
- Before a skill is written, `design.md` lists the decisions the previous text carried out and the checks it performed, each check with the step that performs it afterwards.
- Evaluation: the existing cases of both skills are run before and after. Assertions are added to existing cases where a common behavior has none: what the report distinguishes in `implement`, that the regression test of `fix` fails without the correction, and the tester's contribution in `fix`.
- Established constraint: the shared documents in `plugin/docs/` stay as they are, because six skills still read them.

## Exclusions

- `Reopened:` lines under `Verification` in `idea.md` stay as they are. Replacing them by tasks would change what `review` and `close` write and read; that is a change to established behavior and not part of a rebuild.
- The other six skills, the persona definitions, the shared documents.
- Decision authority in `design`.

## Findings

- `debugging.md` and `verification.md` are restated in the two skills in their own words and stay the authority for the skills in the previous shape. No test compares them. As for the first family, that ends when the last family is rebuilt.

## Open Questions

None
