# Research findings: upstream frameworks and standards

Verified facts from source inspection on 2026-12-08. These are findings, not decisions. Decisions live in [decisions.md](decisions.md). Anything marked *unverified* was not confirmed from source.

## Inspected revisions and licenses

| Project | Revision | License | Notes |
| --- | --- | --- | --- |
| Fission-AI/OpenSpec | 7413e41 (v2.3.0); hands-on tests with installed v1.14.1 | MIT | |
| bmad-code-org/BMAD-METHOD | 5b9138e (v7.2.1) | MIT | `TRADEMARK.md` reserves "BMad" names and logos; adapted material must not use the `bmad-` prefix or branding |
| obra/superpowers | 22f0b46 (v7.0.2) | MIT | `writing-skills/references/anthropic-best-practices.md` is a copy of Anthropic docs; do not redistribute |
| mattpocock/skills | b2fb441 | MIT | `engineering/pr` is reproduced from humanlayer `show-me`; avoid |
| agentic-development/adev-plugin | dfeff0a (v0.28.1) | MIT | |
| awslabs/aidlc-workflows | 783c5ab (v2.11.5) | MIT-0 | |
| bradygaster/squad | 7b731ec | MIT | Role catalog adapted from agency-agents (MIT); keep attribution if reused |
| dsifry/metaswarm | 1ca18ad | MIT | |
| github/spec-kit | 09a20b1 | MIT | Checked only for its specification model |

All are permissive. Adapted copies must keep the upstream MIT notice.

## Specification engine: OpenSpec

Hands-on results (v1.14.1 CLI, scratch project) and source reading (v2.3.0).

**Works natively**

- Living specs in `openspec/specs/<capability>/spec.md`, delta specs in `openspec/changes/<change>/specs/<capability>/spec.md` with `ADDED / MODIFIED / REMOVED / RENAMED Requirements`, archive into `openspec/changes/archive/YYYY-MM-DD-<change>/`.
- Custom workflow schemas (`openspec/schemas/<name>/schema.yaml`): artifacts, `requires` dependencies, templates, per-artifact instructions. A behavior-first schema (`specs` requires nothing, `design` requires `specs`, `tasks` requires both, no proposal) validated, reported status, and archived correctly.
- `openspec status --change <x> --json` gives the artifact graph state (`done / ready / blocked / skipped`); `openspec list --json` gives active changes with task progress. This is a ready-made basis for next-step guidance without a parallel status system.
- `openspec instructions <artifact> --change <x> --json` returns template, instruction, project `context` and `rules` from `openspec/config.yaml`, and dependency paths. This is the documented integration surface (`docs/agent-contract.md`).
- `openspec validate --strict` checks delta structure, SHALL/MUST wording, scenario presence and WHEN/THEN shape.
- Stale-base detection: when change B modifies a requirement that change A already changed and archived, `validate` reports the scenarios B would drop and `archive` aborts without writing. Verified by experiment.
- `skip_specs: true` in a change's `.openspec.yaml` covers technical changes with no behavioral delta. `retire_capabilities: true` covers removing a capability.
- Unknown keys in `.openspec.yaml` are ignored and preserved (tested with `depends_on`).
- The CLI runs without `openspec init`: a hand-written `openspec/config.yaml` plus directories is enough. `init --tools none` also exists. OpenSpec's own skills are therefore optional.
- v2.3 adds lifecycle actions: named agent instructions in `config.yaml` attached to hooks such as `change.apply.before` and `change.archive.before`.

**Constraints**

- The root directory name `openspec/` is hardcoded (`src/core/project-dir.ts`).
- A change is always a directory directly under `changes/`; no nesting.
- `openspec show <change> --json` fails when the change has no `proposal.md` (v1.14.1 and v2.3.0). Validate, status and archive do not need it.
- Archive and sync locate deltas through the artifact whose id is `specs` and whose path is under `specs/`. A custom schema must keep that artifact id and path.

**Missing**

- No dependency metadata between changes, no ordering, no cycle detection. OpenSpec's own conventions spec says dependency order "MAY be documented in proposal prose until formal change stacking metadata is available". No issue plans it (searched 2026-12-08).
- No overlap or conflict report across active changes. The bulk-archive skill does this by agent judgment. Stale detection covers dropped scenarios only, not changed requirement text.

**Direction risk**

- Issue #2033 (open): maintainers state "agent-driven spec reconciliation is the better long-term direction". The deterministic merge in `openspec archive` is in maintenance mode: still supported, bugs fixed, no new merge features. No deprecation, no timeline, no format change proposed. A later comment explores editing specs directly instead of writing deltas; explicitly exploratory.
- v2.0 moved to skills-only delivery in `.agents/skills/`; v2.1 delegates installation to the Vercel `skills` installer.

**Alternatives checked**

- spec-kit: per-feature `specs/<feature>/spec.md`, plan, tasks. No living specification, no delta format, no consolidation step.
- ADEV: its own engine; "Live Spec" edited in place or amended by sibling revision files; no deltas; requires its Node CLI and an event log.
- BMAD, Superpowers, Pocock, AI-DLC: no living/delta specification model.

## Personas

- **BMAD v7** has two kinds of persona:
  - *Team members* (Mary the analyst, John the product manager, Sofia the product owner, Sally the UX designer, Winston the architect, Amelia the builder). Each has seven parts: name, title, icon, role (one sentence on what they do), identity (one sentence on who they are), communication style, and a list of three to six principles. Each is its own skill (`bmad-agent-pm`): calling it makes the agent become that persona, greet with its icon, keep the icon on every message and stay in character "until dismissed". The persona then hands the actual work to persona-neutral skills and carries its character along.
  - *Discussion voices* for group discussions (a security engineer, an adversary, a claim checker, a loop stopper and others). Each has only a name, icon, title and a two-to-three-sentence description. They are combined into named groups with a scene.
  - The definitions sit in `customize.toml` files read by Python scripts, with several layers of project and personal overrides. A team member's description is written a second time by hand in a roster file used for group discussions.
  - The principles are tied to BMAD's own method (epics, tickets, its document levels).
- **Squad:** canonical charter v0.1 has Purpose, Accountable Responsibilities, Non-Responsibilities, Review Authority. Its spec states that Name, Role, Expertise and Style "are not behavioral inputs". Identity reaches a subagent by pasting the charter into a generic subagent prompt.
- **Metaswarm:** measured that referencing a persona or rubric file does not apply it: 1 of 73 design reviewers and 0 of 36 adversarial reviewers opened their rubric. Fixed by embedding criteria in the agent definition and requiring a `Criteria applied:` receipt line.
- **Multi-persona discussion (BMAD party mode):** default is one context voicing all personas. The subagent mode is described upstream as "slower and costlier, and usually a weaker conversation". Rules for distinct voices are portable prose.
- Squad and Metaswarm both moved away from personality and private per-agent memory toward responsibility contracts and reviewed edits to tracked instructions.

## Skills: reuse candidates

No upstream separates behavioral specification from technical planning. Superpowers' design doc and Pocock's `to-spec` both mix them. The specification-stage skills have to be Hive's own; reuse pays off for grilling and from planning onward.

| Hive need | Best starting material |
| --- | --- |
| Grilling | Pocock `productivity/grilling` (30 lines); Superpowers `brainstorming` for sizing and playback |
| Idea refinement | BMAD `bmad-forge-idea` (single state file with Locked / Rejected / Weak points / Open) |
| Brainstorming, elicitation | BMAD `bmad-advanced-elicitation` and `methods.csv`; party-mode prose |
| Technical design | Superpowers `brainstorming` ("lay out the approaches"); Pocock `codebase-design/DESIGN-IT-TWICE.md`, `ADR-FORMAT.md` |
| Implementation planning | Superpowers `writing-plans` (Interfaces, Global Constraints, Review Focus); Pocock `to-tickets` (vertical slices) |
| Implementation and delegation | Superpowers `subagent-driven-development` prompts (`implementer-prompt.md`, `task-reviewer-prompt.md`, `fix-loop.md`) |
| TDD | Pocock `tdd`; Superpowers `test-driven-development` |
| Debugging | Pocock `diagnosing-bugs`; Superpowers `systematic-debugging` and `root-cause-tracing.md` |
| Verification | Superpowers `verification-before-completion` (claim-to-evidence table) |
| Code review | Pocock `code-review` (Standards and Spec axes kept separate); Superpowers `code-reviewer.md`; Metaswarm finding contract |
| Specification review | ADEV `review-specs` (blind parallel reviewers, PASS / PASS_WITH_NOTES / BLOCK, capped re-reviews) |
| Knowledge consolidation | Metaswarm `commands/self-reflect.md` Step 7 (named target file, exact change, evidence; default unapplied); Pocock `retro`. Neither does root-cause classification |
| Skill evaluation | Superpowers `writing-skills` (no-guidance control, repeated runs); Metaswarm grep tests on prompt text |

**Conventions worth taking**

- Skills refer to each other by name, never by `@` include or path (Superpowers).
- Descriptions are "Use when…" triggers only. A description that summarizes the workflow makes agents skip the body (Superpowers, measured).
- Small user-invoked wrapper skills call model-invoked primitives; user-invoked skills do not call each other (Pocock).
- Prohibition-style "iron law" prose helps only with discipline failures and measured worse than no guidance for output-shaping problems (Superpowers' own redesign doc).
- Review findings must cite what they protect (a requirement or scenario) to count as blockers (Metaswarm). Blocking verdicts name location, violated contract, evidence and clearing condition (Squad).
- Review loops need a cap (ADEV 3, AI-DLC 2, Metaswarm 10).

## Guidance, state and workflow

- BMAD, ADEV and AI-DLC all determine the next step from a dedicated state registry (`tickets.toml`, a JSONL event log, `aidlc-state.md`) driven by a CLI or engine. All three explicitly refuse to infer completeness from file presence or prose.
- ADEV and AI-DLC both started as prose and moved control flow into a CLI.
- Transferable without their engines: ADEV's next-step projection table; AI-DLC's per-stage `produces` / `consumes` frontmatter; AI-DLC's three separate proportionality axes (which stages run, depth of questioning, ceremony switches).
- ADEV measured about 31K tokens of duplication from re-invoking skills within one lifecycle. A router skill must be small.

## Session persistence

- No upstream has a temporary log that is deleted after its content is transferred.
- Closest: BMAD `bmad-facilitate`, where the target document is the only persistent state and each unsettled section carries an `<!-- open -->` marker removed when settled. BMAD `bmad-walkthrough` has a compact cross-session handover log template.
- Squad's per-agent history files went stale, caused a repeated reversed decision, and were walked back.

## Context discovery

- No upstream discovers project knowledge without imposing a directory layout.
- Transferable: a "context need → location" routing table in the project's agent instruction file (ADEV); essential versus load-when-relevant tiering (ADEV); Pocock's setup skill that writes pointers into `AGENTS.md`.

## Current state in the owner's projects: the Feng backend

**Nothing here is a goal, a template or an agreed format for Hive.** The Feng backend is one of the owner's projects that tries to move in Hive's direction with today's tools (OpenSpec, BMAD core tools, two custom skills). It is recorded only for the problems it shows.

- **Several tools are stitched together by hand:** BMAD skills for ideas, custom skills for settling behavior and implementation, OpenSpec for the change, plus a long project document explaining how they fit. This is the assembly work Hive exists to remove.
- **The same content is written twice:** technical decisions are recorded in one file and then restated as OpenSpec's `design.md`; behavior discussion is recorded in a draft and then restated as OpenSpec's proposal and delta specs. OpenSpec's artifact set forces the second copy.
- **Its `drafts/` folder is idea gathering and discussion,** not a settled record type. It was never agreed as a format.
- **Reusable skills contain project-specific knowledge:** the technical skill lists this project's own layers and building blocks, so it cannot be reused elsewhere.
- **Four roots, one of them tool-named:** work is spread over `ideas/`, `drafts/`, `openspec/` and `src/`.
- **A technical discussion skill exists and produces a per-change record of how the change is built.** This is the need that Hive's `design.md` covers.

## Evaluation of skills

How the standard and the inspected frameworks test agent behavior. Read at source level on 2026-12-09.

**Agent Skills standard** (`docs/skill-creation/evaluating-skills.mdx`, `optimizing-descriptions.mdx`)

- A test case is a realistic user prompt, a plain-language description of the expected output, optional input files, and assertions (verifiable statements, added after the first run shows what "good" looks like). Stored as `evals/evals.json` inside the skill directory.
- Each case runs in a clean context (a subagent or a separate session), once with the skill and once without it or with the previous version, so there is a baseline.
- Grading records PASS or FAIL per assertion with quoted evidence. Scripts grade what code can check; a model grades the rest; a human reviews the outputs.
- Start with two or three cases. Statistics only matter once cases are run several times.
- Results go into a workspace directory next to the skill, not into the skill.
- Whether a skill is triggered by the right requests is a separate test: queries marked should-trigger or should-not-trigger, each run about three times.
- The standard names no runner. It points to Anthropic's `skill-creator` skill, which automates the loop for Claude Code only.
- `skills-ref validate` checks a skill's structure and frontmatter, but its README says it is for demonstration, not production.

**Frameworks**

- BMAD (`docs/reference/eval-format.md`): the same case shape (`input`, `rubric`, `files`) but kept in a top-level `evals/` that mirrors `skills/`, "so installing the skill never copies them" and so the rubric stays out of reach of the model under test. Has its own runner.
- Superpowers: `tests/` at the repository root. A test (`tests/skill-layout/test-no-dev-files-in-skills.sh`) fails when test scenarios sit inside a skill folder, after an agent found one there and took it for live instructions (their issue 2277).
- ADEV (`docs/eval-harness.md`): planned three tiers; by its own account only the static checks run, the two tiers that need live agent runs are "not built".
- Metaswarm: shell tests that grep prompt text; no behavior runs.

**What this shows**

- The case shape (prompt, expected output, files, assertions) and the with/without baseline are common to the standard and BMAD.
- Two frameworks moved test material out of the installed skill folder for a concrete reason; the standard's default location has that problem.
- Runners are runtime-specific and costly to build. The one framework that designed a full harness has not finished it.

## Runtime and standards

Versions checked: Claude Code 2.1.337, Codex 0.174.0, Gemini CLI 0.72.1, Copilot CLI 1.0.122, OpenCode 1.19.6, `skills` CLI 1.10.1. Most vendor facts came from undated documentation pages through a summarizing fetch; spot-check exact strings before hard-coding them.

**Agent Skills specification** (agentskills/agentskills 83021e2; Apache-2.0 spec, CC-BY-4.0 docs; a Linux Foundation project since 2026-11-04, no tagged versions yet)

- Frontmatter: `name` (required, 1–64 chars, lowercase alphanumerics and hyphens, must equal the directory name), `description` (required, ≤1024 chars), optional `license`, `compatibility`, `metadata`, `allowed-tools` (experimental).
- The reference validator `skills-ref validate <dir>` rejects any other top-level key, so Claude Code extension fields (`disable-model-invocation`, `context`, `agent`, `argument-hint`) fail it. Codex keeps its extras in a sidecar `agents/openai.yaml`.
- Body guidance: under 5000 tokens and 500 lines; resources loaded on demand.
- File references are "relative paths from the skill root", one level deep. The spec defines no cross-skill references, no skill dependencies, no namespaces and no shared resources. Colons are invalid in names, so a name prefix is the only portable namespace.
- The spec does not mandate install locations. `.agents/skills/` is a convention.

**Runtime matrix**

| Runtime | Project skill directories | Explicit invocation | Native subagent files | AGENTS.md |
| --- | --- | --- | --- | --- |
| Claude Code | `.claude/skills`, plugin `skills/` (`.agents/skills` not documented) | `/name`; `/plugin:name` in a plugin | `.claude/agents/*.md`; can preload skills; a skill can target one with `context: fork` and `agent:` | Native since 2.1.277, by default only when no `CLAUDE.md` exists |
| Codex CLI | `.agents/skills` | `$name` | `.codex/agents/*.toml`; cannot preload skills | Native, 32 KiB cap |
| Cursor | `.agents`, `.cursor`, `.claude`, `.codex` `/skills` | `/name` | `.cursor/agents/*.md` | Native |
| Gemini CLI | `.gemini/skills`, `.agents/skills` | None documented | `.gemini/agents/*.md` | Opt-in |
| Copilot | `.github`, `.agents`, `.claude` `/skills` | `/name` | `.github/agents/*.agent.md`; has a `skills` field | Native |
| OpenCode | `.opencode`, `.claude`, `.agents` `/skills` | `@skill-id` | `.opencode/agents/*.md` | Native |

- Hooks exist in every runtime except OpenCode (plugin-only), each with its own configuration shape.
- Plugin manifests differ per runtime. A flat root `skills/` directory is what the `skills` installer, Claude Code plugins, Codex plugins, Cursor plugins and Gemini extensions all discover.

**Portable**

- `SKILL.md` with spec-only frontmatter and skill-relative references.
- Naming another skill in prose.
- Passing persona text in the prompt to a generic subagent. Generic subagents exist in Claude Code, Codex, Gemini, Copilot and OpenCode. Superpowers, BMAD party mode and Pocock all use this instead of native agent files.

**Runtime-specific**

- Native subagent files (Markdown with YAML in most, TOML in Codex), skill-to-named-subagent routing (Claude Code only), hooks, plugin manifests, invocation control, command syntax.

**Sharing one persona file across skills**

| Option | Works in | Weakness |
| --- | --- | --- |
| Canonical file copied into each skill's `references/` by a sync script | Every runtime and installer | Generated duplicates; needs a drift check |
| Persona as its own skill, or one personas skill with a file per persona, loaded by name | Any runtime that loads skills | Relies on the model loading it; both skills must be installed |
| Symlinks to a shared directory | `skills` installer from Git sources, Claude Code plugin cache | Codex plugin install drops symlinks (*secondary source*); Windows checkouts |
| `../../personas/x.md` relative paths | Only when the whole tree is installed together | Breaks with per-skill installers |
| `${CLAUDE_PLUGIN_ROOT}` | Claude Code only | Not expanded in skill bodies elsewhere |
| Installed project directory with a placeholder | Everywhere | Requires a setup step |

**Delivery in other frameworks**

- Superpowers: one `skills/` folder with per-runtime manifests pointing at it.
- BMAD and Pocock: committed skills installed with `npx skills`.
- OpenSpec: skills installed to `.agents/skills` with links into tool folders.
- spec-kit: an installer renders per-agent files.
