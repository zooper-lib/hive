# 1 to 6: reliability (2026-12-11)

Why Hive records a plausible interpretation as an agreed decision, and what might prevent it. In practical use `specify` had written a rule into a product definition that the user had not decided: that a later change to a bundled file never affects the list in the app.

| Part | What was done |
| --- | --- |
| 1 | 15 replays of the turn in which it happened, in a small local test project (Movie Night): five with the original text, five with the corrected working text, five with the original and a check before writing. Then follow-up questions to the sessions that had failed. This part had no written protocol beforehand |
| [2-basis-check](2-basis-check/PROTOCOL.md) | 26 runs: a check of what establishes a decision, before or after writing, and a sentence in `next` on what readiness rests on |
| [3-independent-review](3-independent-review/PROTOCOL.md) | 18 reviews of the results of part 2 by an agent in a fresh context |
| [4-clarified-necessity](4-clarified-necessity/PROTOCOL.md) | 36 reviews of the same results, with and without one clarifying sentence |
| [5-producing-agent](5-producing-agent/PROTOCOL.md) | 8 runs in two new projects (`fixtures/`: veterinary practice, hardware store) with the right answers fixed beforehand. The planned comparison was not run, because the control runs hardly showed the failure |
| [6-clarified-necessity-producing-agent](6-clarified-necessity-producing-agent/PROTOCOL.md) | 20 replays, 10 with and 10 without the sentence, and [one deviation](6-clarified-necessity-producing-agent/DEVIATIONS.md) |

Each folder holds the protocol as written before the runs and the grades. `key.json`, `blindmap*.json` and `map.json` lead from a graded id to its arm. The wordings tested are in `tested-wordings.diff` of parts 2 and 5. The protocols name files of the test setup that are not kept.

The check tested in part 1: "Before an edit to `idea.md` or a delta is made, go through the statements it adds or changes, one by one, and name for each what establishes it: the user's words, a source in the project, a necessary consequence, a delegation. A statement for which you can name none is not written as agreed. It becomes an open question, and the user is asked before anything states an answer."

Model `claude-opus-5-5`, Claude Code 2.1.345, default effort. Hive at commit 164abca plus the corrections of 2026-12-11. Cost: $66.92 in total.

## Results in one line each

- 1: the unauthorized rule appeared in 2 to 3 of 5 replays; asked what establishes it, all failed sessions found the gap.
- 2: a check before or after writing did not help (control 2 of 6, before 4 of 6, after 2 of 6). `next` hardly improved.
- 3: fresh reviewers rejected the rule in 5 of 8 results.
- 4: with the sentence 7 of 8, without it 5 of 8. Not distinguishable from chance.
- 5: two unfamiliar projects, 8 runs: at most one unauthorized decision, nothing settled or delegated returned to the user.
- 6: 7 of 10 with the sentence, 7 of 10 without. No benefit. In all 22 failing runs of parts 2 and 6 the message told the user the effect of the rule.

## Limitations

- The Movie Night runs are variations of one situation. Part 3 reviewed each result once, part 4 once per arm. The sentence tested in part 4 was derived from these same results.
- Checks, grading rules and grades come from the same author (Claude). Outcomes of part 2 were graded with the arm hidden. Reviews in parts 3 and 4 quote the artifact; in part 4 the arm was looked up after grading, but some reviews echo the tested sentence.
- Every Movie Night replay contains the text of the "ponytail" plugin that was active in the original session ("Never stall on an answer you can default"). Part 5 and the reviews of parts 3 and 4 do not. Noticed only before part 6. It is the same in all arms, so the comparisons hold, but the failure rates may not carry over to sessions without it.
- Part 5 has one grader, who also wrote the projects and the ground truth. Eight runs cannot show that the failure is rare in general.
- The agents' reasoning is not recorded; only actions, files and messages are.
- The recordings are not kept, so the grades cannot be checked again.
