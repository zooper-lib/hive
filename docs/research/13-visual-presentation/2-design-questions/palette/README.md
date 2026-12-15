# Palette check (D76), 2026-12-15

Form under test (D76): a coloured bar, the persona's name bold in the normal text colour, the role dim. Module: `hive-look-d76` (built on the no-hand-over design, see `../fallback/`); `hive-look-d76-neutral` has no colour for Tilda, to show the fallback. No model requests: replays of `../make_replay.py`.

## Palette

`palette.py` solves, per OKLCH hue, the most saturated sRGB colour at relative luminance 0.20, half-way (in contrast terms) between white and a dark background. A module cannot tell which theme is active (observed: the API offers no theme query; named colours do not adapt), so one value per persona has to work on both.

| Persona | Colour | white | #f5f5f5 | #1e1e1e | black |
| --- | --- | --- | --- | --- | --- |
| Priya | `#d034c9` | 4.2 | 3.8 | 4.0 | 5.0 |
| Cora | `#b5683b` | 4.2 | 3.8 | 4.0 | 5.0 |
| Anders | `#387ccf` | 4.2 | 3.9 | 3.9 | 5.0 |
| Diego | `#388c3f` | 4.2 | 3.9 | 4.0 | 5.0 |
| Tilda | `#3a878b` | 4.2 | 3.8 | 4.0 | 5.0 |

Every bar is at least 3.8:1 on the four backgrounds (computed). Distinctness (OKLab distance): closest pairs Diego/Tilda 0.114 and Anders/Tilda 0.119; under simulated deuteranopia Cora/Diego 0.038, nearly identical. The best five hues at this luminance (search over 10 degree steps) reach 0.078 under both conditions: `#cb517e #cb592f #3a849a #516efd #b84ccf` (pink-red, orange, teal, blue, violet), with no green and pink next to orange. Colour is supplementary (the name is always shown), so neither set is required; which one is a choice for the implementation.

Assumption: themes with mid-tone backgrounds (neither light nor dark) are not covered by the 3:1 calculation.

## Observed in replays

| | dark theme | light theme (`--settings '{"theme":"light"}'`) |
| --- | --- | --- |
| Bar | the hex values above, as given | the same values |
| Name | bold, default foreground (`ESC[39m ESC[1m`): the terminal's own text colour | same |
| Role (`dimColor`) | `#999999`, emitted by Claude Code: 5.9:1 on #1e1e1e | `#666666`: 5.7:1 on white |
| Neutral bar (`subtle`), unknown colour | `#505050`: 2.1:1 on #1e1e1e, too faint for a bar | not captured |

The raw output confirmed the role colours are Claude Code's, not the driver's. Priya does not appear in the replay; her values are computed only.

Open for the implementation: a neutral theme key that reaches 3:1 in both themes (`subtle` does not on dark); the status of the `*_FOR_SUBAGENTS_ONLY` keys no longer matters if fixed values are used.
