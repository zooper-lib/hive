# Add activity band

## What and why

In Claude Code, a quiet line above the prompt shows which Hive activity was last invoked in the main session and who leads it. It is the first of three independent presentation increments (band, reviewer rows, conversation rendering), and it brings the presentation module into the plugin, which the other two build on.

Decided by the owner on 2026-12-15: D75 to D78, D81 and D82 in `docs/design/presentation.md`. The evidence behind them is in `hive-reliability-evidence/13-visual-presentation/`.

## Scope

- A presentation module for Claude Code in the plugin, named only in Claude Code's manifest. It reads persona names and roles from Hive's persona definitions and holds a colour per persona.
- The activity band: activity and lead, as D78 describes.
- The lead of each led skill as metadata in the skill's frontmatter, beside the unchanged lead sentence, with a test that keeps the two consistent.
- The module's checks, run locally.
- The installation guide and the changelog.

## Exclusions

- Nothing changes in what the model writes, in the skills' instructions or in the persona definitions; the only change to a skill is its frontmatter.
- No change for Codex.
- The band shows no change name, open questions or task progress (D78: neither approved nor rejected), and no running, interrupted or completed state.
- Reviewer rows and conversation rendering are separate changes.

## Findings

- `specify` and `design` were not run as activities. The behavior and the decisions come from the presentation design record, which the owner confirmed decision by decision; the artifacts were written directly, as for `add-specification-tooling`.
- Closing found four built behaviors the specification did not hold: the survey, a skill loaded for reading, an ambiguous short name, an unreadable lead. The owner approved them as built on 2026-12-15, and the specification was completed. It now also names the surfaces where the band is established.

## Open Questions

None
