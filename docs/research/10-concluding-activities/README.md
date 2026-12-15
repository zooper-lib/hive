# 10: close, review, improve and next rebuilt (2026-12-14)

Records behind batch 14 of `evals/results.md`, change `rebuild-concluding-activities` in Hive (D72).

| Item | What it holds |
| --- | --- |
| `tested-wordings.diff` | `r1` (first rebuilt version), `r2` (`close`: evidence older than later work; `improve`: the proposal's text in the message; the nine `close` runs used it before the sentence in `improve` was added, `r2-first`). The delivered `r3` adds to `close` what counts as lasting knowledge, and names every missing statement |
| `report.txt` | Billing source and consumption of every turn. A name is `<arm>-<skill>-<case>-<n>`; `b` is the plugin before the change |

56 runs, 75 turns, `claude-opus-5-5`, effort high. Every turn: `apiKeySource: none`, no overage. Nine `r3` runs were refused once by the subscription's limit (overage rejected, nothing billed) and run again after the reset; the refused attempts were deleted.

Limits: one run per cell in the blind comparison, one model, one sample project. The 20 runs of `r2` and `r3` were checked by the author from the files, not blind. In headless runs neither arm started reviewer subagents; both reviewed in the session and said so. `review/technical-correction-without-a-rule` raised its finding in neither arm and says nothing about the case.
