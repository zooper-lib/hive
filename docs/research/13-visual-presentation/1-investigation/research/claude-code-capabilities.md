# Claude Code: what a plugin can change about how conversations look

Research report of 2026-12-14, checked against code.claude.com and the Claude Code changelog (latest entry 2.1.346, the build installed locally). The changelog carries no dates, so only version numbers are given. Written by a research subagent; kept here as it was reported, shortened in wording only.

Classes: DOCUMENTED (official docs page), CHANGELOG-ONLY, NOT FOUND.

## 1. Mods (`hooks/hooks.json` with `modules`, `register(on, options)`)

DOCUMENTED under the name "mods". Not labelled experimental in the docs read.

- Overview: https://code.claude.com/docs/en/plugins/mods
- Reference: https://code.claude.com/docs/en/plugins/mods/reference
- Drawing: https://code.claude.com/docs/en/plugins/mods/interface
- API: https://code.claude.com/docs/en/plugins/mods/api
- Admin: https://code.claude.com/docs/en/plugins/mods/admin
- Create: https://code.claude.com/docs/en/plugins/mods/create
- Changelog 2.1.287: "Added Claude Mods: plugins may now modify deeper behavior". On by default from 2.1.287 (overview) or 2.1.286 (admin page). Earlier opt-in variable `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` is ignored from 2.1.287.
- Render sites documented: Pane, AbovePrompt, AbovePromptList, BesidePrompt, Underlay, Placed, Backdrop, UserMessage, AssistantMessage, ToolUse, ToolResult, ToolGroup, CommandOutput, AskUserQuestion, ToolProgress, Spinner, TurnDuration, InfoNotice, SessionMode, PromptHint, AgentRow, Placeholder.
- `StatusLine` and `CodeBlock` as render sites: NOT FOUND in the docs (both are in the API declarations the CLI ships).
- `$.ui.toast`, `$.ui.status`: DOCUMENTED. `$.theme.set`: DOCUMENTED for desktop and mobile only; replaced `$.ui.backdrop` in 2.1.319.
- `session.append`, `prompt.compose`: DOCUMENTED. `turn.step`: changelog references only (events page not read).
- Trust: no mod loads in an untrusted directory until the trust prompt is answered. Users turn mods off by disabling the plugin, `--safe-mode`, or `"disableAllHooks": true`. Built-in guard `cc-plugin-sec-default` loads with managed settings or Team/Enterprise login. Anthropic can switch installed mods off remotely.
- Org policy: `allowManagedModsOnly`, `allowManagedHooksOnly`, `disableAllHooks`, `disableSideloadFlags`, `prependPlugins`/`appendPlugins`, `allowModsToOverrideDenyRules`, marketplace restrictions (https://code.claude.com/docs/en/plugins/org).
- Surfaces: terminal (also editor terminals and JetBrains) yes; desktop Code tab yes, some elements terminal-only; VS Code chat panel from extension 2.1.299 (2.1.304 without feature flags); `claude -p` and Agent SDK run hooks but draw nothing; Remote Control draws locally; cloud partial; WSL in desktop no; SSH in desktop only local mods; claude.ai web not listed.

## 2. Output styles

DOCUMENTED, current (https://code.claude.com/docs/en/output-styles, https://code.claude.com/docs/en/plugins/components).
- A plugin ships `output-styles/<name>.md`; shown as `<plugin>:<name>`.
- `force-for-plugin: true` applies it whenever the plugin is enabled and overrides the user's `outputStyle`; first loaded wins.
- History: deprecated 2.0.30, un-deprecated 2.0.32; `/output-style` deprecated 2.1.73, re-added 2.1.269.

## 3. Classic command hooks

DOCUMENTED (https://code.claude.com/docs/en/hooks).
- `systemMessage` is "Warning message shown to the user", discarded by several events (InstructionsLoaded, Setup, MessageDisplay, Notification, SessionEnd, ConfigChange).
- `MessageDisplay` (2.1.152): `displayContent` replaces displayed assistant text, display only. Use from a plugin's hooks.json: NOT CONFIRMED.
- No hook rewrites stored assistant text.

## 4. Status line

User or project settings only (https://code.claude.com/docs/en/statusline); managed settings too (2.1.336). Plugin-provided status line: NOT FOUND. `subagentStatusLine` added, then removed in 2.1.323.

## 5. Markdown and ANSI

- Markdown element in mods "formatted the way Claude's replies are" (DOCUMENTED). `maxProseWidth` setting (DOCUMENTED).
- Tables, headings, lists, links, blockquotes with a continuous left bar: CHANGELOG-ONLY (2.1.97, 2.1.76).
- ANSI in status lines: DOCUMENTED supported. ANSI in assistant text, tool output, hook output: no statement in docs.
- Changelog: 2.1.334 colours in command output fixed; 2.1.329 control sequences shown as symbols (VS Code).

## 6. Subagent `color`

DOCUMENTED: red, blue, green, yellow, purple, orange, pink, cyan; shown in task list and transcript (https://code.claude.com/docs/en/sub-agents). Supported for plugin agents. Ignored in `--agents` JSON.

## 7. Themes

- Custom terminal themes in `~/.claude/themes/<slug>.json`, chosen in `/theme` (https://code.claude.com/docs/en/terminal-config).
- Plugin themes under `experimental.themes`; read-only; a plugin cannot make one the default.
- `$.theme.set`: desktop and mobile only.
