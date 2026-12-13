# Restore persona collaboration

## What and why

`specify` in the new shape was conducted by nobody: it had no lead, named no participant, and said nowhere that a professional view is told to the user. In practical use it talked like a generic coding agent, and the collaboration Hive is meant to provide appeared only when the user asked for it. The comparison is in `docs/findings/persona-collaboration-regression.md`.

This change restores the established persona behavior (D31, D32, D33, D65) in `specify`, as the owner decided on 2026-12-13 (D70). The redesign was to simplify how instructions are delivered, not to change the purpose or the responsibilities of the personas.

## Scope

- `specify` is conducted by Priya from her full definition, read before the first step. This revises D69.
- A persona is described once, in its definition. The skill states only its own assignment.
- The definition of another persona is read when that persona is needed to contribute meaningfully.
- Collaboration is part of the working method and tied to no step. A persona contributes on its own initiative whenever its perspective adds value, also by challenging the lead's assumptions and recommendations.
- The user can recognize the professional identities and whose contribution they hear.
- A difference between judgments that remains is told with the reasons on each side (D65).
- An evaluation case for persona collaboration that assesses substantive contributions, independent perspectives and meaningful challenges, not the presence of names. It is prepared and not run.
- Established constraints, not decided again in design:
  - apart from the lead's definition, nothing is read before the first step, and the skill stays complete for its usual path;
  - the correction is made in the working method, without a further layer of rules or checks;
  - no paid evaluation without the owner's approval.

## Exclusions

- Formal introductions, a round in which every persona speaks, staged discussion, and participation for its own sake.
- A shortened portrait of a persona in the skill. Rejected by the owner.
- The other skills. Those in the previous shape still have lead and participants. D70 holds for each when it is rebuilt.
- The persona definitions in `plugin/docs/personas/` and the shared rules in `plugin/docs/personas.md`. Neither is changed. This is no redesign of the persona system.
- A further reliability investigation.
- README and changelog. What they say about personas holds again with this change; nothing was released without it.

## Findings

- `docs/findings/persona-collaboration-regression.md`: the redesign dropped the lead (D32), the default participants (D33) and the route to differing judgments (D65) together with the up-front reading, and the specification encoded that.

## Verification

- Structure, 2026-12-13: `python3 tests/instructions/test_plugin.py` and `python3 tests/tooling/test_hive.py` pass; `hive.py validate restore-persona-collaboration` reports that the delta fits.
- By reading, 2026-12-13: each scenario of the two modified requirements has its place in "Who is working" or in steps 2, 4 and 5 of the skill.
- Behavior: not verified. No evaluation was run. The case `persona-collaboration` in `evals/specify` is prepared for it, and the next practical use is the first evidence.

## Open Questions

None
