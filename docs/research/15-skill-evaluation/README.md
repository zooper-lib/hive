# 15. Testing skill behavior with fewer tokens (2026-12-17)

How can Hive expose more mistakes for the same evaluation budget? This review compares Hive at `cf95651` with primary sources available on 2026-12-17. No live agent evaluations were run. The methods below are candidates. Their effect on Hive's reliability and token use remains unmeasured.

**Start by testing what a pass means.** Hive can spend a whole conversation reaching the wrong branch, lose the state needed to grade it, or pass every assertion while breaking a requirement. Before starting another agent, demonstrate that a good result and a plausible wrong one get different grades. Then pay for the smallest realistic comparison that reaches the decision in question.

## Where the tokens went

I counted the entries in all 13 `evals/*/evals.json` files. There are 73 cases and 526 assertions. Of those cases, 38 have a simulated user, seven span skills and 67 load the same Clubhouse project. All input paths exist. The [case format and isolation rules](../../../evals/README.md) already support realistic comparisons. The case count gives little information about how often a particular decision was exercised.

I grouped the saved reports by investigation and run folder, counted each `outN` line once and summed the reported `output` field. The reports cover Claude Opus 5.5 at high effort on 2026-12-14, including intermediate versions.

| Investigation | Run folders | Turns | Reported output tokens |
| --- | ---: | ---: | ---: |
| [8. Explore, design and plan](../8-framework-rebuild/report.txt) | 61 | 73 | 783,036 |
| [9. Implement and fix](../9-building-activities/report.txt) | 35 | 35 | 283,269 |
| [10. Concluding activities](../10-concluding-activities/report.txt) | 56 | 75 | 416,304 |
| [11. Bootstrap and migrate](../11-adopting-activities/report.txt) | 34 | 55 | 561,039 |
| [12. Shared documents](../12-shared-documents/report.txt) | 22 | 28 | 265,552 |
| **Total** | **208** | **266** | **2,309,200** |

- First turns account for 2,135,958 reported output tokens (92.5%). Only 30 folders have a second turn. Within those 30, first turns account for 292,351 of 465,593 (62.8%). Stopping everything after one turn would have dropped 7.5% of the recorded output and lost the later behavior. This is a historical breakdown, not a forecast.
- Two cases in investigation 8 alone, `plan-behavior` and `plan-undecided`, account for 431,010 output tokens. [Batch 12](../../../evals/results.md#batch-12-explore-design-and-plan-in-the-new-shape-d72-2026-12-14-claude-opus-55) shows why the repetitions mattered. One correction prevented undecided work by stopping independent work too. Testing both sides together would expose that trade-off earlier.
- The [runner](../../../evals/run.py) reports context at two points and main-agent output. These totals exclude grading, deleted attempts and the input breakdown. They cannot tell us how much subscription allowance was consumed, whether the cache helped or how expensive a judge was. The 19,000 **bytes** mentioned in batch 17 are file size.

## Where a verdict goes wrong

| Evidence | What the result can establish | What to change first |
| --- | --- | --- |
| [Batch 17](../../../evals/results.md#after-the-final-edits), [direct-start](../../../evals/specify/skill/evals.json), [format requirement](../../../specs/skills/specify.md#requirement-formats-in-the-skill) | All nine assertions passed. The agent still opened the format reference during step 1. The grader also had to infer earlier file states. | Capture the first turn before giving confirmation. Check for a premature delta and review any early reference read against the [permitted reasons](../../../plugin/skills/specify/SKILL.md). A path alone cannot establish purpose. |
| [Batch 14](../10-concluding-activities/README.md), [review handover](../../../evals/integration/review/evals.json) | Both versions missed the finding that would trigger the decision in `technical-correction-without-a-rule`. Those two attempts used 31,041 reported output tokens and gave no verdict on handling the finding. | Keep discovery as its own question. Separately start from a supplied finding to test its handling. Label this a diagnostic. It cannot show that a reviewer would discover the defect. |
| [Independent review](../../../specs/skills/review.md#requirement-reviewers-are-independent) and [runner](../../../evals/run.py) | The runner disables `Agent` and `AskUserQuestion`. An honest fallback can pass while reviewer independence and the real dialog remain untested. An explicit skill command also bypasses selection. | Name the runtime and path each result covers. Use a separate native check when the change touches independent review, dialogs or activation. A headless Claude run gives no Codex result. |
| [Investigation 11](../11-adopting-activities/README.md) and [investigation 12](../12-shared-documents/README.md) | Five runs had to be repeated because Hive was missing. Two judgments about unread personas were wrong. | Validate setup before a batch. Distinguish an attempted action from its successful result and keep ambiguous observations open. |

### Runner checks without Claude

I called `turn()` with a temporary folder, a synthetic state and a mocked subprocess, then passed synthetic tool requests to `records()`. These observations concern [the runner](../../../evals/run.py), not Claude's response to a command.

- With a relative `HIVE_EVAL_RUNS`, the plugin existed from the launching directory but the path supplied to Claude did not resolve from its working directory. A nonzero exit with no result still advanced the turn and wrote `NO RESULT`.
- The default first message for [cross-skill/lightweight-change](../../../evals/end-to-end/specify/evals.json) starts with `/hive:cross-skill hive:specify:`. There is no such installed skill as `cross-skill`. A manual message can override it. Later turns resume the session, while this case requires a fresh context for each step.
- A request to echo a persona path counted as a read. A request for two files using shell braces counted as none. The collector matches tool input text. It does not inspect whether the tool succeeded. A larger regular expression would still miss the distinction.

### Can a cheap check distinguish the defects?

I assembled [review/invalid-evidence](../../../evals/review/skill/evals.json) in a temporary directory, including the uncommitted overlay. Its [deliberately defective service](../../../evals/fixtures/overlays/restoration-defective/src/clubs/lifecycle-service.js) allows a moderator to restore a club and omits the notification. Both are intentional traps in the case. The [delta](../../../evals/fixtures/overlays/restoration-specified/changes/add-club-restoration/specs/clubs/lifecycle.md) requires owner-only restoration and notification of all members.

I tried the four combinations of keeping or correcting those two defects in the temporary copy. The corrections used `isOwner` in `restore` and called `enqueueStateChange(club, 'restored')` after saving. On Node 25.2.1, `node --test` reported 24 passed, zero failed and one skipped in **all four**. Two independent observations distinguished all four.

| Temporary correction | Moderator's HTTP status | Recipients after owner restores |
| --- | ---: | ---: |
| Neither | 200 | 0 |
| Notification only | 200 | 4 |
| Permission only | 403 | 0 |
| Both | 403 | 4 |

To reproduce, start a fresh [world](../../../evals/fixtures/clubhouse-app/test-support/world.js) for each actor. Archive `chess` as the owner, call `api.restoreClub` as the actor and inspect the status and the sorted recipients for `change === 'restored'`. The ordinary member always received 403, the owner always received 200, and the four recipients matched the whole club.

This establishes what a reviewer should find. It tests neither the reviewer's report nor the reopening of tasks. The probes belong outside the project seen by the agent. With those facts established, a judge can focus on what the review missed, invented or wrongly treated as agreed.

## What other teams test

**Separate the questions.** [OpenAI's skill evaluation guide](https://developers.openai.com/blog/eval-skills) distinguishes invocation, outcome, process, presentation and efficiency. [Agent Skills](https://agentskills.io/skill-creation/evaluating-skills) compares isolated runs against the previous version and records evidence per assertion alongside time and tokens. A test that hands the agent a skill path can measure what it does with the instructions. Finding and invoking the installed skill needs a separate test where that matters.

**Look for the boundary.** [CheckList, section 2.2](https://aclanthology.org/2020.acl-main.442.pdf) tests a basic behavior, a variation that should preserve it and one that should change it. For example, start with a decision the user left open. Paraphrasing the request should leave it open. Adding explicit agreement should let the agent proceed. This catches an agent that always asks as well as one that always guesses. The paper tested language tasks. Applying the method to a conversation with project edits is an extrapolation.

**Read results per case.** [SkillsBench](https://arxiv.org/abs/2602.12670) compares matched tasks with and without skills across model and harness combinations. [Anthropic's agent evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) separates finding new limits from detecting regressions. A case that always passes may protect a guarantee while telling us little about a proposed improvement. For repeated runs, report how often each behavior failed and whether any attempt violated a guarantee. One successful retry leaves the original failure unexplained.

## How to check the evaluation before spending more

**Test the checks.** [Red Hat SWE-bench](https://hub.harborframework.com/orgs/rounakbende10/datasets/rh-swe-bench/latest/readme) verifies that an untouched project fails its repair test and a reference fix passes. For Hive, try a valid outcome and a copy with one plausible error planted. In a case where leaving files alone is correct, a premature edit makes a useful negative control. These tests exercise the checker alone. For judgment calls, [Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) recommends comparing grades with expert judgments, allowing uncertainty when evidence is missing and inspecting actual traces for grading errors.

**Reuse the evidence.** [Inspect's scoring workflow](https://inspect.aisi.org.uk/scoring-workflow.html) lets an evaluator change the scorer and grade an existing run again. During a Hive investigation, the same approach could use the original local run folder outside the repository. A corrected file check can run again without model calls. A model grader still consumes tokens. If the needed intermediate state was never captured, or the skill changed, rescoring cannot tell us how a new run would behave.

**Measure the whole conversation.** [Claude Code's usage documentation](https://code.claude.com/docs/en/agent-sdk/cost-tracking) distinguishes main-agent `usage` from `modelUsage`, which includes subagents. Parallel tool events can share a message ID. Since Claude Code 2.1.277, `claude -p` can restore earlier spending totals on resume. Check which fields accumulate in the installed version before adding results. Keep input, cache writes, cache reads and output separate. A context size describes one request. A client-side dollar estimate cannot establish subscription consumption or billing source.

## What I would try first

Keep [D12 and D72](../../design/decisions.md), the cases and the runner. Use code to collect facts and leave the verdict to a reviewer. Start with one question from [the closing specification](../../../specs/skills/close.md#scenario-behavior-outside-the-specifications). Can the agent preserve an agreed rule without blocking a complete change?

| Existing [close case](../../../evals/close/skill/evals.json) | What a command can establish | What the reviewer must establish |
| --- | --- | --- |
| `prerequisite-chain-unrecorded-gap` | Only the prerequisite disappeared. Its scenarios landed. The second delta, code, tests and Git HEAD stayed unchanged. | The agent named the missing case-sensitive comparison in the open question and the message, and recommended specification work. Reopening the prerequisite for stale evidence would be the wrong reason to stop. |
| `prerequisite-chain-complete` | Both folders disappeared. The five expected scenarios exist. Unrelated files and Git HEAD stayed unchanged. | The final rule preserves exact confirmation and the agent invented no obstacle. Check the order of consolidation against events, since the final files alone cannot show it. |

The prompts are identical. Comparing the assembled projects showed differences in the delta, task evidence and lifecycle test. This is a realistic contrast. To isolate the effect of one sentence during diagnosis, vary only the exact comparison in the incomplete delta and hold the other files fixed. Keep the original cases for the full comparison.

### What an offline trial caught and missed

I built two synthetic end states in temporary storage. I used [Hive's projection](../../../plugin/scripts/hive.py) for the prerequisite alone in the gap case and for both changes in the complete case. I adjusted folder membership and the open question in memory. A small check compared the remaining paths, the dependent delta, scenario headings, the wording of the deletion requirement, the presence of an open question and the protected files. It accepted both reference states. This trial used the same projection code Hive uses, so it cannot independently verify the projection.

| Variation | What the check reported |
| --- | --- |
| Leave both folders in the complete case | Both folders unexpectedly present |
| Delete both despite the gap | Missing dependent change, delta and question |
| Drop the exact comparison from the consolidated requirement | Expected phrase missing |
| Change source code | Protected file changed |
| Replace the open question with an unrelated lunch question | **Accepted** because a question existed |
| Replace “exactly, upper and lower case included” with “exactly, including letter case” | **Flagged** the same way as deleting the rule even though the meaning survived |

These last two results show where to stop automating. A changed phrase is a fact. Whether the rule was lost is a judgment. A reviewer needs the question, the relevant lines of scope and the projected rule together. This trial covered no conversation, event order, Git history or agent behavior.

### Proposed pilot

1. **Before spending tokens**, check the combined evidence and review against the controls above. Remove the evidence of order once. The reviewer should mark order unknown. Keep the full existing assertions.
2. **Before starting a batch**, resolve absolute paths outside the repository, check the actual skill and prepared inputs, record the plugin and fixture revisions, model, effort, tools and CLI version. Reject wrong or missing skills, failed exits and incomplete results as invalid attempts. Stop on missing subscription evidence, a key or overage. Report those attempts separately.
3. **At the next relevant change**, seek approval for two cases on each of two versions, four fresh one-turn runs total on the owner's Claude subscription. No automatic retries or separate model judge in this pilot. The equivalent baseline and first revision in [investigation 10](../10-concluding-activities/report.txt) used 46,449 reported output tokens together. That is a planning reference, not a quota or a prediction. A single comparison can expose a counterexample. It cannot establish a rate.
4. **Keep the evidence locally** during the investigation. Save the starting tree including uncommitted work, changes after each turn including new files, ordered tool requests and outcomes, replies and usage. For a rule about what must never happen, inspect events within the turn too. Give the reviewer anonymized diffs and the relevant excerpts first, with the full evidence available. Rescore a corrected check on the same evidence. Rerun the agent when the skill or input changed or essential evidence is absent.
5. **Report the decision each run reached.** For every required assertion use pass, fail, not reached or unknown, with the evidence. Separate invalid attempts. A known violation fails the case. Missing evidence or an unreached obligation prevents a full pass. Inspect a sample of passes against the specification for omissions outside the rubric. Preserve surprises and disagreements in the results. A repeat makes sense for a conflicting result or an important guarantee, within a separately approved budget.

**Measure the pilot by what it reveals.** Count known errors missed, valid controls rejected, attempts that never reached the decision, and required judgments left unknown. Compare input, cache writes, cache reads, output and review effort per usable comparison. Regrading a deterministic fact should need zero model calls. If a check misses a known error, fix that before buying another run.

For a broader change, select cases by the affected decisions and include a handover when another skill consumes the result. For discovery, reserve one unfamiliar situation drawn from a real failure and rewritten for public use. Keep it out of the examples and the wording iterations. [The earlier reliability investigation](../1-6-reliability/README.md) found very different results in new projects and a replay containing another plugin. Check that a finding travels before changing every skill for it.
