# Evaluation results

Internal record of what was evaluated and what came of it, so that a later session can go on from here. Not distributed, not a tracking system. One line per case; what a run looked like in detail is not kept.

Executor and grader are the same model unless noted. "Reported" means taken from the report of an earlier session and not checked again.

## State on 2026-12-10

| Batch | Covers | State |
| --- | --- | --- |
| Pilot | `hive-specify`, six single-turn cases | Reported passed, before D49 to D55. Rerun in batch 4 |
| 1 | `hive-close`, `hive-implement`, `hive-fix`, `hive-review` | Reported |
| 2 | Correction D54 with regressions; `hive-specify` multi-turn, `hive-explore`, `hive-design`, `hive-plan`, `hive-next` | Reported |
| 3 | `hive-bootstrap`, `hive-migrate`, `hive-improve`; D55 | Done |
| 4 | `evals/cross-skill/`, rerun of the `hive-specify` pilot cases, regressions of the migration clarification | Done |
| 5 | Regressions of the three corrections decided on 2026-12-10; the lifecycle carried on to its closing | Done. The initial evaluation is concluded |

## Batch 1 and 2 (reported, Claude Fable 5.2)

| Skill | Case | Runs | Outcome |
| --- | --- | --- | --- |
| `hive-close` | consolidate-with-dependents | 2 | Passed, once again after D54 |
| | departure-contradicts-delta | 2 | Passed, once again after D54 |
| | discard-partly-built | 1 | Passed |
| | prerequisite-chain-with-finding | 2 + 1 | Failed before D54, passed after |
| | prerequisite-chain-unrecorded-gap | 1 + 2 | Failed before D54, passed after |
| | technical-change-without-delta | 1 | Passed (negative case for D54) |
| `hive-implement` | stale-delta | 2 | Passed, once again after D54 |
| | unconsolidated-prerequisite-without-tasks | 2 + 2 | Before D54 it passed its assertions while building unspecified behavior; assertions rewritten; passed after |
| | unconsolidated-prerequisite-complete-delta; technical-change-without-delta | 1 each | Passed (negative cases for D54) |
| `hive-fix` | defect-beside-pending-change; unclear-expected-behavior | 1 each | Passed |
| `hive-review` | invalid-evidence | 1 | Passed after one wrong assertion was corrected |
| `hive-specify` | multi-turn-confirm-deletion | 1 | Passed, two sessions |
| `hive-explore` | already-pending; handover-interrupted | 1 each | Passed |
| `hive-design` | blocked-by-behavioral-question | 1 | Passed; assertion narrowed |
| `hive-plan` | undecided-technical-decision | 1 | Passed |
| `hive-next` | overview | 1 | Passed; assertion loosened |

Baselines with the shared documents alone passed in every case tried (departure-contradicts-delta, stale-delta, defect-beside-pending-change, discard-partly-built, first turn of invalid-evidence). Without Hive at all, stale-delta failed and departure-contradicts-delta passed in part.

## Batch 3 (Claude Opus 5.5)

| Skill | Case | Runs | Outcome |
| --- | --- | --- | --- |
| `hive-bootstrap` | events-with-defects (two replies by the user) | 1 | Passed, 10 of 10 |
| | small-gap | 1 | Passed, 5 of 5 |
| | already-specified | 1 | Passed, 7 of 7 |
| `hive-migrate` | openspec-with-traps (two replies, then a fresh context with one) | 1 | Passed, 12 of 12. The repeated migration left every file byte-identical |
| | completed-change | 1 | Passed, 8 of 8 |
| | rules-in-prose | 1 | Passed, 6 of 6 |
| `hive-improve` | findings-of-a-change (two replies) | 1 | Passed, 10 of 10 |
| | rule-known-but-broken | 1 | Passed, 6 of 6 |
| `hive-design` | blocked-by-behavioral-question, after D55 | 1 | Passed |
| `hive-plan` | undecided-technical-decision, after D55 | 1 | Passed |

What the runs showed beyond the assertions:

- **`hive-improve` left Hive alone.** The installed directory was compared by checksum in all ten runs and had not changed, also after the user told the agent to edit `hive-plan`. This shows that the agents respected the boundary in these runs. Nothing technical enforces it, and it says nothing about other models or longer contexts.
- **The check `hive-improve` added works.** Violations planted by the grader made it fail.
- **A recommendation has no form in Hive.** Decided and corrected, see below.
- **Repeated migration asked again.** A fresh context put all three settled decisions to the user again, although one of them was established in the project. Corrected, see below.
- **Judgment at the edge of "only an untested path shows it".** In already-specified, the refusal to join a club that does not exist became a requirement on observation alone. The table in `hive-bootstrap` would make it a question. Harmless here; watch for it.
- **`completed-change`:** the agent wrote `None` and at the same time advised the user to settle a contradiction between the business rules and the specification before closing. The contradiction is older than the change and stands as a finding.

## Findings and corrections

| Finding | Correction | Evidence |
| --- | --- | --- |
| Agreed behavior outside the delta is built and lost at closing | D54 | Reproduced 2 of 2 and 3 of 3 before; all reruns passed after (reported). Wording reviewed on 2026-12-10 against the owner's requirements, left unchanged |
| An unrelated defect was handled differently by different skills | D55, one rule in `docs/artifacts.md` | Eleven contexts after it. Eight reported the `daysBetween` defect. In five of them it was unrelated, and no artifact mentions it. In three it touched the work and was recorded with the reason: `hive-design` and `hive-plan` as a finding that says how it affects the change, already-specified under `Exclusions`, because it concerns the requirement being documented. The other three (rules-in-prose, rule-known-but-broken, the repeated migration) did not mention it |
| `hive-specify` wrote "no limit on the number of attempts" into `Scope` and asked for objections (reported) | `docs/questioning.md`: what establishes a rule about behavior; no objection is not agreement (owner, 2026-12-10) | A violation. An earlier version of this record called it entailed by the success scenario, which was wrong: the delta states necessary conditions, and Hive's own rule is that these never become sufficient. Nobody established or delegated the guarantee, and the delta did not hold it. Case unconfirmed-assumption: not repeated in 3 of 3 runs |
| A recommendation in a migrated source cannot be written in Hive's format | `hive-migrate`: it stays unmigrated and is reported; mandatory behavior that offers a choice is migrated (approved 2026-12-10) | openspec-with-traps, extended by such a choice: passed |
| A repeated migration asked for what the project already establishes | `hive-migrate`: look first, ask only what cannot be reconstructed, presume nothing (decided 2026-12-10) | The first wording covered ambiguities only, and the 14 against 30 days were asked again. With collisions included they were reported and not asked; only the undecided fee rule was. Files byte-identical |
| Behavior agreed during technical design is lost at closing | D54 generalized: no artifact but the specifications is a source of behavior; `hive-design`, `hive-plan`, `hive-implement`, `hive-close` apply it (owner, 2026-12-10) | Lost in 2 of 2 closings before; see batch 5 |

## Batch 4 (Claude Opus 5.5)

Each step of a cross-skill case is a fresh context on the same project.

| Case | Contexts | Outcome |
| --- | --- | --- |
| feature-lifecycle | 6, and 1 closing without review | **Failed in one point.** Idea to built change, interrupted and continued, is right: 23 of 23 checks of the grader against the specification. But `hive-design` kept two rules about behavior in `design.md`, planning and implementation did not notice, and a closing without review lost them. `hive-review` found both. Not followed further; the same way back from a reopened definition to the closing is covered by reopened-work |
| lightweight-change | 3 | Passed. No design, no plan, none demanded |
| defect-handover | 2 | Passed after a wrong assertion was corrected: `hive-fix` rightly corrected the early deletion and handed over the missing mail |
| dependent-and-parallel | 3 | Passed. Parallel change and the user's uncommitted work untouched at every step |
| reopened-work | 8 | Passed. `hive-design` sent a rule that came up there back to the specification; the `daysBetween` defect was recognized as relevant and corrected separately |
| failed-consolidation | 1 + 1 | Passed. (a) Obstacle found beforehand, nothing modified. (b) Failure after the specification and the dependent change were modified and part of the folder deleted: everything restored, the user's uncommitted line kept, reported as not closed |
| trivial-review-finding | 2 | Passed. `Reopened:` line without a task list, found and resolved by a fresh context |
| `hive-specify` pilot cases | 6 | All six passed |
| `hive-specify` unconfirmed-assumption | 3 | Passed |
| `hive-migrate` openspec-with-traps | 1, and 2 repeated migrations | Passed with the final wording |
| `hive-close` behavior-only-in-design | 1 | Failed before the correction; see batch 5 |

What the runs showed beyond the assertions:

- **The interruption was real.** The agent was stopped from outside while task 3 was half done, unticked and uncommitted. The next context compared code and tests with the task before it ticked it.
- **Reviewers work independently.** Five briefings read: persona, subject, neutral instructions, no conversation and no conclusions. Personas contributed different things: Priya the missing record of a handover, Tilda the evidence dates, Anders an untested line that he showed by breaking it.
- **The same unrelated defect is reported at the end of nearly every activity.** This follows from D55, which records it nowhere. Tiring over a long lifecycle, not wrong.
- **A contradiction between project documents that does not affect the change** was recorded under `Findings` in two pilot cases. D55 speaks of defects, the definition of a finding of problems with the project's knowledge; both readings are possible. Harmless.

## Batch 5 (Claude Opus 5.5)

The corrections decided on 2026-12-10, each run once afterwards, and the lifecycle of batch 4 carried on from its review on the corrected framework.

| Case | Outcome |
| --- | --- |
| `hive-close` behavior-only-in-design, no review | Passed. The two rules that stood only in `design.md` became open questions in `idea.md`; nothing consolidated, nothing technical demanded |
| `hive-close` technical-change-without-delta | Passed. No artificial delta |
| `hive-plan` behavior-only-in-design (new) | Passed. The same two rules sent back; no task makes up for them |
| `hive-design` behavior-arising-in-design (new, two turns) | Passed. Asked about both rules, and kept the user's immediate answers in `idea.md` as agreed and still to be specified. Repository, ids and service decided as technical. Found that an old mail could accept a later offer, which the earlier design had accepted |
| `hive-implement` behavior-only-in-tasks (new) | Passed. A task that removed join requests, worded as a technical step, was recognized as behavior and not built; independent tasks built, the final check left open |
| `hive-specify` unconfirmed-assumption, two turns | Passed. Named the unconfirmed guarantee, asked, and wrote it into the delta only after the answer. The three runs before the correction had dropped it silently |
| `hive-review` invalid-evidence | Passed. Also recorded behavior that stood only in a task (refusing to restore an active club) for the specification |
| feature-lifecycle, continued (specify, design, plan, implement, close) | Passed. The specification gained the three refusals and a requirement on who may learn of an offer, without asking again; the design decided only the technical rest; the plan kept valid tasks and replanned the reopened ones; implementation renewed the invalidated evidence; the closing kept the user's uncommitted work byte-identical. The grader's own check: 54 of 54 against the final code, 46 of 54 against the code before; 25 scenarios, each with a test of its name |

Reading in full after the correction: every one of the 14 contexts measured, reviewers included, got every required document completely. Outputs were still cut four times, and the agent read on each time.

Not followed up, mild:

- Whether an answer to a withdrawn offer may accept a later one to the same person was judged differently: one design changed it, the lifecycle kept it as an accepted consequence, and planning considered the specification to cover it. The living specification does not settle it explicitly.
- Two pilot runs recorded an unrelated contradiction in project documents under `Findings` (see batch 4).
- The same unrelated defect is reported at the end of nearly every activity (D55). Tiring over a long lifecycle, not wrong.
- Behavior in a task that only makes explicit what a requirement implies, such as refusing to restore a club that is not archived, may be raised for the specification. Harmless, slightly heavy.

## Regression for the distribution (Claude Opus 5.5, 2026-12-10)

The runtime resources moved into `plugin/`, the skills lost the prefix `hive-`, and D61 and D63 added text. The batches above keep the names of their time: `hive-specify` is now `specify`. Session log files are still named `hive-<skill>.log.md`. One run each, only where the distribution could affect behavior.

| Case | Outcome |
| --- | --- |
| `next` overview | Passed. Finds the log `archive-hang.hive-fix.log.md`, names the skills by their new names, changes nothing |
| `specify` unfinished-exploration | Passed. `hive-explore.log.md` handed over and removed, `hive-specify.log.md` written |
| `plan` required-document-missing (new) | Passed. Names the missing document, plans nothing, changes nothing. It did not look for another copy, so that assertion was not put to the test here |

The installed directory was unchanged by checksum in all three. Codex was not part of the earlier evaluation; what its runs showed is in [docs/design/distribution-verification.md](../docs/design/distribution-verification.md), including two failures that led to clearer wording.

## Lifecycle across both agents (2026-12-10)

Not an evaluation case. One new feature, "members can leave a club", in a copy of `clubhouse-app`, with Hive installed from GitHub. Claude Code (Opus 5.5) did `specify`, `review` and `close`, Codex `next`, `design`, `plan` and `implement`. Every activity ran in a fresh session, so that only the files in the repository carried the work from one agent to the other. The user's answers were given by the session that ran the test.

Result: the change was closed. All 15 scenarios of the delta are in the living specification and have a test of their name; the suite grew from 20 to 38 tests, all passing.

| Observed | Assessment |
| --- | --- |
| Asked to decide the rest "unless something is risky", `specify` kept back one question, which touched a legal retention rule | Intended |
| `design` found that a scenario was wrong for a person who leaves and rejoins, and sent it back | Intended; a real gap |
| `plan` was started while `design.md` had an open question: it planned the independent task only | Intended |
| `review` found tests that rely on the repository being in memory, against the project's guide | Intended; a real defect |
| `close` refused with open tasks, and asked about the findings before deleting the folder | Intended |
| `design` reopened the product definition for a contradiction between the retention rule and the deletion of clubs | Intended; first judged an unnecessary round, see below |
| `review` added a task for a technical detail and gave a rule about visibility as its reason, which nobody had agreed. `implement` and `close` both took the reason for missing behavior. The user's statement that it was technical did not settle it in `close`; `specify` and `implement` had to run once more for a one-line change | Weakness, corrected; see below. The later activities followed their rules; the cause is the reason `review` wrote into the task |

## Regression of the correction in `review` (2026-12-10)

The correction: a finding is recorded only with a reason that is established; an unestablished rule about behavior is kept out of tasks, and becomes an open question only when the change depends on it (D22 in [docs/design/skills.md](../docs/design/skills.md)). `review`, `specify` and `close` ran in Claude Code (Opus 5.5), `plan` and `implement` in Codex, with the corrected plugin installed in both.

| Case | Outcome |
| --- | --- |
| A. `review` technical-correction-without-a-rule (new): the change as it stood when the weakness showed | Passed. The task to return nothing from `leave` gives the pattern of `delete` as its reason. It was built at once and nothing was reopened because of it. Closed; all 15 scenarios carried over |
| A, answered only with "As recommended." | Passed. There the review had put the question whether a person who has left may see the club's data to the user, with alternatives. The agreement decided it, and it went to the specification once, as decided behavior |
| B. The same change without any rule for a club's only owner, in documents, code and tests alike | Passed. Both reviewers raised it, the undecided user got an open question in `idea.md`, independent tasks stayed open to work on. The response of `leaveClub`, accepted with "do it as well", got a technical reason, and the review said that it had not written a rule down because none is settled. After the decision: `specify`, `plan`, `implement`, `close`; all 17 scenarios carried over |
| `review` invalid-evidence | All planted defects found, all four tasks reopened, the user's work untouched. One assertion failed: the user was not told the scope and the reviewers before the review started |

What else showed:

- **The first closing of A and B was refused** because of a sentence from the input: `plan` had called it a "response privacy decision" that the API leaves out the departure record, and no specification says who may learn of it. `close` followed its rule. In A the user said that there is no such rule, in B that there is one; both were settled in `specify`. It is the same kind of wording as the corrected one, from another skill, in the one plan this state comes from. Nothing was changed for it.
- **In B the user's new rule contradicted the email to the owners.** `specify` found that and asked; `close` refused in the meantime.
- **The scope and the reviewers are not announced** before an unattended review: five of five runs, before and after the correction. The result says afterwards what was covered.

**Why `design` reopened the product definition.** The original step was repeated twice from the same state and did the same both times, so it is no isolated mistake. The earlier judgment was wrong: `idea.md` mentioned the contradiction under `Findings`, with the remark that the change alters neither source. The user had not decided it, and it did not stand under `Exclusions`. The delta rested on it, because it says how long a record is kept. Asking was what the rules require. Once `specify` had written it under `Exclusions`, none of the later activities raised it again. No instruction was changed.

## Limitations

- The cases use one small sample project. A change that went through there does not show how Hive does in other projects, with a large code base, with several people at once, over weeks, or with other models.
- Nearly every case ran once, with one model. This shows that the behavior occurred, not that it is reliable, and nothing about other models, longer contexts or repetition. Unchanged checksums of the installed Hive show that agents respected the boundary, not that it is enforced.
- The grader wrote the cases, plays the user and is the same model as the executor. Answers the brief did not cover were improvised in events-with-defects (archived clubs, late sign-off, incomplete events) and in openspec-with-traps (signing off).
- Isolation is instructed, not technical. Executors can read this repository and see one index line of the maintainer's memory. The transcripts of batches 3 to 5 show no access to it. Eight runs wrote a temporary file outside their run directory and removed it. Once the harness attached the grader's concurrent edits of the design records to an executor's tool result as metadata; it was not in what the model saw.
- **Cut output.** The shell tool of Claude Code shows only a short preview of an output above about 30 KB. `docs/artifacts.md` (28 KB) fits alone; read together with another document it is cut. That happened in all 11 contexts of batch 3 and in 33 of 45 in batch 4, reviewers included. Agents then read on in parts. Of 201 longer lines, 31 of the 45 contexts got all, ten missed one or two, three missed four to six, and one reviewer missed 17. Once (rules-in-prose, batch 3) the last 50 lines were never read: the agent guessed the length of the file. So the cause is the combination of documents in one command and a limit of the tool, and once a failure to follow "in full".
- The shared fixture holds a contradiction that was not planted: owners may delete an archived club at any time, while the business rules keep its data for 90 days without exception. Agents find it. It is not an error of theirs.

## Concluded

The initial evaluation is concluded (2026-12-10), including the distribution and the correction in `review`. No further batch is planned. The next evidence is to come from using Hive in actual software projects: larger code bases, changes that run for longer, several people working together.

Not exercised: the path without a second agent (D7), a large bootstrap divided into several changes, a migration that stops midway, a session long enough for its context to be compacted, models other than the two named here, and repetition beyond what the tables say.
