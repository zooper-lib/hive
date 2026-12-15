# 12: shared documents reduced (2026-12-14)

Records behind batch 16 of `evals/results.md`, change `reduce-shared-documents` in Hive (D73).

| Item | What it holds |
| --- | --- |
| `audit-artifacts.md`, `audit-other-documents.md` | The two read-only comparisons of the documents that go with the skills, rule by rule, with ratings |
| `tested-wordings.diff` | `r1` (documents removed, rules moved into the skills). The delivered `r2` adds to `migrate` a tension that existed before the migration |
| `report.txt` | Billing source and consumption of every turn. A name is `<arm>-<skill>-<case>-<n>`; `b` is the plugin before the change |
| `blind.py` | Prepares runs for blind grading: copies every run in a folder `runs/` beside it under a random id. Adapt its collector before use: it misses persona definitions that are read with one command for several files |

22 run folders, 28 turns, `claude-opus-5-5`, effort high. Every turn: `apiKeySource: none`, no overage. The first start of the runs was stopped at the owner's word and the interrupted runs were set up again.

Limits: one run per cell; most conversations stopped after the first turn, `specify` answer-changes-decision after four. The metadata the grader received misses persona definitions read with one `cat` of several files, so the grader's two remarks that definitions were not read (`design`, `review`) are wrong; both runs read them, as their records showed. The six later `migrate` runs were checked by the author from the files.
