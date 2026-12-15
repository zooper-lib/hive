# Add conversation rendering: tasks

## Tasks

- [ ] 1. The block scanner and attribution recognition in `conversation.tsx` ("A block scanner, not paragraph splitting", "The parts cover the reply exactly")
  - Verify: kit tests in `tests/presentation`: for each of the 154 recorded reply blocks (fixture) the parts put back together equal the block; the cases of `What is not an attribution` yield no aside; a code block with an attribution line, a list item with an empty line inside, a numbered list with an attributed middle item, a quoted attribution and a bold one each yield the expected parts
- [ ] 2. Drawing, registered in `register.tsx`, with the surface list ("Drawing a reply", "Surfaces")
  - Verify: kit tests on each surface in the list: a reply with a heading, a table, a code block and one aside holds every passage once (`drawn()`); a reply without attribution and a summary block are left to Claude Code (`keepsBeneath` true); at 56 columns the aside holds the name and not the role; with the persona folder unreadable the reply is left to Claude Code
- [ ] 3. Replays of the hand-written conversation with the finished module, terminal, 110 and 56 columns, dark and light theme (evidence tools: `make_replay.py`, `drive.py`, `fallback/check.py` in `13-visual-presentation/2-design-questions/`)
  - Verify: `check.py` reports no missing passage in all four; one empty line between groups; screens kept under `Findings` by path. The failure-mode replays of the investigation are not repeated: the design keeps the condition they established (no altered hand-over), which task 2's kit tests check
- [ ] 4. Acceptance while a reply streams, terminal: one live reply that contains attributed contributions, small model, throwaway project with Hive from this branch; present the plan and expected usage first (subscription only)
  - Verify: recorded under `Findings`: snapshots during and after streaming; no passage missing or repeated at either point
- [ ] 5. Desktop app and VS Code extension: observe a reply with asides on each (the owner's screen, or computer use with approval); add a surface only where the reply was complete and readable
  - Verify: an observation per surface under `Findings`; the surface list matches it
- [ ] 6. `CHANGELOG.md` under Unreleased, for users
  - Verify: read it
- [ ] 7. Whole change
  - Verify: all four suites pass; `claude plugin validate plugin` has no error; `python3 plugin/scripts/hive.py validate add-conversation-rendering` reports that the delta fits

## Findings

## Open Questions

None
