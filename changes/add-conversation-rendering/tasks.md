# Add conversation rendering: tasks

## Tasks

- [x] 1. The block scanner and attribution recognition in `conversation.tsx` ("A block scanner, not paragraph splitting", "The parts cover the reply exactly")
  - Verify: kit tests in `tests/presentation`: for each of the 77 recorded reply blocks (fixture) the parts put back together equal the block; the cases of `What is not an attribution` yield no aside; a code block with an attribution line, a list item with an empty line inside, a numbered list with an attributed middle item, a quoted attribution and a bold one each yield the expected parts; a contribution inside a list item, a list numbered 1. 1. 1. and a reply with reference links yield asides with the rest of the reply unchanged; an item with a numbered list that would be separated stays whole while another contribution of the reply is an aside
  - Evidence: on 2026-12-15, after the specification changed (D84), `python3 -m unittest discover tests/presentation`: 73 kit tests passed, every case named here among them. For all 77 recorded replies the parts put back together equal the reply, and the number of asides equals an independent count of the attributions that open a paragraph or list item, now including the one inside an item. More than 1,500 replies composed of eleven kinds of blocks lose, repeat and move nothing
- [x] 2. Drawing, registered in `register.tsx`, with the surface list ("Drawing a reply", "Surfaces")
  - Verify: kit tests on each surface in the list: a reply with a heading, a table, a code block and one aside holds every passage once (`drawn()`); a reply without attribution and a summary block are left to Claude Code (`keepsBeneath` true); at 29 columns the aside holds the name and not the role, from 30 on both; with the persona folder unreadable the reply is left to Claude Code
  - Evidence: on 2026-12-15, 11 tests in `conversation.test.tsx` for the terminal, the desktop app and VS Code, 73 kit tests in all, run again after the two apps were switched on. Deliberate faults in scanner and drawing (16 new, 13 of the earlier ones): all make the suite fail, four of them after tests were added
- [x] 3. Replays of the hand-written conversation with the finished module, terminal, 110 and 56 columns, dark and light theme (evidence tools: `make_replay.py`, `drive.py`, `fallback/check.py` in `13-visual-presentation/2-design-questions/`)
  - Verify: `check.py` reports no missing passage in all four; one empty line between any two parts; screens kept under `Findings` by path. The failure-mode replays of the investigation are not repeated: the design keeps the condition they established (no altered hand-over), which task 2's kit tests check
  - Evidence: on 2026-12-15, Claude Code 2.1.347, no model request, with the changed module: `check.py` reports nothing missing and nothing repeated in all four (110 and 56 columns, dark and light), one empty line between any two parts, run again after D85. In addition `compare_native.py`: the 55 recorded replies with contributions and 8 constructed ones, drawn by Claude Code alone and with Hive, show the same words in the same order, list numbers included. Screens: `hive-reliability-evidence/13-visual-presentation/3-implementation/conversation/` (`c-*`, `n*`)
- [x] 4. Acceptance while a reply streams, terminal: one live reply that contains attributed contributions, small model, throwaway project with Hive from this branch; present the plan and expected usage first (subscription only)
  - Verify: recorded under `Findings`: snapshots during and after streaming; no passage missing or repeated at either point
  - Evidence: on 2026-12-15, one live reply on Haiku (plan and usage approved beforehand): it streamed as Claude Code draws it and was redrawn with two asides when complete. In all 34 repaints of the recorded stream no passage was lost or appeared twice (`stream.py`). Screens: `3-implementation/conversation/st-*`
- [x] 5. Desktop app and VS Code extension: observe a reply with asides on each (the owner's screen, or computer use with approval); add a surface only where the reply was complete and readable
  - Verify: an observation per surface under `Findings`; the surface list matches it
  - Evidence: three looks by the owner on 2026-12-15 under Findings, the last one without a fault on either; `desktop` and `vscode` are in the list, and kit tests hold both to the terminal's drawing and to the targets each part needs
- [x] 6. `CHANGELOG.md` under Unreleased, for users
  - Verify: read it
  - Evidence: read on 2026-12-15; the installation guide describes it too
- [x] 7. Whole change
  - Verify: all four suites pass; `claude plugin validate plugin` has no error; `python3 plugin/scripts/hive.py validate add-conversation-rendering` reports that the delta fits
  - Evidence: on 2026-12-15, with the surfaces as decided: instructions 14, tooling 51, distribution 21 and presentation 2 (73 kit tests) passed; `claude plugin validate plugin` (2.1.347) passed; `validate add-conversation-rendering`: the delta fits. Installation, older versions and the distribution test's file discovery stay outstanding (`docs/design/presentation.md`)

## Findings

- **Final look, desktop app and VS Code** (observed by the owner on 2026-12-15, Claude Desktop 19.9903.1 with engine 2.1.345 and the VS Code extension 2.1.346): the links in Cora's and Diego's contributions, whose targets stand at the end of the reply, work on both; names, roles, spacing and Markdown are right on both. Both surfaces were switched on.
- **Desktop app and VS Code, second look** (observed by the owner on 2026-12-15, same versions as the first, after D85 and D86). It left one check open: a link in one contribution whose target stands elsewhere.
  - Confirmed on both: all four names with their roles, the space between consecutive contributions, distinct bars, the table, code block, numbered list and contributions inside list items intact, the last paragraph there. Not looked at again.
  - **Not covered: the link across parts.** Both sessions read the first sample, `sample.md`, whose only link stands beside its target (their records). The sample made for this case is `check.md`: links in Cora's and Diego's contributions, both targets at the end. The sample itself is right; it was never opened. The first samples were moved out of the folder, so that only one is left.
- **Desktop app and VS Code, first look** (observed by the owner on 2026-12-15 with the viewing build, Claude Desktop (engine 2.1.345) and the VS Code extension 2.1.346). What was corrected afterwards was looked at again, see above:
  - Held on both: all four contributions with bar and name; table, lists, code and last paragraph there; the list around Diego reads 1, 2, 3 with the 2 beside him; Anders and the text after him stay inside the first bullet.
  - Two contributions in a row touched. Corrected: one empty line between them, on every surface (D85). The specification had asked for none.
  - The roles were missing in VS Code and there in Claude Desktop. The cause was the rule that left the role out below 60 columns, a number from the prototype without a recorded reason; the VS Code panel is usually narrower. VS Code's engine left the role out at 48 columns and showed it at 70. The owner set the limit to 30 (D86).
  - Reference links: both work in Claude Desktop; in VS Code both look like links, clicking was not confirmed.
- **The sample for that look missed the case that matters.** Its link and its target stood in the same part. Since both apps resolve such links, a link in a contribution would have lost a target written elsewhere. Corrected: each part gets the targets it names. Both apps' engines answer with them; that the link works on the screen has not been seen yet. The kit tests reach this only through `withTargets`; the surfaces themselves are tested since they were added to the list.
- **Tasks 1 to 3 were reopened and verified again** on 2026-12-15 when the owner decided that preservation comes first but justifies no avoidable limitation (D84). The first version left three cases native: replies with reference links, lists numbered 1. 1. 1., and contributions inside a list item. Compared with Claude Code's own drawing, the first had no reason in the terminal, which shows such links as written, and the other two could be drawn. What still stays native is in `design.md`. Task 4 stands: how a reply is redrawn when it is complete did not change.
- **The number of an attributed item was lost** in the first version ("1.", aside, "3."), so "point 2" further down pointed at nothing. It now stands beside the aside.
- **One recorded attribution stays as written:** it stands on a later line of a list item's text, not at the start of a block, which the specification asks for.
- **The bar is a filled column, not a `quote` border.** The border brings an empty row above and below, so two contributions in a row stood two lines apart, against the specification. Pulling them together with a negative margin covered a line of text (observed, `3-implementation/conversation/sp-a.txt`), which D82 rules out. A column one cell wide in the persona's colour has no rows of its own. It is wider than the bar of the prototype.
- **The corpus has 77 replies, not 154.** The earlier count read every reply twice, from the run's output and from its session record; the same holds for the 110 blocks with attributions, which are 55. The proportions in D75 are unaffected. The replies hold no code blocks, quotes or tables, so those rest on constructed cases.
- **The colon is required,** as the design says. 13 paragraphs of the corpus open with a sentence about a persona ("Tilda (Tester) has found a related case"), which the prototype would have taken for a contribution.
- The scanner is in a file of its own, `reply.ts`, so that it is tested without drawing.
- Where a line inside a contribution's paragraph starts with another persona's attribution, a new aside begins, so that nobody's words stand under another name. The corpus has no such case.
- A drawn reply gets the empty line above it that Claude Code's own replies have.

## Open Questions

None
