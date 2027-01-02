# Research

What was investigated while developing Hive, what was found, and what did not work, so that later decisions can build on it. For developing Hive only: nothing here is installed with the plugin or read by a skill.

Research records what was found **at the time**. It does not say how Hive should behave or what state it is in: agreed behavior is in [specs/](../../specs/), decisions and their reasons are in [docs/design/](../design/), and a problem described here may have been solved since. A finding is not rewritten because of later work.

## Investigations

| Investigation | Question | Date | Conclusions |
| --- | --- | --- | --- |
| [1-6-reliability](1-6-reliability/README.md) | Why are unauthorized decisions recorded as agreed, and does a check, an independent review or a clarifying sentence help? | 2026-12-11 | [decision-authority-reliability.md](findings/decision-authority-reliability.md), "Reliability investigation" in [evals/results.md](../../evals/results.md), D66 |
| [7-persona-behavior](7-persona-behavior/README.md) | Why do the personas not lead or contribute in `specify`? | 2026-12-13 | [persona-collaboration-regression.md](findings/persona-collaboration-regression.md), [persona-behavior-investigation.md](findings/persona-behavior-investigation.md), D70, D71 |
| [8-framework-rebuild](8-framework-rebuild/README.md) | `explore`, `design`, `plan` before and after the rebuild | 2026-12-14 | Batch 12 in [evals/results.md](../../evals/results.md), D72 |
| [9-building-activities](9-building-activities/README.md) | `implement`, `fix` before and after | 2026-12-14 | Batch 13, D72 |
| [10-concluding-activities](10-concluding-activities/README.md) | `close`, `review`, `improve`, `next` before and after | 2026-12-14 | Batch 14, D72 |
| [11-adopting-activities](11-adopting-activities/README.md) | `bootstrap`, `migrate` before and after | 2026-12-14 | Batch 15, D72 |
| [12-shared-documents](12-shared-documents/README.md) | What is lost when the shared documents are reduced? | 2026-12-14 | Batch 16, D73 |
| [13-visual-presentation](13-visual-presentation/README.md) | How can persona contributions be shown in Claude Code and Codex? | 2026-12-14 to 15 | [claude-code-presentation.md](findings/claude-code-presentation.md), [presentation.md](../design/presentation.md) |
| [14-question-dialog](14-question-dialog/README.md) | What does the model receive when a question dialog is dismissed or left unanswered? | 2026-12-15 | Its README, D80 |
| [15-skill-evaluation](15-skill-evaluation/README.md) | Where do evaluation tokens go, and why can a run pass with a known defect? | 2026-12-17 | Analysis of five batches, offline checks and a proposed pilot |
| [16-skill-compression](16-skill-compression/README.md) | What helps agents choose a skill, apply its rules and produce a usable result? What can be shortened or loaded later? | 2026-12-24 | Evidence on wording, examples, checklists and evaluation, a worked example and a comparison of BMAD Method, OpenSpec and Superpowers |
| [17-skill-authoring-trials](17-skill-authoring-trials/README.md) | Does `skill-authoring` start on ordinary requests, find and develop meaningful improvements and stay within its limits? | 2026-12-29 | Its README, with the planted weaknesses and the setup to repeat it |
| [18-work-across-skills](18-work-across-skills/README.md) | What can scripts do across Hive's thirteen skills, how can the code be divided, and when does a separate agent help? | 2027-01-02 | [Work across skills](findings/work-across-skills.md), [skill audit](18-work-across-skills/skills.md), [framework comparison](18-work-across-skills/comparison.md) and [idea](../../ideas/artifact-operations/idea.md) |

The comparison with other frameworks that shaped Hive's design is in [research-findings.md](../design/research-findings.md).

## What is kept and what is not

Kept: questions, test plans, results, grades, measurements, limits, the wordings that were tested and not delivered (`tested-wordings.diff`), and tools and prototypes that work on their own.

Not kept: recorded conversations, the output of runs, and the projects they worked on. A grade can therefore not be checked again against the run it belongs to, and ids of single runs lead nowhere. To test something again, run the cases in [evals/](../../evals/README.md) with the current Hive.

## Adding an investigation

1. Create the next numbered folder with a `README.md`: the question, the versions used, the results including what did not work, and the limits. It has to make sense without any recording. Add a row above.
2. Put conclusions that outlive the investigation into `findings/`. Decisions go to `docs/design/` and link here.
3. This repository is public, and everyone who installs Hive downloads it. Do not add conversations, run output, captures that show them, content of other projects, or personal and account data.
