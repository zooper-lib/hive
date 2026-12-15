# 7: persona behavior in `specify` (2026-12-13)

Records behind [persona-behavior-investigation.md](../findings/persona-behavior-investigation.md), D71 and batch 11 of `evals/results.md` in Hive.

| Item | What it holds |
| --- | --- |
| `tested-wordings.diff` | The versions `v1` to `v5` of the correction, compared with the delivered `v6` |
| `grades-blind.json` | The blind grader's grades and notes for 22 first messages, with the arm added afterwards |

59 runs, 67 turns. Model `claude-opus-5-5`, Claude Code 2.1.346, effort high. Arms: `pre` (commit d305207, before D70), `d70` (commit 383bdc8), `v1` to `v6` (the correction on its way; `v6` is the text committed as D71). Cases: a fresh request (`fr`), a resumed one (`rs`), and a replay (`mn`) of a turn from a local test project, Movie Night, in which the owner had seen the failure.

## Variants

- `v1`: three sides as a table in step 5 with an example of a changed question; Cora and Tilda read at first use.
- `v2`: as `v1`, Cora and Tilda read at the start. No difference in behavior from `v1`.
- `v3`: `v1` shortened. Lost the objection to the user's stated position on a fresh request (0 of 2).
- `v4`: three sides moved to "Who is working" and applied in step 2 as well. Objection back (3 of 3).
- `v5`: two sentences reworded. One run attributed three remarks to Cora without reading her definition.
- `v6`: Cora and Tilda read at the start. Final.

## Results, including what did not improve

- Movie Night replay, `d70` to `v6`: recorded alternative dropped silently 2 of 3 to 0 of 3; lead's judgment (0 to 2, blind) 1.0 to 2.0; persona named without a point 1 (blind) to 0.
- Fresh case: user's stated position questioned with a reason 0 of 2 to 3 of 3. Lead's judgment unchanged at 1.0.
- Resumed case: lead's judgment `pre` 0.7, `d70` 1.8, `v6` 1.3. No improvement by the correction; two of three `v6` runs did not put the recorded question in the first message.
- Two `v6` messages were noted as bordering on a round.
- Output tokens to the first message rose by 10 to 26 percent; the skill by about 260 tokens.

## Limitations

- Three runs per cell, one model, mostly first messages. No rate follows.
- The author of the correction wrote the cases, played the user and read the later turns. Only 22 first messages were graded by a separate agent without the arm; that agent is the same model family.
- The agents' reasoning is not recorded.
- No run was long enough to be compacted. The interactive interface, other models and Codex were not exercised.
- All runs used the owner's subscription; the cost figures in the streams are notional ($30.61).
