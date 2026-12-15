# Hive visual presentation: evidence

Material behind the investigation of how Hive's persona contributions can be presented in Claude Code and Codex (2026-12-14). Not part of Hive or its plugin. Nothing here is an agreed design; no presentation convention or architectural decision has been approved.

| Folder | What it holds |
| --- | --- |
| `1-investigation/` | First round. `prototype/hive-look` (Claude Code module, blockquote convention; it also worked with the hooks file outside `hooks/`), `research/` (three research reports: Claude Code, Codex, prior art) |
| `2-design-questions/` | Second round. `hive-look` (the module extended: recognises the existing `Name (Role)` attribution, reads personas from Hive's definitions, takes the band's lead from the skill text), `hive-look-subagent`, `make_replay.py` (writes a session of hand-written replies so rendering is checked with `--resume` and no model request), `fallback/` (failure modes; own README), `palette/` (D76 palette check; own README) |
| `3-implementation/` | Third round, see below |

Model requests: round 1 made three Claude Code turns (two on Opus 5.5, one on Haiku) and one Codex turn. Round 2 made none; every screen is a replay. Captures are kept only where they show a finding, and only of hand-written replies. `drive.py` needs `pip install pyte`.

## Round 2 results in one line each

- The recorded persona runs of investigation 7 (154 reply blocks) contain 110 blocks with attributions; about 82 % of attributions open a line or list item; of 140 such lines about 6 carry the lead's voice, mostly false positives; 48 are longer than 400 characters.
- The module recognised those forms with no change to what the model writes; mid-sentence attributions stay plain.
- Persona names and roles were read from `plugin/docs/personas/` at run time.
- An attributed list was first drawn as one aside; fixed by splitting list items.
- Engine node and Markdown element each end with a blank row; extra margins double the spacing.
- Drawing the engine's bullet in a narrow box was refused ("engine node under a Box with prop width"); the reply's text was then not drawn at all, and the error notice was stored in the session and reappears on every resume.
- 56 columns: wraps cleanly; the role is dropped below 60 columns.
- Light theme (`--settings '{"theme":"light"}'`): Claude Code's own colours adapt, the named persona colours do not; yellow `#f5d90a` on white is unreadable.
- Not verified: streaming, live band, live reviewer rows, VS Code extension, desktop app, builds before 2.1.287.

## 3-implementation (2026-12-15)

Tools used while building the three presentation changes, Claude Code 2.1.347. What was shown is recorded in the changes' `tasks.md`; all three changes are closed, so see commit db51ccf for `add-activity-band` and 4a8b38d for the other two. The settled findings are in [claude-code-presentation.md](../findings/claude-code-presentation.md).

- `drive.py` drives a terminal program in a pseudo-terminal and takes snapshots. It leaves a session as a person does; an earlier one killed it, after which Claude Code started once with its classic renderer.
- `make_replay.py` and `check.py`: the replay of round 2, extended by a fifth reply.
- `compare_native.py`: does Hive's drawing show the same words, in the same order, as Claude Code's own?
- `conversation/stream.py` and `reviewers/frames.py` read the raw output of a capture frame by frame; `conversation/sample.md` is a text to stream.
- `neutral-key/`: the module, the raw screens and the calculation for the contrast of Claude Code's theme keys.
- `apps/`: `headless.py` asks the desktop app's and the VS Code extension's own engines to draw, as the apps do, without a window. `fv.txt` and `fd.txt` are both engines' complete answers for the reply in `h3.json` with the finished plugin.
- `viewing/`: the steps and sample texts of the last look in both apps. The test build it names, with the desktop app's reviewer rows switched on, is not kept.

Correction: the recorded persona runs hold 77 reply blocks, 55 with attributions. The 154 and 110 above count each block twice.

The presentation work was concluded on 2026-12-15 after three looks by the owner in both apps.
