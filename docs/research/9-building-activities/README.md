# 9: implement and fix rebuilt (2026-12-14)

Records behind batch 13 of `evals/results.md`, change `rebuild-building-activities` in Hive (D72).

| Item | What it holds |
| --- | --- |
| `tested-wordings.diff` | `r1`, the first rebuilt version. The delivered `r2` adds reopening under a contradicted hypothesis, the rules of `Scope` compared before code, and the report |
| `report.txt` | Billing source and consumption of every turn. A name is `<arm>-<skill>-<case>-<n>`; `b` is the plugin before the change |

35 runs, one turn each, `claude-opus-5-5`, effort high. Every turn: `apiKeySource: none`, no overage.

Limits: one to three runs per cell, one model, one sample project. `r2` and the two later baseline runs were checked by the author, not blind. The metadata the graders received showed which persona definitions were read, which differs between the arms; they were told not to guess the arm.
