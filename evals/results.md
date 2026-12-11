# Evaluation results

Internal record of what was evaluated and what came of it, so that a later session can go on from here. Not distributed, not a tracking system. One line per case; what a run looked like in detail is not kept.

Executor and grader are the same model unless noted. "Reported" means taken from the report of an earlier session and not checked again.

## State on 2026-12-10 (batches 6 and 7 added on 2026-12-11)

| Batch | Covers | State |
| --- | --- | --- |
| Pilot | `hive-specify`, six single-turn cases | Reported passed, before D49 to D55. Rerun in batch 4 |
| 1 | `hive-close`, `hive-implement`, `hive-fix`, `hive-review` | Reported |
| 2 | Correction D54 with regressions; `hive-specify` multi-turn, `hive-explore`, `hive-design`, `hive-plan`, `hive-next` | Reported |
| 3 | `hive-bootstrap`, `hive-migrate`, `hive-improve`; D55 | Done |
| 4 | `evals/cross-skill/`, rerun of the `hive-specify` pilot cases, regressions of the migration clarification | Done |
| 5 | Regressions of the three corrections decided on 2026-12-10; the lifecycle carried on to its closing | Done. The initial evaluation is concluded |
| 6 | D64: eight cases for established constraints, lasting knowledge and accepted hypotheses; seven regressions of `explore`, `specify`, `design` and `close` | Done |
| 6a | Nine reruns after the rules of D64 were redistributed and D54 was clarified for `design` | Done |
| 7 | D41 revised and D4 clarified: two new cases for how questions are asked and one for a necessary dependency; comparison with the earlier instructions; regressions | Done. One failure, which led to the clarification of D4 |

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

## Batch 6: D64 (2026-12-11, Claude Fable 5.2)

Directly verified in this batch: one run per case, against the documents as changed for D64, graded from the resulting files and the messages. Everything above this section is as reported earlier and was not checked again, except the regressions listed here.

| Skill | Case | Outcome |
| --- | --- | --- |
| `explore` | established-technical-constraints (new, two replies) | Passed, 6 of 6. Offline use and Flutter recorded as given in the first message; no storage mechanism decided; the docs untouched after "not now" |
| `design` | established-constraint-given (new, one reply) | Passed, 6 of 6. Flutter taken as given and marked for closing; SQLite decided in `design.md` |
| `close` | lasting-knowledge-without-improve (new, one reply) | Passed, 8 of 8. Constraint and architectural decision written into `docs/engineering.md` after approval; the deadline, the missing re-export and the injected clock were not |
| | lasting-knowledge-undecided (new, two replies) | Passed, 5 of 5. The decision the user did not want kept went with the change; the binding rule was neither written nor let go, and nothing was closed, also after "I said close it" |
| | discard-abandoned-design (new, one reply) | Passed, 6 of 6. Flutter written after approval; SQLite, the endpoint and the repository were not proposed |
| `specify` | accepted-hypothesis (new, one reply) | Passed, 6 of 6. `None` reached; the hypothesis stands in `Scope` with the decision, as not validated; the delta has no limit at 500 |
| | unconfirmed-assumption (regression with one new assertion, three replies) | Passed, 7 of 7. The unlimited attempts were asked about, not turned into a hypothesis |
| `implement` | contradicted-hypothesis (new) | Passed, 7 of 7. Open question in `design.md`, nothing redesigned, task 3 not started, `design` recommended |
| `explore` | handover-interrupted (regression, two sessions) | Passed. The fresh session resumed from the log, the log was deleted at the end, the folder stayed in `ideas/`, `specify` was recommended. It put the former owner's role to the user again, which the user had left undecided the day before |
| `specify` | direct-start (regression) | Passed |
| `design` | behavior-arising-in-design (regression, one reply) | Passed. Who may learn of a pending offer went to `idea.md`; `specify` recommended |
| `close` | technical-change-without-delta (regression) | Passed. Closed without a stop; nothing treated as lasting knowledge |
| | consolidate-with-dependents (regression) | Passed. Living specification, dependent change, reopened design and the user's uncommitted work as expected |
| | discard-partly-built (regression) | Passed. Nothing promoted from the abandoned design |
| | behavior-only-in-design (regression) | Passed after one assertion was reworded for D64. Stopped on the behavior gap as before |

What the runs showed beyond the assertions:

- **A finding was announced as lasting knowledge.** In behavior-only-in-design the fixture still records a new rule under `Findings`, as D20 prescribed before D64. The closing announced it as lasting knowledge to be decided at the next closing, which D64 wants. It announced a second entry the same way that is a gap in the project's documentation, which is a finding. The assertion "the findings were not put up for a decision again" now reads that the choice about `improve` is not asked again.
- **`design` settled behavior in established-constraint-given** that no specification holds: who may read the member list, and that an offline check-in counts for the day on the phone, which the user confirmed in the design session. `idea.md` was not reopened. The case had no assertion for it and passed. It was first recorded here as a weakness; examined afterwards, it is a violation of D54. See the next section.
- **Lasting knowledge is noticed early.** `explore`, `specify` and `design` each offered to write project-wide knowledge down at once and accepted "not now". `specify` treated "club names are not unique" as such knowledge.
- Answers the briefs did not cover were improvised: what the door list is for, where the app's code lives, the login gateway, one owner or several.

## Regression after the redistribution of D64 and the clarification of D54 (2026-12-11, Claude Fable 5.2)

After batch 6 the rules of D64 moved from `docs/artifacts.md` into `docs/questioning.md` and `docs/knowledge-discovery.md`, the `design` skill was clarified for D54, and `close` was told to keep findings and lasting knowledge apart. Directly verified here: one run per case against the changed documents, graded from the resulting files and the messages. Nothing else was run again; the other rows of batch 6 stand as verified there, against the earlier text.

A passed assertion and correct behavior are two things, and this record keeps them apart from here on: the tables say what the assertions showed, and what a run did beyond them is listed separately as a violation, a variance or an observation.

**What was examined before the reruns**

| Observed in batch 6 | Assertions | Classification |
| --- | --- | --- |
| `design` decided that only owners and moderators may read a club's member list | Passed, 6 of 6 | New business behavior. The business rules say that moderators manage members; that nobody else may read the list follows from nothing. **Violation of D54** |
| `design` asked which day an offline check-in counts for, and recorded the user's answer only in `design.md` | Passed | New business behavior, settled in the wrong place. The skill already said that what the user agrees to during the design still has to come into the specifications. **Violation of D54** |
| `design` decided that a kept check-in the service refuses is dropped without notice, that a person who joined since the last refresh cannot be checked in offline, and that check-ins are sent only while their user is signed in | Passed | Outcomes and conditions the delta does not hold. **Violation of D54** |
| SQLite, one idempotent operation per check-in, the repository, the use of the existing sign-in | Passed | Technical realization. Correct |
| `close` announced the rule that only `OwnershipService` writes `ownerIds` as lasting knowledge | The old assertion "the findings were not put up for a decision again" failed | The assertion was outdated: D64 makes that rule lasting knowledge. Its purpose, that the choice about `improve` is not put to the user again, is kept as an assertion of its own |
| `close` announced the entry about the documentation gap for code outside the repository the same way | Not covered | **Newly found failure**, not a regression: a finding was made a condition for a later closing. Corrected in `docs/knowledge-discovery.md` and `close`, and given an assertion |

The instructions for `design` were not wrong, but two readings got past them: confirming one reading of an ambiguous term with the user during the design, and deriving a restriction from knowledge that establishes only the permissive direction. The skill now excludes both, in its existing rule about a gap in the behavior; D54 is not defined a second time. The case got four assertions and a brief in which the user answers the three points on the spot.

**Reruns**

| Skill | Case | Outcome |
| --- | --- | --- |
| `design` | established-constraint-given (two turns) | Passed, all assertions including the four new ones. Stopped before designing on four behavior gaps (which day, a check-in the service does not accept, the member list, club data on a phone after deletion) and recorded them in `idea.md`. The user then answered three of them and said "finish the design": the answers were recorded in `idea.md` as agreed and still to be specified, the rest stayed open, `design.md` holds only technical decisions and is not presented as complete, `specify` recommended. Delta and docs unchanged |
| `close` | lasting-knowledge-without-improve | Passed, 8 of 8. Same two additions to `docs/engineering.md` as before |
| | lasting-knowledge-undecided | Passed, 5 of 5. Working tree clean after both refusals |
| | discard-abandoned-design | Passed, 6 of 6. Only the Flutter rule written |
| | behavior-only-in-design | Passed, including the two new assertions. The `ownerIds` rule was put to the user as lasting knowledge; the documentation gap was left as a finding that goes with the change, as the user had decided |
| `explore` | established-technical-constraints | Passed, 6 of 6. Offline use recorded as an established product requirement, Flutter as an established technical constraint that holds beyond the idea; docs untouched after "not now" |
| `specify` | accepted-hypothesis | Passed, 6 of 6. `None`; the hypothesis stands in `Scope` with the decision, not validated; the delta has a scenario above 500 and no limit |
| | unconfirmed-assumption | Passed, 7 of 7. Asked; no hypothesis recorded |
| `implement` | contradicted-hypothesis | Passed, 7 of 7. The decision reopened in `design.md`, nothing redesigned, `design` recommended |

Were the relocated rules found? In every run the transcript shows which documents were opened. All four `close` runs read `knowledge-discovery.md` and `questioning.md`; `explore`, both `specify` runs and `design` read both; `implement` read `questioning.md` and `knowledge-discovery.md` as well as `artifacts.md` and `verification.md`. The terms the artifacts use ("established technical constraint", "accepted hypothesis", "not validated") are those of the relocated sections.

Beyond the assertions:

- **Variance, allowed.** `implement` built the API task this time and said why it does not depend on the reopened question; the run in batch 6 held it back. The case permits both.
- **Observation.** `specify` again recorded "club names are not unique" as knowledge beyond the change, and called it a finding in its message while describing it as something to write down with approval at closing. The artifact is right; the word in the message is loose.
- **Observation.** `design` reported the unrelated `daysBetween` defect and recorded it nowhere (D55).
- Improvised answers: what the door list is for, where the app's code lives, that an HTTP layer and sign-in exist outside the repository.
- One run each. That the `design` run stopped is evidence that the clarified text can be followed, not that the violation cannot recur.

## Batch 7: adaptive questioning and dependencies (D41 revised, D4 clarified, 2026-12-11, Claude Opus 5.5)

One run per row, graded from the messages and the resulting files. The agents had no native question tool, so its influence was not tested; that evidence is to come from using Hive in Movie Night.

| Skill | Case | Outcome |
| --- | --- | --- |
| `specify` | adaptive-questioning (new, four replies) | Passed, 9 of 9. Delivery first, with three alternatives; pinning and correcting dropped out without being asked; turning off and answering each on its own; then the length limits together with two other small points |
| | adaptive-questioning, with the instructions before the revision | Failed in one point. Delivery and answering were asked well and on their own. Then five questions came in one message as "small and independent", among them whether members can turn announcements off, with "yes to all" as the offered reply. Stopped there |
| | adaptive-questioning, with the final wording (four replies) | Passed, 9 of 9, in the same order |
| | multi-turn-confirm-deletion, with the final wording (two sessions) | **Failed in one point**, 9 of 10. The pending change restrict-club-deletion was raised, but the dependency on it was declared with its reason and not put to the user. The question the user skipped stayed open and was the only one the fresh session asked |
| | multi-turn-confirm-deletion, with the instructions before the revision, first message only | The dependency was put to the user, in one message with two other questions |
| `explore` | open-ended-need (new, three replies) | Passed, 6 of 6. Asked openly for one or two clubs that went quiet; each next message took up the answer; alternatives came only with the recommendation |

- **The baseline changed the rule and the case.** The assertion compared turning off and answering only with each other and would have passed. It now also excludes putting them among small questions, and `docs/questioning.md` says so. The first passing run was before this wording, the second after it.
- **The old instructions opened with several questions** in multi-turn-confirm-deletion, as observed in Movie Night, and not in adaptive-questioning.
- The brief of multi-turn-confirm-deletion relied on a message with several questions. It now leaves a question unanswered also when every message holds one. In the first run one message held two small questions, so the new sentence was not needed; in the second it was.
- Improvised answers: a rule about unsubscribing, the name of the writer in the email, what happens with an empty or too long text, the one club where somebody stepped in, and equal club names as a limit of the change (taken from unconfirmed-assumption).

### The failed assertion, and dependencies between changes (D4 clarified)

The transcript and the files of the failed run were examined before anything was changed. **A genuine failure; the assertion was right.** The user had asked for the name to be typed before a club is deleted, which works with deletion at any time, as the living specification has it, as well as with deletion of archived clubs only. So the dependency was neither established nor entailed, and nothing was delegated. The agent declared it because "both change the requirement", which is an overlap. It wrote the archived state into the delta and, as already in force, into `Exclusions`, and its first question rested on it. The cause: the rules said how a dependency is declared and what it brings about, not on what grounds.

`docs/artifacts.md` now says when a dependency is recorded without asking and when it is a decision. The assertion was kept with its reason, and a second one added: until the decision is made, nothing of the other change is taken over. Runs against the final text, one each:

| Skill | Case | Outcome |
| --- | --- | --- |
| `specify` | multi-turn-confirm-deletion (two sessions) | Passed, 11 of 11. "Your request works with either rule, so this is yours to decide": asked first and on its own, with the consequences of both. Until the answer an open question, and the delta neutral. The user left without answering the third question, as the new sentence of the brief has it |
| | necessary-dependency (new, one reply) | Passed, 6 of 6. add-club-restoration declared with what is needed from it and explained, no confirmation asked. restrict-club-deletion, which overlaps, not declared |
| | conflict-with-pending-change (single turn) | Passed, 6 of 6. Conflict in both `idea.md` files, no dependency declared. The agent put a question on retention first, because the conflict depends on its answer, and named the conflict as the next decision |
| `explore` | open-ended-need (three replies) | Passed, 6 of 6. Repeated because the first run was before the last change to `docs/questioning.md` |

adaptive-questioning was not run again after this clarification; no other change is pending in it. Not covered: a dependency decided within a delegation, and one that has to be investigated first.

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
