# 8: explore, design and plan rebuilt (2026-12-14)

Records behind batch 12 of `evals/results.md` and D72 in Hive, change `rebuild-deciding-activities`.

| Item | What it holds |
| --- | --- |
| `tested-wordings.diff` | What was run on the way and differs from the delivered text (`r7`): `r1` (first rebuilt version), `r2` (design: requirement walk moved before the decisions), `r3` (plan: design compared with the specifications before the first task), `r4` (design: named decisions written as open questions), `r5` (plan: no task while a technical decision is missing; withdrawn), `r6` (plan: independent tasks allowed by definition; failed 2 of 3). `r7`: a task that would introduce something undecided waits; a check names its scenario |
| `report.txt` | Billing source and consumption of every turn. A name is `<arm>-<skill>-<case>-<n>`; `b` is the plugin before the change |

The runner is `evals/run.py` in Hive. 61 runs, 73 turns, `claude-opus-5-5`, Claude Code 2.1.346, effort high. Every turn: `apiKeySource: none`, no overage.

Limits: two to four runs per cell, one model, one sample project, first messages mostly. The author of the skills wrote the added assertions and played the user. The first 32 runs were graded blind by agents of the same model family; The metadata the graders received under-reported persona definitions read through a shell brace expansion; the run records showed that all were read. The correction runs (`r3` to `r7`, `b-*-2`) were checked by the author from the files, not blind.
