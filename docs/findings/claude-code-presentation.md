# Presentation in Claude Code

**Status:** Settled findings of the presentation work of 2026-12-14 and 2026-12-15, which is concluded. One thing was left unproven: the persona on the desktop app's reviewer rows (D88)
**Scope:** what Claude Code and Codex let a plugin show, and how they behave when it does. The decisions drawn from it are in [presentation.md](../design/presentation.md)
**Versions:** terminal 2.1.346 and 2.1.347, desktop app (engine 2.1.345), VS Code extension 2.1.346, Codex source 0.177.1. Both agents change often: check a finding again before relying on it in another version

Labels: **observed** (seen on a screen, in a session record or in the program), **documented** (official documentation or the API declarations), **computed**.

## What a plugin can show

| | Claude Code | Codex |
| --- | --- | --- |
| The assistant's replies | Can be redrawn by a hooks module, from 2.1.287 (documented). The module sees a reply only when it is complete | Cannot be styled. No hook changes the text, and control characters are removed (observed, source) |
| A line above the prompt | Yes, by the module | No |
| Running agents | Yes, in some places (below) | No colour per agent; plugins cannot define roles (observed, source) |
| Colour codes written by the model | Removed (reported in Claude Code's issues) | Removed (observed, source) |
| `> [!NOTE]` callouts | Not drawn as callouts (reported in Claude Code's issues) | Stay literal (observed) |

- **Codex loads `hooks/hooks.json` of a plugin by default,** also when its manifest names no hooks (observed, source). A module for Claude Code must live elsewhere.
- **A module does not load** in an untrusted folder, with hooks disabled, or where an organization forbids it (documented). `claude -p` runs it and draws nothing (documented).

## Skills and activities

- **`skill.prompt` is not an invocation.** It also fires for a skill preloaded into a subagent and does not say where it runs (documented). `tool.call` for the Skill tool carries `agentId` in a subagent only, and a typed command arrives as `prompt.submit` with its `command`.
- **The model may call a skill by its short name,** `fix` in place of `hive:fix`, and Claude Code reports it as called (observed). Whoever filters by the plugin's name misses it.
- **A value stored with `lasts: 'transcript'`** survives resuming and compacting and is gone after `/clear` (observed).
- **`metadata` in a skill's frontmatter** is the supported place for own keys. Claude Code does not show it to the model, Codex does (observed).

## Drawing without losing content

- **After a failed hook, Claude Code draws what the hook had handed it.** Every tested failure kept the content when nothing altered had been handed over: an exception before or after the call, an invalid call, a refused tree. Content was lost only where the module had handed over a shortened text (observed in replays, one variant of the module per kind of failure).
- **The price** of drawing a reply wholly is Claude Code's bullet. No property controls it.
- **Not tried:** a tree that fails while a surface paints it. Documented: Claude Code draws its own.

## How Claude Code draws Markdown

Observed in the terminal, 2.1.347, unless another surface is named.

- **A numbered list counts on from its first number,** whatever the other items say: 1. 1. 1. is shown as 1, 2, 3. A list cut in two starts again unless the numbers are written out.
- **Numbered lists inside an item** are shown with letters, one level deeper with roman numerals. Drawn apart from their item they change their markers.
- **Reference links** (`[text][1]`) are shown as written in the terminal, target included. The desktop app and VS Code resolve them, and need the target in the same Markdown element.
- **A `quote` border** brings an empty row above and below. Pulled together with a negative margin it covered a line of text.
- **A finished reply is redrawn once.** While it is written it looks as Claude Code draws it. In 34 repaints of one recorded reply nothing was lost or shown twice (one live reply).
- **An empty line is the smallest space** between two elements in the terminal.

## Colour

- **A module cannot ask which theme is active,** and named colours do not adapt: yellow on white reaches 1.4:1 (observed).
- **One fixed value per persona can serve both themes** at medium luminance, at least 3.8:1 on white, `#f5f5f5`, `#1e1e1e` and black (computed), drawn as given (observed). Backgrounds of medium brightness are not covered.
- **A first palette merged two personas for people with red-green blindness:** distance 0.038 between two of them, against at least 0.078 in the set chosen (computed, simulated deuteranopia).
- **Theme keys for a neutral bar** (observed, contrast computed on `#1e1e1e` and on white):

  | Key | Dark | Light |
  | --- | --- | --- |
  | `inactive` | `#999999`, 5.9:1 | `#666666`, 5.7:1 |
  | `promptBorder` | `#888888`, 4.7:1 | `#8a8a8a`, 3.5:1 |
  | `subtle` | `#505050`, 2.1:1 | `#afafaf`, 2.2:1 |

## The surfaces differ

- **The line above the prompt** works in the terminal, the desktop app and VS Code (observed). VS Code adds "From the hive plugin". Claude Code's own surveys use the same place, and a plugin has to make room (documented).
- **Not every list of agents asks plugins.** VS Code's Agent map does not, nor does the desktop's Background tasks pane. The running agent's line in VS Code's focus view does (observed on the screen). So does the card Background tasks in the desktop's session rail, according to the program's code; a plugin's drawing was not conclusively seen there.
- **The desktop's rail and pane have the same name.** The session rail is the column to the right of the conversation (⌘⇧A). Its last card, Background tasks, is there only while something runs. A side pane can take the rail's room (observed in the program's code).
- **In VS Code's focus view the agent's line has no controls,** also without a plugin. Opening and stopping happen in the Agent map (observed in the program's code). Once an agent is stopped there, its line goes (observed on the screen).
- **The terminal removes a subagent's row** the moment it finishes, and dims a row that is not selected (observed).
- **An ordinary VS Code panel can be narrower than 60 character columns.** A limit taken from a terminal hid the personas' roles there (observed).

## What Hive's replies offer

- The recorded persona runs hold 77 reply blocks, 55 with attributions. About 82 % of the attributions open a paragraph or a list item, so they can be recognized without asking the model for anything. Earlier counts of 154 and 110 took each block twice.
- The recorded replies hold no tables, code blocks or quotes. Those rest on constructed cases.
- Nothing in the text marks a decision or a concern. A presentation that inferred it would mislead exactly where Hive separates proposals from decisions (D77).

## How it can be checked

| Way | Shows | Does not show |
| --- | --- | --- |
| `claude plugin test` (`tests/presentation`) | That the module answers as intended, per surface, and that its tree is valid | How it looks, or whether an app asks for it |
| Replaying a hand-written session with `--resume` | The real drawing in the terminal, without a model request | Streaming; the apps |
| Asking an app's own engine, without its window | What the app would be given to draw | Whether a panel asks, and how it looks |
| A person looking at the app | The result | |

None of them replaces a look at the app: tests, replays and engines all passed while contributions still touched and the reviewer's identity was nowhere to be seen.

## Other frameworks

BMAD marks personas with emoji and bold names by instruction to the model. In SuperClaude, Superpowers, Metaswarm and agent-os no visual layer in the terminal was found. Emoji were not used: some are counted as one column and drawn as two, which breaks the layout in several terminals (Claude Code issue 84986).

## Evidence

Outside this repository, in `hive-reliability-evidence/13-visual-presentation/`: `1-investigation/research/` (three research reports with their sources), `2-design-questions/` (failure variants, palette), `3-implementation/` (screens, replays, the apps' engines). Its README explains each folder.
