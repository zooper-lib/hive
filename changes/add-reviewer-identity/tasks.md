# Add reviewer identity: tasks

## Tasks

- [x] 1. `reviewers.tsx`: identification at `agent.spawn` and the stored pairs, registered in `register.tsx` ("Identification at the start of the subagent")
  - Verify: kit tests in `tests/presentation`: a prompt with Tilda's full definition identifies Tilda; one with Diego's and Tilda's identifies nothing; one with Tilda's heading but another role line identifies nothing; a prompt that names Tilda in prose identifies nothing
  - Evidence: on 2026-12-15, `python3 -m unittest discover tests/presentation`: all kit tests passed, 9 of them in `reviewers.test.tsx` with every case named here. Seven deliberate faults were tried; six made the suite fail, and for the seventh (the role line not compared) a test was added
- [x] 2. The `AgentRow` drawing and the surface list ("The row keeps Claude Code's own drawing", "Surfaces")
  - Verify: kit tests on each surface: an identified row holds what is beneath (`keepsBeneath` true) and the name; an unidentified row is left to Claude Code; with the persona folder unreadable the row is left to Claude Code
  - Evidence: on 2026-12-15, same run, for the terminal, the only surface in the list. With desktop and VS Code added to the list in a copy, the same tests passed on both, except the one that expects those surfaces to be left alone. The name's colour was observed after its correction on a subagent's row: `#ffffff` in a dimmed row
- [x] 3. Acceptance with a real review, terminal (D79, D81). Run `hive:review` with two reviewers on a small change in a throwaway project, with the usual model; present the plan and expected usage before the run (subscription only)
  - Verify: recorded under `Findings`: each reviewer's prompt (from the session's records) holds its own definition verbatim and no other; each row shows the right persona for as long as Claude Code shows the row, with Claude Code's status, duration and tokens; when Claude Code removes the row, nothing of Hive's stays; each reviewer's findings are written from its persona's perspective, judged by reading them. One run establishes feasibility, not reliability. If a prompt paraphrases the definition or holds several, stop and bring it back to the owner (D79)
  - Evidence: on 2026-12-15, the live review under Findings, read again against the decided lifecycle (D83): the rows named Tilda and Cora for as long as Claude Code showed them; after `Agent "Tilda reviews product definition" finished · 42s` and the same for Cora the recorded screens hold no row and nothing else of Hive's about them. No new run was needed, the code did not change. A finished row that Claude Code keeps was not observed; a kit test covers it
- [ ] 4. Desktop app and VS Code extension: observe an identified row on each (the owner's screen, or computer use with approval), including that the row can still be opened or stopped; add a surface only where that holds
  - Verify: an observation per surface under `Findings`; the surface list matches it
- [x] 5. `CHANGELOG.md` under Unreleased, for users
  - Verify: read it
  - Evidence: read on 2026-12-15; the installation guide describes it too
- [ ] 6. Whole change
  - Verify: all four suites pass; `claude plugin validate plugin` has no error; `python3 plugin/scripts/hive.py validate add-reviewer-identity` reports that the delta fits

## Findings

- **Desktop app and VS Code: no identity was visible where the owner looked, and the module is not the cause** (observed by the owner on 2026-12-15 with the viewing build, Claude Desktop (engine 2.1.345) and the VS Code extension 2.1.346; a subagent with Tilda's definition). Task 4 stays open and both surfaces stay switched off. What was established, step by step:

  | Question | Answer | From |
  | --- | --- | --- |
  | Did the prompt hold the definition? | Yes, word for word, in both apps | The sessions' records |
  | Did the hook run and match? | Yes: both sessions stored `reviewers: {<agent id>: "Tilda"}` | The sessions' records |
  | Does the app's engine answer with Hive's row? | Yes, from the first request: bar, "Tilda", then the native row | Both apps' own engines, asked as the apps ask them (`3-implementation/apps/headless.py`, two short Haiku sessions) |
  | Does the panel ask for it? | VS Code's Agent map does not; its code names it as not offered to plugins. Nor does the desktop's Background tasks pane | The apps' interface code |
  | Where do the apps ask? | VS Code: the line of a running agent in the conversation, only in focus view. Desktop: the section Background tasks in the session rail | The same code, and the API's description of `AgentRow` |

  That the desktop panel looked at was the pane and not the rail is an inference. The rail and the focus view have not been looked at yet. In VS Code's ordinary view there is no row that could be enhanced.
- The native information stayed visible. Stopping and the finished row were not fully checked.
- The specification first asked for the persona on a completed row, which the terminal does not have. The owner decided that Claude Code's own lifecycle applies (D83); the scenario and the check of task 3 follow that. The code needed no change.
- **Stricter than the design, as the specification asks.** The design identifies a persona by its heading and role lines. The specification leaves the row native when the prompt holds an altered definition, which those two lines cannot tell. A subagent is therefore identified only when its prompt holds the whole definition word for word (white space at line ends aside) and the heading and role line of no other persona.
- **The name is drawn in the theme's text colour explicitly.** Claude Code dims a row that is not selected, and without it the name was dimmed too (observed in the review run).
- **Real review in the terminal** (observed on 2026-12-15, Claude Code 2.1.347, Opus 5.5, one run; plan and usage approved beforehand; screens and raw stream in `hive-reliability-evidence/13-visual-presentation/3-implementation/reviewers/`). `hive:review` on the product definition of `confirm-club-deletion`, with Tilda and Cora:
  - Each reviewer's prompt holds its own definition verbatim and none of the other four (compared with the files).
  - From the first second to the end, the rows read `◯ ▎Tilda general-purpose  …` and `◯ ▎Cora general-purpose  …`, with Claude Code's changing description, duration and tokens.
  - The findings are written from each perspective: Tilda argues from the case the delta leaves undecided, ran it against the code and names what would show it; Cora argues from an owner typing the name and a co-owner who was promised 90 days. The prompt therefore establishes who reviews and is not mere context.
  - A finished reviewer's row is removed by Claude Code at once (D83).
  - One run shows that it works, not that it always does.

## Open Questions

None
