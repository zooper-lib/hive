# Codex: what a plugin can change about how conversations look

Research report of 2026-12-14. Source read at tag `rust-v0.177.1` (commit `68bee04`), paths relative to `https://github.com/openai/codex/blob/rust-v0.177.1/codex-rs/`. The docs at developers.openai.com/codex redirect to learn.chatgpt.com/docs. Written by a research subagent; shortened in wording only. The 325 MB source checkout is not kept; check out the tag again to reproduce.

**Short answer:** a plugin cannot style the assistant's own text. Control characters are filtered from model output, no hook rewrites message text, there is no admonition syntax.

## Hooks
- Events (https://learn.chatgpt.com/docs/hooks): SessionStart, SessionEnd, PreToolUse, PermissionRequest, PostToolUse, PreCompact, PostCompact, UserPromptSubmit, SubagentStart, SubagentStop, Stop, Interrupt, PreModelRequest, PostModelRequest. Only `command` and `mcp_tool` handlers run. `[features] hooks` stable, on by default.
- A plugin loads `hooks/hooks.json` by default; a manifest `"hooks"` entry can name other paths (`core-plugins/src/loader.rs`).
- Hooks are not trusted automatically: the user reviews them in `/hooks`; a project cannot pre-trust (`hooks/src/config_rules.rs`, `hooks/src/engine/discovery.rs`). Plugins with lifecycle hooks are not eligible for the public directory (https://developers.openai.com/codex/plugins/build).
- `systemMessage` shows as a `↳ Hook · <text>` cell and renders ANSI SGR (`tui/src/history_cell/hook_cell.rs`; undocumented).
- No hook transforms assistant text.

## Plugin contents and manifests
- `skills`, `onboardingSkill`, `mcpServers`, `apps`, `hooks`, `interface`. No agents, themes, status line, output styles.
- Manifest priority (`exec-server-protocol/src/protocol.rs`, `DISCOVERABLE_PLUGIN_MANIFEST_PATHS`): `.codex-plugin/plugin.json`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`. Hive's `.codex-plugin/plugin.json` names no hooks, so Codex reads `plugin/hooks/hooks.json`: a Claude Code module must live elsewhere.

## TUI Markdown (`tui/src/markdown_render.rs`)
- Headings keep a literal `#`; bold, italic, strikethrough; blockquotes `> ` (coloured, observed); lists; task lists; adaptive tables; highlighted code; OSC 8 links; raw HTML as text.
- `> [!NOTE]` stays literal (observed). ANSI in model output: ESC stripped (`tui/src/insert_history.rs`).

## Status line, notifications, themes
- `tui.status_line` built-in items; custom MCP provider behind experimental `tui_extensions_statusline`, off by default, user-selected only.
- `tui.notifications`, `notify`: user config only. `tui.theme`: user config; no plugin field.

## Subagents
- Roles in `~/.codex/agents/` or `.codex/agents/`; plugins cannot define roles. `nickname_candidates` (source only): ASCII letters, digits, spaces, `-`, `_`. TUI shows bold nickname, `[role]`, model; no per-agent colour.

## IDE extension and app
- Closed source. Extension bundle contains a GFM renderer (tables, KaTeX, Mermaid, Shiki) and a prompt string telling the model not to use `[!NOTE]`. Not confirmed for chat.
