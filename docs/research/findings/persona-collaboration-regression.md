# Persona Collaboration Regression

**Status:** Corrected in the instructions on 2026-12-13 (change `restore-persona-collaboration`, D70). Open until practical use or an evaluation shows the behavior. Practical use on the same day did not show it: see [persona-behavior-investigation.md](persona-behavior-investigation.md)
**Scope:** `specify` in the new shape (D69), and every skill that is rebuilt after the same concept
**Observation:** 2026-12-13, Movie Night, using the redesigned `specify` skill
**Requirements:** D70 in [decisions.md](../../design/decisions.md)

## Problem

The redesigned `specify` talks like a generic coding agent. Priya does not visibly lead the product discussion, Cora does not contribute from the customer's side, and no other persona challenges an assumption or proposes an alternative on its own.

When the owner explicitly asked for persona collaboration in the same work, the discussion became substantially richer: distinct professional perspectives, real disagreements, further alternatives, and consequences nobody had identified before.

That richer discussion is what Hive is meant to provide without being asked (D33: "This never depends entirely on the user knowing when to request additional expertise").

## Expected behavior

Established by the owner on 2026-12-13 and recorded as D70:

- recognizable professional identities;
- an appropriate leading persona;
- proactive contributions from other personas whenever their perspectives add meaningful value;
- no mandatory participation, no theatrical role-playing, no artificial discussion rounds;
- the benefits of the simplified instruction architecture are kept.

The decision of 2026-12-12 to stop loading persona definitions up front and to drop artificial participation was meant to reduce overhead. It was not meant to remove professional identities or proactive collaboration.

## What the comparison shows

Compared: `plugin/skills/specify/SKILL.md` before the redesign (parent of commit 5e55a74) and now, `plugin/docs/personas.md`, the five persona definitions, `specs/skills/specify.md`, D6, D7, D31 to D33, D39, D65, D69, and the `design.md` of the closed change `redesign-specify` (in the Git history of 5e55a74).

| Element | Previous `specify` | Redesigned `specify` |
| --- | --- | --- |
| Lead | "Lead: Priya (Product Owner)". Her full definition and the "Leading" rules of `personas.md` were read before the first step | No lead. The name Priya does not occur in the skill |
| Cora and Tilda | Default participants, each with what she brings, full definitions read | One sentence in step 4: "the view of the people who use the software and the view of a tester do their work". Their names occur only in a list of definitions to read |
| When another persona comes in | The lead "notices when another persona's expertise would add something and brings that persona in" (`personas.md`, D33) | "Where a point needs expertise you would otherwise guess at". A trigger by deficit, not by value: it fires only when the agent notices that it is guessing |
| What reaches the user | Relevant findings, questions, recommendations and other views, attributed as `Name (Role)` (D31, D33) | The walk in step 4 is answered "in a line for yourself", and "the lines are working notes and are not kept". Nothing says that a perspective speaks |
| Differing judgments | "When judgments differ" in `personas.md` (D65), named in the questions step | Not reachable. Neither the skill nor its references link `personas.md` |
| What remains about participation | "Neither obliged to speak nor the only ones allowed to" beside the positive rules | Only the negative half: "No persona takes part for its own sake" |

The cause is in three places, and they agree with each other, which is why nothing flagged it:

1. **The design dropped more than the decision said.** D69 records "Personas are not loaded up front. The professional perspectives are part of the method." The change's `design.md` lists under what the redesign drops: "The up-front reading of the persona definitions *and the list of participants*". With the list went the lead (D32), the default participants (D33) and the route to D65. None of these decisions was named as revised.
2. **The specification encodes the loss.** "Professional perspectives" in `specs/skills/specify.md` asks for three anonymous perspectives "as part of its method". It has no scenario for a lead, none for a contribution nobody asked for, and its only example of a persona being needed is feasibility or cost, which are Anders and Diego. Its third scenario ends with "nothing announces who takes part". The skill satisfies this specification.
3. **A perspective without an identity is a checklist.** The redesign turned Priya, Cora and Tilda into steps: the reading, the questions, the walk. The steps keep part of what each would check. They do not keep who is asking, what that person cares about, how that person talks, or that their view is said aloud when it differs. `personas.md` already warns of this: "A name or a one-line summary is not the persona."

Nothing could have caught it: `evals/specify` has no assertion about personas, the structural test checks that nothing is read before the first step, and D69 states that the behavior of the redesigned skill is not verified.

## Other skills

| Skills | State |
| --- | --- |
| `explore`, `design`, `plan`, `implement`, `fix`, `bootstrap` | Not affected. Still in the previous shape: "Who takes part" with lead and default participants, `personas.md` and the definitions read up front |
| `migrate`, `improve`, `next`, `close` | No lead by decision (D32). `migrate` and `improve` bring personas in by need. Unchanged |
| `review` | Unchanged. Reviewers receive the full definition in a fresh context |

Two things are worth knowing beyond that table:

- **The same loss is waiting for every skill that is rebuilt.** The concept's settled row ("Persona definitions are not loaded up front …") and its "Shape of a delivered skill" would be applied to `design` next, in the reading that produced this regression.
- **The previous shape was never shown to collaborate either.** In the six skills above, the personas stand in a list at the top and are mentioned in the steps at most once or twice ("from Tilda's angle" in a final review). Only `evals/explore` and `evals/cross-skill` have an assertion about persona contributions. Whether those skills produce visible collaboration in practice is unknown, not established.

Hive's own descriptions now say more than `specify` does: the README ("One persona leads an activity, and the coding agent works from its perspective"), the changelog ("Where their judgment differs in a way that matters, you hear the reasons on each side") and D39 ("A skill that uses personas explicitly references and reads `plugin/docs/personas.md`").

## Correction

Decided by the owner on 2026-12-13 (D70) and carried out in the change `restore-persona-collaboration`:

- `specify` has a section "Who is working". Priya leads from her full definition, read before the first step; this revises D69. The proposal to carry a shortened portrait in the skill was rejected: a persona is described once.
- Cora and Tilda are the usual colleagues, Anders or Diego come in for feasibility and cost, and a definition is read when its persona is needed to contribute.
- Contributions are tied to no step, are told under the persona's name when they change something, and include challenges to the lead. Differing judgments reach the user with both reasons (D65).
- No formal introduction, no round, no staged discussion.
- A case `persona-collaboration` in `evals/specify` assesses substance, not names. It was not run.

## Limits of this finding

- The Movie Night sessions were not read for this investigation. The observation is the owner's report; the cause is derived from the instruction texts.
- No evaluation was run. That the correction produces the wanted behavior is not verified; only the structure of the instructions is.
- Whether the persona definitions were read in the session where collaboration was explicitly requested is not known. It bears on how much of a definition the skill has to carry.
