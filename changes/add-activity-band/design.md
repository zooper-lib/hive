# Add activity band: design

The decisions on what is presented are in `docs/design/presentation.md` (D75 to D82). This holds how the band and the module are built.

## Decisions

### The module lives in `plugin/claude-code/`, named only in Claude Code's manifest

`plugin/.claude-plugin/plugin.json` gets `"hooks": "./claude-code/hooks.json"`, and the type contract of the module's stored values (`"types"`). The Codex manifest is unchanged. The folder is not `hooks/`: Codex loads `hooks/hooks.json` by default when its manifest names no hooks (observed, Codex source 0.177.1), and a path named only in Claude Code's manifest is not loaded by Codex (observed, round 1 of the investigation). Codex therefore sees the folder as inert files.

`tests/distribution` allows `claude-code` among the plugin's top-level entries and refuses a `plugin/hooks/` folder, so that Codex never starts loading the module.

### One entry module, one file per capability

Claude Code accepts one hooks module per plugin; the entry module may import files beside it (both observed with `claude plugin validate` and `claude plugin test`, 2.1.346). `register.tsx` registers each capability from its own file: `band.tsx` here, later `reviewers.tsx` and `conversation.tsx`, and `personas.ts`, which all three use. A capability can be left out by removing one line.

### Persona names and roles from the definitions, colours in the module

`personas.ts` reads `docs/personas/*.md` under the plugin root at run time: the name from `# <Name>`, the role from `**Role:** <Role>`. The module holds only the colour per persona name (D76: presentation data, keyed by persona). Assignments from the set optimised for colour blindness (D82), each at least 3.8:1 on white, `#f5f5f5`, `#1e1e1e` and black (computed in `13-visual-presentation/2-design-questions/palette/`):

| Persona | Colour |
| --- | --- |
| Priya (Product Owner) | `#b84ccf` |
| Cora (Customer) | `#cb592f` |
| Anders (Architect) | `#516efd` |
| Diego (Developer) | `#3a849a` |
| Tilda (Tester) | `#cb517e` |

A persona without a colour, or a colour that cannot be used, gets a neutral bar from a theme key. `subtle` measured 2.1:1 on the dark theme; the key is chosen by measurement in both themes, at least 3:1, during implementation. The name is drawn in the normal text colour, the role with `dimColor` (observed to follow the theme).

### The lead as skill metadata

Each led skill's frontmatter gets `metadata:` with `hive-lead: <Name>`, the name as in the persona definition. `metadata` is the officially supported field: a string map in the Agent Skills specification, documented by Claude Code as not acted on, and ignored by Codex apart from its own key (D78 findings). The lead sentence stays as it is, for the model. A test in `tests/instructions` keeps them consistent: every skill with a lead sentence names the same persona in `hive-lead`, that persona has a definition, and no skill without a lead sentence has `hive-lead`.

The module reads `hive-lead` from the installed `skills/<name>/SKILL.md` through the file system, with a reader for this one key, not a YAML parser.

### Invocation in the main session

- **Invoked by the model:** `tool.call` for the Skill tool, without `agentId` (a subagent's call carries one), naming a skill of this plugin. The band changes only after the call succeeded.
- **Typed by the user:** `prompt.submit` with `command` naming a skill of this plugin.
- **Not an invocation:** `skill.prompt`, which also fires for a skill preloaded into a subagent and does not say where it runs.

The activity is stored with `lasts: 'transcript'`: kept on resume and compaction, absent after `/clear` (documented). Nothing else clears or changes it: no turn end, interruption or other plugin's skill.

### Surfaces where the band is drawn

The band is drawn only on surfaces where its behaviour has been established (D81), held as a list in the module. It started with the terminal; the desktop app and the VS Code extension were added after the band was observed there (2026-12-15). Elsewhere the hook leaves the site to Claude Code.

### Failure

The band hook answers its own tree or leaves the site to Claude Code; it never hands Claude Code altered props. A failure leaves the band empty and touches nothing else (documented: a skipped hook's site is drawn by the engine, which draws no band). An unreadable persona folder or skill file means no lead, or no band, never an error in the conversation.

### Checks run locally

`tests/presentation` holds the module's tests for Claude Code's test kit and a `unittest` runner that copies `plugin/` to a temporary folder, adds the tests and runs `claude plugin validate` and `claude plugin test` there, so that no test file is distributed. Without `claude` on the path the suite is skipped and says why. CI does not install Claude Code: its results depend on the Claude Code version, which updates itself, and no CI infrastructure is added for it. A skip is acceptable in CI and in everyday runs, but not for a release: the release skill runs the suite and stops when it was skipped or failed, so a release containing the module is made only after its tests actually ran and passed. `docs/releasing.md` says so.

Plugin modules need Claude Code 2.1.287 or later. In older versions, with modules disabled, or in an untrusted folder, the module does not load and Hive works as before (documented).

## Findings

- **Neutral bar: `inactive`** (measured on 2026-12-15, Claude Code 2.1.347, colours read from the terminal's raw output):

  | Key | dark | on `#1e1e1e` | light | on white |
  | --- | --- | --- | --- | --- |
  | `inactive` | `#999999` | 5.9:1 | `#666666` | 5.7:1 |
  | `promptBorder` | `#888888` | 4.7:1 | `#8a8a8a` | 3.5:1 |
  | `subtle` | `#505050` | 2.1:1 | `#afafaf` | 2.2:1 |

  `suggestion`, `permission` and `planMode` also reach 3:1 but are coloured, so they are not neutral.

## Open Questions

None
