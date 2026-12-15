# Prior art: visual presentation of persona and multi-agent frameworks in coding agents

Survey of 2026-12-14 by a research subagent; shortened in wording only. Entries marked "snippet" rest on search results, not on a page that was opened.

## Claude Code mods that redraw replies
- murph12F/reply-ui (https://github.com/murph12F/reply-ui): terminal only; tables, prompt band, TLDR cards, "Pick" blocks. Redraws only after a reply finishes, because mods have no hook on streaming text. Greys assume a dark background. A broken hook falls back to the normal drawing.
- innkuika/a2ui-claude-mod (https://github.com/innkuika/a2ui-claude-mod): ```` ```a2ui ```` JSON fences drawn as cards; raw while streaming or on parse failure; raw in cloud sessions with no surface. Prototype.
- stan-dani/a2ui-render (snippet).
- Anthropic sample mods: https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods
- "claude-gfm-render": repository 404, unconfirmed.
- Open issues, all on Desktop: #111521 `AssistantMessage` trees replaced by the default drawing about 2 s after a session opens; #116149 a reply with several text blocks shares one requestId, so a rewrite is drawn twice; #106083 transcript jumps past a mod-drawn message (snippet).

## Other Claude Code mechanisms
- Output styles: system-prompt instructions only ("It doesn't guarantee that something always happens"); `force-for-plugin` overrides the user's style; not applied to subagents other than forks.
- Subagent `color`: 8 fixed colours, native, distributable. OpenCode has an equivalent.
- Status lines: user or project settings; not in the VS Code panel (#55643 and others); ccstatusline and claude-powerline need user setup and sometimes fonts.

## Persona frameworks
- BMAD-METHOD: emoji icons per persona, bold `**Winston (Architect):**` turn headers in party mode; prompt convention only. Emoji crashed a Windows cp1252 console (#2682, fixed). https://docs.bmad-method.org/customize/run-multi-agent-discussions/
- SuperClaude, Superpowers, Metaswarm, agent-os: no in-terminal visual layer found.

## ANSI and emoji
- Claude Code #84144 (closed, not planned): ANSI stripped from assistant text, residue visible; Bash tool output renders 24-bit colour. #16790 similar for tool output.
- Codex #48451: ANSI in hook `systemMessage` (closed as completed).
- Claude Code #84986 (open, reproduced by a maintainer): VS16 emoji counted as one column, two drawn; layout corrupts in WezTerm, tmux, Terminal.app, VS Code. Codex #11211, #52375 similar.

## GitHub alerts
- Not rendered natively by Claude Code (#26390 lists GFM gaps) or Codex.
