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

## Factual statements

How the inspected frameworks treat what an agent states as fact. A delegated survey of their default branches on 2026-12-23, for the change `factual-accuracy`; the passages quoted were read at source. BMAD was read inside `skills/` only, and not every skill.

- **No single rule for every statement to the user was found.** Each rule found covers one report or one step.
- BMAD (`skills/core-tools/bmad-deep-recon/`): "spot-check the load-bearing claims only: the handful per dimension the recommendation actually rests on", while everything else has its single source cited and its confidence marked. "A claim you cannot evidence is stated as an unverified belief or not at all." Effort follows what rests on a claim, and every claim keeps a basis (D152).
- BMAD (`skills/method/bmad-retrospective/references/evidence-gathering.md`): a reader "must always be able to tell 'checked and clean' from 'never checked'".
- Metaswarm (`agents/codebase-researcher.md`): each claim is checked against its source for four kinds of error, among them scope (the source is about a different thing), tense (a plan stated as built) and strength ("the claim is stronger than the source"). Not taken over; `ideas/statements-against-their-source/` draws on it.
- OpenSpec (`src/core/templates/workflows/`): "Distinguish observed behavior from assumptions and proposed additions" (`propose.ts`), "Do not ask the user to repeat facts you can verify" (`explore.ts`), "a partially checked input set is not a fully verified check" (`verify-change.ts`).
- **Not suitable:** spec-kit tells the agent to "make informed guesses" and limits open markers to three (`templates/commands/specify.md`), and OpenSpec allows "a reasonable assumption" for minor details. D125 rules both out where an investigation is needed.
- **From the survey only:** AI-DLC tags every paragraph of one document with its source.

## Sharing instructions between skills

How the inspected frameworks handle instructions that more than one skill needs. Read at source level on 2026-12-09, same revisions as above.

**Where shared instructions live**

- Superpowers: a shared instruction is a skill of its own that other skills name (`test-driven-development` 330 lines, `systematic-debugging` 283, `verification-before-completion` 120). Pointers are worded as mandatory (`**REQUIRED SUB-SKILL:** load superpowers:test-driven-development now`).
- Pocock: the same, as model-invoked skills (`grilling` 30 lines, called from five skills; `tdd` 38; `codebase-design` 114). `.agents/invocation.md` forbids `../other-skill/FILE.md` cross-references.
- BMAD: a skill names another skill; a validator rule (PATH-05) forbids referencing a file inside another skill's folder. What is left is duplicated: `tools/ticket-tree-rules.md` says "No skill loads it: each one states the rules it acts on in its own files. When a rule changes here, change it in every skill that states it." Session logs are not shared; each skill keeps its own (commit 77c050f3 removed the shared log script).
- Metaswarm: 23 guide and rubric files (37 to 783 lines) are copied byte-identically into each skill folder that uses them, with a CI drift check.
- ADEV: no shared folder. About 200 reference files, nearly all owned by one skill; one skill body is injected into every session by a hook. A shared `skills/_common/anti-patterns.md` was proposed and ranked "Deprioritize — minimal savings".
- OpenSpec: three shared fragments (5, 7 and 34 lines) are TypeScript constants interpolated into every generated skill, so each installed skill carries a verbatim copy.
- AI-DLC: one common folder of 17 protocol files (11 to 1,159 lines). The largest is loaded always; the others load when the engine lists them.

**Pointers are skipped**

- Metaswarm measured it (see Personas above). After embedding the criteria and requiring a receipt line, the rubric was still opened in only 5 of 9 runs (`evals/reviewer-rubric/README.md`).
- Superpowers, `docs/plans/2025-11-28-skills-improvements-from-user-feedback.md`, "Problem 8: Skills Not Being Read": a skill existed and "Neither human nor subagents read it before writing tests".
- Pocock, `CHANGELOG.md`: "A skill that names another skill in prose ("run the `/grilling` skill") does not reliably cause it to load", described as the cause of its most-reported problem.
- AI-DLC, commit 28e9787a: modules the agent was sent to "were still read once, so the agent never saw the Construction module's Unit receipt rule … and handed back the same Unit for hours".
- Superpowers moved cross-references from a list at the end of a skill "to its point of use" (commit af67e03).

**Always-loaded text grows and is cut back**

- AI-DLC, commit fbb1460c: rare-path rules were moved out of the always-loaded protocol, about 30% less fixed context (16,131 to 10,505 words).
- Superpowers: after a compaction Claude Code re-attaches each skill cut off at 20,000 characters; one session lost a loop limit that way and ran 18 fix rounds. A test now fails any `SKILL.md` of 20,000 bytes or more.
- Superpowers merged six standalone skills into three (`RELEASE-NOTES.md`, "Skill consolidation").
- BMAD's authoring rule (`bmad-toolsmith/canon.md`): "Carve by relevance, not size … leave in place what is too small to repay the indirection."

**What this shows**

- No inspected framework has a neutral shared document that several skills read from a common place. Each either makes the shared text a skill, copies it, or generates it into every skill. The reason given is installation: a skill must work when installed alone. For Hive that question belongs to installation (D5).
- The shared units that are named and used range from about 30 to 330 lines and are cut by topic.
- Every additional pointer is another chance of a skipped read. Mandatory wording at the point of use is the common countermeasure; none of the frameworks can prove a read without a hook.

## Origin of adopted material

Where Hive's runtime documents take concepts or procedures from other projects (D47). Revisions and licenses are those listed at the top of this file. No upstream text is copied; the documents are written in Hive's own words and name no upstream project.

| Hive document | Source | What was adopted or adapted |
| --- | --- | --- |
| `plugin/docs/specification-format.md` | OpenSpec 7413e41 (MIT) | The living specification structure, and delta sections with `ADDED`, `MODIFIED`, `REMOVED` and `RENAMED`. Changed: scenario-level operations, the addressing rule, explicit Purpose and capability operations (D2, D13 to D15) |
| `plugin/docs/debugging.md` | Superpowers 22f0b46 (MIT), `skills/systematic-debugging/SKILL.md` | Investigation before any correction; reading errors completely; checking recent changes; observing component boundaries; tracing a wrong value to its origin; comparing with a working example; one hypothesis and one change at a time; stopping when corrections keep failing. The fixed limit of three attempts was not taken over |
| `plugin/docs/debugging.md` | Pocock b2fb441 (MIT), `diagnosing-bugs/SKILL.md` | A reproduction that fails on this failure as the first step; shrinking it; raising the rate of intermittent failures; several ranked hypotheses stated as predictions and shown to the user; marked instrumentation removed at the end |
| `plugin/docs/verification.md` | Superpowers 22f0b46 (MIT), `skills/verification-before-completion/SKILL.md` | Evidence before a claim; the steps of deciding what proves a claim, running the check completely and reading the result; a table of claims with what does and does not back them; a delegate's report is not evidence. Its requirement of fresh evidence in every message was not taken over (D40) |
| `plugin/docs/questioning.md` | Pocock b2fb441 (MIT), `productivity/grilling/SKILL.md` | Facts are looked up, not asked; decisions stay with the user; a question is not asked before the decisions it depends on are settled. Its rule of asking all currently answerable questions in one round was not taken over (D41) |
| `plugin/docs/questioning.md` | BMAD 5b9138e (MIT), `skills/core-tools/bmad-forge-idea/SKILL.md` | For each answer, challenge the weak point or build on the strong one; a fuzzy term is made precise before going on; attacking or defending a proposal on request; agreement and praise do not stand in for thinking. Not taken over: two persona voices in every turn, a generated outsider, the session file, the report and its seal (D65) |
| `plugin/docs/communication.md` | BMAD 5b9138e (MIT), `skills/core-tools/bmad-facilitate/SKILL.md` | The result is for a reader who acts on it without the conversation; the user first tells freely what they know. Not taken over: templates, modes, progress counters, section markers (D65) |
| `plugin/docs/personas.md` | BMAD 5b9138e (MIT), `skills/core-tools/bmad-party-mode/SKILL.md` | Voices answer each other's arguments, can be won over by a point, and are not smoothed into one opinion. Not taken over: that somebody always holds out, scenes, banter, staged dialogue, rounds (D65) |
| `plugin/docs/personas.md` | BMAD 5b9138e (MIT), party mode; Metaswarm 1ca18ad (MIT), reviewer rubric evaluation | One agent voices several personas in a discussion; a reviewing agent receives the full persona text, not a pointer (D7) |
| `plugin/docs/session-log.md` | BMAD 5b9138e (MIT), `bmad-walkthrough/templates/log-template.md` | A log that is appended, is not a transcript and is written for another session. Deleting it once its content is transferred is Hive's own (D9) |

The four BMAD skills named here for D65 were read at source at revision 5b9138e (2026-12-11), and the MIT license was confirmed there.

`plugin/docs/artifacts.md` and `plugin/docs/knowledge-discovery.md` follow Hive's own decisions (D3, D4, D8, D10, D16) and take no procedure from another project. The persona definitions in `plugin/docs/personas/` follow D6, D29 to D31 and D51; their content is Hive's own.

The skills `hive:specify`, `hive:design` and `hive:plan` are written from Hive's own decisions (D17, D19, D20, D48) and the shared documents. No upstream skill was consulted for them and they take no procedure from another project; what reaches them from BMAD since D65 comes through the shared documents above. `hive:explore` was written the same way (D18); its brainstorming guidance was added later with the sources in the table below. The same holds for `hive:implement` and `hive:fix`, whose investigation and evidence procedures are those of `plugin/docs/debugging.md` and `plugin/docs/verification.md` above. `hive:close`, `hive:next`, `hive:bootstrap` and `hive:migrate` likewise follow Hive's own decisions (D23, D25, D26, D27) and take no procedure from another project.

| Hive skill | Source | What was adopted or adapted |
| --- | --- | --- |
| `hive:explore` | BMAD 5b9138e (MIT), `skills/core-tools/bmad-brainstorming/SKILL.md` and `skills/core-tools/bmad-facilitate/SKILL.md` | Generating ideas and narrowing them are separate; the angle is changed when ideas stop coming; the user may generate, trade ideas or leave it to the agent; a user who is stuck gets something concrete to react to, and an offered idea is not theirs until they take it. Not taken over: the target of 100 ideas, the technique catalog and selector, stances fixed for the session, the ideas log and its scripts (D65) |
| `hive:review` | Metaswarm 1ca18ad (MIT), finding contract; Squad 7b731ec (MIT), blocking verdicts | A finding names its location, what it is measured against, the evidence and what would settle it. Taken from the summary in this file, not from the upstream text. Approval verdicts and mandatory gates were not taken over (D22) |
| `hive:improve` | Metaswarm 1ca18ad (MIT), `commands/self-reflect.md` | A proposal names its target file, the exact change and the evidence, and is not applied without approval. Taken over through D11 and the summary in this file, not from the upstream text. The root cause classification is Hive's own |
| `hive:review` | ADEV dfeff0a (MIT), `review-specs` | Several reviewers work in parallel without seeing each other's findings. Its review file, status field and capped re-review loop were not taken over (D3, D22) |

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
