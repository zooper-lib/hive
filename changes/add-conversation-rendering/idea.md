# Add conversation rendering

## What and why

In Claude Code, persona contributions the model already writes in Hive's attribution form (`Name (Role): …`, D31) are drawn as asides with the persona's identity, while everything else in the reply stays as written. The third of three independent presentation increments.

Decided by the owner on 2026-12-15: D75, D76, D77, D81, D82 and D84 to D86 in `docs/design/presentation.md`. The fallback and palette evidence is in `hive-reliability-evidence/13-visual-presentation/2-design-questions/`.

## Scope

- Recognising attributed contributions in a finished reply block, in the forms the recorded persona runs show: at the start of a paragraph, in bold, as a list item, as a quoted paragraph.
- Leaving a contribution in native rendering only where an aside would compromise the reply (D84).
- Drawing a reply with such contributions wholly in the module (D82); every other reply and every summary block left to Claude Code.

## Exclusions

- Nothing changes in what the model writes: no classification, no new convention, no instruction (D75, D77).
- No inference of importance, concerns or decisions from wording (D77).
- No imitation of Claude Code's reply bullet (D82).
- Attributions in the middle of a sentence stay plain text.
- No change for Codex.

## Depends on

- add-activity-band: the presentation module in the plugin and its persona reading (`personas.ts`)

## Findings

- `specify` and `design` were not run as activities; see `add-activity-band`.

## Open Questions

None
