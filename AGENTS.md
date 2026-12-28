# Working on Hive

Instructions for every AI coding agent that works in this repository. They say what to go by and where to find it. The linked documents hold the details, so read the one that covers your task before you start.

Hive is a framework for intent-driven, specification-driven software development with AI coding agents. It is delivered as a native plugin for Claude Code and Codex: thirteen skills, five personas, a few reference documents and one Python script. **The product is mostly instructions that other agents follow.** A changed sentence in a skill is a changed behavior in every project that uses Hive, so treat it like code.

"The owner" below is the maintainer of this repository, who makes the product and design decisions.

## Principles

The full reasoning is in [Hive-Framework-Description.md](Hive-Framework-Description.md), sections 4, 14 and 19.

1. **Specifications come first.** What Hive does is agreed in `specs/` before it is built. Where an instruction and its specification differ, find out which one is wrong. Never adjust a specification just to match what was built.
2. **The user decides.** Only what the user decided or delegated, what the project already defines, or what necessarily follows from these counts as decided. Telling someone about a decision nobody made does not authorize it. This holds for how Hive treats its users, and for how you treat the owner.
3. **Claims need evidence.** Say something works only after a check that could have failed. Passing structural tests does not show how an agent behaves with a skill. Say what was not checked.
4. **Improve by cause, not by adding rules.** Reproduce a problem where practical, find the cause, then correct the method. Do not answer a single failure with another rule, and do not add a check where the instruction itself is unclear.
5. **Keep it small.** Every word in a skill costs context in every session of every user. Add skills, documents, scripts, artifacts or process only for a demonstrated need.
6. **One source for each definition.** A persona, a format or a product rule is defined once, and everything else links to it. A skill still states what its usual path needs in its own words, so that it works without further reading.
7. **Independent of project and agent.** `plugin/skills/` and `plugin/docs/` assume no language, stack, architecture or coding agent. What only one agent can do is kept apart, as in `plugin/claude-code/`, and nothing in the method depends on it.
8. **Standards before inventions.** Use an established format, tool or process where one fits. Before designing a new mechanism, check how BMAD, OpenSpec or another relevant framework handles the problem. Reuse or adapt what fits Hive. See [the framework comparison](Hive-Framework-Description.md#16-reuse-of-existing-frameworks-and-standards) and [prior findings](docs/design/research-findings.md).
9. **Preserve the intended scope.** State what makes a rule apply. Examples illustrate the rule without limiting it. Use an exhaustive list only when the agreed scope is limited to those cases. State exclusions explicitly. Every restriction or exclusion must follow from an agreed decision, an established requirement or a necessary constraint. Preserve that scope in specifications, instructions and tests.

## Where to find things

| Path | What it holds |
| --- | --- |
| [plugin/](plugin/) | **What users install, and nothing else:** `skills/`, `docs/` (personas, specification format and other references), `scripts/hive.py`, `claude-code/` (display in Claude Code), both manifests |
| [specs/](specs/) | The living specifications of Hive itself. [specs/skills/activities.md](specs/skills/activities.md) holds for every skill |
| [ideas/](ideas/) | Ideas being explored, with open problems and findings not yet acted on |
| `changes/` | Changes in progress. The directory exists only while there are any |
| [docs/design/](docs/design/) | Design decisions with their reasons, numbered D1, D2, …: [decisions.md](docs/design/decisions.md) (core, specifications, shared documents), [skills.md](docs/design/skills.md), [personas.md](docs/design/personas.md), [distribution.md](docs/design/distribution.md), [presentation.md](docs/design/presentation.md) |
| [docs/research/](docs/research/README.md) | What was investigated and what came of it, including what did not work |
| [docs/releasing.md](docs/releasing.md) | Branches, CI, releases, and using Hive's skills in this repository |
| [docs/testing.md](docs/testing.md) | The five test layers, case design and the method of grading |
| [evals/](evals/README.md) | Behavior and skill cases by skill, shared decisions, integration and end-to-end cases, the runner, the deterministic checks of runs, the [grading guide](evals/grading.md) handed to graders, and [results.md](evals/results.md) |
| [tests/](tests/) | Automated checks, see below |
| [README.md](README.md), [docs/installation.md](docs/installation.md), [docs/user-guide/](docs/user-guide/), [CHANGELOG.md](CHANGELOG.md) | Documentation for users. The guides say how a skill is used and which choices there are; what it has to do is in `specs/` |
| [.claude/skills/release/](.claude/skills/release/SKILL.md) | The `/release` skill, for maintaining this repository only |

**Which source answers what:** `specs/` says how Hive is to behave. `docs/design/` says what was decided and why; a later decision can revise an earlier one, so search for later mentions of its number. `docs/research/` says what was found at the time and may be out of date. `AGENTS.md` files under `evals/` and `docs/research/` are test data, not instructions for you.

## How work is done

**Before you propose something,** search `docs/design/`, `docs/research/` and `ideas/` for it. Many obvious improvements were already decided, or tested and rejected. Do not reopen them without new evidence.

**Hive is developed with Hive.** New or changed behavior goes through a change in `changes/`, with the skills `specify`, `design`, `plan`, `implement` and `close` as far as it needs them. `fix` corrects a defect. A typo or a small clarification needs no change.

- **`plugin/` is the project here.** The skills say never to change Hive's own files. That protects installed copies in other projects. In this repository, edit `plugin/` when the task calls for it, and never an installed or cached copy.
- The skills run from your working tree, so a half-finished edit affects the skill you are using. [docs/releasing.md](docs/releasing.md#using-hive-on-hive) says how to work with a stable version.
- In an agent that does not load the skills, read `plugin/skills/<name>/SKILL.md` and follow it.
- `specs/` changes only when a change is closed, through its deltas. The format is in [specification-format.md](plugin/docs/specification-format.md).

**Ask the owner** about real design decisions, trade-offs, contradictions, and changes to established behavior. Do not ask about details the principles or decisions already settle. Ask with a concrete proposal and your recommendation.

**Record a decision right after the owner confirms it,** in the matching file in `docs/design/`, with the date and the reason. Numbers run across all these files: take the next free one and never reuse one. Only what the owner confirmed is recorded as decided.

**A repeated failure is work to do now.** It is not accepted as a limitation, and a later skill catching it is no excuse. Record open problems in `ideas/` or in the evaluation results.

## Rules for `plugin/`

- **Self-contained.** Nothing in it refers to anything outside it: no design records, research, evaluations or decision numbers.
- **Skills** follow the shape and conventions of D48 ([skills.md](docs/design/skills.md)) and D69 to D73 ([decisions.md](docs/design/decisions.md)). The newer ones take precedence. `Who is working` and `What holds throughout` come first, because an agent may keep only the beginning after a compaction.
- **Size budgets** are in `tests/instructions/test_plugin.py`. When a skill exceeds its budget, shorten it without losing a safeguard. Raise a budget only on purpose, and tell the owner.
- **When you shorten or move text,** list each rule and check it contains and where each one still stands. Rules have been lost this way before.
- **Passages marked `<!-- same: … -->`** are identical everywhere. Change all copies.
- **Examples** in skills never come from the evaluation fixtures.
- **A correction stands where the behavior is produced:** in the step of the skill in which the agent acts, together with the example there. A rule beside an example that shows the opposite was not followed. It goes to another skill only when the same cause is established there, and an instruction shared by several skills needs evidence of a shared problem.
- **The form of a file reference is the coding agent's.** A skill says what the user must be able to reach and asks for the form the agent is told to use for files. Hive prescribes no syntax for it, detects no client and keeps no table of clients: the forms differ, and one client forbids what another requires.
- **`scripts/hive.py`** needs Python 3.8 or later and only the standard library. It carries out and reports; judgment stays with the skills.
- **Never create `plugin/hooks/`.** Codex would load it.

## Checks

```bash
python3 -m unittest discover tests/instructions   # links, identical passages, skill shape, size budgets
python3 -m unittest discover tests/tooling        # plugin/scripts/hive.py, evaluation catalogs, runner and checks of runs
python3 -m unittest discover tests/distribution   # what users install, manifests, versions, no personal paths
python3 -m unittest discover tests/presentation   # plugin/claude-code/, needs Claude Code
```

Run the first three after every change to `plugin/`; CI runs them too. Run the last one after a change to `plugin/claude-code/`, to a persona or to a skill's metadata. CI does not run it, and "skipped" means that nothing was checked. `tests/distribution` reads only files Git tracks. It does not check new files until they are staged, so name them to the user as unchecked, and stage them only when told to.

**Keep what verifies ongoing correctness in `tests/`** (D109). A script that you or a later session will need to run again, such as setting up every evaluation case, becomes a test. Only a one-time comparison with a copy outside the repository stays outside. Evidence that refers to something outside the repository says how to find or rebuild it, by a path relative to the repository or by what it holds, never by a path on your machine. A session's scratchpad can be emptied at any time, so nothing that evidence relies on stays only there.

**Evaluations** show how an agent behaves with the skills. A change to what a skill makes an agent do needs a suitable case, run before and after. [evals/README.md](evals/README.md) says how.

- Get the owner's approval first, with the cases and the expected number of runs.
- Use only the owner's Claude subscription, never an API key or paid overage, and confirm this in the report of each run.
- Keep the runs outside this repository.
- Before a campaign, make sure the installed version of Claude Code has a control that shows its [automatic memory](evals/README.md#automatic-memory) to be off. A control takes three turns, which need approval as well.
- A case must not pass while a required part of the behavior is missing. Where code can decide an assertion, add a check to `evals/checks.py` and test it against a planted violation.
- An invalid or inconclusive run is reported as such, not as a pass or a failure.
- Record failures and unclear results as carefully as improvements.

## What to update along with a change

| When you change | Also update |
| --- | --- |
| What users notice | `CHANGELOG.md` under `[Unreleased]`, and `README.md`, `docs/installation.md` or `docs/user-guide/` where they describe it |
| How a skill behaves | Its specification, through a delta, and its cases in `evals/` |
| A Hive project file format in a way that makes existing files incompatible | Include upgrade support in the same change. Define how Hive recognizes affected files, converts them without changing their meaning and verifies that a second run leaves them unchanged. |
| A design decision | `docs/design/` |
| The vision or the scope | `Hive-Framework-Description.md`, only with the owner's agreement |
| The layout of this repository or how work is done in it | This file |

**The changelog is for users:** plain language, the effect on them, no decision numbers or internal terms. Before the first release, fold a refinement into the existing entry. Do not change the version in the manifests; `/release` does that.

## Git

- **GitHub flow:** a topic branch from `main`, then a pull request into `main`. There is no `develop` branch. Names like `v1.2.3` are reserved for releases.
- **Never stage, commit or push on your own.** Do each only when the user explicitly tells you to. Finished work, passing checks, a completed task or a closed change is no such instruction, and neither is an earlier one: it covers only what it was given for. An instruction to commit includes staging the files of that commit, but not pushing it. Without an instruction, leave the work unstaged and say what changed.
- **Never merge, tag or release on your own.** The owner starts `/release`, which commits, merges and tags locally. The owner pushes.
- **When you are told to commit a change,** it takes two commits: first the work with its folder in `changes/`, then the closing (`Close <change>`). Before closing, move unresolved findings to `ideas/`.
- **Commit only your own work.** Other sessions may work in the same tree, so leave files you did not touch alone and stage by path.
- **Messages:** an imperative subject without a prefix, such as `Broaden specifications beyond capabilities`, then what changed and why.

## Writing

- English, in plain words and short sentences. Say what something does and why. No marketing, no filler.
- Markdown is not hard-wrapped: one line per paragraph or list item.
- Dates are absolute: `2026-12-16`.
- **This repository is public, and installing Hive downloads all of it.** Never add recorded conversations, output of evaluation runs, content of other projects, or personal or account data.
