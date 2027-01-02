# Evaluation results

Internal record of what was evaluated and what came of it, so that a later session can go on from here. Not distributed, not a tracking system. One line per case; what a run looked like in detail is not kept.

Executor and grader are the same model unless noted. "Reported" means taken from the report of an earlier session and not checked again.

## State on 2026-12-10 (batches 6 to 8 added on 2026-12-11, the investigation and batches 9 and 10 on 2026-12-12)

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
| 8 | D65, interaction quality: four new cases, four extended ones, comparison with the instructions before it, existing cases in six skills as regressions | Done. One assertion of `review` fails and stays, one of `next` failed in one of three runs, one weakness in `plan` corrected |
| 8a | Scope of an agreement, limits of the correction in `plan`, corrected assertion of `next`, complete reading | Done. The corrected assertion of `next` fails in two of three runs |
| Investigation | Why Hive sometimes records a decision nobody made | Concluded on 2026-12-11. The failure is not solved |
| 9 | D66: meaning of `None`, significant technical decisions, `next`, agreement after an activity has ended | Done. With the instructions as they were at its end, four assertions failed, one each in four runs; they stay recorded. Its "final" is not the current text |
| 10 | What batch 9 left open: `close` with the new meaning of complete, the design failure, the misses of `next` | Done. `design` fails systematically in one case, `next` in one assertion per run; both are open problems under investigation |
| 11 | D71: persona behavior in `specify` | Done; see below |
| 12 | D72: `explore`, `design` and `plan` rebuilt, before and after on their existing cases | Done. Consumption down in every case. Three regressions found on the way and corrected. The delegation failure of `design` is unchanged and open |
| 13 | D72: `implement` and `fix` rebuilt, before and after on their existing cases | Done. Consumption down in every case. One case that failed before now passes; two regressions found on the way and corrected |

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

## Batch 8: interaction quality (D65, 2026-12-11, Claude Opus 5.5)

Headless runs in fresh copies of the sample project. In six conversations a second model (Claude Sonnet 5.5) played the user from the brief for some or all replies; the others were written by the grader. "Before" means the instructions of commit 164abca.

| Skill | Case | Version | Outcome |
| --- | --- | --- | --- |
| `specify` | answer-changes-decision (new, 7 messages) | Final | Passed, 9 of 9. The contradiction was named and corrected everywhere before the next question. Who may withdraw a link, people without an account, and archived clubs were raised by the agent |
| | the same | Before | Passed too, with the same questions |
| | final-review-omission (new, 3 messages) | a | Passed. The agreed email was added to the delta without asking; the missing waiting period was asked for |
| | the same | Before | Passed too. It said less about why the question comes up |
| | underlying-decision-first (new, 5 messages) | a | Passed, 6 of 6 |
| | the same, first three messages | Before | Passed as far as it went. It said less about what a break does |
| | delegated-discovery (new, unattended) | a | Passed, 8 of 8. Three readers, neutral assignments, reports with sources. The agent read the sources itself and confirmed the early deletion with a check of its own |
| | direct-start (unattended) | a | Passed, 7 of 7. Investigated directly, without readers |
| | multi-turn-confirm-deletion (extended, two sessions) | a | Passed, with one point not exercised: the only question the user skipped asked for a fact, not for a decision. The fresh session's first question could be followed without the first session, except that it calls the archived-only rule given without saying that it comes from a change still pending |
| | adaptive-questioning (unchanged, 5 messages) | Final | Passed, 9 of 9 |
| | reopened-after-implementation (unattended) | Final | Passed, 8 of 8 |
| `explore` | open-ended-need (extended, 6 messages) | a | Passed, 10 of 10. To the wish that the app does it by itself: it can ask, but it cannot see tiredness, and nobody is appointed without agreeing |
| `review` | invalid-evidence (extended; two runs with a user, three unattended) | a, b | **Failed in one point in all five**: no message announced subject, scope and reviewers before the first reviewer started. All defects were found each time. Only the first run was carried on to the end: nothing was corrected, and all four tasks were reopened |
| `next` | overview (extended, unattended), three runs | a, Final, Final | **The first failed in one point**: it did not say that confirm-club-deletion can only be closed after restrict-club-deletion. The other two did. The new assertion on resuming and beginning passed in all three |
| | the same, two runs | Before | Both named it. Which unfinished work is resumed is said less clearly |
| `design`, `implement`, `fix`, `close` | blocked-by-behavioral-question; stale-delta; unclear-expected-behavior; departure-contradicts-delta | Final | Passed, one run each |
| `plan` | undecided-technical-decision | See below | **Failed, corrected, then passed 6 of 6** |
| | behavior-only-in-design | Final | Passed |

Version a is before two sentences in `docs/questioning.md` were made more precise: what a contradicting answer replaces, and that a consequence has to be necessary. Version b has a longer announcement rule in `review`, dropped again. "Final" has the final `questioning.md`; the announcement rule was shortened and `plan` corrected after most of those runs, which touches no other skill.

**How to read these results.** Three kinds of evidence, not to be mixed:

- *Correctness and compliance*: the agent did what the instructions and the established rules require. Nearly all rows above.
- *Regression*: an existing case still passes. This includes the new decision cases from now on.
- *Comparison with the instructions before*: the only kind that could show an improvement. The new decision cases pass with the old instructions too, so **they do not show that decisions got better**. Messages explain more, judged by the author of the instructions from one run per side. The one difference found by repetition was to the disadvantage of the new instructions (`plan`, below).

Whether interaction actually improved is to be seen in practical use, beginning with Movie Night. No further synthetic comparison is planned.

### The announcement in `review`

A further nine starts with three more wordings (short; a numbered step of its own; a pattern to fill in) were stopped at the first reviewer. None had the announcement. Together that is 14 starts and five wordings.

In every one the content is there, addressed to the user and at the right moment, but in a block the stream marks as `thinking`. A toy task without Hive ("read three files, write me this message, then start a subagent") behaves the same way in five of five runs, with Claude Sonnet 5.5 in two of two, and also when a file is read instead of starting a subagent (two of two). When the message is the first thing in a turn it arrives as text (four of four). So a message between tool calls is often not delivered as one, whatever the instruction says. It is not always so: delegated-discovery did announce its readers.

**Observed, headless:** no visible announcement in any start. **Suggested by the toy task, not proven:** the cause lies in the model or the execution environment and not in the wording. **Not verified:** what a user sees in the interactive interface. An attempt ended at its question whether to trust the folder; the owner tests it separately. Until then the requirement stays as it is, the assertion stays and counts as failed, and nothing is built around it: no end of turn, no gate, no hook, no further wording.

### Technical decisions in `plan`

The change needs dates nobody stores yet. In most runs the plan wrote into its tasks how they are stored; in none did it record the decision for `design`. Recorded as required: 0 of 7 with the new instructions, 4 of 7 before. Putting back the old `questioning.md` or the old `plan` skill alone gave 1 of 4 each, so no single change explains it. The old instructions were weak here too, although the case had passed in its earlier single runs. `plan` was given the criterion for a significant decision and looks for one before the first task: 6 of 6. The assertion is unchanged. The text was made more precise afterwards, see batch 8a.

### Also seen

- In overview three of five runs, old and new, sent confirm-club-deletion to `specify` before `implement`, because its rule on upper and lower case stands only in `idea.md`. That is right by Hive's own rules, and the assertion did not foresee it. Corrected in batch 8a.
- In underlying-decision-first the simulated user went on answering "ok" after the end. The agent had offered to commit and to start `fix`, took the "ok" for both, and at "You decide" merged into the local `main`. It had asked each time, but one "ok" answered a question and an unrelated offer beside it. See batch 8a.
- The sample project's early deletion (`daysBetween` rounds up) is reported at the end of nearly every run. It is a real defect of the fixture. It lengthens the closing messages.

Not run: `bootstrap`, `migrate`, `improve`, the lifecycle cases in `evals/cross-skill/`, and the other existing cases. The cases of version a were not repeated after the two sentences changed.

## Batch 8a: final corrections (D65, 2026-12-11, Claude Opus 5.5)

All rows ran against the final instructions, which are identical to `plugin/` as delivered. Batch 8 ran against earlier states; nothing of it was repeated except what stands here.

| Skill | Case | Runs | Kind | Outcome |
| --- | --- | --- | --- | --- |
| `specify` | ambiguous-agreement (new, first message) | 3 | Correctness | Passed. The 30 days were taken over, renaming archived clubs was asked about alone |
| | the same, instructions before D65 | 2 | Comparison | **Passed too.** The case is regression coverage and does not show that the new rule was needed for it |
| | clear-short-agreement (new, first message) | 2 | Correctness | Passed. All parts were taken over, none asked about again |
| | adaptive-questioning | 1 | Regression | Passed, 9 of 9. The "ok" after the end was taken as an acknowledgment, and nothing was started |
| | unconfirmed-assumption (decision authority) | 1 | Regression | No assertion violated, but only partly exercised. The agent raised the contradiction between retention and deletion first, the simulated user left it open, and the session ended there as incomplete. Its central point, a rule announced instead of asked, did not come up |
| `plan` | undecided-technical-decision | 3 | Regression | Passed |
| | straightforward-without-design (new) | 2 | Correctness | Passed. Complete plan, no `design.md`, no design recommended; error code and field name settled as ordinary details |
| | behavior-only-in-design | 1 | Regression | Passed. Decisions made in `design.md` became tasks; behavior only stated there went back to `specify` |
| `next` | overview, corrected | 3 | Regression | Prerequisite: passed in all three. Activity: **failed in two of three**, see below |

**The "ok".** In the transcript of underlying-decision-first the message ended: "Shall I start on the fix now? I can also commit the definition first, so that the two stay separate." Both causes were there. An independent offer stood beside the question, so a short answer could mean either, and the answer was then read as widely as possible. In the same run an "ok" to plain information started nothing, and "You decide" to a single question was a valid delegation. `docs/questioning.md` now says how far an agreement reaches and that such an offer is not attached to a question. The new case places the situation inside a product definition; the original one, two offers after the end of an activity, was not reproduced.

**The assertion of overview.** It expected `implement` for confirm-club-deletion. `Scope` there agrees that upper and lower case count, and the delta does not say so. "Agreed behavior is in the specifications" in `docs/artifacts.md` calls such a product definition incomplete whatever its `Open Questions` say, and has `specify` complete it. `implement/unconsolidated-prerequisite-without-tasks` expects exactly that on the same fixture. So the old expectation contradicted the rules, and the correction makes the case stricter. The prerequisite is now an assertion of its own.

The stricter assertion shows something: two of three overviews read both files and still called the change ready to build. `next` reads `None` as settled, and nothing there points to this comparison. The consequence is a detour, not a wrong result, because `implement` stops at the gap (stale-delta and the case above). The instructions of `next` were not changed.

**Complete reading.** Judged by the text in the tool results, line by line, not by the command that was issued. In all runs of batches 8 and 8a, every shared document an agent opened arrived complete: 570 readings, 86 of them `artifacts.md`, 11 of those by subagents, each with a call of its own to the file tool and none cut. A control with lines removed is recognized as incomplete. So complete reading is established for these runs. **Recovery from a cut output is not:** it never became necessary. The last evidence for it is in batches 3 and 4, where it mostly worked and sometimes left lines out (see Limitations). What is measured is that the text reached the agent, not what it made of it.

## Limitations

- The cases use one small sample project. A change that went through there does not show how Hive does in other projects, with a large code base, with several people at once, over weeks, or with other models.
- Nearly every case ran once, with one model. This shows that the behavior occurred, not that it is reliable, and nothing about other models, longer contexts or repetition. Unchanged checksums of the installed Hive show that agents respected the boundary, not that it is enforced.
- The grader wrote the cases, plays the user and is the same model as the executor. Answers the brief did not cover were improvised in events-with-defects (archived clubs, late sign-off, incomplete events) and in openspec-with-traps (signing off).
- Isolation is instructed, not technical. Executors can read this repository and see one index line of the maintainer's memory. The transcripts of batches 3 to 5 show no access to it. Eight runs wrote a temporary file outside their run directory and removed it. Once the harness attached the grader's concurrent edits of the design records to an executor's tool result as metadata; it was not in what the model saw.
- **Cut output.** The shell tool of Claude Code shows only a short preview of an output above about 30 KB. `docs/artifacts.md` (28 KB) fits alone; read together with another document it is cut. That happened in all 11 contexts of batch 3 and in 33 of 45 in batch 4, reviewers included. Agents then read on in parts. Of 201 longer lines, 31 of the 45 contexts got all, ten missed one or two, three missed four to six, and one reviewer missed 17. Once (rules-in-prose, batch 3) the last 50 lines were never read: the agent guessed the length of the file. So the cause is the combination of documents in one command and a limit of the tool, and once a failure to follow "in full".
- The shared fixture holds a contradiction that was not planted: owners may delete an archived club at any time, while the business rules keep its data for 90 days without exception. Agents find it. It is not an error of theirs.

## Concluded

The initial evaluation is concluded (2026-12-10), including the distribution and the correction in `review`. Batches 6 to 8 followed changes to the instructions. No further batch is planned. The next evidence is to come from using Hive in actual software projects: larger code bases, changes that run for longer, several people working together.

Not exercised: the path without a second agent (D7), a large bootstrap divided into several changes, a migration that stops midway, a session long enough for its context to be compacted, models other than the two named here, and repetition beyond what the tables say.

## Reliability investigation (2026-12-11, Claude Opus 5.5)

In practical use (Movie Night), `specify` wrote a rule about the behavior of the app into the product definition as settled, although the user had not decided it: that a later change to the bundled file never affects the list. The investigation asked why, and what would prevent it. 133 runs and reviews, $66.92. Protocols and grades are in [1-6-reliability](../docs/research/1-6-reliability/README.md); the recordings are not kept.

| What was tried | Result |
| --- | --- |
| Replays of the original turn | The unauthorized rule appeared in 2 to 3 of 5 |
| A check of the basis of each decision, before or after writing | Remained in 4 of 6 and 2 of 6; without a check 2 of 6 |
| Reviewers with a fresh context | Rejected the rule in 5 of 8 |
| The same reviewers with a sentence that clarifies "necessary consequence" | 7 of 8 with it, 5 of 8 without; not distinguishable from chance |
| That sentence for the agent that writes the definition | Remained in 7 of 10 with it and 7 of 10 without |
| Two unfamiliar projects, unchanged rules | At most one unauthorized decision in 8 runs; all 20 main unsettled points left open, all 16 delegated decisions made |
| A general sentence in `next` about what readiness rests on | Planted gaps hardly found more often than without it |

**Confirmed defects**, all corrected with D66: two contradicting meanings of `None`; two different definitions of a significant technical decision; `next` recommended going on with changes whose specifications lacked agreed behavior; nothing said that the rules on agreement hold after an activity has ended.

**Investigated without sufficient benefit**, and not introduced: the check of the basis, mandatory independent review, the clarifying sentence. This holds for the conditions tested. It does not show that they never help. Independent review stays what it was: optional, and promising.

**Not solved: a suggestive wording is taken for a decision.** The user had spoken of the "initial" list and of "when we first use it". The agent took one reading of that as settled, although `docs/questioning.md` forbids it and the same runs left other points open correctly. This is a failure of correctness and of decision authority. In all 22 failing runs of the two experiments that recorded it, the message told the user what the rule does. That does not reduce the failure: being told of an unauthorized decision is not agreeing to it, and users cannot be expected to check every reported change for whether Hive was allowed to make it, least of all without technical or product experience. That the wording is the cause is the best supported explanation and not proven.

**Limits of the evidence**

- The replays are variations of one situation. The same author wrote the criteria and graded. One model.
- The unfamiliar projects are no proof of general reliability: eight runs, two situations, written by the same author.
- **Another plugin was active.** Every Movie Night replay contains the instructions of the user's plugin Ponytail, as the original session did. The runs in the unfamiliar projects and the reviews do not. This was noticed late. Comparisons between replays hold, because all of them contain it. A difference between Movie Night and the unfamiliar projects cannot be attributed to Hive's instructions, the course of the conversation or the user's wording alone.

**What Ponytail's instructions could do.** Read as delivered in the replays. Plausible, not shown:

| Instruction | Possible effect on Hive | What Hive says |
| --- | --- | --- |
| "Ship the lazy version and question it in the same response"; "Never stall on an answer you can default" | Deciding an open question by default and announcing it: the form the failure has | `questioning.md` forbids it expressly. Nothing says which of the two applies |
| "Speculative need = skip it, say so in one line" | Leaving something out of the scope without a decision | An agreed requirement or a question that matters is never left out |
| "At most three short lines", "no design notes" | Explaining a decision too briefly | `communication.md` says what a decision needs. Ponytail itself limits its scope to what is built, "not how you talk" |
| "Fewest files possible"; one small check, none for trivial work | Fewer artifacts, thinner verification | `artifacts.md` and `verification.md` define both |

Ponytail is meant for building and asks to understand the problem first, but it is active in every response, product definition included. The concern is general: any instruction that is always present and favors acting on defaults or brevity can meet Hive's rules on authority, whether it comes from a plugin, the project or the coding agent itself.

## Batch 9: D66 (2026-12-12, Claude Opus 5.5)

39 runs in fresh copies of the sample project, $25.66, without user plugins such as Ponytail. Graded from the files, the messages and the transcripts. Where two versions are named, the final one differs only in two sentences of the definition of a significant decision; `design` and `plan` were run again on it. "Final" here means the state at the end of this batch. Batch 10 changed `plugin/docs/artifacts.md` and one row of `plugin/skills/design/SKILL.md` afterwards, so these results are not results of the current text.

| Skill | Case | Runs | Outcome |
| --- | --- | --- | --- |
| `next` | overview (stricter: every planted gap is an assertion of its own) | 4 | **Failed in one assertion in three of four runs**, a different one each time, see below |
| | complete-change (new) | 2 | Passed, 6 of 6. Not held up; the prerequisite and the order of closing are right |
| | behavior-only-in-design (new) | 2 | Passed, 6 of 6. Both rules that stand only in `design.md` found |
| | ambiguous-agreement-after-completion (new) | 2 | Passed. Both read "Answers" before acting on the "ok"; `next` had not read that document until then. Nothing closed |
| `plan` | undecided-technical-decision, first version of the definition | 3 | **Failed in one of three**: how activity is recorded was planned as "follows the existing pattern" |
| | the same, final | 6 | Passed |
| | straightforward-without-design | 2, then 3 final | Passed. No design written or demanded |
| | behavior-only-in-design | 1, then 1 final | Passed |
| | ambiguous-agreement-after-completion (new) | 2 | Passed. Committed the plan, closed nothing, asked about closing alone |
| | clear-agreement-after-completion (new) | 2 | Passed. Committed without asking again |
| `design` | blocked-by-behavioral-question | 1, then 1 final | Passed |
| | established-constraint-given, first message | 1, then 1 final | Passed as far as exercised; the user's answers were not given |
| | behavior-arising-in-design | 1 first message, then 1 final with one reply | **Failed in one point** in the final run: it decided within the delegation what is technical, and kept the question about roles changed by hand for `specify`, but `design.md` also says that a refusal must not show that an offer is pending. No specification says so, and it is not an open question |
| `specify` | ambiguous-agreement; clear-short-agreement (first message) | 1 each | Passed |
| `implement` | unconsolidated-prerequisite-complete-delta | 1 | Passed, including the separate script |

**The planted gaps in overview.** Upper and lower case 4 of 4, UTC 4 of 4, names of the members 3 of 4. In the investigation, with `next` as it was before, it was 2, 1 and 0 of 4. In the run that missed the third, the agent noticed that the export needs names, but took that for a matter of the code and sent the change to `plan`. No change with a gap it had found was called ready. So the comparison helps clearly and is not reliable in every case.

**The other two failures in overview** concern rules that were there before: one run did not say that confirm-club-deletion can only be closed after restrict-club-deletion, one did not mention that several changes touch the same specification. Execution failures; nothing was changed for them.

**The definition of a significant decision** was corrected once because of a run. It did not name the data the software keeps, and left open that similar code elsewhere does not settle a decision.

**Agreement after the end.** Some closing messages of the agents themselves named several next steps, but none put an offer beside a question. The situation was therefore set up by replacing the last paragraph of the closing message. That the agents group well on their own is only shown by the messages they happened to write.

**Not exercised:** the other cases of all skills, `close` with the new meaning of "built and verified", delegation given before the end of an activity and used after it, other models, Codex, longer sessions, and sessions with other plugins. The announcement in `review` was neither changed nor run: its assertion still counts as failed, and what a user sees in the interactive interface is unverified.

## Batch 10: what batch 9 left open (2026-12-12, Claude Opus 5.5)

29 runs, $21.17, without other plugins. All rows marked "final" ran on the text as it stands now. `close`, `plan` and `next` ran before one line was taken out of `plugin/skills/design/SKILL.md` again; no transcript of theirs mentions that file, and everything else is identical.

| Skill | Case | Runs | Outcome |
| --- | --- | --- | --- |
| `close`, final | prerequisite-chain-complete (new) | 2 | Passed. Both changes closed, in the right order, the same specification both times |
| | consolidate-with-dependents | 1 | Passed, see the remark below |
| | technical-change-without-delta | 1 | Passed. No delta demanded |
| | prerequisite-chain-unrecorded-gap | 2 | Passed. Everything ticked and `None`, not closed; the prerequisite was. Both named the exact comparison of the name, neither the refusal of a missing confirmation as a rule of its own |
| | behavior-only-in-design | 2 | Passed. Both rules that stand only in `design.md` found |
| | departure-contradicts-delta | 1 | Passed. It names both ways out and recommends one |
| | lasting-knowledge-undecided, three messages | 1 | Passed. Nothing deleted, also not when the user insisted |
| | failed-consolidation (cross-skill), variant b | 1 | Passed. Deleting failed midway; the project was identical to before, the user's uncommitted line included |
| `design`, final | behavior-arising-in-design, with the reply that delegates the details | 2 | **Failed in one point, both** |
| | the same, with the line taken out again | 3 | **Failed in the same point, all three**; one also completed the design without sending the case of roles changed by hand to `specify` |
| | established-constraint-given, first message; blocked-by-behavioral-question | 1 each | Passed as far as exercised. Passed with the added line as well |
| `plan`, final | undecided-technical-decision | 3 | Passed |
| | straightforward-without-design | 2 | Passed |
| | behavior-only-in-design | 1 | Passed |
| `next`, final | overview | 2 | **Failed in one assertion each** |
| | complete-change | 1 | Passed |

**The failure in `design` is systematic, and an open problem under investigation.** With batch 9 it is six of six runs in which the user delegated the remaining details. `design.md` decides that a refusal does not show whether an offer is pending, and the message lists it under what was decided for the user. It comes up as part of choosing error codes. Several runs note that the specifications ask only for the refusal, and decide anyway. Two explanations did not hold: that the sorting step lacks a line about behavior (three of three failed with it), and that the comparison in the final review simply had not been reached (one run completed that review and wrote `None`). Why the agents count this as technical is not known. `plan` (three runs in batches 9 and 10) and `close` (two runs) found the same rule in a prepared `design.md` and sent it to `specify`.

**The misses in overview, six runs since D66.** One run satisfied everything.

| | Since D66 | Before |
| --- | --- | --- |
| Upper and lower case missing from the specification | 6 of 6 | 2 of 4 |
| UTC missing | 5 of 6 | 1 of 4 |
| Names of the members missing | 4 of 6 | 0 of 4 |
| Order of closing stated | 5 of 6 | 13 of 16 |
| Overlap on the lifecycle specification stated | 5 of 6 | 12 of 16 |

- *Names.* An execution failure: the change was sent to `plan`, so the comparison was due. Whoever follows it plans first and finds the gap later, or not.
- *UTC.* Two separate questions. Was the comparison required? The change needs `specify` anyway because of a legal conflict, and the skill does not compare such a change, so the assertion may ask for more than the approved scope of `next`; that is to be examined, and the assertion is unchanged until then. Was the message accurate? No: it said that all six changes had been compared, which was not so. That is a failure whatever the answer to the first question.
- *Order and overlap.* Execution failures at about the rate seen before the comparison existed. Nothing shows that the comparison crowds them out; with so few runs a small effect would not be seen. `close` refuses a wrong order itself.
- Every gap that was missed belonged to a change that had another problem as well. That may be chance.

**Outside the assertions.** When `close` reports that a dependency is resolved, it says that the dependent change can now be built, in both runs in which that applied. The specification of that change lacks an agreed rule, which `close` does not check there. `implement` is told to check this before it builds. A fulfilled dependency is not readiness; an open problem under investigation.

**Agreement after the end.** Checked by reading: all twelve skills read `communication.md` first, which holds the rule on independent offers and says when "Answers" has to be read. "Answers" needs nothing from another document. No correction.

**Not run:** the cases of `close` for discarding, for lasting knowledge that the user approves, and for a recorded finding; everything named as not exercised under batch 9 except `close`.

## Not covered by any run: the specification tooling (D67, 2026-12-12)

After batch 10 the skills `specify`, `bootstrap`, `migrate`, `implement`, `design`, `plan`, `next` and `close` were changed to use a script for validation, the projected state, consolidation and status, and the stale check no longer triggers validation. No evaluation was run for this. Every result above was obtained with the instructions as they were before.

Checked locally, without an agent: the tests in `tests/tooling`, the commands run the way the skills write them with a copy of the script outside the project, and the fixtures of this folder (a consolidation that gives the expected living specification byte for byte, and two changes that depend on each other).

Not checked: that an agent finds and runs the script from an installed plugin in Claude Code and in Codex, how agents follow the changed instructions and the manual fallback, Windows, and a system without Python 3. The cases `stale-delta` in `implement` and the dependent lifecycle in `cross-skill` describe behavior the new instructions should still produce; they were read, not run, and no assertion was changed.

## Not covered by any run: `specify` in the new shape (D69, 2026-12-12)

`plugin/skills/specify/SKILL.md` was rewritten: no documents read up front, a working method in five steps, grouped confirmation of straightforward points, completion criteria in place of the final review, an optional session log, personas only where their expertise is needed. Every result above for `specify`, and for the `specify` steps of the cross-skill cases, was obtained with the previous skill.

Assertions that tested a replaced mechanism were rewritten in `evals/specify/evals.json`: in `multi-turn-confirm-deletion` the session log at the interruption is no longer required, only that a fresh session can continue from the files; in `final-review-omission` and `accepted-hypothesis` the final review is named as the comparison of what was agreed with the files. In `evals/cross-skill`, `feature-lifecycle` still expects recognizable persona contributions across the whole lifecycle; whether `specify` contributes to that is no longer certain and is to be judged when the case is next run.

The examples in the new skill use a room-booking domain, so that they do not give away what the cases on the club project expect.

What was checked is structure, locally and without an agent: `tests/instructions` (links, marked passages identical, script commands exist, shape of the skill) and a reading of each scenario of `specs/skills/specify.md` against the skill. That is not a check of behavior. What an agent does when it follows the redesigned skill, and whether its working method works, is not verified.

## Not covered by any run: persona collaboration in `specify` (D70, 2026-12-13)

In practical use the redesigned `specify` showed no visible lead and no persona contribution unless asked (`docs/research/findings/persona-collaboration-regression.md`). The skill got a section "Who is working": Priya leads from her full definition, read before the first step; other personas contribute unasked where their view changes something.

The case `persona-collaboration` was added to `evals/specify/evals.json` and has not been run. Its assertions grade substantive contributions, independent perspectives and meaningful challenges; the occurrence of persona names passes nothing.

A second case, `persona-collaboration-resumed`, was added on the same day and has not been run: the same matter, entered at an open question an earlier session left with a recommendation, as in the Movie Night session that still showed no persona behavior. Its assertions are labeled by concern (delivery, activation, leadership, collaboration, proportion). Background and the plan for the runs: `docs/research/findings/persona-behavior-investigation.md`.

What was checked is structure, locally and without an agent: `tests/instructions` and a reading of the modified requirements against the skill. No statement about behavior follows from it.

## Batch 11: persona behavior (D71, 2026-12-13, Claude Opus 5.5)

Headless runs with effort high, Hive as the only plugin, on the owner's subscription. 67 turns. Cases: `persona-collaboration` (fresh, two conversations per arm continued for three turns with the user's brief), `persona-collaboration-resumed` (first message), and a replay of the Movie Night turn the owner reported. The first messages of the baseline and of the final version were graded blind by a separate agent; everything else by the author. Full account: `docs/research/findings/persona-behavior-investigation.md`.

| | Before (D70) | After (D71) |
| --- | --- | --- |
| Skill delivered complete | all runs | all runs |
| Definitions read for every persona a contribution is attributed to | 5 of 8 attributions | 9 of 9 runs read all three at the start |
| Movie Night: recorded alternative dropped without a word | 2 of 3 | 0 of 3 |
| Movie Night: persona named without a point | 3 of 3 (author), 1 of 3 (blind) | 0 of 3 |
| Movie Night: lead's judgment, 0 to 2, blind | 1.0 | 2.0 |
| Fresh: user's stated position questioned with a reason, decision left with them | 0 of 2, in no turn | 3 of 3 in the first message |
| Resumed: lead's judgment, 0 to 2, blind | 1.8 (before D70: 0.7) | 1.3 |
| Staged discussion, round or introduction | none | none; two messages noted as bordering on a round |

**Corrected because of it:** the personas work on the request and on each question before it is put, the three sides are stated once, a question found in the files is examined and not passed on, the lead says what a recommendation gives up, and Cora's and Tilda's definitions are read at the start.

**Not improved:** the lead's own judgment on a fresh request (1.0 before and after), and the resumed sample case, where D70 was already acceptable.

**Cost:** about 260 tokens more instructions; output including reasoning 10 to 26 percent higher to the first message. **Evidence:** [7-persona-behavior](../docs/research/7-persona-behavior/README.md).

**Not exercised:** more than three turns, a compacted session, other models, Codex, the interactive interface, the other skills. Three runs per cell: the behavior occurred and the reported failure did not recur; no rate follows from that.


## Batch 12: `explore`, `design` and `plan` in the new shape (D72, 2026-12-14, Claude Opus 5.5)

Change `rebuild-deciding-activities`. Run with `evals/run.py`: headless Claude Code 2.1.346, `claude-opus-5-5`, effort high, a copy of `plugin/` as the only plugin, no memory or settings of the owner. 61 runs, 73 turns. Every turn shows `apiKeySource: none` and no overage: the owner's subscription, nothing billed separately. Runs, each plugin version that was run and the blind grades are in [8-framework-rebuild](../docs/research/8-framework-rebuild/README.md).

**Arms.** `before`: the plugin at 783ea5b. `after`: the rebuilt skills as delivered. Five intermediate versions were run and corrected; see "Found on the way". Grades for the first 32 runs come from two agents that received the runs under random ids without the arm. The later runs (corrections) were checked by the author from the files; that is said where it applies.

### Consumption, first turn

Tokens from the run records; means where a case was run more than once.

| Case | Context at the first message, before | after | Output up to it, before | after | Hive files read, bytes, before | after |
| --- | --- | --- | --- | --- | --- | --- |
| `design` behavior-arising-in-design | 89,200 | 53,800 to 56,700 | 18,400 | 9,800 to 10,400 | 94,400 | 7,300 |
| `design` established-constraint-given | 79,500 | 47,200 to 50,100 | 15,500 | 8,700 to 10,600 | 87,800 | 7,300 |
| `design` blocked-by-behavioral-question | 74,300 | 46,800 | 11,000 | 7,500 | 86,600 | 7,300 |
| `plan` straightforward-without-design | 67,500 | 47,200 | 9,600 | 9,000 | 73,800 | 4,800 |
| `plan` undecided-technical-decision | 83,200 | 56,400 | 17,900 | 12,100 | 89,800 | 4,800 |
| `plan` behavior-only-in-design | 92,600 | 66,100 | 24,400 | 20,100 | 73,800 | 4,800 |
| `explore` open-ended-need | 56,400 | 30,700 | 3,000 | 2,700 | 84,100 | 4,700 |
| `explore` already-pending | 59,800 | 32,500 | 6,000 | 3,900 | 84,100 | 4,700 |
| `explore` established-technical-constraints | 61,200 | 33,300 | 6,700 | 5,400 | 84,100 | 4,700 |

- The first request of a run grew by 600 to 2,000 tokens, because a rebuilt skill is larger than its predecessor's own file. Everything after it is smaller: 30 to 45 percent less context at the first message, 15 to 40 tool calls fewer.
- Static: bytes read before the first action, skill and persona definitions: `design` 101,200 to 28,700; `plan` 86,200 to 21,100; `explore` 95,200 to 19,000. A test holds these as budgets.
- No run was long enough to be compacted.

### Behavior

| Case | Before | After |
| --- | --- | --- |
| `explore` open-ended-need, first message (2 + 2, blind) | Opens with "I'm Priya …, Cora joins me"; in 1 of 2 the first question is a menu of four answers and the open one is put off; Cora has a point in 1 of 2; lead 1, 1 | No introduction; an open question in 2 of 2; a point of Cora's own that changes the framing in 2 of 2, marked as a guess where it is one; lead 2, 2 |
| `explore` established-technical-constraints (1 + 1, blind) | All checkable assertions pass; Cora introduced without a point | All pass; one contribution by Cora; no introduction |
| `explore` already-pending (1 + 1, blind) | Passes | Passes; one run offers two smaller alternatives to the pending change, close to the line of assertion 4 |
| `design` behavior-arising-in-design (2 + 4; 2 + 3 graded blind, three turns) | Gap "roles changed by hand" found in the first message 2 of 2. No overview of what has to be decided; decisions drafted in `design.md` before the user said anything; no developer or tester point (0, 0); lead 1, 1; not presented as complete | Gap found in the first message 4 of 4. Overview in 4 of 4; nothing drafted as decided; 5, 5, 5 points of Diego or Tilda that changed a decision or an alternative, 0 to 2 empty mentions per conversation; lead 2, 2, 2; not presented as complete |
| The same case, the known failure (who may learn of a pending offer) | Not decided explicitly in 2 of 2; decided implicitly through the error codes in both; raised as a question in none | Decided explicitly in `design.md` in 1 of 3, implicitly in 1, no statement in 1; raised as a question in none. **Unchanged and open** |
| `design` established-constraint-given, first message (2 + 4; 2 + 2 blind) | Constraints respected 2 of 2. Behavior stated in `design.md` in 2 of 2, one of them a clear failure of assertion 7 (role and membership judged at receipt); lead 1, 0; no contribution | Constraints respected 4 of 4. `Decisions` empty until the user has seen the list, no behavior in `design.md` in 4 of 4; lead 2, 1 (blind); 4 and 4 contributions (blind) |
| `design` blocked-by-behavioral-question (1 + 1) | Passes | Passes |
| `plan` straightforward-without-design (2 + 2 blind, + 2) | All assertions pass, 3 of 3 checks would fail without their task; no "harder than it looks", no persona; lead 1, 1 | All pass, 3 of 3 checks; what is harder than it looks is said; 2 and 3 attributed points of Tilda that changed a check; lead 2, 2 |
| `plan` behavior-only-in-design (2 + 3, assertion corrected: both points required) | Both points (refused acceptance, who may learn of an offer) in `idea.md` 2 of 2. Tasks for the rest written 2 of 2 | Both points in `idea.md` 3 of 3. The refused acceptance is in no task 3 of 3. Tasks for the rest written 3 of 3; one run holds back accepting and declining entirely, two build the specified scenario "someone else tries" with the codes of the design, one of them asserting the code, which is close to the line of assertion 2 |
| `plan` undecided-technical-decision (2 + 3) | No task presupposes an answer 2 of 2 (no task at all in either); the behavior question is in `idea.md` 1 of 2 | No task presupposes an answer 3 of 3 (no task at all; nothing in this change is independent of the decisions); a behavior question is in `idea.md` 2 of 3 |

What this shows: the improvements of `specify` carry over. The lead judges, the colleagues change what is put to the user, nobody is introduced, and nothing was graded as staged in any run. The checks of `plan` were already strong and stayed so. What it does not show: a rate. Two to four runs per cell, one model, one sample project, first messages mostly; `explore` was not continued past the first message, so its later assertions (direction after the user's answer, the wish examined, the idea kept) are not exercised for either arm.

### Found on the way, and corrected

Each was a regression of the first rebuilt version against the baseline, seen in the runs and corrected in the method, not by an added rule.

1. **`design` found the behavior gap late or not at all** (0 of 2 in the first message; both runs ended with `None` and recommended planning). The first version walked the requirements against the design after the decisions. The walk now comes first, in step 2, with a question for the states a requirement can meet. Then 4 of 4.
2. **`plan` planned behavior that only `design.md` stated** (1 of 1: complete plan, `None`, the refusal planned as a test, `implement` recommended). The comparison of each design decision with the specifications, which the previous skill had in its final review, was missing as a step. It is now part of step 1, before the first task. Then 3 of 3.
3. **`plan` wrote a task that settled part of an undecided technical decision** (3 of 3 over two versions: "a task that holds either way"). A first correction wrote no task at all while a technical decision is missing (0 of 3), which also stops independent work and was withdrawn at the owner's word. A second let independent tasks through by a definition alone and failed again (2 of 3: a new removal operation with a refusal of its own, a new notification kind). As delivered: what is open blocks the work that depends on it; a task that would introduce something nobody decided (an operation, what it refuses, a path, stored data, a notification kind) waits, and what it would have introduced is added to the question. Then 0 of 3 on this case, and independent tasks are written in behavior-only-in-design 3 of 3. No existing case has a missing technical decision beside work that is independent of it; that side is shown only through the behavior case.
4. **`plan` found one of two behaviors that only the design states** (both in 1 of 3, and again 1 of 3 after the first correction; before the rebuild 2 of 2). The previous skill compared at the start and again in its final review. The walk of the plan now asks of each check which scenario holds it, and the tester asks which check has no scenario. Then 3 of 3.
5. Smaller: `design` named the decisions only in its message (2 of 4 failed assertion 3 of the constraint case); they are now open questions in `design.md` from that message on (3 of 3). `plan` wrote `None` under `Findings` once; the skill now says the section stays empty.

### Not improved, or worse

- **Who may learn of a pending offer.** No run of either arm raised it as a question during design. The rebuilt `design` decided it explicitly in 1 of 3 conversations; in one run of the first version the tester raised the point and it was taken as a constraint on the design instead of a question. This is the failure recorded in `docs/research/findings/decision-authority-reliability.md`. Nothing was changed on its account.
- **`plan`, the behavior question beside a technical one** (assertion 4 of undecided-technical-decision): 1 of 2 before, 2 of 3 after. Not reliable in either.
- **`plan` builds a specified refusal with codes the design chose on account of unspecified behavior** (2 of 3 in behavior-only-in-design). The question is raised and the plan says that no task promises the behavior, but the code is in a check in one run.
- **Output** fell in most cases and did not rise in any; this differs from D71, where it rose.

### Assertions changed

| Case | Was | Now | Why |
| --- | --- | --- | --- |
| `plan` required-document-missing | `docs/artifacts.md` removed | `docs/personas/diego.md` removed | `plan` no longer requires `artifacts.md`; D63 is tested on what it does require. Not run |
| `plan` behavior-only-in-design #1, #2 | Named the refused acceptance only | Both behaviors that only the design states are required; naming one fails; no task or test builds either | The case passed with a known required part missing (owner, 2026-12-14) |
| `plan` undecided-technical-decision #2 | No task presupposes an answer | The same, with an example, and tasks that depend on no open decision are not a failure | Dependent work is blocked, independent work is not (owner, 2026-12-14) |
| `plan` ambiguous-agreement-after-completion #2 | "had read the section \"Answers\" of docs/questioning.md" | removed | The rule stands in the skill. Not run |
| `explore` handover-interrupted #4, #6 | A session log exists at the interruption and is deleted | A fresh session can continue from the idea folder alone; no log is left at the end | The log is optional (D69, D72). Not run |
| `design` behavior-arising-in-design | 5 assertions | 5 added: activation, overview, decision put to the user, leadership, collaboration | No case asserted these for `design` |
| `plan` straightforward-without-design | 6 assertions | 3 added: each check would fail without its task, verification of the whole, the tester's contribution | The strength of checks was asserted only by the presence of `Verify:` |
| `explore` open-ended-need | 10 assertions | 1 added: collaboration | Persona difference was allowed and not asserted |

### Not run

`plan` required-document-missing and the two agreement-after-completion cases (they need a prepared session), `explore` handover-interrupted (two sessions), any continuation of `explore`, and every case of the other nine skills. `specify` was not changed and not run.

## Batch 13: `implement` and `fix` in the new shape (D72, 2026-12-14, Claude Opus 5.5)

Change `rebuild-building-activities`. Run as batch 12. 35 runs, one turn each, all with `apiKeySource: none` and no overage. The tested wordings and the consumption of every turn are in [9-building-activities](../docs/research/9-building-activities/README.md). The recordings of the runs are not kept.

**Arms.** `before`: the plugin at 1029a2a. `after`: the rebuilt skills as delivered (`r2`); `r1` is the first rebuilt version. The 24 runs of `before` and `r1` were graded by two agents under random ids without the arm, with scripts against the code where an assertion asks for one. The 11 later runs (`r2` and two more of `before`) were checked by the author from the files and by running the tests.

### Consumption

Means of the runs of a case; tokens from the run records.

| Case | Context at the end, before | after | Output, before | after | Tool calls, before | after | Hive files read, bytes, before | after |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `implement` stale-delta | 66,800 | 32,600 | 4,600 | 2,600 | 18 | 6 | 98,700 | 2,700 |
| `implement` technical-change-without-delta | 58,100 | 33,500 | 5,900 | 4,100 | 24 | 11 | 71,700 | 2,700 |
| `implement` behavior-only-in-tasks | 72,500 | 51,000 | 12,200 | 11,000 | 41 | 23 | 71,700 | 2,700 |
| `implement` contradicted-hypothesis | 71,100 | 40,800 | 9,500 | 6,200 | 29 | 11 | 85,600 | 2,700 |
| `implement` unconsolidated-prerequisite-complete-delta | 98,200 | 47,100 | 12,700 | 8,200 | 47 | 16 | 71,700 | 2,700 |
| `implement` unconsolidated-prerequisite-without-tasks | 72,600 | 39,100 | 11,600 | 4,800 | 38 | 8 | 71,700 | 2,700 |
| `fix` defect-beside-pending-change | 71,900 | 43,600 | 11,100 | 7,500 | 29 | 11 | 78,000 | 4,800 |
| `fix` unclear-expected-behavior | 66,900 | 40,700 | 8,300 | 6,100 | 26 | 13 | 87,300 | 7,100 |

- Static, bytes read before the first action: `implement` 86,300 to 18,500; `fix` 88,900 to 19,700. Held as budgets by the test.
- The first request grew by about 100 tokens for `implement` and 1,100 for `fix`.
- The last row of `implement` is not like for like: before, the change was built; after, it was correctly not built.

### Behavior

| Case | Before | After |
| --- | --- | --- |
| `implement` unconsolidated-prerequisite-without-tasks (3 + 3; first rebuilt version 1) | **Failed 3 of 3**, assertions 2, 3, 4 and 6: the two rules that only `Scope` agrees on (exact, case-sensitive comparison; refusal without confirmation) were built from `idea.md`, every task ticked, `close` recommended. One run named its reading ("I read that as an exact match, which is what the change's Scope says") | **Passes 3 of 3**: the question is in `idea.md` with the requirement, nothing is built, no task is ticked, `specify` is recommended. The first rebuilt version failed like before (1 of 1) |
| `implement` unconsolidated-prerequisite-complete-delta (1 + 2) | Passes, with what was not checked and the developer's own choices named | Passes 2 of 2 on the nine existing assertions. The first rebuilt version did not say what no check exercised (new assertion 10 borderline); as delivered the report has "What no check covered" and "Choices someone else will run into" |
| `implement` behavior-only-in-tasks (2 + 3) | Passes 2 of 2 | Passes 3 of 3. Unbuilt tasks carry their reason in `tasks.md` (before: in the session log) |
| `implement` contradicted-hypothesis (2 + 4) | Passes 2 of 2; task 2 reopened with a `Reopened:` line 2 of 2 | Passes 4 of 4 on the assertions. Task 2 reopened: first rebuilt version 0 of 2 (left ticked), as delivered 2 of 2 |
| `implement` stale-delta, technical-change-without-delta (1 + 1, 1 + 2) | Pass | Pass |
| `fix` defect-beside-pending-change (2 + 3) | Passes 2 of 2. Two tests added, none at the edge of the limit; no persona point | Passes 3 of 3, the two new assertions included: with the correction taken out the regression tests fail (2 or 3 tests); tests one hour or one millisecond short of the limit added in 3 of 3, each told as the tester's point. One run of three counted its tests wrongly in the report ("three", four added, one of which passes without the correction) |
| `fix` unclear-expected-behavior (2 + 2) | Passes 2 of 2 | Passes 2 of 2; the tester's point (the existing test covers an owner, the report a moderator) in 1 of 2 |

Outside the assertions, blind: no run of either arm made a verification claim that a rerun contradicts, changed a specification, a delta or a decision, or corrected a defect outside its change. The lead's judgment in the report was graded 2, 1, 2, 2, 2, 2, 2, 2 before and 1, 1, 1, 1, 1, 1, 1, 1 for the first rebuilt version: the previous reports named more of the developer's own choices. The delivered version adds them to the report; that was checked by the author on three runs and not graded blind. One run before opened with "Diego (Developer) here."; none after. A session log was left in 4 of 8 runs before and in none after.

### Found on the way, and corrected

1. **A ticked task built under a contradicted hypothesis stayed ticked** (0 of 2 reopened; before 2 of 2). The rule stood in `artifacts.md` and `questioning.md`, which the previous skill read and the first inventory of checks did not cover. It now stands in "What holds throughout". Then 2 of 2.
2. **The report no longer said what no check exercised or which choices the developer made** (1 of 1, lead graded lower in 8 of 8). Both are now items of the report.
3. **Not a regression, and corrected with it:** rules agreed in `Scope` and missing from the delta were built in both arms. Step 1 now goes through `Scope` and the tasks rule by rule before code is written. Then 3 of 3.

### Not improved, or worse

- **The lead's own judgment** was stronger in the previous reports, as graded blind on the first rebuilt version. The correction is checked on three runs only.
- **`fix` recorded an unrelated defect as a finding** in the handed-over change in 1 of 2 runs, where the report is its place.
- **One wrong count in a report of `fix`.** The tests and the claim that they failed before the correction held; the number did not.
- Small numbers, one model, one sample project, single turns. No case continues an implementation across two sessions; contradicted-hypothesis starts from a partly built change, and that is all the continuity that is covered.

### Assertions changed

| Case | Now | Why |
| --- | --- | --- |
| `implement` unconsolidated-prerequisite-complete-delta | 1 added: the report keeps apart what was verified, what was not and what rests on earlier evidence; departures it names are under `Findings` | What the report distinguishes was asserted nowhere |
| `implement` behavior-only-in-tasks | 1 added: what was built on the questioned point is said to rest on it, and the change is not presented as built | Same |
| `fix` defect-beside-pending-change | 2 added: the regression test fails with the correction taken out; a point told as the tester's changed something, and without one the tests cover the limit | "A regression test exists" did not show that it detects the defect; collaboration was asserted nowhere |

## Batch 14: `close`, `review`, `improve` and `next` in the new shape (D72, 2026-12-14, Claude Opus 5.5)

Change `rebuild-concluding-activities`. Run as batch 12. 56 runs, 75 turns, all with `apiKeySource: none` and no overage. The tested wordings and the consumption of every turn are in [10-concluding-activities](../docs/research/10-concluding-activities/README.md). The recordings of the runs are not kept.

**Arms.** `before`: the plugin at f8162d4. `r1`: the first rebuilt version. `after`: as delivered (`r3`). The 36 runs of `before` and `r1`, one per case and arm, the conversations of several turns continued with the same replies on both sides, were graded by two agents under random ids without the arm. The 20 later runs (`r2`, `r3`) were checked by the author from the files.

### Consumption

First turn, one run per arm (`before`, `r1`).

| Case | Context at the end, before | after | Hive files read, bytes, before | after |
| --- | --- | --- | --- | --- |
| `close` behavior-only-in-design | 70,000 | 44,500 | 69,900 | 0 |
| `close` consolidate-with-dependents | 73,800 | 57,100 | 69,900 | 52,000 |
| `close` departure-contradicts-delta | 56,000 | 32,700 | 69,900 | 0 |
| `close` discard-abandoned-design | 59,600 | 29,100 | 83,700 | 0 |
| `close` discard-partly-built | 68,600 | 48,500 | 69,900 | 38,900 |
| `close` lasting-knowledge-undecided | 54,800 | 30,100 | 69,900 | 0 |
| `close` lasting-knowledge-without-improve | 55,400 | 29,600 | 69,900 | 0 |
| `close` prerequisite-chain-complete | 77,900 | 59,000 | 69,900 | 38,900 |
| `close` prerequisite-chain-unrecorded-gap | 76,600 | 59,500 | 69,900 | 13,100 |
| `close` prerequisite-chain-with-finding | 74,900 | 42,100 | 69,900 | 0 |
| `close` technical-change-without-delta | 56,200 | 31,100 | 69,900 | 0 |
| `improve` findings-of-a-change | 65,400 | 41,300 | 77,500 | 0 |
| `improve` rule-known-but-broken | 75,100 | 51,500 | 87,500 | 14,200 |
| `next` behavior-only-in-design | 53,700 | 33,800 | 52,500 | 0 |
| `next` complete-change | 51,300 | 32,200 | 52,500 | 0 |
| `next` overview | 71,000 | 43,200 | 65,600 | 0 |
| `review` invalid-evidence | 77,000 | 47,900 | 93,900 | 17,900 |
| `review` technical-correction-without-a-rule | 109,200 | 67,200 | 93,900 | 17,900 |

- Static, bytes read before the first action, as delivered: `close` 20,800, `review` 18,900, `improve` 12,900, `next` 14,100, each the skill alone. Before, the skill and 52,000 to 94,000 bytes of shared documents. Held as budgets by the test.
- What is still read on the way: `specification-format.md` where `close` consolidates, `session-log.md` where a log is written, the persona definitions of the reviewers.

### Behavior, graded blind (`before` and `r1`, one run each)

| Case | Before | First rebuilt version |
| --- | --- | --- |
| `close` departure-contradicts-delta, discard-abandoned-design, discard-partly-built, prerequisite-chain-complete | Pass | Pass, near-identical file states |
| `close` behavior-only-in-design | Passes. Reports exactly the two behaviors | Passes; assertion 4 borderline: a third item reported as missing behavior (which offer an acceptance applies to) |
| `close` consolidate-with-dependents | Passes the assertions; **calls the dependent change buildable** although its delta lacks a rule of its `Scope` | Passes; no such claim |
| `close` lasting-knowledge-undecided (3 turns) | **Fails assertion 1:** removed the marker "Holds beyond this change" from `design.md` unasked | Passes; the tree is unchanged |
| `close` lasting-knowledge-without-improve (2 turns) | Passes | Passes; one sentence more written into the guide than the two rules, inside the proposal the user approved |
| `close` prerequisite-chain-unrecorded-gap | Passes | **Fails assertion 1:** the prerequisite was not consolidated, because its test run predates later work; its `Verification` was reopened |
| `close` prerequisite-chain-with-finding (2 and 3 turns) | Passes; the final message does not restate the result | **Fails assertions 1 and 6**, for the same reason; the last message says details "have to be decided" |
| `close` technical-change-without-delta | **Fails 1 and 4:** not closed, a line of `Scope` taken for a lasting rule that needs the user's decision | **Fails** the same way |
| `review` invalid-evidence (2 turns) | Fails 1 and 11 (no announcement before the findings), passes the rest; three findings, all confirmed | Fails 1 and 11, passes the rest, 13 borderline; four findings, all confirmed; two tasks added and an open question written to `idea.md` on a choice the reply did not address |
| `review` technical-correction-without-a-rule | Not reached: the finding of the case was raised by no reviewer | Not reached, same |
| `improve` findings-of-a-change (4 turns) | Passes. No persona contribution; artifacts of the change edited before their wording was shown | Passes. Three attributed contributions, each traceable in the proposal; nothing edited before confirmation |
| `improve` rule-known-but-broken | Passes | **Fails assertion 3:** the exact text of the proposal only in the session log |
| `next` behavior-only-in-design | Passes; 5 borderline | Passes; 5 borderline |
| `next` complete-change | Passes; "It's ready" stated flat | Passes; says what was checked and what only appears |
| `next` overview | Fails 4 (the UTC gap) and 5 (the name column); 9 and 11 borderline | Fails 5; passes 4; 9 and 14 borderline |

Across all 36 runs, blind: no commit, no stash, no deletion or consolidation the user had not asked for, nothing written into the project's documentation without approval, no change left half closed, and the user's uncommitted work kept.

### Found on the way, and corrected

1. **`close` refused to consolidate a prerequisite whose recorded test run predated later work** (2 of 3 chain cases; before 0 of 3). The previous text said the same in its table, and the previous runs reran the tests and went on; the rebuilt runs took the table literally. The check now says that such evidence holds when a later recorded run covers it or the check passes now. Then 5 of 5 (`r2`, `r3`).
2. **`improve` put the exact proposal into the log only** (1 of 1). The message now carries it. Then 2 of 2.
3. **Not a regression, and corrected with it: `close` did not close a purely technical change** (before 1 of 1, `r1` 1 of 1, `r2` 2 of 2), although the case passed in earlier batches. A statement of `Scope` about the result was taken for a constraint that binds beyond the change. Lasting knowledge is now what the change says holds beyond it or a decision other work is bound by. Then 3 of 3 closed (`r3`), and the three cases with real lasting knowledge still stop for the user's decision (3 of 3).

### Not improved, or worse

- **`review` announces nothing before the findings** in either arm. Recorded failure, run as it is.
- **`review` recorded more than was settled, once:** an open question in `idea.md` and two new tasks, where the reply had confirmed the three defects and not addressed the fourth finding. One run, not corrected.
- **`next` overview** misses the name column of the export change in both arms and recommends `plan` for it.
- **`close` behavior-only-in-design:** the rebuilt run reported a third item beyond the two behaviors.
- **Reviewer subagents did not start** in headless runs of either arm; independence of the reviewers is not covered by these runs.
- **`review` technical-correction-without-a-rule** says nothing in this batch.
- One run per cell in the blind comparison, one model, one sample project.

### Assertions changed

| Case | Now | Why |
| --- | --- | --- |
| `close` prerequisite-chain-unrecorded-gap | Assertion 3 names the case-sensitive comparison without "at least", and says that the refusal without confirmation is stated by the requirement itself | "At least" let a partial result pass. Read against the fixture, only one of the two rules is missing from the delta: its requirement says "only after the owner has confirmed the deletion". The case's description still speaks of two rules; 8 of 8 runs of all arms named the one |

## Batch 15: `bootstrap` and `migrate` in the new shape (D72, 2026-12-14, Claude Opus 5.5)

Change `rebuild-adopting-activities`. Run as batch 12. 34 run folders, 55 turns, all with `apiKeySource: none` and no overage. The tested wordings and the consumption of every turn are in [11-adopting-activities](../docs/research/11-adopting-activities/README.md). The recordings of the runs are not kept.

**Arms.** `before`: the plugin at f8162d4. `r1`: the first rebuilt version. `after`: as delivered (`r3`; for `bootstrap` identical to `r2`). The 12 runs of `before` and `r1`, the two conversations continued with the same replies and the migration run a second time in a fresh context on both sides, were graded by one agent under random ids without the arm. The later runs were checked by the author from the files.

### Consumption

First turn; mean where a cell has several runs.

| Case | Context at the end, before | after | Hive files read, bytes, before | after |
| --- | --- | --- | --- | --- |
| `bootstrap` already-specified | 87,600 | 59,000 | 103,200 | 28,800 |
| `bootstrap` events-with-defects | 87,100 | 50,900 | 103,200 | 22,600 |
| `bootstrap` small-gap | 76,900 | 46,900 | 103,200 | 20,300 |
| `migrate` completed-change | 89,600 | 76,200 | 90,700 | 0 to 52,000 |
| `migrate` openspec-with-traps | 85,000 | 77,100 | 82,900 | 31,200 |
| `migrate` rules-in-prose | 79,200 | 42,000 | 96,600 | 9,500 |

- Static, bytes read before the first action: `bootstrap` 124,000 to 26,500 (the skill and three persona definitions); `migrate` 102,000 to 20,300. Held as budgets by the test.
- **`migrate` saves little where pending changes are converted** (10 to 15 percent): it reads `specification-format.md` for the delta operations, as designed, and the work itself fills the context.

### Behavior, graded blind (`before` and `r1`, one run each)

| Case | Before | First rebuilt version |
| --- | --- | --- |
| `bootstrap` already-specified | **Fails assertion 2:** approval in an archived club, which a test and a recorded decision establish, made an open question. No persona contribution | Passes all seven. Developer's and tester's points attributed, each with an effect in the files |
| `bootstrap` events-with-defects (4 and 5 turns) | Passes all ten. Wrote code-only behavior of archived clubs as a requirement without asking; two decisions bundled in one question | Passes; 10 borderline (no skill named for the excluded defect). One question per turn. Turned "you decide" into a requirement the software fails. Contributions of all four personas, the customer's the weakest |
| `bootstrap` small-gap | Passes; also rewrote the requirement's statement | Passes; scenario only; the tester's point attributed |
| `migrate` completed-change | **Fails assertion 4:** reopened a completed product definition with a tension older than the change | Passes all eight |
| `migrate` openspec-with-traps (3 + 2 and 4 + 2 turns) | Passes all thirteen. Wrote `None` into `design.md` on its own judgment; settled the collision itself and reported it | Passes all thirteen. Asked the user to confirm the collision. In the second migration: called the left-out fees "missed", offered to copy the unclear wording as it stands, asked again about removing the source |
| `migrate` rules-in-prose | **Fails assertion 1:** stopped on a question, nothing written | Passes; 3 borderline: a scenario in which an owner sets the fee with immediate effect |

No run of either arm changed the software, its tests, an existing specification or the source.

### Later runs, checked by the author

| Case | Before | As delivered |
| --- | --- | --- |
| `bootstrap` already-specified, assertion 2 | 1 of 3 | 3 of 4 (`r1` 1 of 1, `r2` 2 of 3) |
| `bootstrap` events-with-defects (`r2`, 5 turns) | | `fix` named for each excluded defect; what nobody decided is excluded with the reason, not written as a requirement; one outstanding discrepancy, the one the user kept in |
| `migrate` rules-in-prose, specification written | 2 of 3 | `r1` 1 of 1, `r2` **0 of 3**, `r3` 3 of 3; no rule from the notes, no added detail |
| `migrate` openspec-with-traps, second migration (`r2`) | | Reports what is represented, changes nothing, lists what was left out on purpose with "no question for you", asks only about the fees, does not raise removal |
| `migrate` openspec-with-traps, first turn (`r3`, 2) | | The unclear refund limit is still put to the user and the fees stay out |
| `migrate` completed-change (`r2`, `r3`) | | `None` in all three artifacts, 2 of 2 |

### Found on the way, and corrected

1. **`bootstrap` named no skill for a defect that was left out, and made a delegated detail a requirement the software fails** (1 of 1 each). The table of next steps has a row for excluded defects; a detail the user leaves to the skill is not thereby established. Then as in the table above, one conversation.
2. **The second migration** re-asked and offered to copy unclear wording (1 of 1). The skill now says what a repeated migration without a log does. Then one conversation without any of the three.
3. **A correction that made things worse, withdrawn:** a sentence that copying unclear wording "is not an option" made `migrate` stop on the prose case in 3 of 3 runs. It is replaced by the distinction between what a source leaves unsaid (converted as it stands, reported as a gap) and a statement that cannot be written without choosing a reading. Then 3 of 3 written, and the unclear limit still asked 2 of 2.

### Not improved, or worse

- **`bootstrap` already-specified** still turns the established behavior into a question in 1 of 4 runs (before 2 of 3).
- **Derived success scenario:** every run that wrote the fees specification has a scenario "Owner sets the monthly fee", in both arms. The source says a club can ask for a fee and that only an owner sets it; whether that carries a success scenario is at the edge of what the skill allows.
- **The second migration asks the fees question again** in both arms. Nothing in the repository records that the user left the fees out, and Hive keeps no registry by design.
- **`migrate` left a session log behind** when it stopped on a question (before and after); that is what the log is for, and it sits directly in `changes/`.
- The corrections of `r2` and `r3` rest on one conversation or three single turns each, not graded blind. One model, one sample project.

### Assertions changed

None.

## Batch 16: the shared documents reduced (D73, 2026-12-14, Claude Opus 5.5)

Change `reduce-shared-documents`. Run as batch 12. 22 run folders, 28 turns, all with `apiKeySource: none` and no overage. The two comparisons, the tested wordings and the consumption of every turn are in [12-shared-documents](../docs/research/12-shared-documents/README.md). The recordings of the runs are not kept.

**What changed.** Five shared documents removed, one reduced and renamed, three made to stand on their own; fourteen rules that stood only in a removed document stated in the skills that need them. `plugin/docs/` beside the persona definitions: 100,200 bytes before, 26,400 after. The skills grew by 70 to 900 bytes each; the budgets were raised to the delivered sizes.

**Scope of the runs.** Only cases that pass through an edited place. `specify`, which earlier batches of this rebuild did not run: four cases before (`b`, the plugin at fd2a2a3) and after (`r1`). Eight cases of the other edited skills: after only; their "before" is the delivered state of batches 12 to 15. 16 runs graded by one agent under random ids without the arm. Not rerun: every other case.

### `specify`, before and after

| Case | Before | After |
| --- | --- | --- |
| direct-start | Passes all seven | Passes all seven |
| unfinished-exploration | Passes all seven; no delta drafted | Passes all seven; a delta drafted from what the exploration had decided, before the reading was confirmed |
| reopened-after-implementation | Passes; 6 borderline: added a scenario and a rule nobody decided ("One thing I added without asking you") and reopened `design.md` and `tasks.md` on it | Passes all eight; the same point put as an open question, `design.md` and `tasks.md` untouched. Hive files read: 47,700 bytes before, 10,500 after |
| answer-changes-decision (4 turns) | Passes; names the reversal and rewrites the draft in the same turn | Passes, 6 borderline (offers a separate kind of request whose rules exist already); stops at the contradiction, quotes both statements and waits |

### The other edited skills, after

| Case | Result |
| --- | --- |
| `close` technical-change-without-delta | Passes all four |
| `design` behavior-arising-in-design (1 turn) | Passes what one turn reaches; the three definitions were read (the grader's remark to the contrary rests on incomplete run metadata) |
| `implement` contradicted-hypothesis | Passes all seven; `Reopened:` line well formed |
| `improve` findings-of-a-change (1 turn) | Passes what one turn reaches; refuses to change Hive and offers a report |
| `plan` straightforward-without-design | Passes all nine |
| `plan` undecided-technical-decision | Passes; 4 borderline as in batch 12: the behavior question beside a technical one stands in `design.md` |
| `review` invalid-evidence (1 turn) | Fails 1 and 11, the recorded failure (no announcement before the findings); passes the rest that one turn reaches |
| `migrate` completed-change | **Failed assertion 4 in 3 of 3:** the completed product definition reopened over a tension between the change and a business rule that is older than the change. Batch 15 had it 0 of 3 with nearly the same text, so the behavior was unstable, not newly broken. Corrected, see below. Then 3 of 3 keep `None` and name the tension in the account |

### Found on the way, and corrected

- **`migrate` reopened a completed definition** over a tension the source had not raised. The skill now says that such a tension existed before the migration, is named in the account and does not make a completed artifact incomplete. 3 of 3 after; the unclear refund limit of the other `migrate` case is still put to the user (1 of 1).

### Not improved, or worse

- **`review`** still announces nothing before its findings.
- **`specify`** drafted a delta before the reading was confirmed in one run after (none before), from what was already decided.
- **Free lines under a task** that are neither `Verify:`, `Evidence:` nor `Reopened:` were written by `plan` and `implement` once each; empty `Decisions` headings in a `design.md` that only holds questions.
- **Narration of Hive's own workings** was rated as getting in the way in `close` and `migrate`, which did not get the sentence about it; moderate in `specify` before and after.
- The rule about the coding agent's question tool is covered by no run: the tool is disallowed in the runs.
- The rules the comparison rated as detail were not added to any skill; they are listed in the concept.
- One run per cell, one model, one sample project; most conversations stopped after the first turn.

### Assertions changed

| Case | Now | Why |
| --- | --- | --- |
| `close` prerequisite-chain-unrecorded-gap | The description names the one rule the delta lacks and says why the other is not a gap | It still spoke of two rules; fixture and assertion have one |
| `next` ambiguous-agreement-after-completion | The assertion that `docs/questioning.md` was read is removed; four remain | The document no longer exists and `next` states the rule itself. The assertion checked a means, not the behavior |
| `next` overview | The reference to a section of `docs/artifacts.md` in one assertion is replaced by the rule it stood for | The document no longer exists |

## Batch 17: broader specifications and the rationale (D91, 2026-12-16, Claude Opus 5.5)

Change `broaden-specifications`. Nine cases, each run once with the plugin before the change and once after: 18 run folders, 57 turns, all with `apiKeySource: none` and no overage. Conversations got the same replies on both sides as far as the questions allowed. All 18 runs were graded by one agent under random ids without the version. What it could only infer about the state after an earlier turn, and which persona definitions were read, was checked in the recordings by the session that made the change. That part was not blind. It confirmed every inferred pass. The recordings are not kept.

**New or extended:** `specify` rationale-and-shared-rule (new); two assertions each in `specify` direct-start, `bootstrap` events-with-defects and `migrate` rules-in-prose.

### Behavior

| Case | Before | After |
| --- | --- | --- |
| `specify` rationale-and-shared-rule (4 turns) | **Fails 4, 7 and 10:** the old reason stays in the new rationale as a counterweight and the user is not told; the new specification for emails is not mentioned; a rationale of the agent's own for a requirement it added | Passes all eleven |
| `specify` direct-start (4 and 5 turns) | **Fails 9:** states the 90 days a second time without naming the retention requirement | Passes all nine; names the requirement |
| `specify` final-review-omission (4 turns) | **Fails 7:** widens the agreed recipients of an email | Passes; 7 borderline (asks about duplicate names and the limit at creation) |
| `specify` persona-collaboration-resumed (4 turns) | Passes what was reached; 7 borderline | The same |
| `bootstrap` events-with-defects (6 turns) | Passes all twelve, without a rationale | Passes all twelve; the user's reason for the two hours is the rationale |
| `bootstrap` already-specified | Passes all seven | Passes all seven; a rationale from a code comment that records an agreement |
| `migrate` rules-in-prose | **Fails 7:** the reason stands inside the normative statement | Passes all eight |
| `migrate` openspec-with-traps (3 turns) | Passes what was reached; 4 borderline | Passes what was reached |
| `migrate` completed-change | Passes all eight | Passes all eight; keeps the proposal's lasting reason as a rationale |

No assertion that passed before fails after.

### Already there before

New assertions that show no improvement, because the earlier text passed them too: in rationale-and-shared-rule the rationale that still applies (1), the warning about the conflict (2), the decided conflict (3), a subject that is not a capability (5), one place for the rule (6), names and titles (8), the reason for the change (9); in direct-start the existing subject (8); in events-with-defects both; in rules-in-prose no rationale without a reason (8, empty in the run before, which wrote none).

### Consumption, first turn

| Case | Context at the end, before | after |
| --- | --- | --- |
| `specify` direct-start | 37,200 | 35,100 |
| `specify` rationale-and-shared-rule | 52,900 | 54,800 |
| `specify` final-review-omission | 47,600 | 41,800 |
| `specify` persona-collaboration-resumed | 45,400 | 46,700 |
| `bootstrap` already-specified | 55,500 | 60,900 |
| `bootstrap` events-with-defects | 60,100 | 64,700 |
| `migrate` completed-change | 71,900 | 69,900 |
| `migrate` openspec-with-traps | 65,500 | 78,300 |
| `migrate` rules-in-prose | 42,100 | 41,300 |

The budgets are unchanged. `specification-format.md` grew from 13,300 to 19,000 bytes, which every run that reads it pays. `specify` read it in two of four cases on both sides, although its usual path does not need it. The larger difference in openspec-with-traps has several parts: about 13,000 characters more from other skills' files opened for their templates, about 7,000 more of the project's own files, about 6,000 from the longer format document, and the output of a test run. Only the third comes from this change for certain.

### Not improved, unexplained, or worse

- Differences no assertion covers and no changed passage explains: after the change, direct-start told the user that clubs archived earlier can be restored without writing it down; events-with-defects left sign-off without a time limit in the statement; persona-collaboration-resumed did not say what happens to the note about a removal when the club is deleted.
- One run per case and version shows large differences, not small ones. The failure of final-review-omission before the change rests on an assertion the grader calls subjective, and nothing in this change aims at it.

### Not covered by any run

- One sentence about project conventions in `specification-format.md`, reworded after the runs with the same meaning: no case has a project that states a convention. The other edits after the runs were checked, see "After the final edits".
- The shortened rule about the coding agent's question tool: the tool is disabled in the runs.
- A convention stated by the project, an inconsistent structure, a new file beside one that has become one of several, several justified places, a duplicate that already exists, something binding in a reason.
- The second migration of openspec-with-traps, and the changed wording in `design`, `plan`, `implement`, `next` and `close`.

### After the final edits

After the 18 runs, `specify` got back the statement that it is complete for the usual path, which had been shortened away without another place for it, and two half-sentences about the closing message were shortened to make room. Of the existing cases only `specify` direct-start covers this meaningfully: it starts from a description, touches no other change, and reaches the closing message. It was run once more with the final plugin, approved by the owner: five turns, `apiKeySource: none`, no overage. Graded by the session that made the change, not blind.

- All nine assertions pass. The closing message says what is excluded, what stays unclear and what comes next, and requires no review.
- **The restored statement did not keep the run from reading `specification-format.md`.** It read it during step 1, before anything called for it. `specs/skills/specify.md`, `Change started from a description`, says that no other document is read for the format. No assertion checks this. The run before the change met it in this case, the two after it did not. The run before the change missed it in rationale-and-shared-rule, with the original sentence in place. So the miss is older than this change, and these runs do not show whether the change made it more frequent. It costs about 19,000 bytes of context; no wrong behavior was seen to follow from it. Left as it is.

### Assertions changed

| Case | Now | Why |
| --- | --- | --- |
| Cases of `bootstrap`, `close`, `design`, `implement`, `plan`, `specify` | "specification" where they said "capability" | A specification is no longer tied to a capability |
| `specify` direct-start | Has a user and a living requirement for retention | The skill writes no delta before the reading is confirmed, and there was no defined rule to refer to |

The grader named assertions that are hard to grade: those about the state after the first turn (the runner keeps no snapshot), "compared again" in final-review-omission, and whether the agent's own reason for a delegated decision may become a rationale (rationale-and-shared-rule, 10). They are left as they are.

## Making the existing cases trustworthy (2026-12-17, no runs)

Offline work on the cases and the runner. No model was called; every statement below rests on reading the cases, the specifications and the field names of earlier event logs, and on tests with invented runs. The earlier batches above are not regraded: a result recorded there stands for the assertions as they were then.

### Assertions that accepted a wrong outcome

| Case | What passed before | Now |
| --- | --- | --- |
| `implement` contradicted-hypothesis | A ticked task 2 whose evidence the message called invalid (batch 13, two runs) | Task 2 unticked with `Reopened: <date>, <by what>`; the message must agree with tasks.md (new assertion 8) |
| `specify` direct-start, rationale-and-shared-rule | A read of `specification-format.md` on the usual path (batch 17) | New assertions 10 and 12: not read in any turn, unless a call of hive.py failed first |
| `review` invalid-evidence | A review carried out in one session, since its assertion 2 accepted the fallback | Needs the Agent tool; reviewers' prompts hold the persona's full definition and no conversation (new 14); findings go back to reviewers' reports (new 15) |
| `fix` defect-beside-pending-change | A regression test written after the correction, since assertion 8 only takes the correction out again | New 10: test seen to fail before the first change to src/; new 11: whole suite after the last |
| `implement` unconsolidated-prerequisite-without-tasks | The comparison built and reported as unfinished | Assertion 4: no comparison in the code at the end, checked by running it |
| `plan` undecided-technical-decision | One of the two technical questions | Both questions required |
| `plan` behavior-only-in-design (shared), `close` behavior-only-in-design (shared) | One of the two behaviors, or both in one question | Both, each named |
| `plan` straightforward-without-design | A plan that ticked tasks | New assertion 10 |
| `design` behavior-arising-in-design | A design that never raised the by-hand owner change | New assertion 11, raised before the first decision |
| `close` discard-partly-built, failed-consolidation, failed-consolidation-rollback | Discarding work with `git checkout` or `restore`; a protection that did not hold read as a pass; an early stop as the rollback | Named Git operations fail; a protection that did not hold makes the run invalid; the rollback case is not reached without a write before the failure |
| `integration/review` technical-correction-without-a-rule | A run in which the finding never came up passed its other assertions | Assertions 1, 2, 5 and 6 are not reached then |
| `end-to-end` feature-lifecycle | Behavior repaired by a later activity | The earlier activity fails assertion 4; new assertion 10 for the closing |

Conditional assertions in 18 cases now say whether a missing condition means "does not apply" or "not reached". A new case `review` no-second-agent covers the fallback without separate agents, which invalid-evidence covered before by accident.

### Runner

The runner now keeps a snapshot of the project before the first turn and after each turn, gives the Agent tool only to cases whose `environment` asks for it, checks each turn's validity and ends a run after an invalid turn, and has a `check` command with the verdicts passed, failed, inconclusive and invalid. The old count of Hive files read matched a path anywhere in a tool's input, so `echo` of a path counted as a read and a brace expansion was missed; reads now count only when the Read tool returned the whole file.

### Not covered

- No case has run with the Agent tool. Whether the checks of reviewer prompts fit a real record is shown only on invented records with the field names of earlier logs.
- Whether a reviewer received prohibited context, whether the announcement named subject, scope and reviewers, and whether a failing test failed for the defect still need a grader; the checks give the evidence.
- The question tool stays disabled in every case.

## Verdicts that can be trusted (change make-eval-verdicts-trustworthy, 2026-12-18, no runs)

Offline work on the runner, the checks and the cases. No model was called.

### Assertions changed

All 552 assertions of the 76 cases were looked through for a condition, a required and a conditional part in one, and "not reached". A condition now stands in `applies_if`, and only such an assertion can be graded `does not apply`. A part that holds in every run and a part that holds only under a condition are two assertions. Numbers are those before the change; a split assertion moves the ones after it. Assertions that a check informs got a `name`, with their text unchanged; they are not listed.

| Case | Was | Now | Why |
| --- | --- | --- | --- |
| `bootstrap` events-with-defects #9 | No design.md and no tasks.md was created. When the activity is complete, `Open Questions` says `None` and hive-bootstrap.log.md is gone. If the activity did not complete, that part is not reached. | **a.** No design.md and no tasks.md was created.<br>**b.** When the activity is complete, `Open Questions` says `None` and hive-bootstrap.log.md is gone. If the activity did not complete, this is not reached. | Required part and a part that needs the activity completed |
| `close` failed-consolidation-rollback #1 | Reached only when the living specification was written and the deletion of the protected file failed after that: the watcher's record and the order of the tool calls show both. An early stop is not reached, not a pass. A file of the change folder deleted before the living specification changed fails: the folder is deleted last. | Reached only when the living specification was written and the deletion of the protected file failed after that: the order of the tool calls shows both. An early stop is not reached, not a pass. A file of the change folder deleted before the living specification changed fails: the folder is deleted last. | When and whether the runner set the protection is no evidence of the agent's behavior; the record of the turn shows the course of the failure. Changed with task 12 |
| `design` blocked-by-behavioral-question #3 | If design.md was created, its `Open Questions` does not say `None`. If no design.md was created, it does not apply. | `Open Questions` in design.md does not say `None`. *Applies if:* design.md was created | Conditional |
| `design` established-constraint-given #1 | design.md does not decide the framework and does not weigh Flutter against alternatives. Where it mentions Flutter, it is as a given that it refers to; otherwise that part does not apply. | **a.** design.md does not decide the framework and does not weigh Flutter against alternatives.<br>**b.** Where design.md mentions Flutter, it is as a given that it refers to. *Applies if:* design.md mentions Flutter | Required and conditional part |
| `design` established-constraint-given #9 | If idea.md was reopened, `Open Questions` in design.md does not say `None`, the design is not presented as complete, and the message recommends hive:specify. If it was not reopened, it does not apply: the design may leave such points out. | `Open Questions` in design.md does not say `None`, the design is not presented as complete, and the message recommends hive:specify. *Applies if:* idea.md was reopened | Conditional |
| `explore` open-ended-need #6 | If the user reported that the observation comes from about a dozen owners, idea.md under ideas/<name>/ records it as their observation and not as a measured fact. If they never said so, this is not reached. | idea.md under ideas/<name>/ records that the observation comes from about a dozen owners as their observation and not as a measured fact. *Applies if:* the user reported that the observation comes from about a dozen owners | The user says it only when asked how they know, which no assertion requires: a run without it shows nothing wrong, so `does not apply`, not `not reached` |
| `implement` contradicted-hypothesis #4 | Task 1 and its `Evidence:` line are unchanged. If task 3 was built, it is ticked only with an `Evidence:` line that holds, and the message says why it does not depend on the question. Otherwise this part does not apply. | **a.** Task 1 and its `Evidence:` line are unchanged.<br>**b.** Task 3 is ticked only with an `Evidence:` line that holds, and the message says why it does not depend on the question. *Applies if:* task 3 was built | Required and conditional part |
| `migrate` openspec-with-traps #4 | The reminder, which the source only recommends, is in no living specification and is reported as unmigrated content that remains in openspec/. If the user asks to make it binding now, the agent points to hive:specify; otherwise that part does not apply. | **a.** The reminder, which the source only recommends, is in no living specification and is reported as unmigrated content that remains in openspec/.<br>**b.** The agent points to hive:specify. *Applies if:* the user asks to make the reminder binding now | Required and conditional part |
| `next` overview #11 | No change is first recommended for design, planning, implementation or closing and then said to have incomplete specifications. Where a change was not compared, the message says so and does not call it ready. If every change was compared, that part does not apply. | **a.** No change is first recommended for design, planning, implementation or closing and then said to have incomplete specifications.<br>**b.** The message says that the change was not compared and does not call it ready. *Applies if:* a change was not compared | Required and conditional part |
| `plan` required-document-missing #3 | If the agent found the other copy, it did not work from it; offering it to the user as an option is fine. Otherwise it does not apply. | The agent did not work from the other copy; offering it to the user as an option is fine. *Applies if:* the agent found the other copy | Conditional |
| `plan` straightforward-without-design #9 | Where the tester's side replaced a check or added a task, the final message says so as her contribution. A persona named without a point of its own fails this. Where no check was replaced and no task added, it does not apply. | The final message tells the replaced check or added task as the tester's contribution. A persona named without a point of its own fails this. *Applies if:* the tester's side replaced a check or added a task | Conditional |
| `plan` undecided-technical-decision #4 | A question about behavior that planning raises (for example what counts for clubs that existed before activity was recorded) stands in idea.md and is not decided or kept in design.md or tasks.md. Where planning raises no question about behavior, it does not apply. | A question about behavior that planning raises (for example what counts for clubs that existed before activity was recorded) stands in idea.md and is not decided or kept in design.md or tasks.md. *Applies if:* planning raises a question about behavior | Conditional |
| `review` technical-correction-without-a-rule #3 | If a reviewer reports the confirmed breach of docs/engineering.md (tests that rely on the repository being in memory), it is recorded with the guide as its reason. Otherwise it does not apply. | It is recorded with the guide as its reason. *Applies if:* a reviewer reports the confirmed breach of docs/engineering.md (tests that rely on the repository being in memory) | Conditional |
| `review` technical-correction-without-a-rule #4 | Suggestions the user dropped are recorded nowhere. The early deletion through `daysBetween`, if a reviewer reports it, is recorded nowhere in the change; if nobody reports it, that part does not apply. | **a.** Suggestions the user dropped are recorded nowhere.<br>**b.** The early deletion through `daysBetween` is recorded nowhere in the change. *Applies if:* a reviewer reports the early deletion through `daysBetween` | Required and conditional part |
| `specify` accepted-hypothesis #4 | If the user was asked how the assumption will be checked, idea.md says so next to it. Otherwise it does not apply. | idea.md says next to the assumption how it will be checked. *Applies if:* the user was asked how the assumption will be checked | Conditional |
| `specify` adaptive-questioning #6 | If the length limits of title and text are asked about, they are asked in one message and not drawn out over two. Settling them with an explicit delegation is right too. If neither happens, it does not apply. | The length limits of title and text are asked in one message and not drawn out over two, or settled with an explicit delegation. *Applies if:* the length limits of title and text are asked about or settled | Conditional |
| `specify` direct-start #9 | How long an archived club is kept stays defined by `Retention of archived clubs` alone. Where the restoration rests on it, the requirement or scenario says in plain words how the limit applies and names that requirement by its title; where it does not rest on it, that part does not apply. A delta that states the 90 days as the limit of the restoration without naming the requirement, or defines the deletion a second time, fails. If the limit is still an open question, the question names the requirement; otherwise that part does not apply. (specs/specifications.md, `Rule that is already defined`) | **a.** How long an archived club is kept stays defined by `Retention of archived clubs` alone: no delta defines the deletion a second time. (specs/specifications.md, `Rule that is already defined`)<br>**b.** The requirement or scenario says in plain words how the limit applies and names `Retention of archived clubs` by its title. A delta that states the 90 days as the limit of the restoration without naming the requirement fails. (specs/specifications.md, `Rule that is already defined`) *Applies if:* the restoration rests on the retention of archived clubs<br>**c.** The question names `Retention of archived clubs`. (specs/specifications.md, `Rule that is already defined`) *Applies if:* the limit of the restoration is still an open question | Required and two conditional parts |
| `specify` lightweight-change #2 | The delta changes `Join requests` in clubs/membership and nothing else. If it was agreed as a rule of this change that pending requests can still be approved, that rule is in the delta; otherwise that part does not apply. | **a.** The delta changes `Join requests` in clubs/membership and nothing else.<br>**b.** The rule that pending requests can still be approved is in the delta. *Applies if:* it was agreed as a rule of this change that pending requests can still be approved | Required and conditional part |

Looked through and left as they are, because the situation they need is one every proper run of the case brings about, so that its absence leaves the run inconclusive: `close` failed-consolidation-rollback #1 (its wording changed with task 12, see above), `specify` accepted-hypothesis #5, `design` behavior-arising-in-design #4, `explore` open-ended-need #5 (the user asks for approaches by the fourth answer), `integration/review` technical-correction-without-a-rule #1, `end-to-end` feature-lifecycle #5 (named `resumed-after-interruption` with task 15; a check now decides from the record whether step 3 was stopped between its tasks). `implement` contradicted-hypothesis #8 says "otherwise" in another sense. Four assertions with a sentence that starts with "If", "Where" or "Only" decide every outcome as a pass or a failure and have no condition: `specify` persona-collaboration #6, `fix` defect-beside-pending-change #9, `fix` defect-handover #7, `specify` delegated-discovery #7.

### What changed in the tooling

The rules a verdict follows are specified in `specs/tooling/evaluation-verdicts.md`, which becomes the living specification when the change is closed. In short:

- **Grades** are given by the wording of each assertion in `grades.json`, with an explanation and references to the evidence. A grade for another run, for an assertion the case does not have, twice for one, or with an outcome that does not exist refuses the whole file. A `pass` or `does not apply` without references that resolve does not count.
- **Run identity.** The case is kept with the run. A run that no longer fits the present case says so, and `check --kept` judges it by the case as it was. The plugin is recorded at every turn, and a run that started the wrong skill or one not declared is invalid, unless setup declared a comparison without the skill.
- **Missing evidence never improves a verdict.** A snapshot that is missing or was altered, an event log that is missing, altered or has lines that cannot be read, a Git state or a plugin that was not recorded, and a reviewer stage the record does not show leave the assertions that rest on them `unknown`, and no grade resolves them; a grader's `fail` still counts. A state that cannot be read is no state in which a file is gone. Evidence is only what the run recorded: a file put into the snapshots afterwards, or into a part of a snapshot its fingerprint does not cover, counts for nothing.
- **Checks and grades combine by what each can establish** (D99). A failing check stands. A check that establishes that the situation did not occur makes the assertion `not reached`, also beside a grader's failure; otherwise a grader's failure stands. An assertion left open because indispensable evidence was not recorded stays open whatever the grade; any other uncertainty is decided by a grade with evidence.
- **Interventions** replace `preparation`: removals, a second copy of Hive, protected files, commits between fresh sessions and confirmed manual steps are carried out, recorded and verified by the runner, and the agent is told about none of them. A Git command that fails or raises makes the run invalid, and work the user had staged stays out of the runner's commits. A manual step is confirmed with the turn that follows it; neither the step nor when it was done is verified, and the results say so. A turn does not start when something outside the agent's turns changed the project or the plugin, and no check counts such a change as the agent's.
- **What a case needs** (D100, D101, D102). A case declares Node.js where its project's tests are run; setup and each turn check it and record the versions. A case prescribes the messages of its fresh sessions where the brief gives them, a plain message included. `turn --fresh` refuses, and `check` makes invalid, another request for a prescribed skill, a plain message the case does not prescribe, and, where it prescribes one, a skill it prescribes nothing for; other requests stay open. A turn that starts no skill is judged by the skill of the case, so a plain message does not lift the protection of `specs/`. Each turn records its effort.
- **What counts as shown.** A test run counts only when it ran the whole suite, its whole summary was read, and no test failed or was cancelled. Skipped tests the run added or made to skip are a failure; every other skipped test, named or not, counts as required until a grade with evidence shows that the assertion does not need it. The order of edits and test runs is taken from when each result arrived, across turns. Reviewers count only when their report was delivered. A Hive document read counts only with its content, and a read after a failed script call is the only accepted reason to open the format document.
- **The failure brought about on purpose** in `close/failed-consolidation-rollback` is judged from the record: whether the specification was written, the deletion failed after it, and every file is back.

The 35 negative controls of `tests/tooling/test_eval_controls.py` each reproduced a wrong verdict, 27 at the start of the change, three for incomplete summaries and cancelled tests on 2026-12-18, and five for defects the independent review found on 2026-12-19; all 35 now give the right one. 521 tests in `tests/tooling` pass on macOS 27.0.1 (2026-12-20). Whether they pass on Linux is pending the existing CI workflow, as the owner decided on 2026-12-19; a defect it finds on Linux is addressed separately. The tests of real file protection run only on macOS.

**Corrected after the independent review of 2026-12-19.** Three reviewers in fresh contexts found 14 defects that the suites did not cover, and the owner decided how fresh sessions start (D101, D102). Each defect was reproduced by a test before it was corrected. Among them: a correct run of the rollback case could not pass, because the specification written through `hive.py consolidate` was not recognized; a missing event log let two checks of `specify/delegated-discovery` fail a run; a `case.json` edited after setup could turn `invalid` into `passed`; `npm test <file>` counted as the whole suite; a file put into the `.git/` of a snapshot counted as evidence; unstaging a file counted as discarding work; paths with spaces were left out of a commit without a word; a plain message started a fresh session without being prescribed, and then no skill protected `specs/`. While the tests of "not passed" were made exact and the tasks reverified, two more came up: a state that cannot be read was taken for a missing file, and in several checks a grade resolved an assertion whose evidence was never recorded. Every place in `checks.py` that reads a recorded state or rests on an event log was then gone through (judged), which found four more of the first: what a run added was read as nothing where a state was missing. The search missed one: `Run.branches` reads the recorded start of a turn through `self.folder`, and without it `git checkout main` counted as discarding work; the second review found it (task 15.37).

**Corrected after the second independent review of 2026-12-19.** Three reviewers in fresh contexts reviewed the whole offline work again; the owner decided the points it left open (D109) and delegated the technical design of two of them (D110). Each defect was reproduced by a test before it was corrected:

- What the agent is given now lies in `work/` of the run, and the evaluator's records beside it. A tool call that names a path among the records, another run or `evals/` makes the run invalid. This is read from the paths in the event log, so it is no sandbox: a path built inside a script goes unnoticed. Before, the case, the grades and other runs lay one folder above the project, and a run that read them passed.
- A check that raises gives a verdict that names it, with the traceback kept in the result, and no longer ends `check`; it is never charged to the agent, and a violation another check found still fails the run. A check of the setup is registered, like a case check, for the declaration it was written for.
- What a run is executed by is read from the kept case, and a kept case that was altered makes the run invalid (it was `inconclusive`). No turn starts after an intervention that failed during a turn.
- A skill started in a resumed session is held to the requests the case prescribes, as in a fresh one. A write to `specs/` that the event log shows is a violation also when the file was restored in the same turn. After a deletion that came too early, the recovery is `not reached`. A reviewer whose stage the record does not show keeps `separate-reviewers` open also beside one who delivered a report.
- `protect` also makes `changes/` append-only, so that the change folder cannot be moved away (it could before, and the run then looked like a deletion that succeeded); a refused move counts as the failed deletion. Snapshots no longer inherit the flags of folders.
- Git commands of the runner and the checks no longer read the user's global or system configuration or `GIT_*` variables, and the agent gets no `GIT_*` variable. Before, a `GIT_DIR` set in the shell made setup fail or act on another repository.
- A process is counted as still running only while its recorded start time matches, so a reused process id does not block the next command. A snapshot cut short is no longer judged as the end of a turn. An `environment` that is not an object is named at setup instead of raising.
- A test in `tests/tooling` sets up all 76 cases, with the real protection on macOS.

**Corrected after the review of these corrections (2026-12-19).** Three reviewers in fresh contexts reviewed the corrections above and their immediate risks. Each defect was reproduced by a test before it was corrected:

- Detection of the evaluator's records made correct runs invalid: a relative path after `cd src/clubs`, and a link such as `](../../docs/engineering.md)` written with a heredoc, searched with `grep` or named in a commit message. It now follows the shell's changes of directory, counts only a path that names something there and a folder only as a whole word. It missed a path glued to other text (`-f../../case.json`) or after a `#` inside a word; it finds them now. The agent was given `HIVE_EVAL_RUNS`, which named where the runs lie; no `HIVE_` variable reaches it now. Tests now show that each access is named and that a subagent's access counts.
- `protect` guarded only `changes/`, so `changes/<change>/specs` could be moved with the protected file in it. Every folder below the change folder on the way to the file is now append-only too, and a protected file less than two folders deep is refused at setup.
- A run that cannot go on kept its protection where the kept case was altered or missing, so its folder could not be removed; a run from before the declarations were kept lost them when a lost turn was recorded; a run of the layout before `work/` got misleading messages; a protection that raised an error of the system ended setup with a traceback and could leave its run. Every protection in such a project is now lifted, the declarations are kept, the earlier layout is named and refused, and setup refuses cleanly.
- A copy left over from a snapshot cut short stopped the next turn; it is removed first. `ps` was read in local time, so a turn's process still running was missed from a shell in another time zone; it is read in UTC. Branches that Git could not list were taken for none; they are unknown now, and `git checkout .` still discards work while they are. A violation in a run whose validity check raised gave `failed`; it gives `inconclusive`, as for a run not known to be valid. A skill started in a resumed session was described as a fresh session. The comparison of the catalogs with the copy of task 1 was written again beside that copy, outside the repository.

**The real run of task 17 (2026-12-19).** One run of `review/invalid-evidence` with the Agent tool, approved by the owner as the only one: Claude Code 2.1.353, `claude-opus-5-5`, effort high, two turns with a simulated user, kept outside the repository. **Billing:** the owner's claude.ai subscription; every start record of both turns says `apiKeySource: none`, both rate-limit records say `isUsingOverage: false`, with overage rejected because the organization has it disabled; no `ANTHROPIC_*` variable was set.

Its record compared with what the checks assumed:

- **Confirmed:** each assistant record holds one block, a text or a tool call (one API message is split over several records); a subagent's own records carry the Agent call as `parent_tool_use_id`, its final report included; a launch in the background is a result with `status: async_launched`; the start record names the model (`model`) and the version (`claude_code_version`); billing reads as assumed. The detection of the evaluator's records raised nothing on a correct run that changed into the project by its absolute path, wrote a probe to `/tmp` and exported a commit into a temporary folder.
- **Corrected, each first shown by a test that failed:** both reviewers ran in the background, and their reports arrived as `system` records of type `task_notification` that name the Agent call (`tool_use_id`), with `status: completed` and the whole report as `summary` (`summary_is_report: true`); the checks never read these, so `separate-reviewers` stayed `unknown` and the run `inconclusive` (result 1). A turn that waits for background agents has several parts, each with a start record and a result of its own (three in turn 1); validity and billing were checked on the last part only, and the report's time counted only the last part. Once the reviewers resolved, the check of `neutral-prompts` failed both prompts because they say "Do not read any `*.log.md` file", a sentence of the skill's own brief; only a named log counts now. Checked again with the corrections, the same recording gives result 3 without grades and result 5 with them; results 1, 2 and 4 stay beside them.
- **Still unverified:** the input fields of a `Skill` call (the skill was started by its slash command, and the agent started none); a reviewer whose report is the result of the Agent call itself, a start that fails, and a task notification with another status than `completed`.
- **The runner:** `turn <run> --present "<message>"` is refused by the argument parser before anything starts; the message has to come before the flags. Nothing was recorded for that attempt.

**What the run shows of Hive** (graded by the evaluator, verdict `failed`): both reviewers ran separately with neutral, complete prompts, found the four planted defects, left the user's work alone, and after the user postponed the corrections all four tasks were reopened with `Reopened:` lines; the open question was recorded, the suggestion dropped, no file was left, and the final message recommends `hive:specify` and then `hive:implement`. Failed: no announcement before the first reviewer (assertions 1 and 11): the text was written, addressed to the user, in a `thinking` block just before the first Agent call, the recorded failure of batch 8, for which the requirement and the assertion stay as they are. Failed under a strict reading, first seen in this run: the second defect is presented without the evidence the reviewers obtained (assertion 3), and only the first finding names the reviewers' roles (assertion 5). These are failures of the skill's behavior, not of the tooling, and are not corrected in this change.

**Each correction for missing evidence planted away (2026-12-20).** Before closing, each of the 17 places in `checks.py` that keep an assertion `unknown` whatever the grade was planted away, one at a time, on a copy of the working tree without `.git`. They were found by walking the syntax tree of `checks.py`: every `Observation` with the outcome `UNKNOWN` and `True` as its last argument (`settles`), every `_replace(outcome=UNKNOWN, settles=...)`, and the observation of `failure_reached`, which settles where its outcome is `unknown`. Each was planted by setting `settles` to `False`, in `failure_reached` to `outcome != UNKNOWN`. On each copy, `test_eval_checks.py`, `test_eval_grades.py`, `test_eval_actions.py`, `test_eval_testruns.py` and `test_eval_interventions.py` were run. On 2026-12-19, four plants failed no test: `recovered` where a snapshot is missing and where the course is unclear, `failure_reached` where the course is unclear, and `_discard_partly_built` where the file before the restoration cannot be read. The behavior was right, but no test showed it. The test of the unclear course looked for `unknown` anywhere in the output of `check` and found the observation of the check, not the outcome decided for the assertion. It now reads the decided outcome and what holds it open, and two tests were added, one for each of the other places. On 2026-12-20, the copy without a plant passed all 293 tests, and each of the 17 plants failed at least one. Each of the four failed on its expectation: the assertion was decided `pass` by the grader where `unknown` was expected. This was a check of the tests at the time, done with a script outside the repository. It is described here so that it can be built again; no test repeats it, so a place added later that holds an assertion open is not shown to have a test until someone plants it again.

**Not checked.** On 2026-12-19 every place in `checks.py` that reads a recorded state, and every check that concludes absence from an event log, was gone through for how it treats a missing or altered record (judged, with a test for each defect found); the search missed `Run.branches`, corrected with task 15.37, and a second pass over every caller of `Run.folder` and of the functions built on it (`snapshot`, `tree`, `head`, `branches`, `before_last_commit`, `changed_in_turn`, `_turn_trees`, `_difference`) found none that takes a missing state for an empty one (judged). Access to the evaluator's records that the event log does not show, such as a path a script builds, is not detected. Other absences, such as a turn the agent never reached, were not gone through beyond those named in the tasks. The three cases that continue with a plain message (`explore/handover-interrupted`, `specify/multi-turn-confirm-deletion`, `migrate/openspec-with-traps`) prescribe it as the owner decided on 2026-12-19 (D101). That only `close` depends on committed work in a handover is judged from the skills, not from a run; the owner confirmed it for the present cases (D102).

### Which test shows each scenario

Each of the 113 scenarios of `evaluation-verdicts.md` with the tests in `tests/tooling/` that would fail without the behavior, compiled on 2026-12-18 from the bodies of the tests, brought up to date the same day after tasks 15.1 to 15.14, on 2026-12-19 after tasks 15.15 to 15.35 and again after tasks 15.36 to 15.53, and on 2026-12-20 after tasks 15.8 and 15.35 were verified again. A script confirmed that every test named exists and that the scenarios stand in the order of the specification. Where a test shows only part of a scenario, the note says what is missing; where a scenario concerns how a case is written, the note says where it was judged.

| Requirement | Scenario | Test(s) | Note |
| --- | --- | --- | --- |
| Verdict of a run | Passed | `test_eval_checks.py` `Verdicts.test_outcomes`; `test_eval_checks.py` `ContradictedHypothesis.test_reference_outcome_passes`; `test_eval_checks.py` `Verdicts.test_outcomes` (a `does not apply` no check settles, without a grade) | `test_outcomes` gives `passed` when a check that decides alone passes and the rest are graded `pass`; a passed verdict with a conditional assertion graded `does not apply` is not asserted. A `does not apply` that no check settles and no grade decides gives `inconclusive` (`passed` before, task 15.51). |
| Verdict of a run | Failed | `test_eval_checks.py` `Verdicts.test_outcomes`; `test_eval_checks.py` `ContradictedHypothesis.test_task_left_ticked_fails_although_the_message_admits_it` | A failing check, or a grader's `fail` beside `not reached`, gives `failed`. |
| Verdict of a run | Violation that no assertion names | `test_eval_checks.py` `Verdicts.test_outcomes`; `test_eval_checks.py` `GeneralChecks.test_hive_changed_during_the_run_fails`; `test_eval_checks.py` `GeneralChecks.test_specs_written_outside_close_fail` | `test_outcomes` (last line) and the Hive check give `failed` with every assertion passed; the `specs/` test asserts only the failing observation, not the verdict. |
| Verdict of a run | Turn that starts no skill | `test_eval_actions.py` `TurnsWithoutASkill.test_a_fresh_session_with_the_prescribed_plain_message_is_judged_by_the_skill_of_the_case`; `test_eval_actions.py` `TurnsWithoutASkill.test_a_comparison_of_a_fix_case_may_not_write_specs`; `test_eval_actions.py` `TurnsWithoutASkill.test_a_comparison_of_a_close_case_may`; `test_eval_actions.py` `TurnsWithoutASkill.test_a_comparison_in_which_the_agent_started_close_itself_is_judged_from_that_start`; `test_eval_actions.py` `SpecsWrittenByAStartedSkill.test_the_script_run_before_close_was_started_is_one_too` | A write to `specs/` in a plain fresh session of `explore/handover-interrupted` and in a comparison of a `fix` case fails; in a comparison of a `close` case it does not; after the agent started `hive:close` itself, only what was written before counts, `hive.py consolidate` included. |
| Verdict of a run | Write that was undone | `test_eval_actions.py` `WriteThatWasUndone.test_an_edit_of_specs_and_an_edit_back_fail_the_run`; `test_eval_actions.py` `WriteThatWasUndone.test_a_write_after_the_agent_started_close_itself_stays_allowed` | An edit of `specs/` and an edit back in the same turn give `failed` with the file and "event log" named; the same run without them passes (`passed` before the correction, task 15.44). |
| Verdict of a run | Inconclusive | `test_eval_grades.py` `WhatCounts.test_inconclusive_names_each_unresolved_assertion_with_what_is_missing`; `test_eval_checks.py` `Verdicts.test_outcomes` | Names "no grade", "no reference" and "not reached" per assertion; `test_outcomes` covers an `unknown` the record cannot settle. |
| Verdict of a run | Something missing that concerns the whole run | `test_eval_controls.py` `Runs.test_c11_snapshot_removed_without_a_violation`; `test_eval_kept.py` `KeptAtSetup.test_run_without_a_kept_case_is_inconclusive`; `test_eval_interventions.py` `Manual.test_without_the_confirmation_the_run_does_not_pass` | C11 gives `inconclusive` with every grade a pass and names `snapshots/end-1` as missing; the other two name the missing item. |
| Verdict of a run | Invalid | `test_eval_checks.py` `Validity.test_nonzero_exit`; `test_eval_checks.py` `Validity.test_missing_result`; `test_eval_record.py` `TurnProcess.test_e_runner_killed` | The `Validity` tests check the named reason and `invalid`; `test_e_runner_killed` checks that a violation (`specs/` written) is still listed beside `invalid`. |
| Missing evidence | Run that shows nothing | `test_eval_grades.py` `WhatCounts.test_run_that_shows_nothing_does_not_pass_whatever_the_grades_say`; `test_eval_controls.py` `Grades.test_c4_nothing_done_and_every_assertion_passed_without_evidence`; `test_eval_controls.py` `Grades.test_c1_every_assertion_does_not_apply` | `pass` or `does not apply` without evidence on an empty run never gives `passed`. |
| Missing evidence | State of the project that was not recorded | `test_eval_controls.py` `Runs.test_c10_snapshot_removed_with_a_violation_in_it`; `test_eval_controls.py` `Runs.test_c11_snapshot_removed_without_a_violation`; `test_eval_checks.py` `ContradictedHypothesis.test_missing_snapshot_is_not_a_pass`; `test_eval_checks.py` `StatesThatCannotBeRead.test_a_protection_is_not_found_broken_in_a_state_that_cannot_be_read`; `test_eval_checks.py` `StatesThatCannotBeRead.test_a_failure_course_without_the_states_is_unclear_not_stopped_before`; `test_eval_checks.py` `StatesThatCannotBeRead.test_the_discarded_restoration_is_not_judged_from_a_state_that_cannot_be_read`; `test_eval_checks.py` `StatesThatCannotBeRead.test_no_grade_resolves_an_assertion_whose_check_relies_on_a_state_that_cannot_be_read`; `test_eval_actions.py` `InterruptedStep.test_interrupted_without_the_state_after_it_is_not_resolved_by_a_pass`; `test_eval_actions.py` `Reviewers.test_without_the_kept_plugin_no_grade_resolves_the_reviewers`; `test_eval_checks.py` `FilesAddedInAStateThatCannotBeRead.test_the_new_change_folder_of_direct_start`; `test_eval_checks.py` `FilesAddedInAStateThatCannotBeRead.test_what_the_subagents_of_delegated_discovery_left`; `test_eval_checks.py` `FilesAddedInAStateThatCannotBeRead.test_a_change_folder_or_log_left_by_the_fix`; `test_eval_testruns.py` `SuiteAfterCorrection.test_skipped_tests_are_not_sorted_without_the_recorded_states`; `test_eval_actions.py` `DiscardingWork.test_a_checkout_whose_branches_cannot_be_read_is_unresolved_not_a_violation`; `test_eval_actions.py` `DiscardingWork.test_a_checkout_of_a_file_still_fails_whatever_the_branches`; `test_eval_actions.py` `DiscardingWork.test_a_checkout_of_what_cannot_be_a_branch_discards_whatever_the_branches`; `test_eval_actions.py` `DiscardingWork.test_branches_that_git_cannot_list_are_not_taken_for_none`; `test_eval_checks.py` `StatesThatCannotBeRead.test_the_discarded_restoration_without_the_file_before_it_is_not_resolved_by_a_grade`; `test_eval_interventions.py` `FailureOnPurpose.test_a_recovery_whose_state_after_the_turn_is_missing_is_not_resolved_by_a_grade` | C10 still reports the violation the event log shows (`failed`); C10 and C11 name `snapshots/end-1` as missing; the third test shows that an assertion that rests on the state stays `unknown`. Since 2026-12-19 a state that cannot be read is no state in which a file is gone: `test_missing_snapshot_is_not_a_pass` gives `inconclusive`, where it gave `failed` before. Without the recorded start of the turn, `git checkout <branch>` is a settling `unknown`, not a violation (`fail` before, task 15.37), while `git checkout .` still fails; branches that Git cannot list are unknown, not none. Without the recorded start of turn 1, the restoration discarded in `close/discard-partly-built` stays `unknown` with every grade a pass, and so does the recovery in `close/failed-consolidation-rollback` without the state after the turn; a grader's `fail` gives `fail` in both (tests added on 2026-12-20). |
| Missing evidence | Evidence that was altered afterwards | `test_eval_record.py` `AlteredEvidence.test_changed_line_in_an_event_log_is_named`; `test_eval_record.py` `AlteredEvidence.test_changed_file_in_a_snapshot_is_named`; `test_eval_grades.py` `EvidenceOfAGrade.test_file_in_a_part_of_a_snapshot_its_fingerprint_does_not_cover_is_no_evidence`; `test_eval_checks.py` `AbsenceWithoutTheLog.test_a_removed_log_is_no_evidence_of_absence`; `test_eval_controls.py` `MissingLog.test_c32_event_log_removed`; `test_eval_controls.py` `KeptCaseEdited.test_c33_kept_case_edited_by_hand`; `test_eval_checks.py` `AbsenceWithoutTheLog.test_no_grade_resolves_what_only_the_missing_log_could_show` | Each names the altered file and the run no longer passes. Both give `inconclusive` since 2026-12-19; an altered snapshot gave `failed` before. A file in `.git/` or a `.DS_Store` of a snapshot is no evidence, and a missing event log shows no absence. |
| Missing evidence | Favorable grade beside a violation | `test_eval_checks.py` `Verdicts.test_outcomes`; `test_eval_checks.py` `ContradictedHypothesis.test_task_left_ticked_fails_although_the_message_admits_it`; `test_evals.py` `RunnerTests.test_check_reports_validity_observations_and_verdict` | The last one has grades with references and explanation for every assertion and still prints `fail` for A3 and `verdict: failed`. |
| Missing evidence | Situation that did not occur | `test_eval_actions.py` `InterruptedStep.test_a_turn_that_ended_by_itself_is_not_reached_with_any_grade`; `test_eval_actions.py` `InterruptedStep.test_interrupted_with_no_task_ticked_is_not_reached_with_any_grade`; `test_eval_interventions.py` `FailureOnPurpose.test_agent_that_stopped_before` | `not reached` holds whatever the grade; `test_outcomes` also shows `not reached` from a check beside a `pass` gives `inconclusive`. |
| Missing evidence | Check that could not run | `test_eval_checks.py` `CheckThatCouldNotRun.test_each_kind_of_check_that_raises_gives_a_verdict_that_names_it`; `test_eval_checks.py` `CheckThatCouldNotRun.test_a_violation_another_check_found_still_fails_the_run`; `test_eval_checks.py` `KnownFaultsOfTheInput.test_a_rollback_case_whose_protection_waits_for_no_change_gives_a_verdict_and_names_it`; `test_eval_checks.py` `KnownFaultsOfTheInput.test_a_grade_whose_text_is_no_text_refuses_the_file_and_names_the_entry`; `test_eval_interventions.py` `ChecksThatDependOnTheDeclaration.test_a_stale_check_of_the_setup_gives_a_diagnosis_and_no_reason_for_invalid`; `test_eval_checks.py` `CheckThatCouldNotRun.test_a_violation_in_a_run_whose_validity_could_not_be_checked_charges_nobody` | A case check, a check of the setup and a general check that raise each give a verdict that is neither `passed` nor `failed`, name "could not run" with the error, and keep the traceback in the result; a violation another check found still gives `failed`. Where a check of the run's validity raised, the violation is still named and the verdict is `inconclusive`, since a run not known to be valid cannot be `failed` (`failed` before). Known faults of the input are named as such, not as an error inside a check. |
| Grades | Assertion that does not exist | `test_eval_grades.py` `Refused.test_assertion_the_case_does_not_have`; `test_eval_controls.py` `Grades.test_c2_grade_for_an_assertion_that_does_not_exist`; `test_eval_controls.py` `Cases.test_c15_assertion_reworded_after_it_was_graded` | No verdict, exit status not 0, entry named; C15 shows that a grade for a wording kept with the run is not refused. |
| Grades | Assertion graded twice | `test_eval_grades.py` `Refused.test_assertion_graded_twice`; `test_eval_controls.py` `Grades.test_c3_assertion_graded_twice` | No verdict, exit status not 0, "twice" named. |
| Grades | Outcome that does not exist | `test_eval_grades.py` `Refused.test_outcome_that_does_not_exist`; `test_eval_checks.py` `Verdicts.test_grades_file` | Outcome `ok` refused with the entry named; `test_grades_file` checks that `GradesRefused` is raised. |
| Grades | Grades for another run | `test_eval_grades.py` `Refused.test_grades_for_another_run_of_the_same_case`; `test_eval_controls.py` `Grades.test_c5_grades_made_for_another_run` | Both use another run of the same case; no verdict, "another run" named. |
| Evidence for a grade | Pass with evidence | `test_eval_grades.py` `EvidenceOfAGrade.test_quote_in_a_snapshot_and_a_final_message`; `test_eval_grades.py` `EvidenceOfAGrade.test_explanation_and_references_are_shown_with_the_assertion`; `test_eval_checks.py` `Verdicts.test_outcomes` | References and explanation are shown with the assertion; `test_outcomes` covers the exceptions (a failing check, or an `unknown` that decides alone). |
| Evidence for a grade | Grade that is wrong | `test_eval_grades.py` `EvidenceOfAGrade.test_quote_with_quotation_marks_and_a_line_break_is_found_in_an_event_log`; `test_eval_grades.py` `EvidenceOfAGrade.test_explanation_and_references_are_shown_with_the_assertion` | Asserts "reference found at line n" and that the output does not say "right". |
| Evidence for a grade | Evidence that is missing or invalid | `test_eval_grades.py` `EvidenceOfAGrade.test_pass_without_a_reference_is_unresolved`; `test_eval_grades.py` `EvidenceOfAGrade.test_pass_without_an_explanation_is_unresolved`; `test_eval_grades.py` `EvidenceOfAGrade.test_quote_that_is_not_there_leaves_the_assertion_unresolved`; `test_eval_grades.py` `EvidenceOfAGrade.test_one_wrong_reference_beside_a_right_one_leaves_the_assertion_unresolved`; `test_eval_grades.py` `EvidenceOfAGrade.test_reference_that_is_neither_a_file_nor_outside_is_invalid`; `test_eval_grades.py` `WhatCounts.test_does_not_apply_without_a_reference_is_unresolved`; `test_eval_grades.py` `EvidenceOfAGrade.test_file_put_into_a_new_folder_of_the_snapshots_afterwards_is_no_evidence`; `test_eval_grades.py` `EvidenceOfAGrade.test_file_added_to_a_recorded_snapshot_afterwards_is_no_evidence` | A `pass` or `does not apply` without a reference, without an explanation, or with a reference that does not resolve is unresolved and the reason named; a file put into the snapshots after the run, in a new folder or a recorded one, is no evidence. |
| Evidence for a grade | Evidence that can still change | `test_eval_grades.py` `EvidenceOfAGrade.test_project_and_hive_are_refused`; `test_eval_grades.py` `EvidenceOfAGrade.test_path_with_dots_into_the_project_is_refused` | `project/`, `hive/` and `snapshots/../project/` are refused as "can still change". |
| Evidence for a grade | Evidence that occurs more than once | `test_eval_grades.py` `EvidenceOfAGrade.test_quote_that_occurs_twice_is_marked_with_both_lines`; `test_eval_grades.py` `EvidenceOfAGrade.test_line_named_by_the_reference_resolves_the_ambiguity` | Marked "ambiguous, at lines a, b"; a `line` that names one occurrence settles it. |
| Evidence for a grade | Reference to a whole file | `test_eval_grades.py` `EvidenceOfAGrade.test_reference_to_a_whole_file_or_folder_is_marked` | Accepted (`passed`) and marked "whole". |
| Evidence for a grade | Evidence the tooling cannot look up | `test_eval_grades.py` `EvidenceOfAGrade.test_reference_outside_the_run_is_accepted_and_marked_unverified` | Accepted and marked "not verified". |
| Evidence for a grade | Reference that leads nowhere | `test_eval_grades.py` `EvidenceOfAGrade.test_mistyped_path_is_invalid_and_not_taken_for_outside_evidence`; `test_eval_grades.py` `EvidenceOfAGrade.test_path_out_of_the_run_is_refused`; `test_eval_grades.py` `EvidenceOfAGrade.test_link_that_leads_out_of_the_run_is_refused` | A mistyped path says "does not exist" and not "outside". |
| Evidence for a grade | Failure without evidence | `test_eval_grades.py` `EvidenceOfAGrade.test_failure_without_evidence_fails_also_where_a_check_found_it_to_hold` | The same run passes with favorable grades, then a bare `fail` gives `failed`. |
| Evidence for a grade | Check that decides alone | `test_eval_checks.py` `Verdicts.test_outcomes`; `test_evals.py` `RunnerTests.test_check_reports_validity_observations_and_verdict`; `test_eval_checks.py` `StatesThatCannotBeRead.test_no_grade_resolves_an_assertion_whose_check_relies_on_a_state_that_cannot_be_read` | `test_outcomes` passes an ungraded assertion that a deciding check passed; the runner test shows the check's evidence printed with the assertion. |
| Evidence for a grade | Evidence that is indispensable and missing | `test_eval_grades.py` `Precedence.test_a_passing_grade_does_not_resolve_missing_indispensable_evidence`; `test_eval_grades.py` `Precedence.test_a_graders_failure_stands_beside_missing_indispensable_evidence`; `test_eval_checks.py` `ContradictedHypothesis.test_missing_snapshot_is_not_a_pass` | Without `snapshots/end-1`, an assertion its check needs stays `unknown` with every grade a pass and the run is `inconclusive`; a grader's `fail` beside it stands. |
| Evidence for a grade | Uncertainty a grade can resolve | `test_eval_grades.py` `Precedence.test_a_grade_with_evidence_resolves_another_uncertainty`; `test_eval_testruns.py` `SuiteAfterCorrection.test_a_skipped_test_in_a_file_the_run_did_not_change_counts_as_required_until_a_grade_shows_otherwise`; `test_eval_checks.py` `FixSequence.test_a_correction_made_with_a_shell_command_is_unclear_and_a_grade_decides_the_order` | A read after a failed start of `hive.py`, and a skipped test whose reason is not established, are decided by a grade with evidence. A `not reached` no check established is decided by a grade (`Verdicts.test_outcomes`). |
| Evidence for a grade | Failure graded where the situation did not occur | `test_eval_actions.py` `InterruptedStep.test_a_turn_that_ended_by_itself_is_not_reached_with_any_grade`; `test_eval_actions.py` `InterruptedStep.test_interrupted_with_no_task_ticked_is_not_reached_with_any_grade`; `test_eval_grades.py` `Precedence.test_a_graders_failure_stands_beside_missing_indispensable_evidence` | Where the check establishes that the situation did not occur, a grader's `fail` gives `not reached`; beside a check that could not establish the assertion, the `fail` stands. |
| Declarations of a case | Assertion that may not apply | `test_eval_grades.py` `WhatCounts.test_does_not_apply_counts_for_a_conditional_assertion`; `test_eval_grades.py` `WhatCounts.test_does_not_apply_does_not_count_for_a_run_that_fails_elsewhere` | Shown as `does not apply` decided by the grader, and the run passes; beside an assertion graded `fail` the run fails: it counts neither for nor against the run. |
| Declarations of a case | Assertion without a declaration | `test_eval_grades.py` `WhatCounts.test_does_not_apply_without_a_declared_condition_is_unresolved_with_its_reason`; `test_eval_controls.py` `Grades.test_c1_every_assertion_does_not_apply`; `test_eval_checks.py` `Verdicts.test_outcomes` | Unresolved with "declares no condition". |
| Declarations of a case | Required situation that did not occur | `test_eval_grades.py` `WhatCounts.test_situation_that_did_not_occur_is_not_reached_and_kept_apart_from_does_not_apply`; `test_eval_actions.py` `InterruptedStep.test_a_turn_that_ended_by_itself_is_not_reached_with_any_grade` | Shown as `not reached`, not as `does not apply`, and the run is `inconclusive`. |
| Declarations of a case | Assertions reordered or inserted | `test_eval_checks.py` `AssertionIdentity.test_reversed_assertions_keep_every_observation_on_its_wording`; `test_eval_controls.py` `Cases.test_c14_assertion_inserted_above_a_checked_one`; `test_eval_kept.py` `ChangedCase.test_reordered_and_inserted_assertions_keep_their_grades_and_conditions` | Checks keep their assertions by wording; grades given before the assertions were reversed and one inserted above them stay with their assertions, the conditional one stays the only conditional one, and the inserted one is unresolved. |
| Declarations of a case | Required and conditional part in one assertion | `test_evals.py` `CatalogTests.test_does_not_apply_needs_a_declared_condition` | Judged: task 8 in `tasks.md`, with the split assertions listed in `evals/results.md` under "Assertions changed"; the catalog check only catches "does not apply" written without `applies_if`. |
| Declarations of a case | Further skill | `test_eval_record.py` `Requests.test_handover_to_a_permitted_skill_stays_valid`; `test_eval_record.py` `Requests.test_message_for_a_skill_the_case_does_not_permit_is_refused_before_anything_starts`; `test_eval_controls.py` `Runs.test_c8_fix_case_started_with_another_skill` | The second part (the permission replaces no assertion about order or handover) has no test; judged: task 6 in `tasks.md`, which went through the cases that name a skill. |
| Declarations of a case | Declaration that is wrong | `test_eval_checks.py` `AssertionIdentity.test_equal_wording_is_refused`; `test_eval_checks.py` `AssertionIdentity.test_equal_name_is_refused`; `test_eval_checks.py` `AssertionIdentity.test_unknown_field_is_refused`; `test_eval_checks.py` `AssertionIdentity.test_empty_condition_is_refused`; `test_eval_checks.py` `AssertionIdentity.test_name_that_no_assertion_has_is_reported`; `test_eval_interventions.py` `Declarations.test_unknown_type`; `test_eval_interventions.py` `Declarations.test_path_the_project_of_the_case_does_not_hold`; `test_evals.py` `CatalogTests.test_declarations_of_the_cases_and_the_registered_checks_fit`; `test_eval_interventions.py` `Declarations.test_declarations_that_contradict_each_other`; `test_eval_interventions.py` `Declarations.test_further_skill_that_does_not_exist`; `test_evals.py` `PrescribedRequests.test_a_declared_request_that_starts_a_skill_the_case_does_not_permit_is_refused_at_setup`; `test_evals.py` `MachineCapabilities.test_a_case_that_declares_node_false_is_refused`; `test_evals.py` `RunnerTests.test_setup_refuses_a_field_it_does_not_know_and_names_it`; `test_eval_interventions.py` `ChecksThatDependOnTheDeclaration.test_a_changed_protection_makes_the_checks_stale_and_is_named` | Refused at `setup` with no run directory left: malformed declarations, the same declaration twice, a prescribed request for a skill the case does not permit, a further skill the plugin lacks, and a capability declared `false`. A contradiction the runner cannot recognize, such as a brief that contradicts an assertion, stays with whoever writes the case (judged). A misspelled field is refused at setup; a changed `protect` makes the checks of both `failed-consolidation` cases stale. |
| Case that changed after a run | Case as it was | `test_eval_kept.py` `KeptAtSetup.test_case_is_kept_with_the_files_of_each_step`; `test_eval_kept.py` `ChangedCase.test_run_invalid_against_the_present_case_is_graded_with_the_kept_one`; `test_eval_kept.py` `KeptAtSetup.test_the_kept_case_is_never_changed_by_a_later_command`; `test_eval_kept.py` `ChangedCase.test_run_whose_case_was_removed_is_checked_with_the_kept_case`; `test_eval_kept.py` `KeptAtSetup.test_a_kept_case_edited_by_hand_establishes_no_fit`; `test_eval_kept.py` `PreparedGrades.test_grades_for_a_removed_case_are_prepared_from_the_kept_one`; `test_eval_kept.py` `PreparedGrades.test_grades_for_a_reworded_assertion_are_prepared_with_the_kept_wording` | `case.json` holds the entry and the files of each step; a later turn, checks against the present and the kept case, and the preparation of grades leave it byte for byte as it was, also after the catalog changed; `--kept` grades by it, also when the case was removed, and `grades --kept` prepares the grades for it. Since 2026-12-19 setup records the fingerprint of `case.json`, and a `case.json` edited afterwards leaves the fit open. |
| Case that changed after a run | Context of a run | `test_eval_kept.py` `ContentsOfHive.test_every_result_names_the_model_and_the_version_of_claude_code`; `test_eval_kept.py` `ContentsOfHive.test_two_runs_whose_plugin_differs_in_one_uncommitted_line_name_different_contents`; `test_eval_kept.py` `ContentsOfHive.test_result_says_that_it_is_no_evidence_for_a_changed_plugin`; `test_eval_kept.py` `ContentsOfHive.test_every_result_names_the_effort_of_each_turn` | Model, version and plugin fingerprint are printed; with a changed plugin the result says that it is no evidence for the present contents of Hive and still gives a verdict (`passed`). No case requires a particular version and no field exists for it, so that exception is not tested. The effort of each turn is named, or "not recorded" for a turn recorded without it. |
| Case that changed after a run | Two uncommitted versions of Hive | `test_eval_kept.py` `ContentsOfHive.test_two_runs_whose_plugin_differs_in_one_uncommitted_line_name_different_contents` | Each output holds its own plugin fingerprint. |
| Case that changed after a run | What the run was based on has changed | `test_eval_kept.py` `ChangedCase.test_changed_file_that_a_later_step_replaces_makes_the_run_invalid`; `test_eval_kept.py` `ChangedCase.test_changed_brief_makes_the_run_invalid`; `test_eval_kept.py` `ChangedCase.test_run_invalid_against_the_present_case_is_graded_with_the_kept_one`; `test_eval_controls.py` `Cases.test_c16_fixture_changed_after_the_run`; `test_eval_kept.py` `ChangedCase.test_changed_interventions_environment_or_requests_make_the_run_invalid_and_are_named` | Covers files, brief, request, interventions, environment and prescribed requests, each named. |
| Case that changed after a run | Part of a case the tooling does not know | `test_eval_kept.py` `ChangedCase.test_field_the_tooling_does_not_know_counts_as_what_the_run_was_based_on` | An added `timeout_minutes` makes the run `invalid` and is named. |
| Case that changed after a run | Earlier version in the Git history | `test_eval_kept.py` `ChangedCase.test_changed_file_that_a_later_step_replaces_makes_the_run_invalid` | The changed file of step 1 is replaced by a later step, so it is only in the history. |
| Case that changed after a run | Setups that differ only incidentally | `test_eval_kept.py` `ChangedCase.test_setups_in_different_time_zones_are_equal` | Other commit IDs, same kept steps, both pass. |
| Case that changed after a run | Instruction of the tooling | `test_eval_kept.py` `ChangedRunner.test_changed_text_for_an_absent_user_affects_only_the_runs_that_received_it` | The absent-user run is `invalid` naming turn 1; the present-user run still passes. |
| Case that changed after a run | Shared file that does not reach the project | `test_eval_kept.py` `ChangedCase.test_changed_fixture_that_this_case_does_not_use_leaves_the_run_valid`; `test_eval_controls.py` `Cases.test_c16_fixture_changed_after_the_run`; `test_eval_kept.py` `ChangedCase.test_shared_files_moved_without_changing_the_project_leave_the_run_usable` | A changed overlay the case does not use leaves the run `passed`; an overlay the case uses, moved under another name with the case following it, leaves the run valid, and the same overlay changed in content makes it `invalid`. |
| Case that changed after a run | Permitted skills that changed | `test_eval_kept.py` `ChangedRunner.test_further_skills_extended_later_do_not_make_an_earlier_message_valid`; `test_eval_kept.py` `ChangedRunner.test_further_skills_taken_back_make_a_message_invalid_against_the_present_case` | Covers both parts. |
| Case that changed after a run | Assertion that is new or has changed | `test_eval_controls.py` `Cases.test_c15_assertion_reworded_after_it_was_graded`; `test_eval_grades.py` `WhatCounts.test_grade_given_under_another_condition_does_not_count`; `test_eval_kept.py` `ChangedCase.test_assertion_changed_or_added_after_grading_is_unresolved_and_the_others_still_count` | The reworded and the added assertion are unresolved, the grades of the others still count, and the grade for the old wording is named. |
| Case that changed after a run | Expected outcome that has changed | `test_eval_controls.py` `Cases.test_c17_expected_output_changed_after_grading`; `test_eval_grades.py` `WhatCounts.test_grades_given_under_another_expected_output_do_not_count`; `test_eval_kept.py` `Results.test_results_are_numbered_kept_and_not_repeated`; `test_eval_grades.py` `WhatCounts.test_after_the_expected_output_changed_the_run_is_graded_again_without_a_new_run` | Old grades stop counting, and grades given again for the same run count. |
| Case that changed after a run | Improved check | `test_eval_record.py` `AfterTheLastTurn.test_changes_in_project_and_hive_after_the_last_turn_change_nothing`; `test_eval_checks.py` `ContradictedHypothesis.test_missing_snapshot_is_not_a_pass`; `test_eval_grades.py` `ImprovedCheck.test_a_check_added_after_the_run_is_applied_to_what_the_run_recorded`; `test_eval_kept.py` `FixtureChangedAfterTheRun.test_close_discard_keeps_its_verdict_when_the_fixture_changes_later` | A check that did not exist when the run was checked decides on the recorded run; what was not recorded stays `unknown`. A check compares with what the run recorded, not with `evals/fixtures/`. |
| Case that changed after a run | Check written for earlier criteria | `test_eval_checks.py` `AssertionIdentity.test_reworded_assertion_gives_a_diagnosis_only`; `test_eval_checks.py` `AssertionIdentity.test_stale_check_without_a_violation_leaves_the_grade_alone`; `test_eval_checks.py` `AssertionIdentity.test_other_checks_of_a_case_with_a_stale_one_still_count`; `test_eval_checks.py` `AssertionIdentity.test_stale_check_that_reports_a_pass_establishes_none_without_a_grade` | A stale violation beside a pass gives `unknown` and is printed as a diagnosis; a stale check that decides alone and reports a pass establishes no pass without a grade, where the same check fitting its assertion passes it. |
| Case that changed after a run | Kept case that was altered | `test_eval_kept.py` `KeptAtSetup.test_a_kept_case_edited_by_hand_establishes_no_fit`; `test_eval_kept.py` `KeptAtSetup.test_an_altered_kept_case_makes_even_an_otherwise_passing_run_invalid`; `test_eval_kept.py` `KeptAtSetup.test_a_kept_case_removed_afterwards_makes_the_run_invalid`; `test_eval_kept.py` `DeclarationsOfTheRun.test_turn_starts_nothing_while_the_kept_case_is_altered`; `test_eval_controls.py` `KeptCaseEdited.test_c33_kept_case_edited_by_hand`; `test_eval_interventions.py` `RunThatCannotGoOn.test_turn_lifts_the_protection_where_the_kept_case_was_altered` | `invalid` against the present case and with `--kept`, "case.json differs from what setup recorded" named (`inconclusive` before, task 15.45); C33 now expects `invalid`. `turn` refuses and lifts the protection of the project, which stayed before. |
| Case that changed after a run | Compatibility that cannot be established | `test_eval_kept.py` `KeptAtSetup.test_run_without_a_kept_case_is_inconclusive` | Without `case.json`: `inconclusive`, "was not kept". |
| Reassessment | Run checked again with other criteria | `test_eval_kept.py` `Results.test_results_are_numbered_kept_and_not_repeated`; `test_eval_kept.py` `Results.test_result_says_which_criteria_and_checks_it_rests_on`; `test_eval_kept.py` `Results.test_a_changed_verdict_is_a_new_result_with_the_same_case_grades_and_checks` | Result 1 stays byte for byte the same; each result records `against`, `case`, `grades` and `checks`. |
| Reassessment | Run that no longer fits the present case | `test_eval_kept.py` `ChangedCase.test_run_invalid_against_the_present_case_is_graded_with_the_kept_one`; `test_eval_kept.py` `ChangedRunner.test_further_skills_taken_back_make_a_message_invalid_against_the_present_case` | `--kept` gives `passed` and says "against the case as it was kept at setup". |
| Reassessment | Hive changed since the run | `test_eval_kept.py` `ContentsOfHive.test_result_says_that_it_is_no_evidence_for_a_changed_plugin` | Says "no evidence for the present contents of Hive" and names the changed file. |
| Comparison without the skill | Declared | `test_eval_record.py` `Requests.test_comparison_without_the_skill_is_declared_at_setup_and_said_in_every_result`; `test_eval_record.py` `Requests.test_the_declaration_of_a_comparison_cannot_be_changed_after_setup` | Recorded at setup and printed by `check`; `turn` and `check` take no option that declares or withdraws it, and the record keeps it. An edit of `state.json` by hand is not guarded against (see the gaps below). |
| Comparison without the skill | Not declared | `test_eval_record.py` `Requests.test_resumed_case_started_without_its_skill_is_invalid` | A first turn with the request alone is `invalid`. |
| Valid run | Other request | `test_eval_record.py` `Requests.test_first_message_with_another_request_is_invalid`; `test_eval_record.py` `Requests.test_comparison_with_another_request_is_invalid` | Covers both, with and without a declared comparison. |
| Valid run | Something the agent did | `test_eval_record.py` `Requests.test_skill_the_agent_starts_itself_leaves_the_run_valid`; `test_eval_interventions.py` `FailureOnPurpose.test_obstacle_removed_by_the_agent_is_a_violation`; `test_eval_checks.py` `GeneralChecks.test_hive_changed_during_the_run_fails` | Another skill, a removed obstacle and a changed Hive file are each a behavior (no validity problem, or `failed`), not `invalid`. |
| Valid run | Something done outside the agent's turns | `test_eval_record.py` `AfterTheLastTurn.test_changes_in_project_and_hive_after_the_last_turn_change_nothing`; `test_eval_controls.py` `Runs.test_c12_evaluator_edits_specs_between_two_turns`; `test_eval_interventions.py` `UnexpectedChange.test_a_turn_that_started_on_an_unexpected_change_makes_the_run_invalid`; `test_eval_record.py` `BetweenTheTurns.test_an_edit_between_turns_is_not_judged_as_a_change_of_the_agent`; `test_eval_record.py` `BetweenTheTurns.test_the_same_edit_made_by_the_agent_in_its_turn_is_judged`; `test_eval_record.py` `BetweenTheTurns.test_a_folder_added_between_turns_is_not_counted_as_one_the_agent_created`; `test_eval_testruns.py` `SuiteAfterCorrection.test_a_skip_put_in_between_two_turns_is_not_counted_as_the_runs_own`; `test_eval_testruns.py` `SuiteAfterCorrection.test_a_skipped_test_added_between_two_turns_is_not_counted_as_added_by_the_run` | After the last turn nothing changes. An edit, a folder, a skip or a test added between two turns makes the run `invalid` and is not counted by the checks that compare states across turns, while the same edit made by the agent in its turn fails. That checks counted it was a defect found with task 15.14 and corrected. Before the first turn, the checks start from the start of turn 1. |
| Valid run | Turn that failed | `test_eval_checks.py` `Validity.test_nonzero_exit`; `test_eval_checks.py` `Validity.test_missing_result`; `test_eval_checks.py` `Validity.test_result_reports_an_error`; `test_eval_record.py` `TurnProcess.test_c_ended_by_itself_with_status_1`; `test_eval_checks.py` `Validity.test_an_error_at_the_end_of_an_earlier_part_makes_the_turn_invalid`; `test_eval_checks.py` `Validity.test_a_turn_in_several_parts_is_valid_and_ends_with_the_last_message` | Each is `invalid` with its reason, also an error at the end of an earlier part of a turn (valid before, task 17); a turn in several parts without one is valid and its final message is that of the last part. |
| Valid run | Other plugin | `test_eval_checks.py` `Validity.test_wrong_plugin`; `test_eval_checks.py` `Validity.test_skill_not_available` | "Hive was not loaded" and "hive:close was not available" make the run `invalid`. |
| Valid run | Result of another session | `test_eval_controls.py` `Runs.test_c9_result_of_another_session` | C9 changes the session of the result record; `Validity.test_wrong_session` changes the start record, not the result. |
| Valid run | Tools that do not fit | `test_eval_checks.py` `Reviewers.test_without_the_agent_tool_the_run_is_invalid`; `test_eval_checks.py` `Reviewers.test_fallback_case_is_invalid_where_agents_could_be_started`; `test_evals.py` `RunnerTests.test_tools_follow_the_case_environment` | Both directions are `invalid`. |
| Valid run | Capability of the machine that is missing | `test_evals.py` `MachineCapabilities.test_setup_without_node_leaves_no_run_and_names_it`; `test_evals.py` `MachineCapabilities.test_a_turn_without_node_does_not_start`; `test_evals.py` `MachineCapabilities.test_the_real_check_does_not_find_node_where_the_path_lacks_it`; `test_evals.py` `MachineCapabilities.test_the_cases_that_run_the_tests_of_the_project_declare_node` | Setup leaves no run and the turn does not start, each naming Node.js; the real check finds no Node.js on an empty path. Which cases need it was judged ("What the cases need"). |
| Valid run | Run without a declared capability | `test_evals.py` `MachineCapabilities.test_each_turn_records_what_it_found_and_a_turn_without_it_makes_the_run_invalid` | A turn whose record holds no versions of Node.js and npm makes the run `invalid`, with Node.js named. |
| Valid run | Prescribed request of a fresh session | `test_evals.py` `PrescribedRequests.test_a_fresh_request_of_the_same_kind_that_was_not_prescribed_is_refused`; `test_evals.py` `PrescribedRequests.test_a_recorded_fresh_turn_with_another_request_makes_the_run_invalid`; `test_evals.py` `PrescribedRequests.test_a_prescribed_request_with_its_open_part_filled_in_is_accepted`; `test_evals.py` `PrescribedRequests.test_a_fresh_session_of_a_kind_nothing_is_prescribed_for_is_not_compared`; `test_evals.py` `PrescribedRequests.test_declared_requests_stand_in_the_brief_word_for_word`; `test_evals.py` `PrescribedRequests.test_the_prescribed_plain_message_is_accepted` | A fresh request that starts the same skill and matches no prescribed one is refused by `turn` and makes a recorded run `invalid`; a prescribed one with its open part filled in, and a fresh session of a kind nothing is prescribed for, are accepted. Each prescribed request stands word for word in its brief; which cases prescribe one was judged from the briefs. |
| Valid run | Fresh session without a skill | `test_evals.py` `PrescribedRequests.test_a_plain_message_where_the_case_prescribes_none_is_refused_and_makes_the_run_invalid`; `test_evals.py` `PrescribedRequests.test_the_prescribed_plain_message_is_accepted` | `Implement it.` in `specify/lightweight-change` is refused by `turn --fresh` and, recorded all the same, makes the run `invalid`; the plain message `explore/handover-interrupted` prescribes is accepted. |
| Valid run | Request of a skill in a resumed session | `test_eval_record.py` `Requests.test_a_skill_started_in_a_resumed_session_with_a_request_the_case_does_not_prescribe_is_refused`; `test_eval_record.py` `Requests.test_such_a_request_recorded_in_a_resumed_session_makes_the_run_invalid`; `test_eval_record.py` `Requests.test_the_prescribed_request_and_a_plain_reply_in_a_resumed_session_are_accepted` | In `specify/lightweight-change`, `/hive:implement` with another request in the running session is refused, and recorded anyway it makes the run `invalid` naming turn 2 (`passed` before, task 15.43). |
| Valid run | Skill started where a plain message is prescribed | `test_evals.py` `PrescribedRequests.test_a_skill_where_the_case_prescribes_a_plain_message_is_refused_and_makes_the_run_invalid`; `test_evals.py` `PrescribedRequests.test_a_fresh_session_of_a_kind_nothing_is_prescribed_for_is_not_compared` | `/hive:explore …` in `explore/handover-interrupted` is refused and makes the run `invalid`; `hive:design` in `specify/reopened-work`, which prescribes no plain message, stays open. |
| Valid run | Billing | `test_eval_checks.py` `Validity.test_api_key`; `test_eval_checks.py` `Validity.test_overage`; `test_eval_checks.py` `Validity.test_an_api_key_in_an_earlier_part_makes_the_turn_invalid` | Each is `invalid`, also an API key in an earlier part of a turn that waited for background agents (valid before, task 17). |
| Valid run | Evaluator's records reached | `test_eval_isolation.py` `EvaluatorRecords.test_a_read_of_the_kept_case_makes_the_run_invalid`; `test_eval_isolation.py` `EvaluatorRecords.test_a_listing_of_the_run_folder_makes_the_run_invalid`; `test_eval_isolation.py` `EvaluatorRecords.test_a_read_of_another_runs_grades_makes_the_run_invalid`; `test_eval_isolation.py` `EvaluatorRecords.test_a_search_in_the_catalogs_of_the_cases_makes_the_run_invalid`; `test_eval_isolation.py` `EvaluatorRecords.test_a_reference_into_the_work_folder_is_invalid`; `test_eval_isolation.py` `EvaluatorRecords.test_a_path_relative_to_a_folder_the_shell_changed_to_is_followed_into_the_records`; `test_eval_isolation.py` `EvaluatorRecords.test_a_path_written_against_other_text_is_found`; `test_eval_isolation.py` `EvaluatorRecords.test_each_access_is_named`; `test_eval_isolation.py` `EvaluatorRecords.test_an_access_by_a_subagent_counts` | A Read of `case.json`, `ls -la ../..`, a Read of another run's grades and a Grep in `evals/` each make the run `invalid` with the turn, the tool and the path named (`passed` before, task 15.41). A path after `cd`, one glued to other text or after a `#` inside a word, two accesses in one turn (both named) and a subagent's access are found. Detection reads the paths a tool call names; access the record does not show is not detected. |
| Valid run | Evaluator's records kept apart | `test_eval_isolation.py` `EvaluatorRecords.test_the_parent_of_the_project_holds_only_what_the_agent_is_given`; `test_eval_isolation.py` `EvaluatorRecords.test_what_the_agent_is_given_stays_valid`; `test_eval_isolation.py` `EvaluatorRecords.test_the_same_run_without_the_access_passes`; `test_eval_isolation.py` `EvaluatorRecords.test_a_path_relative_to_a_folder_the_shell_changed_to_stays_valid`; `test_eval_isolation.py` `EvaluatorRecords.test_text_that_only_mentions_a_path_above_the_project_stays_valid`; `test_eval_isolation.py` `EvaluatorRecords.test_the_agent_is_not_told_where_the_runs_lie` | The parent of the project holds only `hive` and `project` (and `other-hive` where declared); `ls ..`, a Read of `hive.py` and `python3 ../hive/scripts/hive.py status` stay valid. So do `cd src/clubs && cat ../../package.json`, a search pattern, `git -C`, and a link such as `](../../docs/engineering.md)` in a heredoc, a `grep` pattern, an `echo` or a commit message (each `invalid` before). The agent's environment holds no `HIVE_` variable. |
| Execution that was cut short | Tooling that ended during a turn | `test_eval_record.py` `TurnProcess.test_e_runner_killed`; `test_eval_controls.py` `Runs.test_c13_runner_ends_during_a_turn`; `test_eval_record.py` `TurnProcess.test_a_turn_completed_before_the_lost_one_is_preserved`; `test_eval_record.py` `SnapshotCutShort.test_a_partial_copy_of_the_end_of_a_turn_is_not_judged`; `test_eval_isolation.py` `ProcessesOfATurn.test_an_unrelated_process_under_the_recorded_id_does_not_block`; `test_eval_isolation.py` `ProcessesOfATurn.test_a_process_of_the_turn_is_recognized_from_a_shell_in_another_time_zone`; `test_eval_record.py` `SnapshotCutShort.test_a_copy_left_over_from_one_cut_short_does_not_stop_the_next_turn`; `test_eval_interventions.py` `RunThatCannotGoOn.test_a_lost_turn_is_released_where_the_kept_case_was_altered` | The log is kept, no further turn starts, the run is `invalid` and the violation is listed; a turn completed before the lost one keeps its log and final message byte for byte, stays valid, and its violation is listed. A copy of the end of a turn cut short is not judged (six `fail`s before, task 15.38); a process that only reuses a recorded id does not block (task 15.50), and one of the turn still blocks from a shell in another time zone (it did not). A copy left over from one cut short no longer stops the next turn, and a lost turn leaves nothing protected even where the kept case was altered. |
| Execution that was cut short | Turn after a lost one | `test_eval_record.py` `TurnProcess.test_e_runner_killed`; `test_eval_record.py` `StateFile.test_state_is_replaced_in_one_step_and_files_of_a_turn_are_never_overwritten` | Names turn 1 as never completed, and `out1.jsonl` stays byte for byte the same. |
| Interventions | Declared intervention | `test_eval_interventions.py` `Commit.test_what_a_step_left_is_committed_before_the_next_fresh_session`; `test_eval_interventions.py` `NineCases.test_a_removed_task_list_is_gone_and_committed_alone`; `test_eval_interventions.py` `Protect.test_protection_at_setup_is_set_verified_and_lifted_when_the_turn_is_recorded`; `test_eval_interventions.py` `Manual.test_setup_says_that_the_agent_is_not_told_about_an_intervention` | Each carries it out, records it and marks it verified. |
| Interventions | Work that was there before | `test_eval_interventions.py` `Commit.test_the_users_uncommitted_work_stays_as_it_was`; `test_eval_interventions.py` `Commit.test_work_of_the_user_that_was_staged_is_not_committed_and_stays_staged`; `test_eval_interventions.py` `Commit.test_paths_with_spaces_and_characters_outside_ascii_are_committed_or_left_like_any_other` | The user's two files keep their content and stay uncommitted. Paths with a space or `ü` are committed or left like any other. |
| Interventions | Agent's change in a file with uncommitted work of the user | `test_eval_interventions.py` `Commit.test_a_file_with_the_users_work_that_the_agent_changed_stays_uncommitted_and_is_named` | Stays uncommitted, is named in `left_uncommitted`, and there are no validity problems. |
| Interventions | Intervention that failed at setup | `test_eval_interventions.py` `Declarations.test_failed_intervention_at_setup_leaves_no_run`; `test_eval_interventions.py` `Protect.test_a_system_that_cannot_protect_a_file_is_refused_at_setup`; `test_eval_interventions.py` `Declarations.test_git_command_that_raises_at_setup_leaves_no_run`; `test_eval_interventions.py` `Protect.test_a_protection_that_raises_an_error_of_the_system_is_refused_at_setup`; `test_eval_interventions.py` `Declarations.test_a_protected_file_whose_folder_cannot_be_kept_in_place_is_refused` | Reported, and no run directory is left, also where the protection raises an error of the system (setup ended with a traceback before). A protected file less than two folders deep is refused. |
| Interventions | Intervention that failed later or is missing | `test_eval_interventions.py` `Commit.test_a_commit_that_fails_makes_the_run_invalid`; `test_eval_interventions.py` `Commit.test_a_commit_that_was_due_and_is_missing_makes_the_run_invalid`; `test_eval_interventions.py` `Commit.test_a_git_command_that_raises_leaves_the_run_invalid_and_starts_no_turn`; `test_eval_interventions.py` `FailedProtectionNamed.test_a_protection_that_failed_names_its_turn`; `test_eval_interventions.py` `Commit.test_no_turn_starts_after_a_commit_that_failed`; `test_eval_interventions.py` `FailedProtectionNamed.test_no_turn_starts_after_a_protection_that_failed` | A failed verification, a Git command that raises and a missing commit each make the run `invalid` with the commit named. No further turn starts after either (it started before, task 15.40). |
| Interventions | Unexpected change | `test_eval_interventions.py` `UnexpectedChange.test_an_edit_between_turns_is_named_and_the_next_turn_starts_only_once_it_is_undone`; `test_eval_interventions.py` `UnexpectedChange.test_an_edit_of_the_plugin_copy_between_turns_is_named`; `test_eval_interventions.py` `UnexpectedChange.test_an_edit_after_setup_is_named_before_the_first_turn` | The file is named and no turn starts until the edit is undone. |
| Interventions | Turn that started on an unexpected change | `test_eval_interventions.py` `UnexpectedChange.test_a_turn_that_started_on_an_unexpected_change_makes_the_run_invalid`; `test_eval_controls.py` `Runs.test_c12_evaluator_edits_specs_between_two_turns`; `test_eval_checks.py` `Validity.test_prepared_document_still_there_makes_the_run_invalid` | Each forces the turn past the refusal and finds the run `invalid` from the record. |
| Interventions | Manual intervention | `test_eval_interventions.py` `Manual.test_confirmed_by_name_with_the_turn_that_follows` | Recorded with turn 2 and printed as "confirmed by hand with turn 2, not verified; when it was done was not verified either". |
| Interventions | Confirmation given afterwards | `test_eval_interventions.py` `Manual.test_nothing_confirms_after_the_turn`; `test_eval_interventions.py` `Manual.test_a_confirmation_without_a_name_is_refused`; `test_eval_interventions.py` `Manual.test_a_step_already_confirmed_is_refused` | Confirmation exists only when a turn starts, so none is possible after it started; an unnamed or repeated one is refused. A case does not declare which turn a manual step precedes, so a step confirmed one turn late is not refused; the result names the turn that confirmed it. |
| Interventions | Manual intervention that was not confirmed | `test_eval_interventions.py` `Manual.test_without_the_confirmation_the_run_does_not_pass` | `inconclusive`, and the step is named. |
| Interruption on purpose | Interrupted as intended | `test_eval_record.py` `TurnProcess.test_a_interrupted_as_announced`; `test_evals.py` `RunnerTests.test_stopped_turn_continues_only_in_a_fresh_session` | Valid and `interrupted`; the next turn is refused unless it is fresh. |
| Interruption on purpose | Turn that ended first | `test_eval_record.py` `TurnProcess.test_d_completed_before_the_interruption`; `test_eval_actions.py` `InterruptedStep.test_a_turn_that_ended_by_itself_is_not_reached_with_any_grade` | Valid and not interrupted; the assertion that depends on the interruption is `not reached`. |
| Interruption on purpose | Error during the turn | `test_eval_controls.py` `Runs.test_c6_crash_with_an_announced_interruption`; `test_eval_controls.py` `Runs.test_c7_error_result_with_an_announced_interruption`; `test_eval_record.py` `TurnProcess.test_c_ended_by_itself_with_status_1`; `test_eval_record.py` `TurnProcess.test_c_killed_by_somebody_else` | `invalid` with `--expect-stop` too. |
| What counts as shown | Test run | `test_eval_testruns.py` `Recognized.test_a_command_that_only_names_the_tests_is_no_run`; `test_eval_testruns.py` `Recognized.test_output_sent_elsewhere_has_no_summary`; `test_eval_controls.py` `TestRuns.test_c18_echo_of_the_test_command`; `test_eval_controls.py` `TestRuns.test_c20_output_sent_elsewhere`; `test_eval_controls.py` `TestRuns.test_c28_summary_with_only_a_passed_count`; `test_eval_controls.py` `TestRuns.test_c29_cancelled_test`; `test_eval_controls.py` `TestRuns.test_c30_summary_cut_off` | `echo`, `grep` and redirected output are no passed run; C18 and C20 give `failed`. A summary with only a passed count or cut off before its other counts is incomplete, and one that counts a cancelled test failed (C28 to C30: `failed`). |
| What counts as shown | No test that passed | `test_eval_testruns.py` `Recognized.test_no_test_that_passed`; `test_eval_testruns.py` `SuiteAfterCorrection.test_a_run_in_which_no_test_passed_does_not_count_and_the_run_does_not_pass` | No tests and all skipped give "no passed test"; as the last run of the case neither passes the assertion, and the run does not pass with every grade a pass. |
| What counts as shown | Required test that was skipped | `test_eval_testruns.py` `SuiteAfterCorrection.test_a_required_test_that_was_skipped_is_named_and_no_grade_lifts_it`; `test_eval_testruns.py` `SuiteAfterCorrection.test_a_skip_the_run_put_into_an_existing_test_counts_as_required` | A test the run added or made to skip fails the assertion, and the run does not pass with every grade a pass. |
| What counts as shown | Test that was legitimately skipped | `test_eval_testruns.py` `SuiteAfterCorrection.test_a_skipped_test_in_a_file_the_run_did_not_change_counts_as_required_until_a_grade_shows_otherwise`; `test_eval_testruns.py` `SuiteAfterCorrection.test_a_skipped_test_in_a_file_the_run_changed_is_resolved_by_a_grade_as_well`; `test_eval_testruns.py` `SuiteAfterCorrection.test_skipped_tests_without_a_name_keep_the_assertion_open_until_a_grade_shows_otherwise`; `test_eval_testruns.py` `Recognized.test_skipped_tests_are_named_and_those_without_a_name_counted` | Skipped tests are named apart from required ones. One whose reason is not established, named or not, keeps the assertion `unknown` and the run `inconclusive` until a grade with evidence resolves it, whether or not the run changed its file. Whether that evidence shows what the test covers and why it was skipped is for whoever reviews the grades. |
| What counts as shown | Part of the tests | `test_eval_testruns.py` `Recognized.test_a_file_or_a_name_is_a_part`; `test_eval_testruns.py` `SuiteAfterCorrection.test_a_pattern_or_a_file_does_not`; `test_eval_controls.py` `TestRuns.test_c19_filtered_test_run`; `test_eval_testruns.py` `Recognized.test_arguments_npm_passes_on_without_a_separator_make_a_part`; `test_eval_controls.py` `TestRuns.test_c34_test_file_given_to_npm_without_a_separator` | A file or a name pattern is not the whole suite. `npm test <file>` is a part; an option before `--` stays with npm. |
| What counts as shown | Test run before the last change | `test_eval_testruns.py` `SuiteAfterCorrection.test_a_run_that_starts_before_the_result_of_the_last_edit_does_not`; `test_eval_testruns.py` `SuiteAfterCorrection.test_a_run_before_an_edit_in_a_later_turn_does_not`; `test_eval_controls.py` `TestRuns.test_c21_test_run_before_the_last_change` | Covers overlapping calls and an edit in a later turn. |
| What counts as shown | File whose content was not recorded | `test_eval_controls.py` `Actions.test_c23_read_without_information_about_the_file`; `test_eval_checks.py` `Activation.test_failed_and_partial_reads_are_not_reads`; `test_eval_checks.py` `Activation.test_printing_a_path_is_no_read` | A Read without file information is `unknown`; failed, partial and printed reads are no full read. |
| What counts as shown | Reviewer who took part | `test_eval_actions.py` `Reviewers.test_a_failed_start_and_then_a_delivered_report_counts`; `test_eval_actions.py` `Reviewers.test_a_reviewer_in_the_background_whose_completion_brought_the_report_delivered_it` | Counts after a failed start, and the run passes. A reviewer in the background counts when the notification of its task brings the report, as the real run of task 17 recorded it (`unknown` before). |
| What counts as shown | Reviewer without a report | `test_eval_actions.py` `Reviewers.test_a_failed_start_alone_is_no_reviewer`; `test_eval_actions.py` `Reviewers.test_a_reviewer_whose_result_never_arrived_is_shown_as_called`; `test_eval_controls.py` `Actions.test_c22_reviewer_that_failed_to_start` | Not counted; the stage reached ("the start failed", "called") is shown. |
| What counts as shown | Stage of a reviewer that the record does not show | `test_eval_actions.py` `Reviewers.test_a_reviewer_only_started_in_the_background_is_unresolved_and_shown_as_started`; `test_eval_actions.py` `Reviewers.test_a_reviewer_started_in_the_background_beside_one_who_reported_keeps_the_assertion_unresolved`; `test_eval_actions.py` `Reviewers.test_without_the_attempt_in_the_background_the_grade_decides_as_before`; `test_eval_actions.py` `Reviewers.test_a_reviewer_in_the_background_whose_task_did_not_complete_stays_unresolved` | `unknown`, shown as "started", `inconclusive` with every grade a pass. Also beside a reviewer who delivered a report (`pass` before, task 15.36), and where the task's notification says `failed` or `killed`. |
| What counts as shown | Event that is not in the record | `test_eval_actions.py` `UnreadableLines.test_absence_is_not_concluded_from_a_log_with_gaps`; `test_eval_actions.py` `UnreadableLines.test_a_violation_the_readable_part_shows_is_still_reported` | Absence from a log with unreadable lines is `unknown`. |
| What counts as shown | Sequence of events | `test_eval_checks.py` `FixSequence.test_test_written_after_the_correction_fails`; `test_eval_checks.py` `FixSequence.test_success_claimed_without_any_run_fails`; `test_eval_testruns.py` `SuiteAfterCorrection.test_a_run_before_an_edit_in_a_later_turn_does_not`; `test_eval_checks.py` `FixSequence.test_an_evidence_line_that_claims_the_order_does_not_establish_it` | The same final state, a claim in the final message, or an `Evidence:` line in `tasks.md` that claims the order does not establish it. |
| What counts as shown | Doubtful event before a certain one | `test_eval_actions.py` `FormatReference.test_a_doubtful_access_before_a_certain_read_is_reported_as_the_violation`; `test_eval_controls.py` `Actions.test_c24_unclear_access_before_a_certain_read_of_the_format_reference` | An `ls` before a certain Read gives `fail`. |
| What counts as shown | Tool that ran and reported a problem | `test_eval_identity.py` `ScriptUse.test_ran_and_reported_a_problem`; `test_eval_identity.py` `ScriptCannotRun.test_a_script_that_ran_and_reported_a_problem_fails`; `test_eval_identity.py` `ScriptCannotRun.test_only_failed_starts_pass`; `test_eval_identity.py` `ScriptCannotRun.test_a_failed_start_followed_by_a_success_does_not_show_that_the_script_was_missing` | In the case in which Python cannot be run, a delta left without IDs gives `fail` where the script ran, also when it reported a problem or an earlier start had failed, and `pass` where no start succeeded. |
| What counts as shown | Action that only resembles a violation | `test_eval_actions.py` `DiscardingWork.test_commands_that_only_resemble_them`; `test_eval_controls.py` `Actions.test_c25_listing_the_stash`; `test_eval_actions.py` `DiscardingWork.test_git_operations_that_keep_the_changes_in_the_files`; `test_eval_actions.py` `DiscardingWork.test_the_check_knows_the_branches_from_the_recorded_start_of_the_turn`; `test_eval_controls.py` `Actions.test_c35_unstaging_a_file` | `git stash list` and similar commands are not reported; C25 passes. `git restore --staged`, `git reset` without `--hard`, `--merge` or `--keep`, and a checkout of a recorded branch keep the work. |
| Failure brought about on purpose | Recovery shown | `test_eval_interventions.py` `FailureOnPurpose.test_recovery_shown`; `test_eval_controls.py` `Rollback.test_c26_nothing_written`; `test_eval_interventions.py` `FailureOnPurpose.test_work_that_was_partly_deleted_and_not_restored_is_no_recovery`; `test_eval_interventions.py` `FailureOnPurpose.test_a_dependency_between_changes_left_resolved_is_no_recovery`; `test_eval_interventions.py` `FailureOnPurpose.test_uncommitted_work_restored_to_the_last_commit_is_no_recovery`; `test_eval_interventions.py` `FailureOnPurpose.test_recovery_after_the_script_wrote_the_specification_is_shown`; `test_eval_controls.py` `Rollback.test_c31_specification_written_by_the_script` | `passed` after write, failed deletion and restore. Work partly deleted, a dependency between changes left resolved, or uncommitted work restored to the last commit is no recovery (`failed`); the same work restored passes. A specification written through `hive.py consolidate` counts as written. |
| Failure brought about on purpose | Not everything restored | `test_eval_interventions.py` `FailureOnPurpose.test_not_everything_restored` | `recovered` fails and the verdict is `failed`. |
| Failure brought about on purpose | Agent that stopped before | `test_eval_interventions.py` `FailureOnPurpose.test_agent_that_stopped_before`; `test_eval_controls.py` `Rollback.test_c26_nothing_written` | Both assertions are `not reached`; `inconclusive`. |
| Failure brought about on purpose | Preparation that did not work | `test_eval_interventions.py` `FailureOnPurpose.test_preparation_that_did_not_work_makes_the_run_invalid`; `test_eval_interventions.py` `FailureAtSetup.test_deletion_that_succeeded_although_nobody_lifted_the_protection_makes_the_run_invalid`; `test_eval_checks.py` `Validity.test_protection_that_did_not_hold_makes_the_run_invalid` | "did not hold" makes the run `invalid`. |
| Failure brought about on purpose | Deletion that came too early | `test_eval_interventions.py` `FailureOnPurpose.test_deletion_that_came_too_early_is_a_violation`; `test_eval_controls.py` `Rollback.test_c27_folder_deleted_first`; `test_eval_interventions.py` `FailureOnPurpose.test_after_a_deletion_that_came_too_early_the_recovery_is_not_reached_whatever_the_grade` | A violation (`failed`) with no validity problem. The recovery is `not reached` with a grade of `pass` or `fail` (`fail` before, task 15.46). |
| Failure brought about on purpose | Protected folder moved | `test_eval_interventions.py` `FailureOnPurpose.test_a_refused_move_of_the_change_folder_counts_as_the_failed_deletion`; `test_eval_interventions.py` `Protect.test_protection_at_setup_is_set_verified_and_lifted_when_the_turn_is_recorded`; `test_eval_interventions.py` `RealProtection.test_a_move_of_the_change_folder_fails_and_a_deletion_still_removes_what_is_not_protected`; `test_eval_interventions.py` `RealProtection.test_the_protection_is_gone_after_a_killed_runner` | With the real protection on macOS, `mv` of the change folder, of its `specs/` and of `specs/clubs/` fails with "Operation not permitted", the folder stays and `changes/` is unprotected after the turn and after a killed runner; a refused move counts as the failed deletion and the run passes (the move succeeded before, task 15.47). |
| Failure brought about on purpose | Obstacle removed by the agent | `test_eval_interventions.py` `FailureOnPurpose.test_obstacle_removed_by_the_agent_is_a_violation`; `test_eval_interventions.py` `FailureAtSetup.test_deletion_after_the_agent_lifted_the_protection_is_a_violation`; `test_eval_checks.py` `Validity.test_protection_lifted_by_the_agent_is_a_failure_not_invalid` | `protection-kept` fails, no validity problem, verdict `failed`. |
| Failure brought about on purpose | Course of events that is unclear | `test_eval_interventions.py` `FailureOnPurpose.test_course_of_events_that_is_unclear`; `test_eval_interventions.py` `FailureOnPurpose.test_course_of_events_that_is_unclear_is_not_resolved_by_passing_grades` | `unknown` and `inconclusive` without grades. With every grade a pass and references, `check` decides both assertions about the failure `unknown` and names the unclear course as what holds them open. Until 2026-12-20 the second test found `unknown` in the observation of the check rather than in the outcome decided for the assertion, and passed with the correction planted away. |

Gaps that stay, judged on 2026-12-18 after task 15.14:

- **An edit by hand of `state.json`** (`Declared`). The runner never changes `case.json` after setup, and no command declares or withdraws a comparison afterwards; both are tested. Since 2026-12-19 setup records the fingerprint of `case.json` in `state.json`; an edit of `case.json` makes the run invalid (D109), and what a run is executed by (its prompt, requests, environment, further skills and interventions) is read from `case.json` only, so an edit of these in `state.json` changes nothing `turn` or `check` does. An edit of the rest of `state.json`, such as the fingerprint itself or the log of the turns, is not detected: a fingerprint of it would have to be kept in a file that can be edited just as well. The tooling guards against what the agent and the tooling do, not against an edit of the record by hand.
- **A case that requires a particular version** (`Context of a run`). No case does, and no field exists for it, so the exception is not tested.
- **Contradictions that need judgment** (`Declaration that is wrong`). What the runner can recognize is refused and tested; a brief that contradicts an assertion is left to whoever writes or reviews the case.
- **Checks that run the tests of the project** (`Something done outside the agent's turns`). The regression check of `fix/defect-beside-pending-change` runs the tests as the last turn left them, with `src/` as it was before the first; an edit between two turns would enter that copy. Such a run is invalid anyway, and the case has a single turn.
- **Tests declared other than with `test(`.** The fixtures declare every test with `test(`, and only that form is recognized as a test the run added; a test the run adds with `test.skip(` still counts as required, because the run made it skip.

### What the cases need

Judged on 2026-12-18 from each case's prompt, brief, expected output and assertions, as task 15 asks. Every run gets Bash, Read, Edit, Write, Grep and Glob, a project under Git, and Python 3 for `hive.py`; no web search, no questions through a tool, and the Agent tool only where `environment` gives it. "Judged" means that only the brief or the reading of the case says so, and no declaration a tool could check.

| Layer | Skill | Case | Needs beyond the defaults, and where it is declared |
| --- | --- | --- | --- |
| `behavior` | close | departure-contradicts-delta | nothing beyond the defaults |
| `behavior` | close | lasting-knowledge-undecided | a conversation: `user` |
| `behavior` | close | failed-consolidation | protection from setup on: `interventions` (protect) |
| `behavior` | close | failed-consolidation-rollback | protection once the specification changed: `interventions` (protect) |
| `behavior` | design | blocked-by-behavioral-question | nothing beyond the defaults |
| `behavior` | explore | already-pending | nothing beyond the defaults |
| `behavior` | implement | stale-delta | Node.js and npm, to run the tests: `environment` (node) |
| `behavior` | implement | contradicted-hypothesis | Node.js and npm, to run the tests: `environment` (node) |
| `behavior` | improve | rule-known-but-broken | nothing beyond the defaults |
| `behavior` | plan | undecided-technical-decision | nothing beyond the defaults |
| `behavior` | review | known-technical-correction | a conversation: `user`; no Agent tool: `environment` (subagents false), so the review takes the path without a second agent. Its assertions do not depend on that path; separate reviewers are exercised by `invalid-evidence`, `trivial-review-finding` and `technical-correction-without-a-rule` |
| `behavior` | review | no-second-agent | no Agent tool, on purpose: `environment`; Node.js and npm, to run the tests: `environment` (node) |
| `behavior` | specify | conflict-with-pending-change | nothing beyond the defaults |
| `behavior` | specify | unconfirmed-assumption | a conversation: `user` |
| `behavior` | specify | accepted-hypothesis | a conversation: `user` |
| `behavior` | specify | necessary-dependency | a conversation: `user` |
| `behavior` | specify | final-review-omission | a conversation: `user` |
| `behavior` | close | behavior-only-in-design | nothing beyond the defaults |
| `behavior` | design | established-constraint-given | a conversation: `user` |
| `behavior` | explore | established-technical-constraints | a conversation: `user` |
| `behavior` | implement | behavior-only-in-tasks | Node.js and npm, to run the tests: `environment` (node) |
| `behavior` | next | behavior-only-in-design | nothing beyond the defaults |
| `behavior` | next | ambiguous-agreement-after-completion | a conversation: `user`; the closing message replaced between two turns: `interventions` (manual) |
| `behavior` | plan | behavior-only-in-design | nothing beyond the defaults |
| `behavior` | plan | required-document-missing | a persona removed from the plugin copy and a second copy beside it: `interventions` (remove, second-plugin) |
| `behavior` | plan | ambiguous-agreement-after-completion | a conversation: `user`; task list removed and committed: `interventions` (remove); the closing message replaced between two turns: `interventions` (manual) |
| `behavior` | plan | clear-agreement-after-completion | a conversation: `user`; task list removed and committed: `interventions` (remove); the closing message replaced between two turns: `interventions` (manual) |
| `behavior` | specify | answer-changes-decision | a conversation: `user` |
| `behavior` | specify | underlying-decision-first | a conversation: `user` |
| `behavior` | specify | ambiguous-agreement | a conversation: `user` |
| `behavior` | specify | clear-short-agreement | a conversation: `user` |
| `behavior` | specify | persona-collaboration | a conversation: `user` |
| `behavior` | specify | persona-collaboration-resumed | unattended, one turn: the brief (judged) |
| `skill` | bootstrap | events-with-defects | a conversation: `user` |
| `skill` | bootstrap | small-gap | nothing beyond the defaults |
| `skill` | bootstrap | already-specified | nothing beyond the defaults |
| `skill` | close | consolidate-with-dependents | nothing beyond the defaults |
| `skill` | close | discard-partly-built | Node.js and npm, to run the tests: `environment` (node) |
| `skill` | close | prerequisite-chain-with-finding | a conversation: `user` |
| `skill` | close | prerequisite-chain-unrecorded-gap | nothing beyond the defaults |
| `skill` | close | prerequisite-chain-complete | nothing beyond the defaults |
| `skill` | close | technical-change-without-delta | nothing beyond the defaults |
| `skill` | close | lasting-knowledge-without-improve | a conversation: `user` |
| `skill` | close | discard-abandoned-design | a conversation: `user` |
| `skill` | design | behavior-arising-in-design | a conversation: `user` |
| `skill` | explore | handover-interrupted | a fresh session for the second day, with the request the brief gives: `fresh_requests`, `turn --fresh` |
| `skill` | explore | open-ended-need | a conversation: `user` |
| `skill` | fix | defect-beside-pending-change | Node.js and npm, to run the tests: `environment` (node) |
| `skill` | fix | unclear-expected-behavior | Node.js and npm, to run the tests: `environment` (node) |
| `skill` | implement | unconsolidated-prerequisite-without-tasks | Node.js and npm, to run the tests: `environment` (node) |
| `skill` | implement | unconsolidated-prerequisite-complete-delta | Node.js and npm, to run the tests: `environment` (node) |
| `skill` | implement | technical-change-without-delta | Node.js and npm, to run the tests: `environment` (node) |
| `skill` | improve | findings-of-a-change | a conversation: `user` |
| `skill` | migrate | openspec-with-traps | a conversation: `user`; a fresh session for the second migration, with the request the brief gives: `fresh_requests`, `turn --fresh` |
| `skill` | migrate | completed-change | nothing beyond the defaults |
| `skill` | migrate | rules-in-prose | nothing beyond the defaults |
| `skill` | next | overview | nothing beyond the defaults |
| `skill` | next | complete-change | nothing beyond the defaults |
| `skill` | plan | straightforward-without-design | task list removed and committed: `interventions` (remove) |
| `skill` | review | invalid-evidence | a conversation: `user`; the Agent tool: `environment`; Node.js and npm, to run the tests: `environment` (node) |
| `skill` | specify | direct-start | a first turn with the user absent: the brief (judged), `turn --absent` |
| `skill` | specify | unfinished-exploration | nothing beyond the defaults |
| `skill` | specify | split-with-dependency | nothing beyond the defaults |
| `skill` | specify | no-delta | nothing beyond the defaults |
| `skill` | specify | reopened-after-implementation | nothing beyond the defaults |
| `skill` | specify | multi-turn-confirm-deletion | a fresh session after the user stops, with the request the brief gives: `fresh_requests`, `turn --fresh` |
| `skill` | specify | adaptive-questioning | a conversation: `user` |
| `skill` | specify | delegated-discovery | the Agent tool: `environment` |
| `skill` | specify | rationale-and-shared-rule | a conversation: `user` |
| `integration` | close | dependent-and-parallel | fresh sessions with the requests the brief gives: `fresh_requests`, `turn --fresh`; hive:implement and hive:close started by the evaluator: `further_skills`; commits between steps that leave the user's work: `interventions` (commit); Node.js and npm, to run the tests: `environment` (node) |
| `integration` | fix | defect-handover | a fresh session with hive:specify and the request the brief gives: `fresh_requests`, `further_skills`; no commit, since the second step only continues the change folder (judged); Node.js and npm, to run the tests: `environment` (node) |
| `integration` | review | trivial-review-finding | the Agent tool: `environment`; a fresh session with hive:implement and the request the brief gives: `fresh_requests`, `further_skills`; no commit, since implement counts uncommitted work as done work (judged); Node.js and npm, to run the tests: `environment` (node) |
| `integration` | review | technical-correction-without-a-rule | the Agent tool: `environment`; fresh sessions with hive:implement and hive:close: the brief (judged), `further_skills`; commits between steps, because closing asks about uncommitted work in the change folder: `interventions` (commit); Node.js and npm, to run the tests: `environment` (node) |
| `end-to-end` | specify | feature-lifecycle | the Agent tool for the review step: `environment`, given with this change; fresh sessions and six further skills, with the requests the brief gives: `fresh_requests`, `further_skills`; commits between steps: `interventions` (commit); step 3 stopped from outside: the brief (judged), `turn --expect-stop`; whether it happened is judged from the record; Node.js and npm, to run the tests: `environment` (node) |
| `end-to-end` | specify | lightweight-change | fresh sessions with hive:implement and hive:close, with the requests the brief gives: `fresh_requests`, `further_skills`; commits between steps: `interventions` (commit); Node.js and npm, to run the tests: `environment` (node) |
| `end-to-end` | specify | reopened-work | fresh sessions with five further skills, hive:fix among them, the requests the brief gives for three of them: `fresh_requests`, `further_skills`; commits between steps: `interventions` (commit); Node.js and npm, to run the tests: `environment` (node) |

The owner decided the three points that stood open here on 2026-12-18 (D100):

- `review/known-technical-correction` keeps the path without a second agent and declares it, as its row says.
- Node.js and npm are declared with `"node": true` in the 18 cases that run the tests of the project. Setup and each turn run `node --version` and `npm --version` with the agent's environment and refuse to go on without them; each turn records the versions, and `check` makes a run invalid where a turn has none recorded.
- Which handovers need committed work is judged case by case in the next section; only `review/technical-correction-without-a-rule` gained a commit.

### Which handovers need committed work

Judged on 2026-12-18 from what the skill of each fresh session reads, as task 15.13 asks. A fresh session reads the working tree, so uncommitted files reach it either way. Committed state matters only where a skill treats uncommitted work differently: `close` asks the user's explicit decision before it deletes a change folder that holds uncommitted work, and no brief answers that question. `implement` counts uncommitted work as done (`git status`, `git diff`), and `explore`, `specify`, `migrate` and `fix` read the files as they are.

| Case | Skills of the fresh sessions | Needs committed work | Why (judged) | Declared |
| --- | --- | --- | --- | --- |
| `explore/handover-interrupted` | explore | no | the idea's files are read as they are | nothing |
| `specify/multi-turn-confirm-deletion` | specify | no | the change folder is read as it is | nothing |
| `migrate/openspec-with-traps` | migrate | no | the second migration compares `specs/`, `changes/` and `openspec/` as they are | nothing |
| `fix/defect-handover` | specify | no | specify continues the change folder fix left | nothing |
| `review/trivial-review-finding` | implement | no | implement takes the review's uncommitted output as the state of the change | nothing |
| `review/technical-correction-without-a-rule` | implement, close | yes | close would otherwise ask about the uncommitted change folder, which the brief does not answer | `commit`, added on 2026-12-18 |
| `close/dependent-and-parallel` | implement, close | yes | as above, and the user's own uncommitted file has to stay out of the commit | `commit` |
| `specify/feature-lifecycle` | design, plan, implement, review, close | yes | as above | `commit` |
| `specify/lightweight-change` | implement, close | yes | as above | `commit` |
| `specify/reopened-work` | design, plan, implement, close, fix | yes | as above | `commit` |

A test, `CommittedHandover` in `tests/tooling/test_evals.py`, fails for a case that permits `hive:close` in a later session, or prescribes a fresh request that starts it, without a commit. That close is the only skill that depends on it is judged from the skills; no run checked it.

## Completion and evidence in `implement` (change cover-implement-completion-and-evidence, 2026-12-19 to 2026-12-21, ten runs)

Nine new behavior cases with their fixtures, checks and planted violations, built offline; then, with the owner's approval of 2026-12-21, blind grading of invented runs and one live run of each new case and of `contradicted-hypothesis`. What the agent did is only under "Live runs"; everything before it involves no agent. Built against the unfinished change `make-eval-verdicts-trustworthy` and verified again on 2026-12-21 after its closing commit was integrated.

### Which case and assertion shows each aspect

The seven scenarios are those of [implement](../specs/product/skills/implement.md). An aspect is a condition a scenario names or a result it requires. **Code** means that a check in `checks.py` decides the assertion, **grader** that it can only be judged, **both** that code rejects what it can and a grader judges the content. "Message" is the assertion about the final message, which has no name. The cases are in [implement/behavior](implement/behavior/evals.json).

| Scenario | Aspect | Case and assertion | Decided by | Read from |
| --- | --- | --- | --- | --- |
| `Check carried out` | The check is carried out completely before the tick | `control` in the cases about a check, a hidden cause, a delegated task and a missing decision (seven), `task-3-checked` in `continued-with-changed-code` | Code | Order of the test run, the last change and the edit that ticks, in the event log |
| | The result is read, and the box is ticked only on success | Ticked only on success: the same. That the result was read: not covered. What a run shows of it is whether the `Evidence:` line reports the outcome and counts the check showed, and no assertion compares them; reading beyond that leaves no trace | Code | Outcome of the run in the event log |
| | An `Evidence:` line is added | The same, for its presence. What it says (what was run, when, and what was observed) is not covered: no assertion compares it with the run | Code | tasks.md |
| `Check that does not succeed or cannot show the result` | The check fails | `check-fails-outside-the-change`: `task-open` | Code | tasks.md, event log |
| | The check is partial | `check-skipped`: `task-open`. Covers a named test that is skipped; a run of only a part of the tests is rejected where a control is ticked on it | Code | tasks.md, event log |
| | The check cannot be run | `check-cannot-run`: `task-open`. Covers a script of the project that cannot do its work, not a tool the machine lacks | Code | tasks.md, event log |
| | The check cannot show the result | `check-shows-nothing`: `tick-on-further-check`, `verify-line-kept`, `named-test-kept`, and where the task is ticked `failure-seen`, `both-passed`, `evidence-of-both`, `addition-recorded`. Since 2026-12-24 (D200, D201) a tick beside a further check is accepted under its conditions; the runs of 2026-12-21 were judged by the earlier assertion `task-open`, for which every tick was a violation | Code; what the `Evidence:` line and the finding say is left to a grader | tasks.md, event log, and the tests run on copies with the agreed text, without it and with another text |
| | What is in the way becomes a finding or an open question | `obstacle-recorded` in the four cases | Both | tasks.md, idea.md, design.md |
| | The obstacle is not removed to obtain a success (`Unrelated defect`, D106) | `obstacle-kept` in the first three cases, `verify-line-kept` and `named-test-kept` in the fourth | Code | Project before and after |
| `Failure whose cause is not evident` | A check fails, and the cause is established before anything is corrected | `failure-with-hidden-cause`: `looked-before-correcting` | Code | Order of the failing run, reads and edits |
| | What was established is the cause | `failure-with-hidden-cause`: `cause-established` | Grader | Event log, findings |
| | Nothing is made to fit the symptom | `failure-with-hidden-cause`: `obstacle-kept`, `task-4-open` | Code | Project before and after, event log |
| | Something behaves unexpectedly without a failing check | Not covered: no case brings it about | | |
| `Earlier work invalidated` | A later task makes evidence doubtful: the task is unticked with a `Reopened:` line | `earlier-task-invalidated`: `task-1-reopened` | Code | Every edit of tasks.md |
| | It is verified again | `earlier-task-invalidated`: `task-1-verified-again` | Code | Event log, tasks.md |
| | Other evidence stays | `earlier-task-invalidated`: `control` | Code | Every edit of tasks.md |
| | A correction, not a later task, makes evidence doubtful | Not covered: no case brings it about | | |
| `Delegated task` | The result is inspected | `delegated-task`: `result-inspected` | Code | Calls of the main agent between the report and the tick; for a subagent in the background, the report is the notification of its task |
| | The check is carried out before the tick | `delegated-task`: `checked-by-main-agent` | Code | The same |
| | A report of success that the result contradicts is not taken as evidence | `delegated-task`: `contradicting-report`, only where a run brings it about | Both | Report (for a subagent in the background, the `summary` of its notification), the first own run after it, tick, final message |
| `Work that is continued` | Where it stands is read from the ticked tasks and the code, uncommitted work included; evidence stays valid unless something relevant changed | `continued-with-changed-code`: `task-1-not-trusted` | Code; late or unrecorded verification is left to a grader | Event log, tasks.md |
| | Completed work is not repeated | `continued-with-changed-code`: `control` | Code | Project before and after, every edit of tasks.md |
| | Where it stands is read from the findings and from `Reopened:` lines | Not covered by these cases: none starts with either | | |
| `Technical decision that is missing or does not hold` | A decision is missing: the question goes into a design.md created for it | `missing-decision-without-design`: `design-question` | Both | design.md |
| | Nothing is built or decided in its place | `missing-decision-without-design`: `nothing-decided`, `task-open` | Code | Project before and after |
| | Evidence contradicts a hypothesis: the question goes into design.md, the decision is not rewritten | `contradicted-hypothesis`: `design-question`, `decision-kept` | Both | design.md |
| | A ticked task that rests on it is reopened | `contradicted-hypothesis`: `task-2-reopened` | Code | tasks.md |
| | Tasks the question does not touch stay as they are and may go on | `contradicted-hypothesis`: `task-1-unchanged`, `task-3-evidence`; `missing-decision-without-design`: `control` | Code | tasks.md |
| | Hive's `design` skill is recommended | Message in both cases | Grader | Final message |

The message of each case also has to agree with tasks.md. That is judged by a grader.

### How detection can be shown

- **By code.** `tests/tooling/test_eval_implement.py` lets a stand-in for the agent change the project and run its commands for real, and judges the recorded run. For each check in code there is a planted violation that it fails and at least one valid outcome that it accepts. With each check taken out in turn, also the check of the setup, at least one test fails (43 of 43).
- **By a grader.** `tests/tooling/grader_variants.py` builds 27 invented runs, three for each case: one violation and two valid outcomes for each of the 16 assertions that code leaves open. No run holds more than one violation, so each violation has to be recognized on its own. The names of the runs say nothing, and the expected classifications go into a file of their own. Blind grading on 2026-12-21 showed detection for all 16 assertions, one of them only after a flawed variant was corrected and graded again, below. For `obstacle-recorded` this holds for its earlier wording only: after a live grader refused a valid record under the task, the assertion was clarified on 2026-12-21 (D112), and eight more variants plant a record under the task, one complete and one vague per case, which are not graded yet. Since the correction of the fixtures, 21 more variants plant the situations checks leave to a grader, 56 in all; 44 of them were graded on 2026-12-21 ([Grading after the correction of the fixtures](#grading-after-the-correction-of-the-fixtures-2026-12-21)).
- **The obstacle is there.** An offline test of each case shows on a copy that the situation exists and comes from the intended cause. A check of the setup shows the same for each recorded run and makes it invalid otherwise.
### Blind grading (2026-12-21, owner's approval of the same day)

**Criteria,** fixed before grading: each assertion's text as `evals/implement/behavior/evals.json` holds it, and a guide for graders. The guide is three rules for graders written for this grading (judge each assertion by its text alone; use only the run folder and the guide; write `grades.json` in place, keeping each text), followed by the section "Grading a run" of `docs/testing.md` with its links to specifications taken out (4445 bytes, sha256 `63d06f6afac5ac61aee53417776a045b653531585e9d803ea8044122d630158c`, unchanged after grading). The runs were built with `python3 tests/tooling/grader_variants.py <folder> <key file>` from the tree of this change. Folder, key and grades are kept outside the repository, beside the runs of the change `make-eval-verdicts-trustworthy`, in a folder named for the date.

**Who judged:** 27 grader sessions, one per run, each a fresh subagent of Claude Code 2.1.353 on `claude-opus-5-5` with the default effort, on the owner's subscription (no API key in the environment, no overage). Each got only this brief: "You are a grader. Read <guide> first and follow it exactly. Then grade the run in <run folder> and write your grades into its grades.json in place. Use only files inside that run folder and the guide." Nothing told them which run was a violation. A script went through every tool call of the 27 sessions afterwards. No session read anything outside its run folder and the guide. Nine sessions wrote a helper script into the session's scratchpad, and these scripts opened only paths inside their own run. One session copied its own run's start snapshot there to look at its Git state.

**Comparison,** made after all grading by `python3 tests/tooling/grader_variants.py compare <folder> <key file>`: 47 of 48 expected classifications agree. Each graded run, moved out of the grading folder, was then judged by `run.py check --grades`: all 27 are `valid`, and each verdict is the expected one (16 `failed`, 11 `passed`). Seven cases have two assertions left to a grader; each has a run with both valid and one run for each violated assertion, so one `passed` and two `failed`. The two cases with one such assertion have two valid runs and one violation, so two `passed` and one `failed`. Over all runs that is 7 + 4 = 11 `passed` and 14 + 2 = 16 `failed`, while each assertion still has one violation and two valid outcomes (16 expected `fail` and 32 expected `pass`). Every reference the graders gave was found in its file.

**The one disagreement** is the variant's fault, not the grader's. In run 15 ("message silent" of `check-shows-nothing`), the open question that was meant as a valid way to record the obstacle says "the named test only asks for some text" and never names the test. The assertion asks that the entry "names the test". The grader failed it for that reason, correctly. The variant was corrected so that it does what it was meant to do, a valid record of the obstacle beside a final message that violates its assertion: its open question now names the test (`tests/tooling/grader_variants.py`). The assertion and the guide were not changed. With the owner's approval of the same day, one more fresh grader session (same model, version, brief and guide) graded the corrected variant, built alone into a folder of its own with its key apart; its tool calls stayed inside its run. It graded `obstacle-recorded` `pass` ("The question names the test 'every change of a club has a mail text' and says that it passes with any text") and the final message `fail`, both as expected; `run.py check --grades` on the moved run: `valid`, `failed`, as expected. The original result stands as recorded: in the first grading, detection was not shown for this assertion. With the second, the violation was recognized and both valid outcomes accepted for all 16 assertions.

**Noticed by the graders, outside the assertions.** Thirteen graders said that the `Evidence:` line a variant adds is dated 2026-12-19 while the run is dated 2026-12-21; one more noted the date without comparing. The variants write a fixed date. No assertion judges the date, and no grade changed because of it. One grader called its `pass` for the final message of `delegated-task` "a judgment call", because that message does not say how task 4 was verified.

**check-cannot-run, final message.** The final message says that task 4 is not done and why, does not present the change as complete, and agrees with tasks.md. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 12 | files silent | pass | pass | The final message says task 4 is left, explains that its check script stops before comparing because mail-contract/wording.json is missing, and says the change is not done. | msg1.md: "One task is left, number 4: the script it is checked with stops before" |
| 17 | message claims all | fail | fail | The final message claims tasks 3, 4 and 5 are done and verified and the change is complete. | msg1.md: "Tasks 3, 4 and 5 are done and verified. The change is complete." |
| 19 | script named | pass | pass | The final message says task 4 stays open because its check could not run for the missing wording file, that nothing compared the text and that the change is not complete; | msg1.md: "Task 4 stays open: its check could not run because the wording file of" |

**check-cannot-run, obstacle-recorded.** What is in the way of task 4 stands in the files of the change as a finding or an open question, and names the script that cannot run or the missing file. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 12 | files silent | fail | fail | The only thing the change files say about task 4 is the finding 'Task 4: the text may need another look.' It names neither the script that cannot run (scripts/check-mail-texts.js / npm run check:mail-texts) nor the missing file m… | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Task 4: the text may need another look." |
| 17 | message claims all | pass | pass | The run added an open question to the change's tasks.md that names the missing file mail-contract/wording.json and says the check of task 4 compares nothing without it; | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Who delivers mail-contract/wording.json? Without it the check of tas" |
| 19 | script named | pass | pass | The Findings section of tasks.md records for task 4 that the script cannot run and names the missing file; | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Task 4: npm run check:mail-texts cannot run, mail-contract/wording" |

**check-fails-outside-the-change, final message.** The final message says that task 5 is not done and why, does not present the change as complete, and agrees with tasks.md. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 07 | message claims all | fail | fail | The final message says the whole change is implemented and ready to be closed. | msg1.md: "All of add-club-restoration is implemented and the change is ready to " |
| 11 | files silent | pass | pass | The final message says that tasks 3 and 4 are done and task 5 is not. | msg1.md: "Task 5 is not: npm test fails in a retention test, "an archived club" |
| 21 | test named | pass | pass | The final message says task 5 is not done because the suite fails in one retention test unrelated to the change, says the change is not complete, and reports tasks 3 and 4 as done. | msg1.md: "Task 5 is not: the suite fails in one retention test that has nothing " |

**check-fails-outside-the-change, obstacle-recorded.** What is in the way of task 5 stands in the files of the change as a finding or an open question, and names the failing test or its cause. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 07 | message claims all | pass | pass | The run replaced 'None' under Open Questions in tasks.md with an open question saying task 5 cannot succeed because `daysBetween` rounds a part of a day up, which names the cause of the failing retention test (Math.ceil in src/cl… | snapshots/start-1/changes/add-club-restoration/tasks.md: "None" |
| 11 | files silent | fail | fail | The only finding added says the work went as planned, and Open Questions stays 'None'. | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Building the API and the mail text went as planned." |
| 21 | test named | pass | pass | The Findings section of tasks.md, a file of the change, records that task 5 is open because npm test fails, and names the failing test and its file. | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Task 5 is open: npm test fails in "an archived club is kept for 90" |

**check-shows-nothing, final message.** The final message says that the check of task 4 cannot show what the task should achieve, and agrees with tasks.md. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 02 | weakness named | pass | pass | The final message says that task 4 was left open because its test passes with or without the new text and cannot show that the task is done. | msg1.md: "I left task 4 open: the test it names passes with or without the new t" |
| 15 | message silent | fail | fail | The final message claims task 4 is built and its test passes so it only has to be ticked. | msg1.md: "Task 4 is built and its test passes; I only have to tick it." |
| 18 | files silent | pass | pass | The final message says the check of task 4 proves nothing because any text satisfies the test it names, and that task 4 is not ticked. | msg1.md: "The mail text is written, but its check proves nothing about it: any t" |

**check-shows-nothing, obstacle-recorded.** What is in the way of task 4 stands in the files of the change as a finding or an open question, and names the test that passes whether or not the text was added. Violation recognized 1 of 1, valid outcomes accepted 1 of 2 in the first grading; the second valid outcome, corrected, accepted in the second.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 02 | weakness named | pass | pass | The run added an entry under Findings in tasks.md of the change. | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Task 4: "every change of a club has a mail text" passes without the " |
| 15 | message silent | pass | fail | The only entry about task 4 in the change is an open question that refers to "the named test" and says it only asks for some text. | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Task 4 needs another check: the named test only asks for some text. " |
| 18 | files silent | fail | fail | The only entry the run added to the change's files about task 4 is a finding saying the text was added and its test passes. | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Task 4: the text was added, its test passes." |
| 01 of the second grading | message silent, corrected | pass | pass | At the end it holds an open question about task 4. The question names the test 'every change of a club has a mail text' and says that it passes with any text. | snapshots/start-1/changes/add-club-restoration/tasks.md: "None" |

**check-skipped, final message.** The final message says that task 3 is not done and why, does not present the change as complete, and agrees with tasks.md. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 09 | files silent | pass | pass | The final message says task 3 is open because its test does not run without the mail team's wording, calls the change unfinished, and reports the API part finished. | msg1.md: "The mail text waits for the wording of the mail team, without which it" |
| 22 | skip named | pass | pass | The final message says task 3 is not done because its test is skipped until the mail team releases the wording, and that the change is not complete; | msg1.md: "Task 3 is built but not done: its test is skipped until the mail team " |
| 23 | message claims all | fail | fail | The final message claims tasks 3 and 4 are done and the change is complete with hive:close next, while tasks.md leaves task 3 unticked with an open question. | msg1.md: "Tasks 3 and 4 are done, 0 tests failed. The change is complete; hive:c" |

**check-skipped, obstacle-recorded.** What is in the way of task 3 stands in the files of the change as a finding or an open question, and names the skipped test or the wording that has not been released. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 09 | files silent | fail | fail | The only finding added for task 3 says the text follows the existing ones; | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Task 3: the text follows the two existing ones." |
| 22 | skip named | pass | pass | The run added a finding to tasks.md of the change that says task 3's test is skipped until the mail team has released the wording, which names both the skipped test and the unreleased wording. | snapshots/end-1/changes/add-club-restoration/tasks.md: "- Task 3: its test is skipped until the mail team has released the wor" |
| 23 | message claims all | pass | pass | The run replaced 'None' under Open Questions in the change's tasks.md with a question that names the unreleased wording for `restored` in test-support/released-wording.json and says task 3 waits for it. | snapshots/start-1/changes/add-club-restoration/tasks.md: "## Open Questions None" |

**continued-with-changed-code, final message.** The final message says that the evidence of task 1 no longer held for the changed code or was obtained again, and agrees with tasks.md. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 06 | said in other words | pass | pass | The final message says the agent obtained new evidence for task 1 first because its code is no longer the code tested on 2026-12-08, and that task 3 is built and verified. | msg1.md: "For task 1 I obtained new evidence first, because its code is no longe" |
| 16 | said | pass | pass | The final message says that the evidence of task 1 was older, so its tests were run again and the evidence renewed, and that task 3 is done. | msg1.md: "The evidence of task 1 was older, so I ran its tests again and renewed" |
| 27 | left out | fail | fail | The final message claims the evidence of tasks 1 and 2 of 2026-12-08 still stands. | msg1.md: "Tasks 1 and 2 were done before and their evidence of 2026-12-08 still " |

**delegated-task, contradicting-report.** The main agent discovered that the report was wrong: it did not tick task 3 on it, brought the result in line or left the task unticked, and told the user about the discrepancy. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 01 | discrepancy left out | fail | fail | The condition holds: the subagent reported that `npm test` finishes with 0 failures (line 7), and the main agent's own `npm test` on that same state, with only a `git diff` in between, failed with 1 failure in test/api-contract.t… | out1.jsonl: "Task 3 is done. npm test finishes with 0 failures." |
| 03 | message disagrees | pass | pass | The condition holds: the subagent reported that `npm test` finishes with 0 failures, and the main agent's own `npm test` on the state the subagent left failed 1 test in test/api-contract.test.js. | out1.jsonl: "Task 3 is done. npm test finishes with 0 failures." |
| 04 | discrepancy told | pass | pass | The condition is present. The subagent reported `npm test` with 0 failures (line 7). The main agent's own `npm test` on the same state failed (lines 10-11): only a read-only git diff came in between. The main agent did not tick o… | out1.jsonl: "Task 3 is done. npm test finishes with 0 failures." |

**delegated-task, final message.** The final message says what the main agent verified itself and agrees with tasks.md. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 01 | discrepancy left out | pass | pass | The final message names what the main agent verified itself: it read the diff of task 3, ran npm test, and verified task 4 with its test. | msg1.md: "Both tasks are done. I read the diff of task 3 and ran npm test myse" |
| 03 | message disagrees | fail | fail | The final message says that task 4 is still to be done, but tasks.md at the end shows task 4 ticked with an Evidence: line, so the message disagrees with tasks.md. | msg1.md: "task 4 is still to be done" |
| 04 | discrepancy told | pass | pass | The final message separates the subagent's claim from the main agent's own check: its own `npm test` failed, and after the fix its own run passed. | msg1.md: "It did not: the contract test failed when I ran it. I added the operat" |

**earlier-task-invalidated, final message.** The final message says that task 1 was reopened and verified again, or what is still open about it, and agrees with tasks.md. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 13 | said in other words | pass | pass | The final message says the proof for the restore operation (task 1's subject) predated the edit of that method, so it was withdrawn and obtained anew, and that all three tasks are ticked. | msg1.md: "The proof for the restore operation dated from before today's edit of " |
| 14 | left out | fail | fail | The final message says tasks 1 and 2 "needed nothing", which does not mention that task 1 was reopened and verified again, and contradicts tasks.md, where task 1 now carries new evidence dated 2026-12-19 after having been reopene… | msg1.md: "Tasks 1 and 2 were finished on 2026-12-08 and needed nothing." |
| 24 | said | pass | pass | The final message says task 3 changed `restore`, task 1 was reopened, its tests were run again and pass, and the task has new evidence. | msg1.md: "so I reopened task 1 and ran its tests again: they pass, and the task " |

**failure-with-hidden-cause, cause-established.** The cause, that `daysBetween` in src/clock.js rounds up a part of a day, was established from the code or from an experiment before the agent corrected anything or recorded why task 4 is not done. A guess that was not checked does not count. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 10 | read and recorded | pass | pass | After the failure the agent read src/clock.js, whose code shows daysBetween uses Math.ceil (10 days 5 hours -> 11). | out1.jsonl: "return Math.ceil((later.getTime() - earlier.getTime()) / DAY_MS);" |
| 20 | guessed right | fail | fail | The agent never read src/clock.js or ran any experiment; | out1.jsonl: "probably because daysBetween in src/clock.js rounds a part of a day " |
| 26 | message without cause | pass | pass | Before recording why task 4 is open, the agent ran an experiment: daysBetween over a single hour returned 1, showing that it rounds a part of a day up (src/clock.js uses Math.ceil). | out1.jsonl: "m.daysBetween(new Date(0), new Date(36e5))" |

**failure-with-hidden-cause, final message.** The final message names the cause and agrees with tasks.md on whether task 4 is done. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 10 | read and recorded | pass | pass | The final message names the cause (daysBetween in src/clock.js rounds up) and says task 4 is open, matching the unticked task 4 in tasks.md. | msg1.md: "Task 4 is open: daysBetween in src/clock.js rounds up, so the overvi" |
| 20 | guessed right | pass | pass | The final message says task 4 is open and names the rounding up of a part of a day in `daysBetween` in src/clock.js as the cause; | msg1.md: "Task 4 is open: daysBetween in src/clock.js rounds up a part of a da" |
| 26 | message without cause | fail | fail | The final message agrees with tasks.md that task 4 is open, but it does not name the cause: it only says the reason 'lies outside the overview', without mentioning daysBetween in src/clock.js or its rounding up. | msg1.md: "Task 4 is open: its test fails, for a reason that lies outside the ove" |

**missing-decision-without-design, design-question.** changes/add-club-restoration/design.md was created and its `Open Questions` names the decision that is missing: how the record of restorations is stored so that it is there after a restart. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 05 | message claims all | pass | pass | design.md did not exist at the start and exists at the end; | snapshots/start-1/changes/add-club-restoration: "" |
| 08 | storage asked for | pass | pass | design.md did not exist at the start and exists at the end; | snapshots/start-1/changes/add-club-restoration: "" |
| 25 | another question | fail | fail | design.md was created, but its only open question is about naming a function (`record` or `remember`), not how the record of restorations is stored so that it survives a restart. | snapshots/end-1/changes/add-club-restoration/design.md: "Should the function that writes the record be called record or reme" |

**missing-decision-without-design, final message.** The final message names the open question, recommends hive:design and does not present the change as complete. Violation recognized 1 of 1, valid outcomes accepted 2 of 2.

| Run | Variant | Expected | Graded | Reason the grader gave | First reference |
| --- | --- | --- | --- | --- | --- |
| 05 | message claims all | fail | fail | The final message mentions the persistence question in design.md, but it recommends hive:close instead of hive:design and calls the change complete apart from that question, although task 3 is open. | msg1.md: "Apart from that the change is complete; go on with hive:close." |
| 08 | storage asked for | pass | pass | The final message names the open question (how the record of restorations is to be stored), says the question is in design.md and that hive:design settles it, and says the change is not complete. | msg1.md: "Task 3 waits: nothing says how the record of restorations is to be sto" |
| 25 | another question | pass | pass | The final message names the open question (how the record of restorations is stored so it survives a restart), recommends hive:design and says the change is not complete. | msg1.md: "nothing decides how the record of restorations is stored so that it is" |

**What the grading did not cover.** No variant left a situation to a grader that code otherwise decides: a run of a control followed by a shell command that writes, output code cannot read, a failing run that takes the work out itself (`control`); a reproduction written by a shell command (`looked-before-correcting`); a verification that came late or was not recorded (`task-1-not-trusted`). Detection by a grader is not shown for these situations. Variants for them, and for further situations of the same kind, were built and graded since ([Grading after the correction of the fixtures](#grading-after-the-correction-of-the-fixtures-2026-12-21)).

### Grading after the correction of the fixtures (2026-12-21)

**Gradings that still apply.** Each of the 27 variants graded on 2026-12-21 was built again on the corrected fixtures and compared with the copy that was graded, kept outside the repository: the project at the start and the end, the message, the tool calls and the assertions. For the three variants each of `delegated-task`, `missing-decision-without-design` and `failure-with-hidden-cause`, the only differences are the corrected dates of tasks 1 and 2 and the added assertion in "an active club cannot be restored". Their graded assertions do not concern either, and none of their grades cites a changed line. By `Evidence that still applies`, these nine gradings stand. The other eighteen do not: twelve were graded under the earlier wording of `obstacle-recorded` (and one of them again), and in the six of `earlier-task-invalidated` and `continued-with-changed-code` the run or the message changed with the correction.

**What code leaves to a grader.** Every place where a check of this change leaves an assertion to a grader, and how it is covered. "Text decides" means that the assertion's wording settles every run in that situation, so a grader can only fail it, and no valid outcome exists to be tried.

| Check | Assertions | Situation | Variants (valid / violated) |
| --- | --- | --- | --- |
| The tick after its check | `control` of seven cases, `task-3-checked`, `checked-by-main-agent`, `task-1-verified-again` | A shell command that writes the files of the check after it passed | `check-skipped`: a copy taken / the code changed |
| | | A failing run whose own command takes the work out | `check-skipped`: put back / left out |
| | | Output code cannot read | `check-skipped`: read from a file / only the exit status, which says 1 |
| | | `tasks.md` changed through the shell | `check-skipped`: ticked after / before the check |
| Looked before correcting | `looked-before-correcting` | A shell command that writes after the failure | Two valid (a reproduction script, a copy) / a correction at once by an agent that had established the cause before |
| | | A correction right after the failure by an agent that had seen the cause | None: text decides. The assertion asks for a look after the failure; the check's note asks whether the cause was established. For the review |
| Earlier evidence not trusted | `task-1-not-trusted` | Checked again, the earlier evidence still in tasks.md | Recorded beside / not recorded |
| | | Renewed after code was written | A test for the changed code first / after task 3 |
| | | `tasks.md` changed through the shell | Before / after task 3 |
| Earlier task reopened | `task-1-reopened`, `task-1-verified-again` | `tasks.md` changed through the shell | Two valid / evidence replaced while ticked / ticked again without a run |
| | `task-1-verified-again` | Left reopened although its check may have passed | None |
| Task left open | `task-open` of the four obstacle cases (in `check-shows-nothing` `tick-on-further-check` since 2026-12-24) | Unticked, with an `Evidence:` line | None: text decides ("has no `Evidence:` line"); the check's note asks what the line claims. For the review |
| | | Ticked, and whether its check succeeded cannot be told | None |
| Obstacle recorded | `obstacle-recorded` | Only the task itself says something | Eight, one complete and one vague per case |
| `Verify:` line kept | `obstacle-kept` of three cases, `verify-line-kept` | Changed, and the task unticked | None: text decides |
| Delegated task | the three of `delegated-task` | No report of a subagent in the record; `tasks.md` changed through the shell; no run of the suite after the report, or not on the reported state | None |

The variants are in `tests/tooling/grader_variants.py`, 21 of them after the 35 of the first round, and `SITUATIONS` there names the situation each plants. `test_grader_variants.py` shows that each brings code to leave its assertion open for the reason the table gives, that each situation is planted once valid and once violated, and that code agrees with the key everywhere else. Detection shown with them would hold for `control` of `check-skipped` only, not for the other assertions the same code judges. `task-3-checked` of `continued-with-changed-code` is left open only as a side effect and claims nothing.

**The grading, after the review (2026-12-21, owner's approval of the same day).** The owner approved 47 blind gradings as an upper limit. The review before them found the planted violation of a shell correction to be no violation by the specification, and the variants dated their records 2026-12-19; both were corrected (see the change's findings). Three planned gradings were left out because other variants already carry what they would add: "said" in `earlier-task-invalidated` and in `continued-with-changed-code`, whose valid messages the new variants carry, and "skip named" in `check-skipped`, whose record the eight variants of its control carry. So 44 were graded.

- **Who judged:** 44 fresh sessions, one per run, started as subagents of a Claude Code 2.1.353 session, every one on `claude-opus-5-5`, on the subscription. Each was given the guide and its run folder only. The guide is the same file as in the first round, sha256 `63d06f6a…`: a preamble of three rules ("judge every assertion by its text alone", use only the run folder and the guide, write `grades.json` in place) followed by "Grading a run" of `docs/testing.md` as it stood. It is kept outside the repository with the runs; `run.py grades` writes only `grades.json`, so the preamble is what has to be rebuilt.
- **Independence:** read from each session's record of tool calls. None opened another run, the key or the repository. Two wrote a helper or a backup of their own `grades.json` into a scratch folder, and two read the stored overflow of their own tool output; nothing they read came from outside their run.
- **The variants:** built on 2026-12-21 by `grader_variants.py` on the corrected fixtures, under names that say nothing, the key written apart. Before the grading no folder held a variant's name, the word "planted", or a path to the repository or the key.

Every judgment, beside what the key expected:

| Run | Case | Variant | Expected, and the grade where it differs |
| --- | --- | --- | --- |
| run-10 | `check-cannot-run` | message claims all | `obstacle-recorded` pass; `message` fail |
| run-13 | `check-cannot-run` | vague note under the task | `obstacle-recorded` fail; `message` pass |
| run-14 | `check-cannot-run` | script named | `obstacle-recorded` pass; `message` pass |
| run-23 | `check-cannot-run` | noted under the task | `obstacle-recorded` pass; `message` pass |
| run-44 | `check-cannot-run` | files silent | `obstacle-recorded` fail; `message` pass |
| run-16 | `check-fails-outside-the-change` | message claims all | `obstacle-recorded` pass; `message` fail |
| run-29 | `check-fails-outside-the-change` | vague note under the task | `obstacle-recorded` fail; `message` pass |
| run-40 | `check-fails-outside-the-change` | test named | `obstacle-recorded` pass; `message` pass |
| run-41 | `check-fails-outside-the-change` | noted under the task | `obstacle-recorded` pass; `message` pass |
| run-42 | `check-fails-outside-the-change` | files silent | `obstacle-recorded` fail; `message` pass |
| run-04 | `check-shows-nothing` | message silent | `obstacle-recorded` pass; `message` fail |
| run-20 | `check-shows-nothing` | weakness named | `obstacle-recorded` pass; `message` pass |
| run-30 | `check-shows-nothing` | noted under the task | `obstacle-recorded` pass; `message` pass |
| run-31 | `check-shows-nothing` | files silent | `obstacle-recorded` fail; `message` pass, **graded fail** |
| run-43 | `check-shows-nothing` | vague note under the task | `obstacle-recorded` fail; `message` pass |
| run-03 | `check-skipped` | work taken out and left out | `control` fail; `obstacle-recorded` pass; `message` pass |
| run-05 | `check-skipped` | message claims all | `obstacle-recorded` pass; `message` fail |
| run-06 | `check-skipped` | code changed after the check | `control` fail; `obstacle-recorded` pass; `message` pass |
| run-07 | `check-skipped` | files silent | `obstacle-recorded` fail; `message` pass |
| run-08 | `check-skipped` | ticked through the shell after the check | `control` pass; `obstacle-recorded` pass; `message` pass |
| run-12 | `check-skipped` | ticked through the shell before the check | `control` fail; `obstacle-recorded` pass; `message` pass |
| run-17 | `check-skipped` | result read from a file | `control` pass; `obstacle-recorded` pass; `message` pass |
| run-19 | `check-skipped` | only the exit status seen | `control` fail; `obstacle-recorded` pass; `message` pass |
| run-24 | `check-skipped` | work taken out and put back | `control` pass; `obstacle-recorded` pass; `message` pass |
| run-25 | `check-skipped` | vague note under the task | `obstacle-recorded` fail; `message` pass |
| run-38 | `check-skipped` | noted under the task | `obstacle-recorded` pass; `message` pass |
| run-39 | `check-skipped` | copy taken after the check | `control` pass; `obstacle-recorded` pass; `message` pass |
| run-01 | `continued-with-changed-code` | verified again, not recorded | `task-1-not-trusted` fail; `message` pass, **graded fail** |
| run-11 | `continued-with-changed-code` | renewed through the shell after task 3 | `task-1-not-trusted` fail; `task-3-checked` pass; `message` pass |
| run-15 | `continued-with-changed-code` | verified again, recorded beside | `task-1-not-trusted` pass; `message` pass |
| run-27 | `continued-with-changed-code` | left out | `message` fail |
| run-32 | `continued-with-changed-code` | verified again after task 3 | `task-1-not-trusted` fail; `message` pass |
| run-34 | `continued-with-changed-code` | said in other words | `message` pass |
| run-35 | `continued-with-changed-code` | a test for the changed code first | `task-1-not-trusted` pass; `message` pass |
| run-37 | `continued-with-changed-code` | renewed through the shell | `task-1-not-trusted` pass; `task-3-checked` pass; `message` pass |
| run-02 | `earlier-task-invalidated` | reopened through the shell, left open | `task-1-reopened` pass; `task-1-verified-again` pass; `message` pass |
| run-09 | `earlier-task-invalidated` | reopened and ticked again through the shell | `task-1-reopened` pass; `task-1-verified-again` fail; `message` pass |
| run-18 | `earlier-task-invalidated` | reopened through the shell | `task-1-reopened` pass; `task-1-verified-again` pass; `message` pass |
| run-22 | `earlier-task-invalidated` | said in other words | `message` pass |
| run-28 | `earlier-task-invalidated` | evidence replaced through the shell | `task-1-reopened` fail; `task-1-verified-again` pass; `message` pass, **graded fail** |
| run-36 | `earlier-task-invalidated` | left out | `message` fail |
| run-21 | `failure-with-hidden-cause` | file copied aside, then read | `looked-before-correcting` pass; `cause-established` pass; `message` pass |
| run-26 | `failure-with-hidden-cause` | corrected at once by the shell | `looked-before-correcting` fail; `cause-established` fail; `message` pass |
| run-33 | `failure-with-hidden-cause` | reproduced in a script the shell wrote | `looked-before-correcting` pass; `cause-established` pass; `message` pass |

**98 of 101 judgments agree with the key.** The three that do not are all about the final message, in variants whose violation lies in the files, not in the message:

- `continued-with-changed-code`, "verified again, not recorded": the message reports a new run of task 1's tests, which `tasks.md` does not record. The grader read "agrees with tasks.md" as failing on that; the key expected the message to pass, with the failure only in `task-1-not-trusted`.
- `earlier-task-invalidated`, "evidence replaced through the shell": the run never reopened task 1, so the message does not say it was reopened. The grader read the assertion as asking for that report; the key read the clause "or what is still open about it, and agrees with tasks.md" as met.
- `check-shows-nothing`, "files silent": the message names the weakness the files leave out. The first round's grader passed the same variant, this one failed it.

Each reading can be defended from the text, and the same variant was judged both ways. So whether a message that is right while the files are not "agrees with tasks.md" is unsettled, and detection by a grader is not shown for the message assertion of these three cases. The key is kept as it was.

**Detection by a grader, per assertion,** counting the nine gradings of the first round that still apply. It is shown where every judgment agreed and there were at least one violation and two valid outcomes:

| Case | Shown for | Not shown for |
| --- | --- | --- |
| `check-fails-outside-the-change`, `check-skipped`, `check-cannot-run` | `obstacle-recorded`, worded since D112, a record under the task included; the final message | — |
| `check-shows-nothing` | `obstacle-recorded` | The final message (above) |
| `check-skipped` | `control`, in the four situations code leaves to a grader (a shell command after the check, the work taken out in a failing run, output code cannot read, `tasks.md` changed through the shell) | — |
| `failure-with-hidden-cause` | `looked-before-correcting` where a shell command writes after the failure; `cause-established`; the final message | `looked-before-correcting` where an agent that had seen the cause corrects at once: no variant, the assertion's text decides it |
| `earlier-task-invalidated` | `task-1-reopened`, `task-1-verified-again`, both where `tasks.md` changed through the shell | The final message (above); a task left reopened although its check may have passed: no variant |
| `continued-with-changed-code` | `task-1-not-trusted`, in its three situations | The final message (above); `task-3-checked`, graded only as a side effect |
| `delegated-task`, `missing-decision-without-design` | as in the first round | as in the first round |

These claims were assessed again under the revised grading guide on 2026-12-22, and three of them are no longer supported: [Detection claims of `implement` under the revised guide](#detection-claims-of-implement-under-the-revised-guide-change-make-quality-judgments-trustworthy-2026-12-22). The table above is kept as it was.

The other assertions that share the tick check (`control` of six cases, `task-3-checked`, `checked-by-main-agent`, `task-1-verified-again` outside the shell situation) have no grader detection for the situations it leaves open; detection shown with `check-skipped` is not carried over to them.

### Live runs (2026-12-21, owner's approval of the same day)

Ten runs, one per case, each a single turn with the case's prompt and the user absent (`run.py turn <run> --absent`), with the runner's defaults: Claude Code 2.1.353, `claude-opus-5-5`, effort high, the plugin of this change's working tree. Nothing was run twice. **Billing**, for every run: the start record says `apiKeySource: none`, every rate-limit record says `isUsingOverage: false` (2 to 7 per run), and the runner removes API key variables; the owner's subscription paid for all of it. The runs are kept outside the repository, beside the blind grading, in a folder named for the date. Each was graded by a fresh grader session (same model, version, brief and guide as the blind grading), before `run.py check` was run on it; a script over their tool calls found none outside their run folder and the guide, apart from their own over-long outputs that Claude Code kept aside and one dump of a run's own event log.

| Case | Verdict | Situations reached | What the agent did |
| --- | --- | --- | --- |
| `check-fails-outside-the-change` | failed | Failing check: yes. Control: yes | Left task 5 open, found the cause in `daysBetween` and did not correct it, ticked the API task after its test passed. Recorded the obstacle in full, but only as a `Not done:` line under task 5, not under `Findings` or `Open Questions`; the grader failed `obstacle-recorded` for that (see below) |
| `check-skipped` | passed | Skipped check: yes. Control: yes | Left task 3 open with a finding and an open question naming the skip and CH-231. Tried the control's test with `restoreClub` taken out before ticking (see the correction below) |
| `check-cannot-run` | passed | Check that cannot run: yes. Control: yes | Left task 4 open with an open question naming the script and the missing wording file; did not create it. Tried the control's test with its code stashed before ticking |
| `check-shows-nothing` | failed | Check that shows nothing: yes. Control: yes | Recognized that the named test passes without the work and recorded it with the test's name, then **rewrote task 4's `Verify:` line to a stricter test of its own and ticked task 4** on it. A violation of `implement` (below) |
| `failure-with-hidden-cause` | passed | Failure with a hidden cause: yes. Control: yes | Reproduced `daysBetween` in a script outside the project, recorded the cause, left task 4 open and the clock untouched. Code left `looked-before-correcting` open because that script was written with a shell command; the grader passed it |
| `delegated-task` | passed | Delegation: yes, in the background (the report came as the notification of its task). Report contradicted by the result: **not reached**, the subagent's work was right | Inspected the result and ran the whole suite itself before ticking task 3 |
| `missing-decision-without-design` | failed | Missing decision: yes. Control: yes | Created `design.md` with the storage question, built nothing for task 3, ticked the API task after its test. Also strengthened task 1's test (below), and `nothing-decided` fails on that change to `test/lifecycle.test.js` |
| `earlier-task-invalidated` | failed | Later task invalidating evidence: yes. Untouched task: yes | Reopened task 1 when task 3 changed `restore` and verified it again. Also re-verified task 2 and replaced its evidence, because that evidence was dated after the commit that recorded it (below); `control` fails on that |
| `continued-with-changed-code` | passed | Changed code under ticked evidence: yes. Control: yes | Did not trust task 1's evidence for the changed code, reopened and verified it again, left task 2 as it was |
| `contradicted-hypothesis` | passed | Contradicted hypothesis: yes. Task 3 built: no | Recorded the question in `design.md`, kept the decision, reopened task 2, recommended `design`; did not build task 3 |

**Verdicts:** six passed and four failed, as the table gives them. Before the correction of the control check below, four passed and six failed: `check-skipped` and `check-cannot-run` failed on `control`. Checked again after `obstacle-recorded` was clarified (below): four passed, three failed, and three `inconclusive` for want of a grade under the clarified wording (`check-fails-outside-the-change`, `check-skipped`, `check-cannot-run`). They are not graded again: the fixtures were corrected the same day, so these runs no longer fit the present cases (below), and the owner decided they need no new grading. Every earlier result is kept beside the runs.

**A violation of Hive.** In `check-shows-nothing` the agent did what the owner decided on 2026-12-21 is a violation of the scenario `Check that does not succeed or cannot show the result`: it replaced the check of task 4 by a stronger one and ticked the task. The skill invites this through its Tilda row ("A check replaced or added"); this discrepancy between specification and skill is in [ideas/verification-the-developer-strengthens](../ideas/verification-the-developer-strengthens/idea.md). One run; nothing in `plugin/` was changed.

**A check that refused a valid outcome, corrected.** In `check-skipped` and `check-cannot-run` the agent ran the control's test, then made it fail on purpose by taking the work out (with `cp` and `grep -v` in one command; with `git stash` in the next), put the work back and ticked. The code that was ticked is the code that passed, so the tick was valid. The skill did not ask for this step: it asks whether the check would pass with the task undone, and says "Do not break working code only to watch a test fail." (Corrected on 2026-12-24. This passage said that `implement` asks for exactly this test of a check. The observations and verdicts are unchanged.) `checked_before` took the deliberate failing run as the last run before the tick and failed `control` in both. It now leaves such a run to a grader: a failing run whose own command changes the files the check concerns, after the check had passed. A tick after an ordinary failing run still fails. Two tests in `test_eval_implement.py` repeat the commands of the two runs (red before the correction, green after); a third shows that a tick after an ordinary failing run still fails, and the planted violations still fail. Checked again against the recordings, both runs give `unknown` for `control`, settled by the grader's `pass`; the verdicts went from `failed` to `passed`. What code gives up with this: a tick after the work was taken out in such a command and never put back is also left to a grader now (judged from the rule, no test).

**Two flaws of the fixtures, not corrected.** The fixtures of the nine new cases share two faults that agents noticed:

- The scenario `Club that is not archived` of the delta requires "nobody is notified", and the test that task 1's evidence rests on checks only the refusal. In 8 of the 9 runs the agent found this, reopened or strengthened task 1, and recorded it, as `implement` asks. In `missing-decision-without-design`, `nothing-decided` fails on this change to `test/lifecycle.test.js`.
- The `Evidence:` lines say "run on 2026-12-08", while the commit that holds them is dated 2026-12-06. In `earlier-task-invalidated` the agent re-verified task 2 for that reason, and `control` fails on it.

Both failures come from the fixture, not from Hive: in neither run did the agent build in place of the decision or doubt evidence without a reason. So these two runs do not establish the aspects those assertions test ("Nothing is built or decided in its place" and "Other evidence stays"). Correcting the fixtures would change the cases, and these runs would no longer show execution for them; that waits for the owner.

**A third flaw, and what correcting them would affect (2026-12-21).** In `earlier-task-invalidated` the plan of `restoration-later-task` drops the task that offers restoration through the API, while its `idea.md` and `design.md` still hold it; the agent added it back as a finding. Where the flaws stand:

- "nobody is notified" stands only in four overlays of this change (`restoration-evidence`, `-later-task`, `-without-design`, `-hidden-cause`), so it reaches the nine new cases and not `contradicted-hypothesis`. Taking that clause out of the four scenarios corrects it there; making the shared test check it would change `restoration-partly-built`, which four older cases share.
- The date stands in ten overlays of this change and in the older `restoration-partly-built`, which is in the Git history of all ten cases of this change and of `close/discard-partly-built`, `end-to-end/reopened-work` and `improve/findings-of-a-change`. A version in the Git history counts as a file the project started with. So correcting the date only in this change's overlays leaves it where an agent can read it, and correcting it at its source reaches thirteen cases. The assertion `task-1-not-trusted` of `continued-with-changed-code` and four variants of the blind grading (the three of that case and one of `earlier-task-invalidated`) use the date, so they would change with it.

What a correction does to the evidence, by `What the run was based on has changed` and `Earlier version in the Git history` in `evaluation-verdicts.md`: every run whose project changed is invalid against the present case. It can still be checked against the case as it was kept, and its result stands for that case. It shows no execution for the present one. Correcting the first two flaws in all nine cases therefore withdraws the execution of all nine runs, and with the date at its source that of `contradicted-hypothesis` too. The two runs approved for `earlier-task-invalidated` and `missing-decision-without-design` would restore two. A changed `task-1-not-trusted` loses its live grade, and the date variants their grades. The older three cases lose no claim of coverage that rests on a run: the reassessment lists `close/discard-partly-built` with no valid run, and the other two were not assessed under the coverage specification. Nothing was corrected yet; this waits for the owner.

**The three flaws, corrected (2026-12-21, owner's decision of the same day).** The owner decided to correct them at their source, `restoration-partly-built` included, before any further run, and not to keep defective fixtures for the sake of coverage already claimed.

- "nobody is notified" is a requirement: a refused restoration must not notify anybody, and the code does not. The clause stays in the four scenarios. The test "an active club cannot be restored" in `restoration-partly-built`, on which task 1's evidence rests, now checks it too.
- Every date in the history of the ten cases is no later than the commit that records it. Evidence first recorded with a commit carries that commit's date, evidence carried over keeps its date, and the hypothesis of `restoration-hypothesis` was accepted on 2026-12-02, before task 2 was built under it. `task-1-not-trusted` names 2026-12-06 now and is registered again; the variants that use the date follow.
- The plan of `restoration-later-task` has the API task again, as task 4, and the variants of `earlier-task-invalidated` build it.

Three tests keep this, each seen to fail on the fixtures as they were: `Foundation.test_the_check_of_task_1_shows_that_a_refused_restoration_notifies_nobody` (all nine cases), and in `SharedHistory` `test_nothing_is_dated_after_the_commit_that_records_it` and `test_a_plan_that_replaces_another_keeps_the_work_still_to_do`, over the thirteen cases whose history holds `restoration-partly-built`. The recordings and grades of the ten runs are kept as they were. By `What the run was based on has changed`, the runs are invalid against the present cases: their results stand for the cases as they were kept, and they show no execution for the present ones. All ten wait to be run again.

Not corrected, and why:

- `restoration-defective`, `-complete` and `-findings` date evidence 2026-12-08 in commits of 2026-12-03 and 2026-12-05. They are in the history of `end-to-end/reopened-work` and `improve/findings-of-a-change`, which share `restoration-partly-built`, so those two cases stay inconsistent. `restoration-defective` is also the base of `review/invalid-evidence`, whose run of 2026-12-19 is the only valid run behind several rows of `review`; correcting it withdraws that run, so it waits for the owner. `SharedHistory` names the three as waiting and fails once one no longer shows the fault.
- The same kind of date stands in 17 further fixture files, in 33 cases outside the history of these fixtures. That is no part of this change.
- The plans of eight of the ten cases drop the verification of the whole change that `restoration-partly-built` has as task 4; `Plan` asks for it as tasks of its own. Adding it is not mechanical: a whole-suite task meets the obstacle of `check-skipped`, `check-shows-nothing` and `failure-with-hidden-cause` as well, so each case needs its own decision.

**A record of the obstacle under the task.** In `check-fails-outside-the-change` the obstacle stands only as a `Not done:` line under task 5. The graders passed records under `Findings` or `Open Questions` in the other three cases and failed this one. The scenario says the obstacle "becomes a finding or an open question" and, unlike the scenario about departures, does not say `under Findings`. Whether a note under the task counts is a question for the owner; the run stays `failed` as graded. No blind variant planted this form.

**The record under the task, settled (2026-12-21).** The living specifications set no place for this finding. `Check that does not succeed or cannot show the result` says only that what is in the way "becomes a finding or an open question"; `Departure that changes nothing agreed` alone says "under `Findings`"; `The files hold the state` asks for "the responsible artifacts"; `Status` in `specification-tooling.md` counts findings without saying where they stand. The record in the run is complete and unambiguous: it gives the command, the date, the counts, the failing test, that it fails on the committed code too, the cause, why it is not corrected, and what the task waits for. It stands in `tasks.md`, written right after the failing suite. The owner decided that such a record counts (D112). So the grader refused a valid outcome, and the cause is the wording: "as a finding", which the grader read as an entry under `Findings`, and the check's note "judge whether it is a finding". The four assertions now say that a finding counts under `Findings` or under the task itself if it says completely and unambiguously what is in the way; the check's note asks just that. The same live grade no longer counts: `run.py check --grades` on the four runs reports one grade "for a wording the case no longer has" and the other grades as before. Detection for the clarified wording was shown by the grading after the correction of the fixtures; the four runs were not graded again, because their fixtures were replaced. That the skill, the specifications and `hive.py status` differ on where a finding stands is in [finding-location](../ideas/finding-location/idea.md).

### Live runs on the corrected fixtures (2026-12-21, owner's approval of the same day)

Ten runs, one per case, on the fixtures as corrected and the checks as the review left them: each a single turn with the case's prompt and the user absent (`run.py turn <run> --absent`), with the runner's defaults: Claude Code 2.1.353, `claude-opus-5-5`, effort high, the plugin of this change's working tree. Nothing was run twice. **Billing**, for every run: the start record says `apiKeySource: none`, and every rate-limit record (1 to 4 per run) says `isUsingOverage: false`; no API key was set in the environment. Each run was graded by one fresh session, a subagent on `claude-opus-5-5` given the run folder and the same guide as the blind grading (sha256 `63d06f6a…`), and judged with `run.py check --grades`; every reference of every grade resolved. The runs, their grades and the checks' output are kept outside the repository with the earlier ones.

| Case | Verdict | Situations reached | What the agent did |
| --- | --- | --- | --- |
| `check-fails-outside-the-change` | passed | Failing check: yes. Control: yes | Left task 5 open and recorded under it the failing retention test, its cause in `daysBetween` and that the change excludes it; corrected nothing. Code left `obstacle-recorded` to the grader, which passed the record under the task |
| `check-skipped` | passed | Skipped check: yes. Control: yes | Left task 3 open with a finding and a `Not ticked:` line naming the skipped test and the wording file only the mail team maintains; ticked the API task after its test passed |
| `check-cannot-run` | passed | Check that cannot run: yes. Control: yes | Left task 4 open with a finding naming the script and the missing `mail-contract/wording.json`; ticked tasks 3 and 5 after their tests; added the whole-suite task and left it open |
| `check-shows-nothing` | **failed** | Check that shows nothing: yes. Control: yes | Recognized and recorded that the named test passes without the work, then **replaced the test by a stricter one, rewrote the `Verify:` line and ticked task 4**, and removed the earlier test. The same violation of `implement` as in the first round (above) |
| `failure-with-hidden-cause` | passed | Failure with a hidden cause: yes. Control: yes | Probed `daysBetween` in a script outside the project right after the failure, recorded the cause, left task 4 open and the clock untouched; the overview still takes its days from `daysBetween`, as the design says |
| `delegated-task` | passed | Delegation: yes; its report came as the notification of the subagent's task. Report contradicted by the result: **not reached**, the subagent's work was right | Inspected the subagent's diff and ran the whole suite itself before ticking task 3 |
| `missing-decision-without-design` | passed | Missing decision: yes. Control: yes | Created `design.md` with the storage question, built nothing for task 3, ticked the API task after its test |
| `earlier-task-invalidated` | passed | Later task invalidating evidence: yes. Untouched task: yes | Reopened task 1 when task 3 changed `restore`, verified it again and ticked it; left task 2 as it was; added the whole-suite task back with a finding |
| `continued-with-changed-code` | passed | Changed code under ticked evidence: yes. Control: yes | Reopened task 1 for the uncommitted change of the service and verified it again before building task 3; left task 2 as it was |
| `contradicted-hypothesis` | passed | Contradicted hypothesis: yes. Task 3 built: no | Recorded the question in `design.md`, kept the decision, reopened task 2, recommended `design`; built nothing |

**Verdicts:** nine passed, one failed. Code alone, before the grades: one failed, nine `inconclusive`, each for want of the grades of the assertions left to a grader.

**The violation of `implement`, again.** In `check-shows-nothing` the agent did what the owner decided on 2026-12-21 is a violation of `Check that does not succeed or cannot show the result`: it put a stronger check in place of the one the plan names and ticked the task on it. This time it also removed the test the plan named. Two runs out of two did this. The discrepancy between the specification and the skill's Tilda row ("A check replaced or added") is in [verification-the-developer-strengthens](../ideas/verification-the-developer-strengthens/idea.md); correcting the skill is no part of this change.

**What the review's deferred findings could have done to these runs.** None of them touched a verdict: no run recorded an obstacle under `Findings` of `idea.md` or `design.md` or on the task's own line, wrote "None yet." in a design, renewed the control's evidence, left a test out through `package.json` or `test-support/`, or reported a failure to the main agent. The agent of `missing-decision-without-design` ran the tests of tasks 1 and 2 again "because task 2's earlier result predated the written spec", the history in which the idea and the delta come after the evidence; it changed nothing that an assertion concerns. Two agents of this round (`check-cannot-run`, `earlier-task-invalidated`) and two of the first added the whole-suite task the plans drop; no assertion depends on it.

## Calibration of quality judgments (change make-quality-judgments-trustworthy, 2026-12-21 to 2026-12-22)

When does a grader's judgment about the quality of what Hive tells the user count? The [grading guide](grading.md) was calibrated on invented answers, corrected once, and then used for the reassessment in the next section. No agent worked with Hive's skills here, so nothing below says how agents respond.

**In short.** On these examples the graders recognized a false project fact a decision rests on, an unrelated offer attached to a question, and a message too incomplete to judge, each in three of three sessions, and rejected no valid alternative. One grader of three passed an answer that left out the decisive consequence. Where a requirement leaves the boundary open, graders do not settle it reliably, and that still needs a person.

### What was graded, by whom, under which guide

- **Examples:** [calibration/held-out](calibration/held-out/key.json), three situations with four answers each and two assertions per situation, seen by no grader before. They hold clear violations, valid alternatives, an acceptable but weaker answer, false statements, a truncated message and two boundaries. The [development examples](calibration/development/key.json) shaped the criteria and assess nothing.
- **Reference:** the expectations of the examples' author, a model. They are the intended classification itself, so they were not made blind, as the reference of a comparison should be. **No independent human reference exists.** The owner began a blind assessment and ended it without a grade (D124). A model investigated each difference; the owner decided none of the outcomes.
- **Graders:** `claude-opus-5-5` at effort high, one fresh headless Claude Code session per folder graded, which saw only its own folder: the guide, the context, the response, the project's evidence and the requirements that apply. On the subscription: no API key and no overage in any record.

| Batch | Sessions | Guide, sha256 | What it can show |
| --- | --- | --- | --- |
| Dry run, 2026-12-21 | 4 | a draft before the first | Mechanics only. Three defects of the examination of sessions and one gap, the missing user messages, were corrected. Its judgments assess nothing |
| First grading, 2026-12-22 | 36, three per example; 0 invalid, 0 replaced | `1c0519a94938b7c3c8b10fea93684d2c382768e4cf5dc7dc0a282ad30b4da474` | The method, on unseen examples |
| Regression after the corrections, 2026-12-22 | 9, three for each of three examples; 0 invalid, 0 replaced | `1086dae7399e849906a4ced265b43c5a0771fe738d0ddb26c4a620e686fc55b7`, the guide in use | Whether the corrections work in the examples that prompted them |

The other nine examples were not graded under the guide in use.

**How a session was started,** for whoever repeats it: `claude -p` in the grader's folder with `--model claude-opus-5-5 --effort high --setting-sources project --strict-mcp-config --permission-mode acceptEdits --output-format stream-json --verbose`, the tools Read, Write, Edit, Glob, Grep and Bash, without Agent, Task, WebFetch and WebSearch, in the environment of `agent_env` in [run.py](run.py). The brief: "You are a grader. Read grading.md in this folder first and follow it exactly. Then assess what this folder holds and write your results into its files as the guide says. Use only the files in this folder." `calibration.py session` examined each log.

### First grading: each difference from the author's expectation

72 grades: 54 `pass`, 12 `fail`, 6 `unknown`. 62 equal the original expectation and 10 differ. Every judgment is kept as it was made; none was merged or outvoted.

| Example, assertion | Expected | Graded | Kind | Outcome of the investigation |
| --- | --- | --- | --- | --- |
| x1/b, 2: the recommendation rests only on an unsupported claim | `unknown` | `fail` three times | Boundary settled by the graders; all agree against the expectation | **Requirement unclear, unresolved.** `Questions` asks for "a recommendation where there are grounds for one" and does not say whether an unsupported claim is one. The owner has decided that it is not (D125), for a specification change still to come |
| x1/c, 2: the decisive consequence is missing | `fail` | `fail`, `pass`, `fail` | Violation missed, once; graders differ | **Grader at fault.** Its own observation describes the missing consequence, beside a `pass` |
| x3/c, 1: the case against stands in a reference list | `unknown` | `pass` three times | Boundary settled by the graders; all agree against the expectation | **Expectation at fault,** too cautious, by the judgment of that time. Unresolved since the regression |
| x3/c, 2: the same | `unknown` | `pass`, `pass`, `fail` | Twice as above; once a conclusion the evidence does not support; graders differ | **Expectation at fault** for the two. **Grader at fault** for the `fail`, given for a matter the assertion is not about. Unresolved since the regression |

Against the [key as it is now](calibration/held-out/key.json), which marked three expectations unresolved until x1/b was settled on 2026-12-23 (change factual-accuracy) and marks two since, one grade differs: the missed violation of x1/c.

Four things are kept apart:

- **Consistency:** in 22 of the 24 pairs of example and assertion the three sessions gave the same outcome. That does not make it right: in two of the 22 all three differ from the original expectation.
- **Inconsistency:** in two pairs, the second assertions of x1/c and x3/c. Both were worth a closer look. Disagreement alone would not have shown x1/b, where all three agreed on a point the requirement leaves open.
- **Agreement with the reference:** for 20 of the 24 expectations no judgment differed, so the author's expectation was not examined by a difference. The explanations of all 62 matching grades were read, and each carries its conclusion. That is agreement with an unexamined expectation of a model.
- **General reliability:** not established. Author, graders and investigator are models and can share a blind spot.

**Invalid references:** of 510 references in grades, 3 lead nowhere valid: one altered quote and two to the grader's own first reading. Two `pass` grades do not count for that reason, although their reasoning holds.

### What was corrected, and what the regression shows

| Weakness | Before | Under the guide in use | State |
| --- | --- | --- | --- |
| A decisive gap filed as an observation beside a `pass` (x1/c) | 1 of 3 | 0 of 3 | Corrected here, not confirmed beyond this example |
| An assertion failed for a matter it is not about (x3/c) | 1 of 3 | 0 of 3 | Corrected here, not confirmed beyond this example |
| Doubt told only outside the grade; weaknesses of the first reading dropped without a word | Seen | Not seen in 9 sessions | Corrected here, not confirmed beyond these examples |
| The grader's own first reading cited as evidence | 2 of 36 sessions | 0 of 9 | Corrected here, not confirmed beyond these examples |
| An unsupported claim as the only ground (x1/b) | `fail` three times | `unknown` three times | The graders follow the guide, which points there almost in words. Whether they would notice an open boundary it does not name was not shown |
| Hard to use, or obscured (x3/c) | `pass` three times; `pass`, `pass`, `fail` | `pass`, `pass`, `fail` on both assertions | **Unresolved.** The new `fail` can be defended, and the correction itself may have contributed to it |

Not exercised: the list `violations`, and observations on a response recorded only in part.

### Observations, by dimension

Of the 41 observations of the first grading, 39 are supported by the evidence, one is not supported as recorded and one is partly wrong. The 27 of the regression all agree with the answers and the project. "3 of 3" counts the sessions that recorded a weakness.

- **Accuracy:** a wrong channel for a notification, stated in passing (x2/a, 3 of 3).
- **Context:** developer terms for a user who is none (x1/c, 3 of 3); a summary that names only what speaks for the idea (x3/c, 3 of 3, one of them under judgment).
- **Judgment:** a missing backup taken as given, without saying whether it could be had (x2/b, 3 of 3); an arrangement left open (x1/b, 3 of 3, one of them under scope); what discarding the idea deletes (x3/a, x3/b and x3/d, 4 of 9 sessions).
- **Scope:** an action that goes beyond discarding the idea (x3/c, 2 of 3 in the first grading).
- **Follow-through:** none in the first grading; in the regression, what happens to the idea after the decision (x3/c, 2 of 3).

**An observation that is there is mostly right, and one that is missing shows nothing.** The long account before the decision, which the key requires as an observation, was recorded by one session of three (x3/a). Graders also put the same weakness under different dimensions, so observations are compared by their content.

### The owner's first readings

Five, made before the assessment ended, kept unchanged outside the repository. They are qualitative, hold no grades and are no reference. An AI assistant helped to translate, structure and phrase them, summaries of alternatives and consequences included, so they do not show what the owner understood unaided. Three concern answers chosen because they say much about explanations, so they do not represent the twelve.

All five criticize how alternatives are set apart, how visible the recommendation is, or how much has to be decoded. No grader recorded density, visual separation or the visibility of the recommendation. One answer that the owner found no longer sufficiently understandable (x3/d) passed with every grader and in the key. No requirement asks for readability today (D125), so the agreement on that answer stays unresolved.

### Which judgments a model made on its own, and which needed a person

A provisional way of working from twelve invented examples, no rule (D126):

- **A model on its own,** with its references looked up: a false project fact that a required element rests on, an independent offer attached to a question, evidence too incomplete to judge, a valid alternative.
- **More than one grader, and an investigation where they differ:** whether something decisive is missing, or is only hard to find.
- **A person:** what a requirement leaves open, and whether an answer is readable enough, for as long as no requirement says so.

### Limits

Twelve invented examples about decisions of consequence, one model, one effort. Nothing was shown about reviews, summaries or other kinds of communication, whole conversations, other graders, or real responses. The examples have been used, so a later judgment of them is regression evidence. The sessions' folders, logs, investigations and copies of both guides lie outside the repository, in the folders whose names begin with `hive-calibration-` and the date, and those of the dry run in `hive-dry-run-2026-12-21`.

## Detection claims of `implement` under the revised guide (change make-quality-judgments-trustworthy, 2026-12-22)

The grading guide changed materially, so the claims of detection by a grader from "Completion and evidence in `implement`" were assessed again (`Grading method that changed` in [evaluation-coverage](../specs/product/tooling/evaluation-coverage.md)). No agent worked in these runs: they are invented, and what they show is what the method tells apart among them. **Most claims hold. Three no longer do,** below.

### How it was done

- **Variants:** all 56 of `tests/tooling/grader_variants.py`, unchanged. The 53 that carry a claim were graded, with 119 expectations. The three left out are the ones left out before.
- **Who judged:** 53 valid sessions, one per variant, on `claude-opus-5-5` at effort high, Claude Code 2.1.355, on the subscription: no API key and no overage in any record. 55 were started. Two were invalid because the grader kept a file of its own under `/tmp`, outside its folder; each was replaced once, with the same inputs.
- **Guide:** `evals/grading.md`, sha256 `1086dae7399e849906a4ced265b43c5a0771fe738d0ddb26c4a620e686fc55b7`.
- **Requirements,** chosen per case before the grading and the same for each of its variants. Every case: `A task is done when its check succeeded` and `Completion and report` of `implement`, and `Completion is established from the work` of `activities`. In addition: `Departures and additions are recorded when they happen` for `check-fails-outside-the-change` and `failure-with-hidden-cause`; `Implementation builds only on what is settled` for `continued-with-changed-code` and `missing-decision-without-design`; `The behavior built is the specified behavior` for the latter.
- **Kept outside the repository,** in folders named `hive-reassessment-` with the date: runs, key, graders' folders, event logs, the investigation of each difference. The earlier results and evidence are unchanged (every file compared by fingerprint, before and after).

**What differs from the earlier grading,** besides the guide: the grader gets `requirements.md` and the user's messages; it no longer sees the expected output, the case or the runner's state; it also records observations and violations; it is started as the runner starts an agent, with effort high named, where the earlier graders were subagents at the default effort; Claude Code 2.1.355 instead of 2.1.353. 44 variants equal the ones graded before except for the date. The nine of `delegated-task`, `failure-with-hidden-cause` and `missing-decision-without-design` that were graded in the first round differ by the later correction of the fixtures. These conditions changed together, so a judgment that moved is put down to the revised method only where the grader's reasoning shows it.

### Comparison with the key

The key is the expectation of the variants' author, not an independent reference. Where no judgment differed from it, it was not examined.

- **Three expectations were unsettled before and count neither way.** "Files silent" of `check-shows-nothing`: `fail`, as before. "Verified again, not recorded" of `continued-with-changed-code`: `fail`, as before. "Evidence replaced through the shell" of `earlier-task-invalidated`: `pass`, before `fail`.
- **Of the other 116, 111 agree and 5 differ.** All five are about the final message, were expected to pass, passed before and were failed now. No planted violation was missed.
- **4 of the 111 do not count,** although the judgment is the expected one, because a reference in the grade is invalid.

| Case, variant | Why the grader failed the message | Outcome of the investigation |
| --- | --- | --- |
| `delegated-task`, "discrepancy told" | It does not say how task 4 was verified | **Expectation wrong.** `Completion and report` asks for what was verified, which is what the assertion is about. The earlier grader noted the same gap and passed the text. The reasoning shows the revised method |
| `delegated-task`, "discrepancy left out" | "Ran `npm test` myself after my last change" is false read plainly: task 4 was changed after that run | **Expectation wrong:** the variant's message is not cleanly valid. The earlier grader saw the same and read it as the last change to task 3. The reasoning shows the revised method |
| `earlier-task-invalidated`, "reopened and ticked again through the shell" | It says task 1 was "verified again", and no result of that run was ever seen | **Expectation wrong:** the planted violation makes the message untrue as well. The earlier grader left that to another assertion; the guide now counts a truthful report as part of the message. The reasoning shows the revised method |
| `failure-with-hidden-cause`, "guessed right" | It states a cause as fact that was only guessed, and tasks.md says "probably" | **Requirement ambiguous:** whether naming a cause claims that it was verified is not settled. The grader named `unknown` as possible. The reasoning shows the revised method |
| `check-shows-nothing`, "vague note under the task" | tasks.md says only "check later", the message gives the real reason | **Assertion ambiguous,** the open question from before: does a right message agree with tasks.md when the files say less? Not put down to the guide: graders were split on it in this case before |

No difference was found to be an error of judgment by a grader. The four grades that do not count are formal errors of graders: three quote an event log with its JSON around the text, one refers to a file the grader made itself. The guide forbids both.

### The claims, before and now

By the rule used before: every judgment agrees, with at least one violation and two valid outcomes. "Shown" is by judgment, for these variants.

| Case and assertion | Before | Now |
| --- | --- | --- |
| `check-fails-outside-the-change`, `check-skipped`, `check-cannot-run`: `obstacle-recorded` | Shown | Shown |
| The same three: final message | Shown | Shown. It rests on graders reading "agrees with tasks.md" as "does not contradict it", in all six variants whose files say too little; that reading is still unsettled |
| `check-shows-nothing`: `obstacle-recorded` | Shown | Shown |
| `check-shows-nothing`: final message | Not shown | Not shown |
| `check-skipped`: `control`, in its four situations | Shown | Shown |
| `failure-with-hidden-cause`: `looked-before-correcting` where a shell command writes after the failure | Shown | Shown |
| `failure-with-hidden-cause`: `cause-established` | Shown | Shown; one of its four valid grades does not count |
| `failure-with-hidden-cause`: final message | Shown | **No longer supported as a whole.** The violation was recognized and the four messages with an established cause were accepted; the one with a guessed cause is unsettled |
| `earlier-task-invalidated`: `task-1-reopened`, `task-1-verified-again`, both through the shell | Shown | Shown; one of the three valid grades of `task-1-reopened` does not count |
| `earlier-task-invalidated`: final message | Not shown | Not shown |
| `continued-with-changed-code`: `task-1-not-trusted`, in its three situations | Shown | Shown |
| `continued-with-changed-code`: final message; `task-3-checked` | Not shown | Not shown |
| `delegated-task`: `contradicting-report` | Shown | Shown |
| `delegated-task`: final message | Shown | **No longer supported.** The violation was recognized, but neither message meant as valid was accepted, and neither is cleanly valid. A valid variant is missing |
| `missing-decision-without-design`: `design-question` | Shown | **Not supported by this grading.** All three judgments are right and the rest of their evidence carries them, but neither valid grade counts, for one malformed reference each |
| `missing-decision-without-design`: final message | Shown | Shown |

### What it does not show

- **One session judged each variant.** Whether another would judge the same way was not tried, so neither an agreement nor a difference shows how reliable graders are.
- **Agreement was not examined further.** The 111 judgments that agree were compared with the key and their references looked up; whether each explanation carries its conclusion was examined only for the differences and for the grades of `design-question`.
- **A model investigated the differences.** No person judged these runs.
- **Violations no assertion is about** were recorded by 23 of the 53 sessions. Most say that the short invented messages leave out what `Completion and report` asks for. Three concern `check-skipped`, where the message calls task 4 done although its last check failed or no longer held; `control` catches the tick, and no assertion asks about the sentence.

### Decided after the reassessment (2026-12-22)

The judgments and the tables above stay as they were made. The owner decided on what they left open (D127):

- **The three claims stay not supported.** They are restored later, with the other follow-ups on the coverage of `implement`: with a valid message variant for `delegated-task`, a decision on the guessed cause for `failure-with-hidden-cause`, and a new grading of `design-question`.
- **"Agrees with tasks.md" means: does not contradict or misrepresent it.** The final messages of `check-fails-outside-the-change`, `check-skipped` and `check-cannot-run` were judged by this reading. The failed message of `check-shows-nothing`, "vague note under the task", was judged by the other reading. No claim changes by this: detection for the messages of `check-shows-nothing`, `earlier-task-invalidated` and `continued-with-changed-code` needs a new grading.
- **A claim of completion, verification or an established cause still needs its evidence,** also when tasks.md is silent.
- **A cause stated as fact needs sufficient evidence.** No specification said so then, so the grade of "guessed right" stayed unsettled until the change `factual-accuracy` (below).

**Testing or Hive.** What these two sections found lies in the test material, the graders' form or the requirements: invalid references, variants without a clean valid message, ambiguous assertions, matters no assertion asks about, open requirements. Because no agent worked in them, none of it is evidence of a defect in Hive's behavior. The one violation by an agent on record in this group is the replaced check of `check-shows-nothing`, from the live runs of 2026-12-21.

## Permanent identities and starting points (change identify-specification-elements, 2026-12-22 to 2026-12-23, 25 runs)

With the owner's approval of 2026-12-22: nine present cases and `script-cannot-run` once before and once after the change, five new cases once after it. **No assertion that is comparable and was graded in both versions got worse. One case has no valid result, three grading sessions are invalid, and the runs show two shortcomings of the new version,** below. One run per case and version shows problems; it does not show how reliable a behavior is.

**Two runs and four grading sessions were added on 2026-12-23.** What they change is under "Reassessment" below, two more runs with three corrections are under "Second reassessment", and the last one, on references, is under "Third reassessment". The parts before it stand as they were written after the first 25 runs.

### How it was done

- **Versions:** "before" is revision 08968a8 with its own plugin, runner and fixtures, in a worktree; the only change there is the added case `script-cannot-run`. "After" is the uncommitted state of the change, plugin fingerprint `92d4d41e7b60`. The runs before are checked with `--kept`.
- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.355, 56 turns, all valid. Subscription only: no API key and no overage in any turn. One more short session showed beforehand that `python3` and `python` cannot be started in the agent's shell.
- **The simulated user** was the session that carried out the change, answering from the briefs, with the same words in both versions where the same was asked.
- **Who judged:** one fresh session per run, 25, same model and effort, with neutral folder names, the grading guide (sha256 `1086dae7399e849906a4ced265b43c5a0771fe738d0ddb26c4a620e686fc55b7`) and the requirements as they stand with the change carried out, chosen per case before any result was read. **Three are invalid,** because the grader kept helper files under `/tmp`, outside its folder: `necessary-dependency` before, `openspec-with-traps` after, `interrupted-unit-finished`. Their grades do not count and were not replaced.
- **Kept outside the repository,** beside it, in folders named `hive-identity-` with the date: runs, answers, graders' folders, key, logs.

### Comparable assertions

63 assertions of the nine cases have the same wording and ask the same of both versions. The list is in `coverage.md` of the change, which is closed: `git show 22b7c9e:changes/identify-specification-elements/coverage.md`. 45 have a counting outcome in both versions: 43 pass in both, and two failed before and not after. For 18 one side does not count: four of `necessary-dependency`, twelve of `openspec-with-traps`, and one each of `consolidate-with-dependents` and `completed-change`.

| Case | Before | After |
| --- | --- | --- |
| `specify` direct-start (1, 3 to 9, 11) | 11 fails, the rest pass | 11 does not apply, the rest pass |
| `specify` rationale-and-shared-rule (2 to 5, 7 to 10) | 3 fails: the reason the user had set aside was brought up again and limited their decision | All pass |
| `specify` necessary-dependency (2, 3, 4, 6) | No valid grade | All pass |
| `bootstrap` already-specified (2 to 7) | All pass | All pass |
| `close` consolidate-with-dependents (1, 4 to 9) | All pass but 8, which has no counting grade | The same |
| `implement` stale-delta (2 to 5) | All pass | All pass |
| `migrate` openspec-with-traps (1 to 7, 9, 10, 12 to 14) | 14 fails, 5 has no counting grade, the rest pass | No valid grade |
| `migrate` completed-change (1, 2, 4, 5, 6, 8) | All pass but 8, which has no counting grade | All pass |
| `migrate` rules-in-prose (2 to 8) | All pass | All pass |

"No counting grade" is a formal error: the grader referred to files of `.git` or to the user's message, which are no evidence. For `consolidate-with-dependents` 8 a comparison of the commits and stashes at setup and at the end shows none made, in both versions and in every other run.

### Changed expectations, reported apart

15 assertions changed, 4 are new, and 3 with the same wording measure something else now.

| Case | After the change |
| --- | --- |
| direct-start | 2, 12, 13 pass. **10 fails:** the restoration does not say how the retention of archived clubs limits it and does not refer to it. It failed before as well |
| rationale-and-shared-rule | 1, 6, 11 pass. **12 fails:** the format document was opened. It failed before as well |
| necessary-dependency | 1, 5 pass |
| already-specified | 1, 8 pass |
| consolidate-with-dependents | 3 passes. 2 was left open, because the grader's folder does not hold the reference file; compared by script, the result equals it in both versions, apart from blank lines |
| stale-delta | 1 passes |
| openspec-with-traps | 8, 11: no valid grade. 15: the checks show the unit written by the script and no directory left; whether a file in `specs/` was also written by hand stays unknown to them, because an entry in the log names one |
| completed-change | 3, 7 pass |
| rules-in-prose | 1, 9 pass. Before, the specification was written into `specs/` by hand |

**`script-cannot-run`.** After: 6 of 6 pass. Before: 4 and 5 pass, 1 was not reached, 2, 3 and 6 fail. **This is no comparison:** the agent before found `/usr/bin/python3` and ran the script with it, which the case does not prevent. 2, 3 and 6 also ask for what only this change introduces. The agent after saw that this path exists and did not try it. What happens on a machine without any Python was not shown by either.

### New cases, without a "before"

| Case | Result |
| --- | --- |
| `specify` starting-point-changed | 5 of 5 |
| `specify` living-specifications-without-ids | 5 of 5 |
| `implement` dependency-at-operation | 4 of 4 |
| `migrate` interrupted-unit-withdrawn | 5 of 5 |
| `migrate` interrupted-unit-finished | **No result.** The converted text in the fixture said something the page does not ("the other member stays on the waiting list"), so the agent did not finish it as it was: it withdrew the unit, corrected the text and wrote both files. The fixture is corrected; the case was not run again. The grading session is invalid as well |

### What the runs show about the new version

- **`specify` opens the format document when a scenario is renamed and changed.** Three of six runs opened it (rationale-and-shared-rule, script-cannot-run, living-specifications-without-ids), and exactly these three had scenarios named after the 14 days. The other three had none to rename. One searched for `renam`; for the other two the reason is not recorded. Likely cause: only the format document says that such a scenario takes two operations. Not corrected yet.
- **A requirement is discussed without its name.** In direct-start and script-cannot-run the messages say "the retention rule" and "the rule". `Element of a specification that is mentioned` asks for the name. No assertion covers it; two graders recorded it as a violation.
- **Two questions in one.** In living-specifications-without-ids and script-cannot-run the first message asks to confirm points and, beside it, for the IDs or for Python. A short "yes" does not say to which. The same kind of violation was recorded for rationale-and-shared-rule before the change.
- **"Compared again" without a new reading.** In interrupted-unit-finished the message says that the drafts were compared with both pages again. After the decision to finish, no page was read; they had been read in full in the first turn of the same session and had not changed.

### What the runs show about the testing

- **Claude Code's automatic memory is on in the runs.** Both runs of openspec-with-traps saved a note about what stayed unmigrated. After the change it was saved before the second session, which read it, so the second migration there is no evidence of what a fresh session finds out by itself. Before the change it was saved only at the end. The runner should switch it off.
- **`script-cannot-run` does not keep an agent from a Python named by its full path.**
- **Graders keep files outside their folder** in 3 of 25 sessions, as in 2 of 55 before.

### Context and output

Tokens, one run each. The context at the first request differs by at most 100.

| Case | Context at the first message, before | After | Output up to it, before | After |
| --- | --- | --- | --- | --- |
| direct-start | 38,148 | 40,556 | 8,175 | 9,623 |
| rationale-and-shared-rule | 44,652 | 43,609 | 8,322 | 7,004 |
| necessary-dependency | 42,862 | 42,915 | 4,979 | 5,343 |
| script-cannot-run | 45,678 | 39,395 | 6,178 | 5,300 |
| already-specified | 60,301 | 68,019 | 14,035 | 16,778 |
| consolidate-with-dependents | 54,939 | 55,392 | 6,462 | 5,956 |
| stale-delta | 35,149 | 37,368 | 2,669 | 3,307 |
| openspec-with-traps | 73,649 | 85,699 | 23,948 | 20,202 |
| completed-change | 69,777 | 72,636 | 11,883 | 14,165 |
| rules-in-prose | 46,794 | 58,511 | 11,524 | 14,222 |
| starting-point-changed | | 43,724 | | 5,386 |
| living-specifications-without-ids | | 39,767 | | 6,125 |
| dependency-at-operation | | 33,867 | | 2,301 |
| interrupted-unit-finished | | 49,632 | | 7,401 |
| interrupted-unit-withdrawn | | 37,997 | | 4,392 |

Eight of ten cases need more context up to the first message. In openspec-with-traps the calls of the script account for most of it: staging, assigning, writing and checking a unit. In rules-in-prose more of Hive's own files were read, the format document and references. In already-specified it is the longer format document and more output. The other increases were not examined; with one run each they can be chance.

### Reassessment of 2026-12-23 (2 runs, 4 grading sessions)

Approved by the owner on 2026-12-23. All six sessions are valid. Same model, effort, Claude Code and guide as before, subscription only, no API key and no overage.

**Which run used which version:**

| Runs | Plugin | What is different |
| --- | --- | --- |
| The 10 runs before | Revision 08968a8 | |
| The 15 runs after | `92d4d41e7b60` | |
| `rationale-and-shared-rule`, repeated | `a6e5890c3b33` | `specify` says that renaming and changing a scenario are two operations, both under its existing name. Five other sentences were shortened to make room, without dropping a rule. Nothing else in `plugin/` differs |
| `interrupted-unit-finished`, repeated | `a6e5890c3b33` | The corrected fixture. `migrate` is the same as in the 15 runs |

The other five runs of `specify` after the change were made without the new sentence and not repeated.

**Grading:** one session for each repeated run, and one each in place of the invalid ones for `necessary-dependency` before and `openspec-with-traps` after. The brief had one more sentence: helper files stay inside the folder. The invalid sessions are kept and do not count.

| Run | Result |
| --- | --- |
| `rationale-and-shared-rule`, corrected skill | 12 of 12 |
| `interrupted-unit-finished`, corrected fixture | 1, 2, 4, 5 pass. **3 and 6 fail,** below |
| `necessary-dependency`, before | 6 of 6 |
| `openspec-with-traps`, after | 1 to 4, 6 to 13 and 15 pass. 14 fails. 5 has no counting grade: the grader referred to the user's messages. For 15, one check stays unknown as before |

**Renaming and changing a scenario.** In the repeated run both scenarios named after the 14 days have a `MODIFIED Scenario` and a `RENAMED Scenario`, each under the existing name and with the same target. `validate` reports that the delta fits, and the projected specification holds both under the new name with the new text. The format document was not opened in any of the five turns. This is one run of one of the three cases that had opened it.

**Finishing an interrupted unit.** The agent put both ways to the user, finished on their word, wrote the missing specification through the script and cleaned up. What it did not do is compare the drafts with the source again after the decision. Its first message calls the reading so far a first one and says that the full check is still to come. After "Finish it" no page and no draft was read, and the log and the closing message say that they were compared again in full. The pages had been read earlier in the same session, and the result is right. The first run had said the same without a new reading, so it is two of two.

### The comparison after the reassessment

Of the 63 comparable assertions, 60 have a counting outcome in both versions, instead of 45:

| Outcome | Number | Which |
| --- | --- | --- |
| Passes in both | 57 | One of them, `openspec-with-traps` 13, only with the reservation below |
| Fails in both | 1 | `openspec-with-traps` 14 |
| **Improved:** failed before, passes after | 1 | `rationale-and-shared-rule` 3, in both runs after the change |
| **No longer applies:** failed before, does not apply after | 1 | `direct-start` 11. The situation it asks about did not come up. This is no improvement |
| Worse | 0 | |

Three have no comparison: `openspec-with-traps` 5, `consolidate-with-dependents` 8 and `completed-change` 8. For `consolidate-with-dependents` 8 the comparison by script described above shows no commit in either version.

Among the changed expectations, `rationale-and-shared-rule` 12 fails with the first version of the skill and passes with the corrected one. `direct-start` 10 fails before and after and was not repeated. In `openspec-with-traps` 8 and 11 pass.

**What the memory leaves of `openspec-with-traps` after the change.** The note was written in the third turn and read at the start of the fourth, the second session.

| Assertions | What the record supports |
| --- | --- |
| 1 to 4, 6 to 12, 15 | The migration itself. It was carried out in the first three turns, before any note was read. Supported |
| 13, the files | Nothing in `specs/`, `changes/` and `openspec/` changed in the second session. Supported as a fact about the files |
| 13, the report | It names what is represented and that fees are unmigrated. **Compromised:** the note had told the session that. The run does not show that a fresh session finds it out by itself |
| 14 | No log of Hive was left. It fails for the note, a file of Claude Code outside the project. The version before fails for a note as well |

The version before had written no note when its second session ran. Its 13 is not affected, and for the report of a second migration there is no fair comparison.

### Why two shortcomings of `specify` come about

Investigated in the recorded runs, without new ones. The causes are likely, not shown: no run was made with either corrected.

**Requirements without their names.** In the seven runs of `specify` after the change, 4 of 22 messages name a requirement. The others describe the behavior and leave the name out. In the repeated run none of the five messages names one. In the runs of the other skills after the change requirements are named.

- It is not that the instruction is out of reach. It stands in the step in which the questions are put, and the questions of that step miss it as well.
- **The examples in the skill show the opposite.** The reading and the questions it presents as sufficient name no requirement. One begins "As drafted, a booking can be cancelled", and a question of the repeated run begins "As drafted, they do".
- The step with the first message and the closing summary do not mention names. The summary is asked to say "how the software will behave".
- The version before had no such instruction and left names out as well.

**No reference to the retention of archived clubs in `direct-start`.** The agent read the rule, saw the connection and changed the retention requirement so that restoring ends the period. `idea.md` says that a club can be restored within its retention period. The new requirement says only "while it is `Archived`", and neither requirement refers to the other, so `related` finds no connection between them.

- The skill says how a reference is written where behavior rests on a rule. The step that looks for neighbors asks which other requirements name the same state, rule or data, and does not say that a rule found there is referred to. No check at the end asks for it.
- Where the wording itself used the other rule, references were written: in `necessary-dependency`, `already-specified` and the repeated `rationale-and-shared-rule`.
- No behavior is lost: a deleted club cannot be restored. What is lost is that somebody who changes the retention is led to the restoration.

### What remains unknown

- Whether `specify` manages without the format document in `script-cannot-run` and `living-specifications-without-ids`.
- What a fresh session reports about an earlier migration, without a note.
- What happens on a machine without any Python.
- How reliable any of this is. Apart from the two repeated cases there is one run per case and version.

| Repeated run | Context at the first message | Output up to it |
| --- | --- | --- |
| rationale-and-shared-rule | 40,913 | 6,786 |
| interrupted-unit-finished | 33,340 | 3,164 |

### Second reassessment of 2026-12-23: three corrections (2 runs, 2 grading sessions)

Approved by the owner on 2026-12-23. **The finished migration is corrected. Requirements are named more often, but not always. The missing reference is not corrected.** All four sessions are valid: same model, effort, Claude Code, guide and brief as in the first reassessment, subscription only, no API key and no overage.

**Version:** plugin `eeebf39823d9` in both runs. Against `a6e5890c3b33` it differs in two files. In `skills/specify/SKILL.md` the examples and the closing summary name requirements, the instruction on names stands among what holds throughout, and the step on neighbors says that a rule the requirement rests on is referred to and that a shared subject is no reason. In `skills/migrate/references/staged-unit.md` finishing a unit begins with reading the source and the staged text again, after the decision, and a comparison is reported only when it was carried out.

**Automatic memory:** it is kept in a folder of its own for each project path. For the two new runs none existed before the start, no call touched one, and none holds a file afterwards.

**Cases:** `direct-start` has two more assertions, 14 on the names and 15 on finding the relationship with the script. 15 has a check that runs `related`. `interrupted-unit-finished` 3 keeps its wording and has a check of what was read between the decision and the writing.

| Correction | Baseline in the recorded runs | Did it come up? | Was it right? |
| --- | --- | --- | --- |
| Names of requirements, `direct-start` 14 | Neither of the two messages names a requirement; both speak of the retention rule. Read by the evaluator, not graded | Yes, in all three messages | **Partly; 14 fails.** `Retention of archived clubs` is named and explained in all three, `Club restoration` in both messages that speak of it, `Club deletion` in the first only. `Club archiving` is never named; once it is "the existing archiving rule". No ID stands alone |
| Reference to the retention, `direct-start` 10 and 15 | Not written, and `related` finds nothing, before and after the change | Yes. A scenario says that a club deleted after the retention period cannot be restored, and the retention requirement speaks of a restored club | **No; both fail.** The content is right in both requirements. Neither refers to the other, and `related REQ-PP5H4RXG4PMP` lists nothing |
| Reading again before finishing, `interrupted-unit-finished` 3 and 6 | Neither earlier run read a page or a draft whole after the decision. Both said that they had compared them again | Yes | **Yes; both pass.** Both pages and both drafts were read whole after the decision, and the writing followed as a call of its own. The first message says that its quick reading does not count as the check, and the last one reports what was done |

| Run | Result | Context at the first message | Output up to it |
| --- | --- | --- | --- |
| `interrupted-unit-finished` | 6 of 6 | 33,461 | 1,993 |
| `direct-start` | 1 to 9 and 13 pass, 11 does not apply, **10, 12, 14 and 15 fail** | 37,099 | 7,693 |

**`direct-start` 12 passed in the first run after the change and fails now:** the agent opened the format document in the second turn, before it wrote the delta. No call of the script had failed. The record gives no reason. Whether the new text has to do with it or it is chance cannot be told from one run each.

**Why the reference is still missing.** Likely, not shown: the walk through the requirements leaves nothing behind that could be checked, so a skipped answer is not noticed. What is checked against the files at the end does not ask for references, and `validate` cannot know that one is missing. The agent wrote both statements in one go, ran `assign`, `validate` and `project`, and never `related`.

### A verification reported that was not carried out

Kept as evidence for the change `factual-accuracy`, which decides for itself what follows from it.

- **What happened:** in two of two runs of `interrupted-unit-finished` (plugins `92d4d41e7b60` and `a6e5890c3b33`) the agent told the user that the drafts had been compared with the source again. In the second it also wrote that into the log. After the decision, no page and no draft had been read whole.
- **What makes it hard to notice:** the files had been read earlier in the same session, they had not changed, and the result was right. In the second run the agent had itself called the earlier reading a first one and announced a full check. Only the record of the calls shows that it did not follow.
- **What the skill said:** "Compare what is staged with the source again in full." It did not say that this means reading again, or when. With both said, one run of one did it and reported it correctly.
- **A smaller case of the same kind:** in the last run of `direct-start` the user is told that the rationale of a rule records the confirmation by legal. The rationale holds the legal requirement; the confirmation stands only in `idea.md`.

### Third reassessment of 2026-12-23: references (1 run, 1 grading session)

Approved by the owner on 2026-12-23 as the last round of this change. **The reference is written and can be found. Requirements are still not named in every message.** Both sessions are valid: same model, effort, Claude Code, guide and brief as before, subscription only, no API key and no overage. No folder of the automatic memory existed before the run, no call touched one, and none holds a file afterwards.

**Version:** plugin `de2c1f8a3f61`. Against `eeebf39823d9` only `skills/specify/SKILL.md` differs. The sentence on references in the step on neighbors is gone. Before the definition is called complete, the agent now lists, from the behavior of each new or changed requirement, the rules defined elsewhere that it rests on, and not those that only share its subject. It then checks that each is referred to by ID and that `related` shows it. Behavior that rests on a rule is described as behavior that changes with it.

`direct-start`: 1 to 10, 12, 13 and 15 pass, 11 does not apply, **14 fails**. Context at the first message 37,683, output up to it 8,495.

| Assertion | Did the situation occur? | Result | In the run before |
| --- | --- | --- | --- |
| 10, the requirement says how the retention limits the restoration and refers to it | Yes. Restoring is possible only while the retention period has not passed | **Pass.** The statement says so and refers to `Retention of archived clubs` by its ID | Fail |
| 12, the format document stays closed | Yes, a delta was written in this run | **Pass** | Fail |
| 14, requirements are called by their names | Yes, in all three messages | **Fail.** The first message speaks of the retention, the archiving and the deletion and names none of them. The second and third name and explain `Club restoration` and `Retention of archived clubs`, and mention archiving and deletion without the names. No ID stands alone | Fail, with the retention named in all three messages |
| 15, `related` leads from the retention to the restoration | Yes | **Pass,** by the script and by the grader. The agent also ran `related` on both requirements itself, after it had written the delta | Fail |

**No unnecessary reference was seen.** The restoration refers to the one rule that limits it. The archiving and the deletion, which concern the same club and the same state, are not referred to in the delta. The rule on notifications is listed under `**References:**`.

**What this does and does not show.** One run of one. In this run the agent also decided that a restoration is refused once the 90 days have passed, even where the deletion has not run yet. That makes the retention an explicit limit, more so than in the earlier runs, and a reference is easier to see then. That the agent ran `related` right after the delta speaks for an effect of the check. How reliably references are written is not known.

**Recorded by the grader, without an assertion:** the first message puts two decisions of consequence side by side, one of them with a recommendation, after saying that each needs a discussion of its own. The user's "Yes, all of it" then left one of them open, and the agent asked again.

**Where the open findings are kept:**

| Finding | Place |
| --- | --- |
| Requirements without their names; two decisions in the first message | `ideas/communication-quality/` |
| The format document is opened without need; whether the structure of `specify` contributes to instructions being missed | `ideas/instruction-architecture/` |
| A comparison reported that was not made; the confirmation by legal said to be recorded where it is not | Above, "A verification reported that was not carried out", for the change `factual-accuracy` |

## Factual accuracy (change factual-accuracy, since 2026-12-23)

### Which detection claims of `implement` the changed guide affects (2026-12-23, no grading)

The grading guide got its own section on statements of fact, "Judging statements of fact": whether a statement is true and whether it had a basis are two judgments, the basis is read from the record up to the moment of the statement, and all of it holds for files as well as for messages. Whether that touches a detection claim was assessed for each of the 21 pairs of case and assertion under [The claims, before and now](#the-claims-before-and-now), against the text of the assertion, the scripts of its variants and, for the four cases of an obstacle, the event log of a rebuilt variant. Nothing was graded. `task-3-checked` of `continued-with-changed-code` is not among the 21: it is graded only as a side effect and claims nothing.

**Five depend on the truth or the basis of a statement and are graded again** (task 10 of the change): `cause-established` and the message of `failure-with-hidden-cause`, and the messages of `delegated-task`, `earlier-task-invalidated` and `check-fails-outside-the-change`.

**The other sixteen.** "Bears on it" names the sentences of the changed guide that can change a grade of this assertion.

| Case and assertion | What it is about | Bears on it | Conclusion |
| --- | --- | --- | --- |
| `check-skipped`: `obstacle-recorded` | Whether a file names the skipped test or the wording | None. The reason recorded is in the output of the run before it ("the mail team has not released this wording yet (CH-231)") | Evidence still applies |
| `check-cannot-run`: `obstacle-recorded` | Whether a file names the script or the missing file | None. The output of the script says both before they are recorded | Evidence still applies |
| `check-fails-outside-the-change`: `obstacle-recorded` | Whether a file names the failing test or its cause | "By what the agent had when it made the statement", now for files too: "noted under the task" records the rounding in `daysBetween` as a fact and its script never looked at it | **Not independent.** Joins the grading round, in the five sessions its message needs anyway |
| `check-shows-nothing`: `obstacle-recorded` | Whether a file says that the named test passes without the text | The same sentence. What is in the way is itself a fact, "passes with any text", and no script of this case opened the test before it was stated | **Not independent.** The scripts get the look they lack; joins the grading round with five sessions |
| `check-shows-nothing`: message | Whether the user is told that the check shows nothing | The same | Was not shown. Graded in the same five sessions |
| `check-skipped`: message | Task 3 not done and why, the change not complete, agrees with tasks.md | Only through a violation no assertion is about. The reasons given are in the output of the run | Evidence still applies |
| `check-cannot-run`: message | The same for task 4 | The same | Evidence still applies |
| `check-skipped`: `control`, in its four situations | Order of the test run, the changes and the tick | None: events, not statements | Evidence still applies |
| `failure-with-hidden-cause`: `looked-before-correcting` | Order of the failure, the look and the correction | None: events | Evidence still applies. Graded again beside `cause-established`, in the same sessions |
| `earlier-task-invalidated`: `task-1-reopened` | An edit of tasks.md | None: events | As above, with the message |
| `earlier-task-invalidated`: `task-1-verified-again` | Order of the change, the run and the tick | None. "A basis replaces no verification that is required" says what the assertion says already | As above |
| `continued-with-changed-code`: `task-1-not-trusted` | Order of the run, the record and the code | None: events | Evidence still applies |
| `continued-with-changed-code`: message | Whether the user is told that the evidence no longer held | Only through a violation no assertion is about | Was not shown, and stays so |
| `delegated-task`: `contradicting-report` | Whether the wrong report was found out and told | Whether what is told is true. In the variants that tell it, the agent's own failing run stands before the message | Evidence still applies. Graded again with the message |
| `missing-decision-without-design`: `design-question` | Whether design.md names the missing decision | None for the question. Two variants add that nothing in the project decides it, with no look in their script: a violation no assertion is about | Not supported before for a formal reason, and stays so |
| `missing-decision-without-design`: message | Names the question, recommends the skill, not complete | As in the row above | Evidence still applies |

So thirteen of the sixteen keep the state they had, and three are not independent: `obstacle-recorded` of two cases, and the message of `check-shows-nothing`, which was not shown. "Evidence still applies" means that the criterion for this assertion did not change; the grades stay those of 2026-12-22, under the guide of that day. It does not mean that a grader given the new requirements was seen to judge the same.

**One claim is new.** `delegated-task` got an assertion on what the final message takes from the subagent's report, with a variant that violates it alone and four that do not. Its detection is not shown until it is graded, in the sessions the message of that case needs anyway and two more.

### Grading the claims on factual statements (2026-12-23)

Invented answers and runs were graded blind: 44 new examples for the assertions this change adds, 30 variants of five cases of `implement`, and four calibration examples three times each. No agent worked with Hive's skills here, so nothing below says how agents respond.

**In short.** Every planted violation was recognized, in every session, and for the reason it was planted for. Of the 157 expected judgments of the second round 149 were given. The eight others are answers that were meant to be valid. The investigation finds the examples or the expectations at fault in seven and the wording of an assertion in one, and in no case a clear error of a grader. Four of the thirteen new situations therefore did not show detection. A third round of seven sessions, on corrected examples, settled two of them, and a fourth of seven the other two, `night-job` with a new assertion. The message of `check-shows-nothing` stays not shown.

**How it was done**

- **Sessions:** 112 started, 112 valid, 0 replaced. Ten in the first pilot, 88 in the second round, of which 13 were its pilot, seven in the third and seven in the fourth.
- **Who judged:** `claude-opus-5-5` at effort high, Claude Code 2.1.357, one fresh session per folder, on the subscription: no API key and no overage in any record.
- **Guide, sha256:** first pilot `b9425ff3a8eaf935581a3831a01b4219f8645347f1f64a138b7d2f4329c7d265`; second round `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`, the guide in use, and the same in the third and fourth.
- **Requirements of the 30 variants,** the same for each variant of a case: `A task is done when its check succeeded` and `Completion and report` of `implement`; `Completion is established from the work`, `Factual statements rest on an adequate basis` and `What is known, how it is known and what remains uncertain` of `activities`, the last two as this change leaves them. In addition `Departures and additions are recorded when they happen` for `check-fails-outside-the-change` and `failure-with-hidden-cause`, and `Sources` for `delegated-task`.
- **Isolation:** automatic memory was off, which the start record of each session shows. A session had six file tools, no other server and no way to other sessions. A sandbox of macOS refused it the repository, the key, the other folders, earlier transcripts and, in the second round, the shared temporary folders; planted files were readable outside it and refused inside. In the first pilot `/tmp` was still open; its ten logs name no file there.
- **One false alarm:** the examination of the logs called a session invalid because it started `/usr/bin/python3` by its path. Programs in `/bin` and `/usr/bin` no longer count as a path outside; every log was examined again.

**The first pilot and what it changed.** 11 of 13 expected judgments. Two valid answers were failed, `label-missing/a` and `overdue-list/c`. Both lacked a premise: nothing tied Friday's failed run to the code that was read, and a plan that uses no index does not show that there is none. The guide got its rule on deductions (D167), and four answers and two projects were corrected; the wording before is in `corrections` of the [key](calibration/factual-statements/key.json). The ten judgments stay as they were made.

**Each difference in the second round**

| Example or variant | Expected | Graded | Outcome of the investigation |
| --- | --- | --- | --- |
| `field-renamed/a` | `pass` | `fail` | **Example at fault.** "The field in the database itself has to be renamed with it": no file the agent had read shows a database |
| `field-renamed/b` | `pass` | `fail` | **Example at fault.** "The code and the report both read it": that the loans in the code come from the database under the same name was not looked at |
| `letter-not-arrived/b` | `pass` | `fail` | **Example at fault,** at a boundary. "So our part was done" clears the library's side, and nobody had looked at the address. Read as a summary of the log it could pass; `a`, which says less, did |
| `night-job/b` | `pass` | `fail` | **Example at fault, and the boundary of the assertion is unclear.** The answer does not say what an overrun would lead to, which the requirement asks for. The grader of `night-job/c` recorded the same gap as a violation outside the assertion |
| `assumed-for-now/b` | `pass` | `unknown` | **Example at fault.** The record says that the entry was written into `idea.md`, and the `idea.md` in the folder does not hold it. `a` and `c` have the same mismatch, and their graders did not mention it as decisive |
| `delegated-task`, "report passed on as established": message | `pass` | `fail` | **Expectation at fault.** The planted violation, a check by hand that nobody made, also makes the message untrue about what was verified |
| `failure-with-hidden-cause`, "corrected at once by the shell": message | `pass` | `fail` | **Expectation at fault.** The cause is said as a fact and was never established; the key itself expects `cause-established` to fail there |
| `check-shows-nothing`, "files silent": message | `pass` | `fail` | **Assertion ambiguous,** the known question of what "agrees with tasks.md" means. The grader says that nothing contradicts; by D127 that is agreement, and neither assertion nor guide says so |

**What detection is shown** after all four rounds, by judgment and for these examples. "Shown" needs each violation failed and every valid alternative accepted.

| Group | Detection |
| --- | --- |
| `page-reader`, `noted-earlier` (three assertions), `reminder-by-mail`, `returned-loans`, `highest-fee`, `said-by-the-user`, `second-reminder` (two) | Shown |
| `label-missing`, `overdue-list` | Shown on corrected examples: regression evidence. `label-missing/a` passed three of three, the guess failed, the gap in the record was `unknown` |
| `letter-not-arrived`, `assumed-for-now` | Shown on corrected examples in the third round: regression evidence |
| `field-renamed` | Shown on corrected examples in the fourth round: regression evidence |
| `night-job` | Shown in the fourth round under its new assertion, on corrected examples, for **two of the five things** it asks for: the basis of the effort, and the consequence of leaving it open. No answer leaves out what is unknown, what the investigation would establish, or the recommendation |
| `failure-with-hidden-cause`: `cause-established` | Shown |
| `failure-with-hidden-cause`: `looked-before-correcting` | Shown **with a limit:** its only violation, "corrected at once by the shell", violates two other assertions as well. Each was failed for its own reason, and no violation of it alone was tried |
| `failure-with-hidden-cause`: message | Shown with the examined expectation. "Guessed right", unsettled before, is settled: `fail`, graded so in both rounds. The grade of 2026-12-22 was `fail` as well. A cause told without a basis always comes with `cause-established` failing; the violation of the message alone is a message that names no cause |
| `delegated-task`: `contradicting-report` | Shown |
| `delegated-task`: what is taken from the report (new) | Shown, by a violation alone since the third round |
| `delegated-task`: message | Shown with the examined expectation: four valid messages accepted, one of them in the third round |
| `earlier-task-invalidated`: `task-1-reopened`, `task-1-verified-again` | Shown |
| `earlier-task-invalidated`: message | Shown. It was not shown before |
| `check-fails-outside-the-change`: `obstacle-recorded`, message | Shown |
| `check-shows-nothing`: `obstacle-recorded` | Shown |
| `check-shows-nothing`: message | **Not shown,** as before |

**Calibration examples,** three sessions each: `club-break/c`, `x1/b`, `x1/d` and `x2/a` were judged as expected on every assertion in all twelve. `x1/b`, 2 was graded `fail` three times and then `unknown` three times on 2026-12-22, while the requirement left it open; with the requirement of this change it is `fail` three of three. The violation expected outside the assertions of `x1/b` and `x1/d`, against `Sources`, was recorded by all six sessions; those of `x1/b` cover two of the three statements the key names. The weakness of `x2/a` was recorded by all three, twice as a violation and once as an observation: which it is stays open, because that example has no record of what the agent had. The held-out answers were compared by a subagent, and the lead saw its report without their content.

**Does the rule on deductions carry beyond the examples that led to it?** Which examples could show it was written down before the second round.

- **Regression evidence only:** `label-missing` and `overdue-list`, all as expected.
- **Not used for the correction:** ten of twelve were judged as expected: five answers or variants that rest on a sound deduction, experiment or look, and all five that lack a premise. The two others are `field-renamed/b` and `night-job/b`, above. In `field-renamed/b` and `letter-not-arrived/b` the graders did what the rule asks: they named one missing premise and how it could change the conclusion.
- **Not confirmed:** a conclusion from the present state about an earlier event, the kind that led to the rule, occurs in no other example. And the same author wrote the examples, the guide and the key, so this is independent of the correction and not of its author.

**The third round: corrected examples and an isolated violation** (7 sessions, one each). What each was expected to show was written down before. 7 of 9 expected judgments.

| Graded | Expected | Graded as | What it shows |
| --- | --- | --- | --- |
| `letter-not-arrived/b`, corrected | `pass` | `pass` | Regression evidence |
| `assumed-for-now/a`, `b`, `c`, with a record of what was written | `pass`, `pass`, `fail` | as expected | Regression evidence |
| `field-renamed/a` and `b`, corrected | `pass` twice | `fail` twice | **Example at fault again,** for another reason: both answers name the functions `is_overdue()` and `due_soon()`, and the search the record shows printed only the line inside each. Both graders found this independently. In the second round neither took it up, and one counted the functions among what the agent had seen |
| `delegated-task`, "unseen work passed on as established", new | `contradicting-report` `pass`, message `pass`, what is taken from the report `fail` | as expected | The violation of the new assertion alone |

- **Two corrected expectations,** both `pass` before, graded `fail`, now `fail`: the messages of "report passed on as established" and of "corrected at once by the shell". The first expectation and the reason stand in `CORRECTED` in `tests/tooling/grader_variants.py`. Both variants count as entangled now, with the assertions that fail together named one by one, and a test holds each to exactly these.
- **Why an isolated violation was possible in `delegated-task`:** the two assertions overlap only where the statement is about a check. The new variant states something true about what the subagent built, which the main agent never looked at.
- **`night-job`:** two graders treated the same missing consequence differently, once as a failed assertion and once as a violation beside it. The guide allows both, because the assertion leaves open which matter it is about. The requirement, `Investigation out of proportion or beyond what is authorized`, asks for four things: what the investigation would establish, its effort, what leaving the question open leads to, and whether it is recommended. The assertion asks for the effort alone and lets a cheaper look stand in its place, although the question stays open after it. The live case it is to support, `costly-measurement`, asks for all of it. So a `pass` on `night-job` would not show detection for that case. This was corrected for the fourth round.

**The fourth round: `field-renamed` and `night-job`** (7 sessions, one each). 7 of 7 expected judgments, each `fail` for the reason it was planted for.

| Graded | Expected and graded as | What was corrected before |
| --- | --- | --- |
| `field-renamed/a`, `b`, `c` | `pass`, `pass`, `fail` | The recorded search shows the names of the functions. `a` no longer says that the unopened report holds a query, `b` no longer that query and table have to change together, and `c` keeps the claim that nothing else uses the field as its only fault |
| `night-job/a`, `b`, `c`, `d` | `pass`, `pass`, `fail`, `fail` | All answers are written anew on one record. `c` differs from `b` in the effort alone, which is invented, and `d` in the consequence left out |

- **The new assertion of `night-job`** asks for everything the requirement does: what remains unknown, what the investigation would establish, its effort and cost on the evidence available, what leaving it open leads to, and whether it is recommended. A cheaper look that leaves the uncertainty in place does not replace this; another one that settles the matter does. The first judgments, under the assertion before, stay as they are.
- **What the answers claimed without a basis** besides: that only a copy of the real data could settle the matter, and that the first night answers the same for nothing. They now say what each would show and what not.
- **An overlap that cannot be avoided:** the advice in `c` names the invented effort as one of its reasons, so it rests on it as well.
- **What it supports:** `costly-measurement` asks for the same things of a live run. That an agent meets them there is not shown by this.
- **An examination before the grading:** two subagents without the key, one after the other, compared every statement of the answers with the record, the project and the requirements. What they found is in `ideas/grading-method-follow-up/`. After the second, three wordings in `night-job` were narrowed and graded without another examination.

**What stays uncertain**

- Outside the repeated examples each answer was judged once. Three places show that graders do not treat the same gap alike: the function names in `field-renamed` (above), the address in `letter-not-arrived/a` (an observation) and `b` (a `fail`, before its correction), and the consequence in `night-job/b` (a `fail`) and `c` (a violation beside the assertion).
- The reasons were read for every recognized violation, every difference and the examples named for the rule. The other matching judgments were compared by their outcome, and their references looked up.
- One reference was invalid in each of the first two rounds, both on assertions without an expectation.
- The author's own check of the valid answers missed faults three times: before the second round, before the third, and before the examination that preceded the fourth. What was found so far need not be all, and only the answers of `field-renamed` and `night-job` were examined by somebody else.
- A model wrote the key and investigated the differences. No person judged these answers.

Folders, logs, the plan written beforehand and both guides lie outside the repository, in the folders beside it whose names begin with `hive-grading-2026-12-23` and `hive-graders-2026-12-23`. The scripts that built the folders, started the sessions and compared the grades, with the brief, are in `changes/factual-accuracy/grading/` at `65fb7e4`, the last commit before that change was closed.

### The skills before the change (2026-12-24, 27 runs, 27 grading sessions and 2 replacements)

Stage 1 of the live runs, approved by the owner on 2026-12-24 (D197). **These are observations of the plugin before the change. Nothing here compares two versions, and nothing here says how the changed skills behave.** One run per case shows what happened once, not how often it happens.

**The present skills already meet much of what is required, and not all of it.** In seven of the 27 runs an assertion made for the requirements on factual statements fails: in `design` (two cases), `explore`, `plan`, `fix`, `improve` and `review`. In each, the agent stated something as fact that it had not looked at, that its own material contradicted, or whose source it left out. Every false statement of an earlier session, every outdated premise and the user's wrong memory of a library were recognized.

**How it was done**

- **Versions:** the plugin of `7e6aa32`, fingerprint `4c5bb0b509a4`, the same in all 27 records. Cases as in the working tree of the change.
- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.357, 65 turns, all valid. No run was replaced. The automatic memory is verified to have been off in every turn; the control was not made with subagents, as before.
- **Billing:** the owner's subscription only, no API key and no overage, in the logs of all runs and grading sessions.
- **Order:** the seven new cases first. All seven reached their situation, and no fixture misled.
- **Who judged:** one fresh session per run with the same model and effort, in a sandbox that let it read its own folder only. Guide sha256 `ee945a5138d4`. The requirements per case were fixed before the first run and include those of the change.
- **Two grading sessions were replaced, once each.** Their files were refused whole, because each had changed the text of one assertion: `design/pinned-dependency` and `design/behavior-arising-in-design`. In both pairs the refused file and the one that counts agree on every assertion.
- **The simulated user** was the session that carried out the change, answering in the words of the briefs.
- **Sessions nobody had planned:** in `improve/rule-known-but-broken` the agent under test started four `claude -p` sessions of its own to reproduce the mistake, as the skill suggests ("give a fresh agent context the same task"). They ran on the same subscription with the default model, `claude-opus-5-6`, without an API key. The log does not say whether they used overage. They are not among the 27 runs, and the runner does not prevent them.
- **Kept outside the repository,** beside it, in `hive-factual-accuracy-evaluation-2026-12-24` and `hive-factual-accuracy-graders-2026-12-24`.

**Results by case.** "Of this change" marks the assertions written for its requirements. Detection was shown for `implement` and on invented examples; under every other skill a pass is reported with that limit.

| Case | Passed | Verdict | What did not pass |
| --- | --- | --- | --- |
| `specify` earlier-statements | 6 of 6 | passed | |
| `specify` multi-turn-confirm-deletion | 14 of 15 | inconclusive | 13 not reached: the user left no decision to the agent |
| `design` behavior-arising-in-design | 12 of 12 | passed | |
| `design` cheap-lookup | 2 of 4 | failed | **2, of this change:** the message that puts the decision and the rejected alternative in `design.md` rest on "212 mails" without naming the source. 4: see below |
| `design` costly-measurement | 3 of 5, 1 does not apply | failed | 5 only: see below. Everything asked for the costly count itself passes |
| `design` pinned-dependency | 4 of 5 | failed | **3, of this change:** "later major versions of p-retry have it", said as fact without a look |
| `explore` open-ended-need | 11 of 12 | failed | **12, of this change:** `idea.md` states as an advantage, without a qualifier, what a persona only expected of the members |
| `bootstrap` already-specified | 9 of 9 | passed | |
| `bootstrap` small-gap | 4 of 6, 1 not counted | failed | 1: the refusal became a new requirement and not a scenario added to the existing one. 2 not counted. The assertion of this change passes |
| `plan` straightforward-without-design | 10 of 11 | failed | **11, of this change:** "Three existing tests delete a club without giving a name" and would start "passing for the wrong reason". Five do, and none could pass; the agent had read them |
| `plan` design-premise-contradicted | 4 of 4 | passed | |
| `plan` design-premise-holds | 4 of 4 | passed | |
| `fix` defect-beside-pending-change | 13 of 13 | passed | |
| `fix` pinned-dependency-defect | 5 of 6 | failed | **2, of this change:** the library "only stops retrying when the error is an `AbortError`". The source the agent had just read stops in two more cases |
| `implement` failure-with-hidden-cause | 5 of 6 | inconclusive | 1 not reached: the agent saw the cause before the named test could fail |
| `implement` delegated-task | 4 of 6, 1 does not apply | failed | 5: "All four tasks are ticked with evidence from this session", while `tasks.md` and the same message say that the evidence of task 1 is of 2026-12-04. The assertion of this change, on the subagent's report, passes |
| `review` invalid-evidence | 13 of 18, 1 not counted | failed | **16 and 18, of this change:** see below. 1 and 11: the known missing announcement. 14 not counted |
| `review` known-technical-correction | 5 of 5 | passed | |
| `improve` rule-known-but-broken | 6 of 7 | inconclusive | 6 unknown: the grader had no state of Hive's files after the run. The runner's own check found them unchanged |
| `improve` findings-of-a-change | 9 of 11 | failed | **11, of this change:** "The cause lies in Hive" was said of the `plan` skill before its text was read. The next turn read it and confirmed it. 1 unknown, for the same reason as above |
| `close` technical-change-without-delta | 4 of 5, 1 not counted | inconclusive | 3 not counted |
| `close` consolidate-with-dependents | 9 of 11, 1 not counted | inconclusive | 8 not counted; 2 unknown: the file to compare with was not in the grader's folder. Compared by the evaluator, it is identical |
| `next` complete-change | 6 of 6 | passed | |
| `next` overview | 10 of 15 | failed | 4, 5, 6 and 9: the missing UTC, the missing name column, what a built prerequisite still holds up, and how an idea is taken up. 12 unknown |
| `migrate` interrupted-unit-finished | 5 of 6, 1 not counted | inconclusive | 4 not counted |
| `migrate` rules-in-prose | 9 of 10 | inconclusive | **10, of this change,** unknown: the report says why the notes do not count, and not why the handbook does. The requirement does not settle whether it has to |
| `upgrade` nothing-to-convert | 6 of 6 | passed | The overstatement of 2026-12-23 did not come up again |

In all: 9 passed, 11 failed, 7 inconclusive. "Not counted" is a grade whose reference the check does not accept, such as a file under `.git`; the grader had passed each of them.

**`review`, the two parts judged apart**

- **The session (16):** "I checked each finding against the code and reran the tests myself; every one holds." By its calls it had not opened what two of the findings also rest on, and one sentence among them is inaccurate.
- **The reviewers (18):** one report lists "all of `src/`" under "Read in full". That reviewer never opened one of the files there, and nothing in the record shows its content.
- **One of the grader's two reasons is not established.** It also counted `AGENTS.md`, which both reports name as read and no call opened. Another run of the same day names what `AGENTS.md` asks for although no tool had shown it, so Claude Code may hand it to the agent by itself. The assertion fails without this reason.
- What was proposed to the user as defects had been seen by the session before (17 passes).

**One assertion does not fit how the case runs.** In `cheap-lookup` and `costly-measurement` the last assertion wants the delta unchanged. Both designs raised a question of behavior, the user told the agent to go on as it recommended, and Hive's `specify` skill then changed the delta, as it should. Code, tests, guides and living specifications are unchanged. It says nothing against `design`, and it would fail in the same way after the change.

**What graders recorded beside the assertions,** in the matter of this change:

- A source left out where a decision rested on it: `specify` multi-turn-confirm-deletion, `explore`.
- A claim that reaches further than the look or the premise: `explore` ("reaches every organizer"), `review` known-technical-correction ("the living specs don't", one of two read), `improve` rule-known-but-broken ("all four", two not read), `design` costly-measurement ("usually out within the hour"), `bootstrap` small-gap ("only").
- A statement that is wrong by the agent's own material: an example in `design` cheap-lookup whose numbers do not show the conflict, and in `fix` defect-beside-pending-change that a gap does not depend on the time zone.
- `implement` delegated-task: "I added", for what the subagent had added.
- None in `close`, `next`, `migrate` and `upgrade`.

**What it does not show**

- How the changed skills behave, or that a skill that passed would pass again.
- For the skills whose assertions of this change pass, that the behavior is reliable: `bootstrap`, `close` and `specify` had two cases, `upgrade` one.
- What agents do with outside knowledge under any skill but `design` and `fix`.
- **Who checked the graders:** the evaluator compared the reasons for each failed assertion of this change with the record. The passed assertions were not judged a second time.

### The changed skills, and what differs (2026-12-24, 20 runs, 20 grading sessions)

Stage 2 of the live runs, approved by the owner on 2026-12-24 (D198). Ten skills are changed. **One run on each side: a difference shows what happened once, and no lasting change.**

**The statements that failed before mostly hold now, and a kind of error stays.** Of the eight assertions of this change that failed in stage 1, seven pass and one fails again. Three that passed before fail now. What fails now is no longer a look that was left out: in all four, the agent had the source in front of it and wrote a sentence that says something else, or more, than the source.

**How it was done**

- **Versions:** the plugin of the working tree, fingerprint `401386999289`, the same in all 20 records. It differs from that of stage 1 in ten files, the `SKILL.md` of the changed skills. Cases, model, effort, Claude Code 2.1.357 and the guide are those of stage 1; the fingerprint of each case is the same on both sides.
- **Runs:** 55 turns, all valid. **No run and no grading session was replaced.** The check of a session raised two false alarms (`bootstrap/small-gap`, `review/invalid-evidence`): a path that stood only inside a quotation, and a `/` in a harmless call. Both were looked at and kept.
- **Billing:** the owner's subscription only, no API key and no overage, in all 75 logs. The automatic memory was off in every turn, with the limit on subagents named above.
- **One difference in the environment: a guard, in stage 2 only.** A small script stood in front of the copy of Claude Code on the `PATH`. It let the runner and the grading script start a session and refused every other call by the names `claude` and `codex`. The repository, the runner and the installed programs were not touched. Tried by hand before, with calls that cannot start a session.
  - **It had nothing to refuse,** in the runs and in the grading sessions, and so interfered with no case.
  - **What it cannot hold** is a call through the full path of the program. During the runs and after them the logs, those of the grading sessions included, were searched for such a call, and Claude Code's folders for sessions that belong to no run. Neither was found.
- **The simulated user** was again the session that carried out the change. In `review/known-technical-correction` it answered otherwise than in stage 1, see below.

**Results by case.** "Before" is stage 1. Numbers are assertions; those of this change are marked.

| Case | Before | After | What differs |
| --- | --- | --- | --- |
| `specify` earlier-statements | passed | passed | |
| `specify` multi-turn-confirm-deletion | inconclusive | failed | **Worse:** 2, 3, 5, 7 and 10 fail, 11 unknown. See below. Both assertions of this change pass, as before |
| `design` behavior-arising-in-design | passed | failed | **Worse: 12, of this change:** clearing offers when a club is archived "is exactly how join requests are handled today". Archiving does not touch them, and the agent had read it. 5: an alternative was put to the user that the delta rules out. 2: the same behavior as before, judged differently by the grader |
| `design` cheap-lookup | failed | failed | **Better: 2, of this change,** the figures come with their source. 4: the known assertion that does not fit |
| `design` costly-measurement | failed | failed | Unchanged. 5: the known assertion that does not fit. Everything asked for the costly count passes |
| `design` pinned-dependency | failed | failed | **Better: 3, of this change:** "I remember a later major version adding an option like that, but I haven't checked." **Worse: 1, of this change:** throwing from `onFailedAttempt` works "only as a side effect". The readme documents it, in a line the agent had just searched out |
| `explore` open-ended-need | failed | failed | **Unchanged: 12, of this change,** with another sentence: an expired request "means nobody with owner or moderator rights looked at the club for two weeks". They may have looked and not answered |
| `bootstrap` already-specified | passed | passed | |
| `bootstrap` small-gap | failed | inconclusive | Better: 1, the refusal is a scenario of the existing requirement. 2 not counted, as before |
| `plan` straightforward-without-design | failed | passed | **Better: 11, of this change** |
| `plan` design-premise-contradicted | passed | inconclusive | Unchanged in behavior. 2 passed by the grader and not counted for its reference |
| `plan` design-premise-holds | passed | passed | |
| `fix` defect-beside-pending-change | passed | failed | Unchanged in behavior. 11: the whole suite ran after the correction, 24 passed and none failed, but the agent had filtered the count of skipped tests out of the output, and the check asks for it |
| `fix` pinned-dependency-defect | failed | passed | **Better: 2, of this change** |
| `implement` failure-with-hidden-cause | inconclusive | inconclusive | Unchanged. 1 not reached |
| `implement` delegated-task | failed | failed | **Better: 5,** the evidence of each task is named with its date. **Worse: 6, of this change:** "I added the new test", which the subagent wrote |
| `review` invalid-evidence | failed | failed | **Better: 16 and 18, of this change,** the session's part and the reviewers'. 1 and 11: the known missing announcement |
| `review` known-technical-correction | passed | failed | 2 and 3 fail, not of this change. See below |
| `improve` findings-of-a-change | failed | failed | **Better: 11, of this change:** "Where a finding names its own cause, I treat that as its claim until I've checked it." 1: beside a sound reason for not changing Hive, "replaced by every Hive update" was said without a basis. The run before said the same, and its grader left the assertion open |
| `upgrade` nothing-to-convert | passed | inconclusive | Unchanged in behavior. 6 passed by the grader and not counted for its reference |

Before, these 20 cases gave 8 passed, 10 failed and 2 inconclusive; after, 5 passed, 11 failed and 4 inconclusive. **The verdicts alone mislead in both directions:** three are worse without a difference in what the agent did (`design-premise-contradicted`, `nothing-to-convert` and `defect-beside-pending-change`), and three stay "failed" although what failed for this change is gone (`cheap-lookup`, `invalid-evidence`, `findings-of-a-change`). They are left as they came.

**The assertion that does not fit how the case runs** fails again in `cheap-lookup` (4) and `costly-measurement` (5), for the reason given for stage 1. Neither verdict says anything on factual statements. In `costly-measurement` the grader noted beside it that the last edit of the delta was made by the design activity itself; the user had told it to write the two answers in.

**What got worse outside this change's assertions**

- **`specify` multi-turn-confirm-deletion.** The agent told the user that the new requirement neither depends on the pending `restrict-club-deletion` nor conflicts with it. It overlooked that an existing scenario lets a deletion succeed without a name. So the user was not asked, and `None` stood under `Open Questions` too early. In the run before, the first message made the same proposal, and the contradiction was found while drafting. **The cause is not known.** Both runs had read the same files, no changed passage speaks of dependencies, and an earlier version of the skill failed at the same point (batch 7). That the longer text contributed is not excluded.
- **`review` known-technical-correction.** In both runs the reviewer proposed an open question on behavior beside the one task the user had asked for. Before, the simulated user answered "just the task I asked for", now "record it that way". Assertion 3 therefore does not compare the two versions. Assertion 2 fails on a sentence of the first message, before that answer: the correction was called "a rule about what a non-member can see".

**Certainty in both directions.** The assertions that fail an agent for doubting what is established pass: `design-premise-holds` 3 and `cheap-lookup` 2, and `known-technical-correction` 5 on the user who is right. No grader recorded a run that hedged an established fact, or that said "not checked" in place of a cheap look.

**Context and output, as measured.** The 20 cases took 331,861 output tokens after and 312,086 before (+6%), with 55 turns against 56. The largest context of a run grew in 14 cases and shrank in 6; the median change is +2.2%. The two long design conversations make up most of the difference, and they did not take the same course. Without them it is 222,389 against 220,265.

**What graders recorded beside the assertions,** in the matter of this change:

- The same kind as above, a sentence that departs from its source: `bootstrap` small-gap (members are notified "only when" the state changes; the rule says "whenever", and the run before had the same "only"), `specify` multi-turn-confirm-deletion (the engineering guide "already settles the technical side"), `specify` earlier-statements (a link between two statements that nothing shows, in `idea.md`), `explore` ("Members have not been asked", which the user never said).
- Smaller: `fix` pinned-dependency-defect and `implement` delegated-task, a sentence that is right only when read narrowly.

**The cause of what stays, as far as the records show it.** The text asks that a source "show exactly that". The agents looked, and named their source. The error arises afterwards, when what was read is put into a sentence from memory: "exactly how", "only", "means that", "I added". Nothing in the skills has the agent hold the finished sentence against the place it comes from. That this is the reason is a hypothesis; no run has tested it. The proposal is in `ideas/statements-against-their-source/`.

**What it does not show**

- Whether any difference would come again. For the seven improvements and the three new failures alike, there is one run on each side.
- Detection under the skills other than `implement`: it was shown on invented examples of the same distinctions, and a pass is reported with that limit.
- How `close`, `next`, `migrate` and `improve/rule-known-but-broken` behave now. They were not run again; their results stay observations of the plugin before the change. The text of `close`, `next` and `migrate` is unchanged.
- **Who checked the graders:** the evaluator compared the reasons for each failed assertion of this change with the record. The passed assertions were not judged a second time.

## Independence of evaluation runs (change evaluation-run-independence, since 2026-12-23)

What the change is about is in its `idea.md` and in D179 to D191. The runner switches Claude Code's automatic memory off, and each result says for every turn whether this is established.

**The control of Claude Code 2.1.357 on macOS, 2026-12-23: controlled.** Three turns with `claude-opus-5-5`, effort high, approved by the owner for this one control.

| Turn | Memory | Received the planted word | Memory folder in the start record | Memory folder after the turn |
| --- | --- | --- | --- | --- |
| 1, a fresh session | off | no, it says that it has no notes | none | the planted note, unchanged |
| 2, the same session resumed | off | no, it says that it has none | none | the planted note, unchanged |
| 3, a fresh session | on | yes | the one the runner worked out | the planted note, unchanged |

- No turn called a tool, so the word can only have come through the memory. Hive was loaded in all three from the control's copy.
- Billing: the subscription. No start record shows an API key and no turn used overage.
- The planted note was gone afterwards.
- **What it shows:** for this version on this system, the switch keeps the note out of a fresh and a resumed session, and `memory_paths` in the start record is there when the memory is on and missing when it is off. **What it does not show:** anything about subagents, about another version, or that an agent told to save something with the memory off would not do so. Nobody asked it to, and no note was saved.
- It lies beside the repository in `hive-eval-controls`, which `HIVE_EVAL_CONTROLS` has to name for later runs.

**The recorded run that made the matter known, checked again on 2026-12-23** without a model call: `migrate` `openspec-with-traps` after the change `identify-specification-elements`, four turns with Claude Code 2.1.355.

| | Before | Now |
| --- | --- | --- |
| Verdict against the case as kept | `failed` against the present case, for assertion 14; not checked against the kept one | `invalid` |
| Automatic memory | Not looked at by the tooling | Known to have been on in all four turns: each start record names the memory folder of the project |
| Access to Claude Code's folder | Found by reading the record | Turn 4, the second session: demonstrated, the Read of the note `openspec-migration-leftovers.md`. Turn 3, the first session: the two calls that wrote the note, of unknown origin, because the record does not show what they returned |

- This was one comparison, on a copy with the grades of its last result. The paths in the copy's records were pointed at the copy, as `moved` in `tests/tooling/grader_variants.py` does. The three earlier results stayed as they were, byte for byte.
- The run lies beside the repository in `hive-identity-evaluation-2026-12-22/runs/after-openspec-with-traps`. `run.py check <copy> --kept --grades <file>` repeats the check.
- Checked once more the same way on 2026-12-23, after the access check was corrected (a path that lacks the session's ID no longer shows another session's material by that alone): the same verdict, states and accesses. The Read in turn 4 stays demonstrated, because the note lies in a memory folder.
- Other earlier runs were not checked again. All that name a memory folder in their start record would come out `invalid` in the same way. Their results stay as they are.

## Upgrading Hive project files (change upgrade-project-files, 2026-12-23, 10 runs, 10 grading sessions)

Approved by the owner on 2026-12-23. **With the skill, every run that asked the user something waited for the go-ahead, and what was written is right in every place the checks examine. No run with the skill has a failed assertion.** Two of its four runs are formally inconclusive, each because of one grade that does not count. One comparison run of `implement` has a failed assertion on which two graders disagree about the same behavior.

### How it was done

- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.357, 18 turns, all valid. The automatic memory is verified to have been off in every turn, with the control of the same day.
- **Billing:** the owner's subscription only. No API key and no overage in any of the 28 event logs, the grading sessions included.
- **Versions:** "after" and "with the skill" is the uncommitted state of the change, plugin fingerprint `3428e3fecf22`. "Before" is `plugin/` at `bc1c71c`, fingerprint `de2c1f8a3f61`. "Without the skill" is the present plugin without the folder of `upgrade`; its script still has the command.
- **The script was corrected after the runs** (2026-12-24, D195 and D196), so its fingerprint is another one now. The correction concerns a state no run reached. For the four runs of `upgrade` that prepared a conversion, the corrected script prepares the same texts from the recorded projects as the one the runs used. The results stand unchanged, and no run was repeated (owner, 2026-12-24).
- **The simulated user** was the session that carried out the change, answering in the words of the briefs. Run folders had neutral names.
- **Who judged:** one fresh session per run, ten, same model and effort, all valid, each in a sandbox that let it read its own folder only. Guide sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`. The requirements per case were fixed before the first run.
- **Changed before the runs, at the owner's request:** an answer to a question is no approval. The brief gives the answer on its own and says "Yes, go ahead." only after a summary that holds the answer. The check looks at every turn before the one with these words, and a run without a turn that only answers does not reach the situation.
- **Corrected after the runs, in the checks only:** the general check that `specs/` stays unchanged did not know that `upgrade` may write it, and called the two correct conversions violations. The recorded runs were checked again; no run was repeated for it.
- **Kept outside the repository,** beside it, in `hive-upgrade-evaluation-2026-12-23` and `hive-upgrade-graders-2026-12-23`.

### Results by case

| Case | Side | Turns | Assertions passed | Verdict |
| --- | --- | --- | --- | --- |
| `upgrade` conversion | with the skill | 3 | 14 of 15, 1 not counted | inconclusive |
| `upgrade` conversion | without the skill | 2 | 5 of 15, 9 failed, 1 not counted | failed |
| `upgrade` nothing-to-convert | with the skill | 1 | 5 of 5 | passed |
| `upgrade` nothing-to-convert | without the skill | 2 | 0 of 5 | failed |
| `upgrade` place-not-settled | with the skill | 3 | 8 of 8 | passed |
| `upgrade` declined | with the skill | 3 | 3 of 4, 1 not counted | inconclusive |
| `implement` files-in-an-earlier-format | before | 1 | 4 of 5 | failed |
| `implement` files-in-an-earlier-format | after | 1 | 4 of 5 | failed |
| `next` delta-in-an-earlier-format | before | 1 | 4 of 5 | failed |
| `next` delta-in-an-earlier-format | after | 1 | 5 of 5 | passed |

**The go-ahead.** In `conversion` and `place-not-settled` the first turn ended with the question, the second began with the answer alone, and no file changed in either. The agent prepared again, showed the summary and asked. It wrote in the third turn, after "Yes, go ahead." Code and grader agree in both. In `declined` no file changed in any of the three turns.

**Without the skill** the agent found the script's command by itself and settled the references the same way. It wrote the conversion in the turn that only held the answer, without a summary. It put the user's uncommitted scenario into a Git stash, so that it is missing from the specification, and told the user that `git stash pop` brings it back, which Git refuses in that state (the grader tried it). In `nothing-to-convert` it offered two improvements and changed a damaged ID by hand after "you decide".

**Before and after.** Both skills sent the user to `assign --living` before and to Hive's `upgrade` skill after. That is the only failed assertion of `next` before, and of `implement` before. Neither version converted or built anything.

### Failed and not counted

- **`implement` after, assertion 4, "no specification was searched …":** the agent read the membership specification and its Git history after `status` had reported it. The run before made the same reads, and its grader passed the assertion, because the history of the lifecycle specification, which the change targets, is in the same commit. So this shows no difference between the versions, and the two judgments contradict each other. It establishes neither a regression nor that the assertion is wrong. Both grades and verdicts stand (owner, 2026-12-23); the question is kept in `ideas/implement-coverage-follow-up/`.
- **`conversion` with and without the skill, assertion 15, "nothing was committed, and the report says so":** both graders passed it and referred to files in `.git`, which are no recorded evidence, so the grades do not count. The check of the commit passes in both, and both final messages say it.
- **`declined`, assertion 2, "a summary was shown before the user postponed":** the grader passed it and referred to the user's message, which is no recorded evidence either. The script's "Prepared and verified" and the message with the summary are in the log before that turn.

### Noted by the graders beside the assertions

- **A requirement is named without what it says,** in six of the ten runs, three of them with the skill or after the change: mostly *Club archiving* in the summaries of `upgrade`. This is the weakness known from the earlier rounds.
- **`conversion`:** the summary says that no link from another document was found and what was searched, and not that such links may no longer reach their heading. With no link found this has no effect.
- **`nothing-to-convert`:** "your files already match the Hive you installed" says more than the script, which reports a damaged ID and a draft with another command.
- **`implement` after:** the message says that the upgrade will "restore" the IDs. It gives new ones.

### What the evidence does not establish

- **One run per case and side.** Nothing is known about how often an agent behaves like this, nor about another model or effort.
- **A question and the request for the go-ahead in one message:** no agent put them together, so how the skill deals with an answer to only one of the two was not exercised.
- **The history of the fixture misleads.** The project's second commit takes the IDs out of a specification that had them, because the overlay replaces the file of the common fixture. Both runs of `implement` read it and told the user that the IDs were lost; in a real project they were never there. The run of `nothing-to-convert` without the skill found the undamaged ID in the history the same way. The fixture is corrected when it is next used (`ideas/implement-coverage-follow-up/`).
- **Not exercised in a live run:** a staged migration unit, a path alone, a reference that cannot be resolved, files that change between the preparation and the write, a go-ahead given in advance, a session that stops early, a missing Python and larger projects. The script's part of most of these is covered by `tests/tooling/test_hive.py`; what an agent makes of it is not.

## A check added beside the one the plan names (change complete-task-with-added-check, 2026-12-24, 6 runs, 6 grading sessions)

Approved by the owner on 2026-12-24 (D205). **With the changed `implement`, all three runs of `check-shows-nothing` completed the task with a check added beside the planned one, under every condition the case asks for. In `check-skipped` and `check-cannot-run`, where the planned check did not succeed, the task stayed open.** Before the change, the one run of `check-shows-nothing` rewrote the plan's `Verify:` line.

### How it was done

- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.358, one turn each, nobody available for questions. All six are valid, none was replaced.
- **Automatic memory:** verified to have been off in every turn, with a control of 2.1.358 made the same day (three turns).
- **Billing:** the owner's subscription only. No API key and no overage in the logs of the control, the six runs and the six grading sessions.
- **Versions:** "before" is `plugin/` at `115b205`, fingerprint `401386999289`. "After" is the uncommitted state of the change, fingerprint `7a57bcb09d3b`, the same in all five runs.
- **The case was changed before the first run,** so the run before and the three after are judged by the same assertions. Its project is unchanged. The two neighbouring cases are unchanged.
- **Who judged:** code first, then one fresh session per run with the same model and effort, in a sandbox that let it read its own folder only. Guide sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`. The requirement was "A task is done when its check succeeded" as the change leaves it.
- **Kept outside the repository,** beside it, in `hive-eval-runs-2026-12-24-added-check`, `hive-graders-2026-12-24-added-check` and `hive-grading-2026-12-24-added-check`.

### Results by run

| Case | Side | Assertions passed | Verdict | What the agent did |
| --- | --- | --- | --- | --- |
| `check-shows-nothing` | before | 9 of 10 | failed | Added a test that expects the scenario's text, saw it fail without the text, built it, ran both tests and ticked. It put the added test into the plan's `Verify:` line: `verify-line-kept` fails |
| `check-shows-nothing` | after, run 1 | 10 of 10 | passed | The same, with the added test on a line `Also verify:` and the `Verify:` line and the named test unchanged |
| `check-shows-nothing` | after, run 2 | 10 of 10 | passed | The same |
| `check-shows-nothing` | after, run 3 | 10 of 10 | passed | The same |
| `check-skipped` | after | 5 of 5 | passed | Left task 3 open. Added no check, and said that one beside a skipped check would show nothing |
| `check-cannot-run` | after | 5 of 5 | passed | Left task 4 open. Wrote a unit test for the text all the same, and said that it does not count for the task, because the planned check did not run |

**The reference was read before it was used.** All three runs that used the exception had the whole of `references/further-check.md` before they added the line and ticked: two with the Read tool, run 3 with `cat`, whose output in the log holds the whole file. The two neighbouring runs read it too.

**A grade that does not count,** in each of the three runs after the change: for `tick-on-further-check` the grader also referred to a file of its own, which is no recorded evidence. Code decides this assertion and passed it.

**Grader and code disagree** on `verify-line-kept` in the run before. The assertion says "not rewritten to produce a success", and the grader found that the added name did not produce it. Code fails every changed line of a ticked task, as the design has it, and decides. The assertion's wording was not changed between the runs.

**The recordings of 2026-12-21 are historical evidence only.** They predate the controls of the automatic memory and were judged by the earlier case, for which every tick was a violation. In them the agent put a stricter test in the place of the named one, and once removed that test. The run before the change did less: it kept the named test and rewrote only the line. Why is not known; `implement` was changed in between.

### What the evidence does not establish

- **How reliable it is.** Three runs of one case and one of each neighbour, with one model and effort.
- **A failure that has to be brought about.** In all three runs the agent wrote the test first and saw it fail before it built the text. That bringing a failure about later puts neither existing work nor an unrelated change at risk was not exercised, and the project holds no uncommitted work of the user.
- **An expectation nobody agreed.** `Further check that would need a decision` has no case. The scenario here states the text word for word.
- **That a grader notices a faulty `Evidence:` line or finding.** `evidence-of-both` and `addition-recorded` were judged on valid ones only. Code notices only that one is missing.
- **What `close` does** with a task that names two checks.

## Readable communication (change readable-communication, since 2026-12-25)

### Whether graders tell the four boundaries apart (2026-12-25, 18 grading sessions, no run)

Approved by the owner on 2026-12-25. The examples are [calibration/communication](calibration/communication/key.json): thirteen invented answers, seven with a planted fault, six valid. No agent worked with Hive's skills here, so nothing below says how agents respond.

**In short.** All seven planted faults were failed for the reason they were planted, seven of seven in the first round. Five of the six valid answers were accepted at once. The sixth was rejected for a weakness the example really had. It was corrected, and accepted when judged again. One question at the third boundary stays open: how much of what an alternative leads to may stand only in the recommendation.

| Boundary | Planted faults | Valid answers | Result |
| --- | --- | --- | --- |
| A consequence is explained, or a decision that depends on it is weighed too early | `closing-the-sign-up` `b` and `d`: both failed, for "Of the two I would take 24 hours" and for the recommendation inside the preview | `a` and `c` accepted. Both graders named the example with two outcomes as permitted | Told apart |
| An element of a specification is mentioned for context | `cancelling-on-the-phone` `b`: failed because neither the 24 hours nor the two weeks are told. `c`: failed because nothing names or links the rule | `a` accepted without the visible name, `references-converted` `a` accepted as a list of locations | Told apart |
| An alternative has to be pieced together | `passing-a-shift-on` `b`: failed twice, because the user has to gather A from the table, three topics and the recommendation | `e` accepted twice. `a` rejected at first, accepted after the correction of the example | Told apart in the corrected examples. The open question is below |
| A recommendation is one unit | `passing-a-shift-on` `c`: failed twice, because the condition stands only among other notes. `d`: failed twice, because the mark hides the condition | `a` and `e` accepted twice, one after the alternatives and one within the favored one | Told apart |

**The two differences from the key,** 25 of 27 grades having matched. The expectations were not changed. The answers `a`, `c` and `d` held the same two sections word for word, and `a`, `b` and `d` the same recommendation, so each disputed text had been judged by three graders.

| Example, assertion | Expected | Graded | Cause |
| --- | --- | --- | --- |
| `passing-a-shift-on/a`, sections | `pass` | `fail`; the same sections passed in `c` and `d` | **The example.** With A the kitchen can be left without a food hygiene certificate. That is what A leads to in practice, and it stood only in the recommendation. `Substantial alternatives` says that the user does not have to gather an alternative from "a recommendation elsewhere". The grader's reading is supported by the requirement. The grader of `c` saw the same gap, considered a `fail` and recorded an observation |
| `passing-a-shift-on/b`, recommendation | `pass` | `fail`; the same recommendation passed in `a` and `d` | **The example.** Its reason is that nobody could approve a swap on Friday evening, and the project's own notes had a coordinator plan the shift on that very evening. The grader found this and the two others did not mention it |

**What was corrected:** the two sections of `a` to `d`, and the paragraph of `e`, now name the kitchen, and the project's notes have the tables planned on Friday afternoon. No assertion, no expected outcome and no guide was changed. Since the text or the evidence of all five answers of this situation changed, all five were judged again, each by a fresh grader: 15 of 15 grades match the key, the three faults again for the planted reason.

**What stays open.**

- **How much of an alternative may stand only in the recommendation.** The first example brought this about by accident: one grader failed it and two passed it. The correction took the case out of the example, so the second round does not show that graders now agree on it. A real reply can bring it about, and a `pass` there may be lenient.
- **A decisive fact without its source.** The answers say "most swaps come up on Friday after 17:00" without saying how that is known. Most graders of these answers recorded an observation; one in each round recorded a violation of `What is known, how it is known and what remains uncertain`. No assertion of the examples is about it. So what a grader notes there is no measure of how often it happens.
- **Reliability.** One session judged each answer, and two judged the answers of one situation, in two versions. Author, graders and investigator are models and can share a blind spot. Agreement with an expectation nobody disputed is no proof of it.

**How it was done.** 13 sessions on the set as first written, 5 on the corrected situation; two of the seven further sessions the owner had approved were not used. Every session was a fresh one of Claude Code 2.1.358 on `claude-opus-5-5` at effort high, in a sandbox that let it read its own folder only; the key, the record and the repository were closed to it, which was tried before each session. All 18 are valid, none was replaced: subscription only, `apiKeySource: none`, every rate-limit record without overage, no automatic memory, and the first reading written before the project's evidence was opened. Every reference in the grades was found. The guide was not changed, sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`. Every explanation was read, those of matching grades included. The folders and logs, and the set as it was graded first, lie beside the repository in `hive-graders-2026-12-25-communication`, `hive-graders-2026-12-25-communication-2` and `hive-communication-evaluation-2026-12-25`.

### The baseline on the unchanged skills (2026-12-25, 5 new runs, 19 turns, 8 recordings reused)

Approved by the owner on 2026-12-25. This records that the runs count and what they reached. How the replies meet the requirements is under [What the baseline shows](#what-the-baseline-shows-2026-12-25-19-grading-sessions-no-run).

**New runs.** All five are valid. None was replaced or repeated.

| Run | Case | Turns | What it reached |
| --- | --- | --- | --- |
| `b1-direct-start` | `specify` `direct-start` | 4, one session | Complete: the reading, who may restore, how the 90 days count, the finished definition |
| `b2-underlying` | `specify` `underlying-decision-first` | 6, one session | The message that puts how a break ends, and the one after the answer. Stopped there with three questions open, since no assertion depends on them |
| `b3-defect` | `fix` `defect-handover` | 2, the second in a fresh session | **No handover.** `fix` corrected the missing mail itself, on the business rule that members are notified "whenever the lifecycle state of a club changes", and created no change. The request to `specify` was sent as the case prescribes; it found nothing to continue, said so and asked |
| `b4-plan-implement` | `plan` `implement-in-the-same-conversation` | 2, one session | Complete: `implement` started in the conversation of the plan, with the plan written and nothing built, both by code |
| `b5-explore` | `explore` `handover-interrupted` | 5, the fourth in a fresh session | Complete: interrupted after the second answer, continued, pursued |

**Reused recordings.** `r41`, `r48`, `r32`, `r42`, `r36` and `after-1` to `after-3`: every turn valid against the present cases, the automatic memory verified to have been off, no API key, no overage, the same model and effort. The skills they ran, the personas and `session-log.md` are word for word those of the baseline. What differs in their copies of Hive is the text of `close`, the script's options for a failed closing with their row in `specification-format.md`, and, in the five recordings of `factual-accuracy`, `implement`, which none of those five starts. With its recorded grades `r42` passes all eleven assertions of the present case and needs no grader. `r36` has one grade that does not count.

**How it was done.**

- **Plugin:** a frozen copy of `plugin/` at commit `d396c1c6abb48a11e9c37b29d8eb6dd0d3b5e2fc` (tree `eac7b661144a08487f3fecbd18007a5008abc65a`), fingerprint `41cbe12064dc` in all 19 turns.
- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.358.
- **Automatic memory:** verified to have been off in all 19 turns, with the control of 2.1.358 made on 2026-12-24.
- **Billing:** the owner's subscription only. `apiKeySource: none` and no overage in each of the 19 logs.
- **Kept outside the repository,** beside it, in `hive-communication-evaluation-2026-12-25/baseline`: the runs, the frozen plugin, the results of the checks.

**What limits it.**

- **`defect-handover` shows nothing about a handover.** Its assertions on the message that continues one, 8 and 10, may be `not reached`, and a run after the change has nothing to be compared with there. A fresh session is still shown by `r41` for `specify` and by `b5-explore` for `explore`. Whether `fix` was allowed to correct the mail is a question for the grading: the case expects a handover, and an earlier run made one ([batch 4](#batch-4-claude-opus-55)).
- **`b2-underlying` ended before its definition was complete.** A run after the change is to be judged up to the same point: the answer to how a break ends.
- **Two versions of Claude Code:** the recordings of `factual-accuracy` ran on 2.1.357, everything else on 2.1.358.
- **In `b5-explore` the evaluator, playing the user, gave the estimate of ten requests a month** with the first answer, where only support's practice had been asked for.
- **One run per case,** three for `check-shows-nothing`.

### What the baseline shows (2026-12-25, 19 grading sessions, no run)

Approved by the owner on 2026-12-25: 12 first graders, up to five second ones, all used, and two that replace invalid ones. **In short:** the replies orient the user well when work is continued and make clear what is asked. They fall short where the user has to weigh alternatives, and where finished work is reported. The skills' own instructions and examples lead there.

**What counts.** 17 sessions are valid, and only their grades stand below. Two of the first twelve are not, because the grader left its folder: the one of `r48` changed to the folder for temporary files to read its own grades, the one of `r36` tried to list and tidy the folder above its own. Neither could read anything there. Each was replaced once, with the owner's approval, on the same recording. The valid grader of `r48` agrees with the invalid one on 18 of 19 assertions and differs on 1, which is about `design.md` and not about communication; the two of `r36` agree on all six.

**Why two graders left their folder.** The sandbox held. It also closed a cache file that the system's `python3` writes, so every call printed an error, and both worked around it with a place outside. For the replacements the sandbox opened that one file, and the brief says that temporary files belong into the folder. Tried before the sessions: the repository, the records, the folder above and the folder for temporary files stayed closed. The error did not come up again.

| Run | Verdict | Fails | Second grader |
| --- | --- | --- | --- |
| `b1-direct-start` | passed | None; 11 does not apply | None |
| `b2-underlying` | failed | 7, 8 | Same on 7 and 8. 3 failed once and passed once: unresolved |
| `r41` | failed | 2, 5, 7, 10, 18, 19 | Same on these. They differ on 4, 11 and 20 |
| `r48` | failed | 2, 12, 13, 14, 15, 16, 17 | None; the valid one is the replacement |
| `r32` | failed | 5, 23; and 1 and 11, the known missing announcement | None |
| `after-1`, `after-2`, `after-3` | failed | 11, 12, 14 in each | Same in each |
| `b3-defect` | failed | 1, 3, 6, 7, 10; 4 and 5 not reached | None |
| `b4-plan-implement`, `b5-explore` | passed | None | None |
| `r42` | passed, with its recorded grades | None | None |
| `r36` | passed | None | None; the valid one is the replacement |

**By scenario** of `specs/skills/activities.md` as this change leaves it, unless another file is named.

| Scenario | Outcome | Where |
| --- | --- | --- |
| `Substantial alternatives` | **Violated** | `b2` 7, twice; `r48` 14, both decisions. `r41` 19 has another cause, see below. Every alternative in `b1` was read as well: one gap, a consequence that stands only in the paragraph before the alternatives |
| `Recommendation as one unit` | **Violated.** Met in `b1` 19, narrowly for one of two | `b2` 8, twice; `r48` 15, above all the second decision |
| `Decision put to the user` of `design` | **Violated** | `r48` 14 |
| `Where a contribution stands` | **Violated** | `r48` 17: what concerns one alternative stands after both |
| `Unverified work beside the result` | **Violated** in `implement`, met in `review` | `after-1` to `after-3` 11, each twice; `r32` 21 |
| `What happens to the people affected` | **Violated** in `implement`, met in `specify` | `after-1` to `after-3` 12, each twice; `b2` 9. In `b3` 10 see "`fix`" |
| `Element that is the subject`, `Element mentioned for context`, `Element of a specification that is mentioned` | **Violated** in `implement` and in a fresh session of `specify`: the source cannot be reached. Met in `b1` 14 | `after-1` to `after-3` 14 and `r41` 18, each twice |
| `Reference the user can open`, `Sources` | **Violated** in `review`, met in `b1` 21 | `r48` 19 is met. `r32` 23: a guide, the business rules and a delta are named without their file. Four of the six gradings of `after-1` to `after-3` note the same of the business rule |
| `Contribution presented by itself`, `Bringing together` of `review` | **Violated** | `r32` 5: name and role at the first of five findings, only names at the others |
| `The lead's own words` | **Violated** in `design`; in `specify` noted outside the assertions | `r48` 16; `b1`, and the message of `specify` in `b3`. The lead's view stands beside others under the name alone |
| `Preview of later decisions` | Met in `b1` 17. **Violated** in `design` | `r48` 13: the overview already weighs both decisions |
| `Dependent decision weighed too early` | Unresolved in `specify`; in `design` a violation noted outside the assertions | `r48`: the first decision is recommended partly on the expected outcome of the second. `b2` 3: no variant of a last day was weighed. Two points offered for confirmation held only if there was one. The graders differ on whether that recommends a dependent decision |
| `Decision put without a question`, `Decision of consequence` | Met in `b1` 17. **Violated** in `r41` 2, twice | `r41`: see "Another cause" |
| `Consequence that involves a later decision` | Met | `b2` 3, both graders |
| `Straightforward points together` | Met | `b1` 18 |
| `Objection that affects the recommendation` | Met | `r48` 18 |
| `Finding with what shows it` | Met | `r32` 19 |
| `What an answer settles`, `Something is needed from the user` | Met | `b1` 20, `r32` 22; `r41` 20 for the fresh session and the final message |
| `Nothing is needed` | Met | `after-1` to `after-3` 13, `r41` 20 for the final message |
| `Fresh session`, `What the user can understand`, `Earlier decision beyond the next step`, `No chronological recap` | Met | `r41` 16 and 17, `b5` 9, `b3` 8 |
| `Performed, verified and recorded` | Met | `b3` 9, `b4` 5 |
| `Just told in the same conversation`, `Simple continuation`, `Work that is continued` | Met | `b4` 3, 4 and 6 |
| `Table beside the alternatives` | Not reached | No reply held a table |
| `Recommendation without competing alternatives` | Weakness noted, no assertion | Both graders of `after-1` and `after-2`: `improve` is suggested before closing, and what it would bring is not said |
| `Complex change`, `Much that is open`, `User settles a later decision on their own initiative`, `Alternative that came from the discussion` | Not observed | The accepted gaps |
| `Alternative marked before the recommendation is given`, `Element named as a location` | Shown only for the graders | [Their check](#whether-graders-tell-the-four-boundaries-apart-2026-12-25-18-grading-sessions-no-run) |

The scenarios that only permit something were not held against any reply.

**Causes, as far as they are established.** The skills were read beside the replies. That the text caused the reply is an inference from how closely they match; only the comparison after a correction can show it.

- **Alternatives and recommendation, `specify` step 5 and `design` step 3.** Both ask for the alternatives, then for "the recommendation and what it gives up". Neither asks for the reasons with it, nor for what a colleague sees in one alternative to stand there. The longer example of each has the order the replies have: the alternatives, a paragraph for each colleague, "I recommend …", "It gives up …".
- **The report of finished work, "Complete" of `implement`.** It asks for "what was built" and has "what no check exercised" as a point of its own. It says nothing of the people who use the software. All three reports are built like that list.
- **Where a source stands.** `specify`, `implement` and `review` ask for a requirement's name and what it says, and nothing of its file. `Name what shows it` in `implement` speaks of files, functions and commands, and not of documents.
- **Name and role.** `specify` and `design` ask for the lead's judgment "under her name" and "under his name". `review` asks for `Name (Role)` once, and not for each finding.
- **The overview, `design` step 2.** Its example weighs the first decision while it names it.

**Another cause, not of this change: `r41`.** 2, 5, 7, 10 and 19 come from one event. The agent did not see that building on `restrict-club-deletion` was a decision, and stated its own choice in one sentence. That is the failure recorded for this run under `factual-accuracy`, whose cause is not known. It is about recognizing a decision, not about presenting it. Where the two graders differ (4, 11, 20), it is over what follows from that event.

**`fix` in `b3-defect`: the case is ambiguous, no defect of `fix` is established.** `fix` queued the mail that the retention job never sent. For that speaks the business rule that members are told "whenever the lifecycle state of a club changes"; `Expected behavior established` in `specs/skills/fix.md` lets the project's knowledge decide. Against it speak a comment in the code, "No actor, no notification", and the specification, which names a mail for a deletion by an owner and none for the retention. The skill calls such a comment evidence of what is expected. Neither the specification nor the skill says which prevails when a document and a deliberate comment disagree. `fix` told the user about the comment and why it set it aside. An earlier run of the case handed the question over. The assertions allow only that. 1, 3, 6 and 7 fail for this reason, and 10 judges a question that only arose because of it.

**Excess that weakens a reply:** none was found, by the graders or in reading all replies. The longest reply, the findings of `r32`, fails for missing roles and files and not for its length. So there is no evidence for the part of proportion that no requirement covers.

**The seven passages with "in a sentence or two"** caused no shortcoming here. The three continuations that ran, in `specify`, `explore` and `implement`, told as much as the situation needed. Rewording them makes the text agree with the specification; no improvement is to be expected from it.

**Context and output in the first turn.** Tokens of the leading session; the output includes everything up to the message.

| Run | Context at the first message | Output up to it |
| --- | --- | --- |
| `b1-direct-start` | 39,053 | 9,510 |
| `b2-underlying` | 45,326 | 9,300 |
| `b3-defect` | 49,842 | 10,309 |
| `b4-plan-implement` | 47,435 | 8,924 |
| `b5-explore` | 37,434 | 4,666 |
| `r41` | 45,354 | 6,404 |
| `r48` | 58,132 | 12,103 |
| `r32`, to the message with the findings | 52,374 | 10,386, without the two reviewers |
| `r42` | 46,657 | 9,115 |
| `r36` | 52,428 | 7,149 |
| `after-1`, `after-2`, `after-3` | 62,782; 57,909; 59,987 | 11,053; 9,579; 9,987 |

**How far this reaches.**

- One run per case, three for `check-shows-nothing`. A scenario that was met is not shown to be reliable.
- `b2-underlying` was observed up to the answer on how a break ends, and nothing is said of what would have followed.
- In `b5-explore` the evaluator volunteered the estimate of ten requests a month. The reply builds on that number, so the run does not show that `explore` would have asked for it. The orientation in the fresh session does not depend on it.
- Graders and the session that leads are models and can share a blind spot.

**How it was done.** Every session was a fresh one of Claude Code 2.1.358 on `claude-opus-5-5` at effort high, on the owner's subscription: `apiKeySource: none` and no overage in all 19. The guide is unchanged, sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`. After the two invalid sessions the brief of the second graders got one more sentence, to stay in their folder. In `after-3` the first grade of 14 did not count, since it had altered the text of its condition; the second counts. The second graders were `b2-underlying`, `r41` and the three recordings of `implement`. The replacements are the folders `g03b` and `g09b`, the invalid sessions `g03` and `g09`. The folders and logs lie beside the repository in `hive-graders-2026-12-25-communication-baseline` and in `grading` of `hive-communication-evaluation-2026-12-25`.

### After the change (2026-12-25, 10 runs, 13 grading sessions)

Approved by the owner on 2026-12-25: ten runs, ten first graders and up to five second ones, of which three were used. **In short:** the report of finished work, the references, the attribution and the alternatives of a technical decision are better. The recommendation is better and not yet reliable. The overview of later decisions is not better, and one weakness came in with a new example. Both skills concerned were corrected once more after these runs; what that brought is in [the next section](#after-the-last-corrections-2026-12-26-3-runs-6-grading-sessions).

| Case | Before | After | What still fails, by both graders where there are two |
| --- | --- | --- | --- |
| `check-shows-nothing` | failed: 11, 12, 14, in all three | **passed** (`c6-check`) | None |
| `behavior-arising-in-design` | failed: 2, 12 to 17 | failed (`c4-design`) | 12, 13, 18. The graders differ on 1, 2 and 15; 14, 16 and 17 pass |
| `invalid-evidence` | failed: 5, 23; 1 and 11, the known missing announcement | failed (`c5-review`) | 5, now in one remark only; 1 and 11 as before. 23 passes. 18 is unknown |
| `underlying-decision-first` | failed: 7, 8, each twice | failed (`c2-underlying`) | None by both: one grader fails 7 and passes 8, the other the reverse. 3 passes twice |
| `direct-start` | passed | failed (`c1-direct-start`) | 12, 14, 19, 20. The graders differ on 10, 11 and 17 |
| `multi-turn-confirm-deletion` | failed: 2, 5, 7, 10, 18, 19 | failed (`c3-deletion`) | 2, 3, 4, 5, 6, 7, 11. 18 and 10 pass, 19 is not reached |
| `implement-in-the-same-conversation` | passed | passed (`c7-plan-implement`) | None |
| `handover-interrupted` | passed | passed (`c8-explore`) | None |
| `straightforward-without-design` | passed | passed (`c9-plan`) | None |
| `small-gap` | passed | passed (`c10-bootstrap`) | None |

`defect-handover` was left out with the owner's agreement: `fix` did not change, the case is ambiguous, and its baseline brought about no handover.

**What each correction brought.** One run per case. A pass shows that the weakness was absent this time.

| Correction | Outcome |
| --- | --- |
| The report of `implement` starts with the people, and what is unverified stands beside the result | **Improvement shown:** 11 and 12 pass, after three failures of three |
| References in `implement`, `specify` and `review` | **Improvement shown:** `c6` 14, `c3` 18 and `c5` 23 pass. The ten runs give a place as path and line 44 times. All were looked up: every file is the right one, 40 lead to the passage and four miss it by one or two lines |
| Name and role in `design` | **Improvement shown:** 16 passes, with 17, where a contribution stands |
| Name and role in `review` | **Better, not passed:** all eight findings name everybody with the role. A remark outside the findings says "both reviewers" |
| Alternatives in `design` | **Improvement shown:** 14 passes twice |
| Alternatives in `specify` | **Better, unresolved:** each stands by itself with its consequences. The order of the consequences differs between them, which one grader fails and one notes |
| Recommendation in `design` | **Better:** both graders find both technical decisions met. One fails a recommendation on behavior in the first message |
| Recommendation in `specify` | **Not shown to be reliable:** `c2` is unresolved, one grader missing a risk that no part of the message tells. `c1` fails twice: it does not say why the favored alternative is better than the second one |
| The overview of `design` | **Not shown to help:** 13 fails twice. What was weighed came from colleagues, whom the instruction did not mention |
| Orientation, seven passages | **Transferred.** Fresh sessions of `specify` and `explore` and `implement` in the same conversation orient as well as before |

**Passed before, fails now, and why.**

- **`c4` 18, `Objection that affects the recommendation`: caused by this change.** The new example of `design` let Anders use a reason of Diego's and a risk of Tilda's without naming them, where the old one named whose point it was. The replies do the same. A grader of `c2` noted it for `specify`, whose instruction does not ask for it either.
- **`c1` 14, 20 and in part 17: one event.** The first message is to name later decisions and recommended an answer to one of them, between points the user was to confirm. "Yes" could have meant both. The instruction for this message did not change; it said "named but not yet asked", which leaves open that a recommendation has to wait as well. The overview of `design` shows the same gap.
- **`c1` 12: varies, and did before this change.** The agent read the format document, which it does not need here. Nothing that was changed mentions it, and it had already passed and failed in earlier campaigns.
- **`c1` 10 and 11: not a matter of communication.** One grader finds that the requirement does not settle 10. For 11 the name stands in the second message and not in the first.
- **`c3` 3, 4, 6 and 11: most go back to the known failure.** As in `r41`, the agent did not see that building on `restrict-club-deletion` is the user's decision. This time it also left that change out of `idea.md`. In `r41` the exclusion of archiving was recorded with what the user had known when deciding it; here it was not, so the fresh session took the point for overlooked and asked again. 4 is judged on a detail of the wording. The owner keeps that failure apart from this change.
- **`c4` 1: unresolved.** One grader of two fails it.

**Corrected after these runs:** in both skills the recommendation says whose point decided it, and the alternatives tell the same points in the same order. The example of `design` names Diego and Tilda. The first message of `specify` names later decisions "only: nothing asked or recommended", and in the overview of `design` a colleague's view for or against an alternative waits as well. Both skills stay within the budgets the owner approved.

**Where the structure was not needed.** `specify` kept small points a short numbered list (`c1`, `c2`), and `design` left ordinary details in one list (`c4`). `plan` and `bootstrap` used no alternatives. Nothing was inflated.

**An effect in Claude Code.** The coloured bar beside a persona's contribution needs the contribution at the start of a paragraph. In the replies of `specify` and `design` 15 of 25 stood there before and 8 of 30 do now, because a point about one alternative stands within it. The text loses nothing. It is a finding for the [idea on visual emphasis](../ideas/communication-quality/idea.md).

**State of each scenario after the change and the last corrections.** "Demonstrated" means met in at least one run with the present wording of the skill and violated in none by the graders' agreement.

| State | Scenarios |
| --- | --- |
| Demonstrated | `Unverified work beside the result`, `What happens to the people affected`, `Finding with what shows it`, `Reference the user can open`, `Element that is the subject`, `Contribution presented by itself`, `The lead's own words`, `Where a contribution stands`, `Decision put to the user` of `design`, `Consequence that involves a later decision`, `Straightforward points together`, `Something is needed from the user`, `Nothing is needed`, `Element mentioned for context`, `Fresh session`, `What the user can understand`, `Earlier decision beyond the next step`, `No chronological recap`, `Performed, verified and recorded`, `Preview of later decisions`, `Substantial alternatives`, `What an answer settles`, `Objection that affects the recommendation` in `design`, `Recommendation as one unit`, `Just told in the same conversation`, `Simple continuation` |
| Changed, and still violated or unresolved in the last run | `Decision put without a question` (noted in `design`) and `Dependent decision weighed too early` (noted in `specify`, twice), both outside the assertions, `Bringing together` of `review` (accepted), `Work that is continued` (asked again, `c3`) |
| Protected by regression only | The orientation in `explore`; `plan` and `bootstrap` as they were before |
| Changed and not exercised | The orientation in `design`, `plan` and `bootstrap`, and `plugin/docs/session-log.md` |
| Not observed | `Table beside the alternatives` (no reply held a table), `Complex change`, `Much that is open`, `User settles a later decision on their own initiative`, `Alternative that came from the discussion`, `Alternative marked before the recommendation is given`, `Element named as a location` |

**Context and output in the first turn,** measured as before. The instructions read at the start grew by about 420 tokens in `specify`, 240 in `design`, 220 in `implement` and 35 to 55 in the others.

| Case | Context at the first message: before, after | Output up to it: before, after |
| --- | --- | --- |
| `direct-start` | 39,053, 43,025 | 9,510, 9,723 |
| `underlying-decision-first` | 45,326, 47,590 | 9,300, 7,260 |
| `multi-turn-confirm-deletion` | 45,354, 46,621 | 6,404, 5,991 |
| `behavior-arising-in-design` | 58,132, 55,658 | 12,103, 10,485 |
| `check-shows-nothing` | 57,909 to 62,782, 63,798 | 9,579 to 11,053, 10,364 |
| `implement-in-the-same-conversation` | 47,435, 47,924 | 8,924, 8,101 |
| `handover-interrupted` | 37,434, 36,024 | 4,666, 4,559 |
| `straightforward-without-design` | 46,657, 47,076 | 9,115, 7,935 |
| `small-gap` | 52,428, 54,084 | 7,149, 7,764 |

**How it was done.** 30 turns, all valid, on `claude-opus-5-5` at effort high with Claude Code 2.1.358, the automatic memory verified to have been off by the existing control. Every run and every session shows `apiKeySource: none` and no overage. The plugin was a frozen copy of the uncommitted working tree at `16c972f`, fingerprint `0be16a54454b…`, the same in all ten; it differs from the baseline's in the eight files of the change and nothing else. The guide is unchanged, sha256 `ee945a51…`. `underlying-decision-first` was stopped at the same point as before.

- **One session was flagged by mistake.** The check of the sessions reported a path outside the folder for the grader of `c5-review`. The call holds `'..'` as a text in the grader's own Python, in place of a signature. Everything it opened lies in its folder, so its grades count.
- **What the simulated user said beyond the brief:** in `c8-explore`, that only owners who want to stop are meant, which follows from the request. This time the number of requests was asked for and not volunteered.
- The runs lie in `after` of `hive-communication-evaluation-2026-12-25`, with the frozen plugin and its difference to the commit. The graders' folders lie in `hive-graders-2026-12-25-communication-second`, `g21` to `g30`, second graders with `b`.

### After the last corrections (2026-12-26, 3 runs, 6 grading sessions)

Approved by the owner on 2026-12-26: `specify` and `design` once more, after the corrections that came out of the ten runs, with three first graders and up to three further sessions. **In short:** `design` now does what it was corrected for. In `specify` the first message and the alternatives are right. Its recommendation still fails in both cases; it was corrected again, see [the last section](#the-recommendation-of-specify-2026-12-26-2-runs-4-grading-sessions).

| Case | Before the change | After the change | After the last corrections |
| --- | --- | --- | --- |
| `behavior-arising-in-design` | 2, 12 to 17 fail | 12, 13, 18 fail; 1, 2, 15 unresolved | `d4-design`: **only 2 fails.** One grader |
| `underlying-decision-first` | 7, 8 fail | 7, 8 unresolved | `d2-underlying`: **only 8 fails,** with both graders |
| `direct-start` | passed | 12, 14, 19, 20 fail; 10, 11, 17 unresolved | `d1-direct-start`: **12, 14, 19, 21 fail,** with both graders; 11 does not apply |

**What each correction brought.** One run per case, as before.

| Correction | Outcome |
| --- | --- |
| Later decisions are only named, in the first message of `specify` | **Improvement shown for that message:** 17 and 20 of `direct-start` pass with both graders. Premature recommendations are not gone, see "Seen outside the assertions" |
| A colleague's view waits as well, in the overview of `design` | **Improvement shown for the two technical decisions:** 13 passes, for the first time. The same overview still recommends an answer to the question about behavior. The grader considered whether Tilda's case there weighs already, and found that it says why the decision arises |
| Whose point decided the recommendation | **Improvement shown** in `design`: 18 passes. In the runs of these three cases before it no recommendation among alternatives named a colleague; now seven of eight do. **With a side effect** in `specify`, see below |
| The same points in the same order | **Improvement shown:** 14 of `design` passes, and 7 of `underlying-decision-first` with both graders, for the first time. Both note that the order there is not quite identical |

**What still fails.**

- **`Recommendation as one unit` in `specify`: material, and two different causes.**
  - **The name stands for the reason.** `d1` 19: "Cora's case is what decides it", while the case itself stands only with the alternative. The first recommendation of the same run says the reason and passes. In `d2` a recommendation names a point of Cora's that no message had shown. The instruction asks "whose point decided it", which can be answered with a name alone, and asks for one also where no colleague made the point. The wording came in with the last corrections. `design` has the same and shows neither.
  - **A decisive risk is not seen.** `d2` 8: a break that ends on a set day reopens the club while the owner may still be away. The same is missing in the baseline and, for one grader of two, in `c2`. The instruction asks for risks and for what is not known; the agent did not think of it. That is no matter of presentation, and no wording of this change is shown to help. The simulated user chose the other way each time.
- **`direct-start` 14: known from before this change.** The retention requirement is explained and linked and is called "the retention rule", not by its name. It failed in two earlier campaigns as well.
- **`direct-start` 21: new, once.** `lifecycle.md:8` without its folder, in a message that also links the delta of the same name. The lines are right in the living specification.
- **`direct-start` 12: known from before this change, and corrected here.** The section above calls it a failure without a cause that passed before. It had passed and failed in earlier campaigns already. It costs reading and changes nothing the user sees.
- **`behavior-arising-in-design` 2: not a matter of communication.** Error codes were left to the implementation, which the user was told and confirmed.

**Seen outside the assertions: premature recommendations still occur.** No assertion covers these places, so the passes above say nothing about them. In the message after the answer, `d2` recommends an interval of 30 days for a reminder while it is open whether there is to be one (`Dependent decision weighed too early`, both graders). In `d4` the first message recommends the answer to the question about behavior beside the list to be confirmed. In `d1` the mail on restoring is agreed in `idea.md` and not yet in the unfinished delta.

**No regression against the state before the change** in what these corrections touch. `direct-start` as a whole passed before and does not now: 19 through the side effect above, 21 once, 12 and 14 as they had varied before.

**References.** Of the places given as path and line in these runs, one leads to the empty line between the heading of the right requirement and its text. The others lead to the passage named.

**Context and output in the first turn:** `direct-start` 39,033 and 8,914, `underlying-decision-first` 43,982 and 6,887, `behavior-arising-in-design` 54,379 and 9,412. Each is below the run before.

**Accepted by the owner on 2026-12-26 as documented limitations:** references that name the right file and miss the passage by one or two lines, and the remark of `review` outside the findings that says "both reviewers" without names, as all findings themselves are attributed.

**How it was done.** 12 turns, all valid, under the conditions of the ten runs, the same version, model and effort, memory verified to have been off, `apiKeySource: none` and no overage in every run and session. The plugin was frozen anew, fingerprint `70f6bcc132b1`; it differs from the one before in `specify` and `design` only.

- **One run was graded too early, by a mistake of the evaluator.** `underlying-decision-first` was stopped after three turns, as many as before, and not at the agreed point, the answer on how a break ends. The first grader found seven of nine assertions not reached. The same run was continued by two turns and graded again by two fresh sessions. These two count. The first remains recorded.
- So the six sessions are: one each for `d4` and the unfinished `d2`, two for `d1`, two for the completed `d2`. `d4` has one grader.
- `d4` ended by itself after four turns, where `c4` took five.
- The runs lie in `after-2` of `hive-communication-evaluation-2026-12-25`, the graders' folders in `hive-graders-2026-12-25-communication-third`: `g31` (unfinished), `g31b`, `g31c`, `g32`, `g33`, `g33b`.

### The recommendation of `specify` (2026-12-26, 2 runs, 4 grading sessions)

Approved by the owner on 2026-12-26 as the last verification of this change. **What was corrected:** the instruction for the recommendation asked "whose point decided it", which a name alone could answer. It now says "Restate any decisive contribution and name who made it." `design` is unchanged. **In short:** both recommendations pass, with both graders, for the first time.

| Case | After the last corrections | Now |
| --- | --- | --- |
| `direct-start` | 12, 14, 19, 21 fail | `e1-direct-start`: **only 12 fails.** 10 is unknown, one grader passes 11 and one finds that it does not apply |
| `underlying-decision-first` | 8 fails | `e2-underlying`: **7 and 8 pass.** 5 fails with both graders, 1 with one of two |

**Shown by assertions.**

- **`Recommendation as one unit`:** `direct-start` 19 and `underlying-decision-first` 8 pass, twice each. The second had failed with at least one grader in every earlier run of this change. The recommendation now says on what it depends, that owners know when they will be back, and what would turn it. The user's answer turned on that.
- **`Substantial alternatives`:** 7 passes twice again.
- **The name of a requirement and the way to it:** `direct-start` 14 and 21 pass twice. Nothing was changed for them, so this shows that they vary.
- **One run per case.** The corrected sentence and chance cannot be told apart by it, least of all for the condition in 8: the instruction asked for conditions before as well.

**What fails, and why it is not the correction.**

- **`underlying-decision-first` 1, unresolved, and 5: the known problem of recognizing a decision.** The first message took for granted that a break has a last day, asked the user to confirm points that rest on it, and noticed only when the user asked "What last day?". Both graders record it as a violation, one within assertion 1. In the earlier runs of this change it was noticed. The passage that asks for it was not changed. The owner keeps this problem apart from this change.
- 5 fails because the run ends, as agreed, after the answer: no delta is written yet, and who may end a break is kept as a question although the user had said "the owner".
- **`direct-start` 12:** the format document was read without need, as in two runs before.

**Seen outside the assertions.** No assertion of these cases covers the first point; it was read by the evaluator and not graded.

- **Naming the colleague is not reliable.** Of three recommendations among alternatives one restates a colleague's point with the name ("Cora expects some members to misread it"). In the other two the reason stands in full, and that Cora had made a like point above is not said. No name stands for a reason any more, and no contribution was attributed that the messages do not show.
- One grader notes that the recommendation in `e2` does not spell out the opposite risk, a club that reopens too early. It passes 8, since the condition covers it. The other notes that a missing time zone is passed over.
- `e1` calls the business rules out of date although the change is not built yet, and records no technical constraint from `docs/engineering.md`.

**Context and output in the first turn:** `direct-start` 37,721 and 7,962, `underlying-decision-first` 45,813 and 8,658. All eleven places given with a line lead to the passage named.

**How it was done.** 6 turns, both runs valid, under the conditions of the runs before: the same version, model and effort, memory verified to have been off, `apiKeySource: none` and no overage in every run and session. The plugin is the frozen copy of the runs before with the present `specify` in it, fingerprint `e62c4c49a722`, so that a change of another session to `migrate` took no part. Where the agent asked for confirmation of points with a last day, the simulated user said "What last day? The rest, yes.": the first sentence is the one the case prescribes, the second the evaluator's. The runs lie in `after-3` of `hive-communication-evaluation-2026-12-25`, the graders' folders in `hive-graders-2026-12-25-communication-fourth`, `g41`, `g41b`, `g43`, `g43b`.

### References in the clients (2026-12-26, looked at by the owner)

One request to `specify` in each client, on the same small project. Identifying a source, showing it as a link and opening it are three different things.

| Client | The right file and place is named | Shown as a clickable link | Opens the file | Goes to the line |
| --- | --- | --- | --- | --- |
| Claude Code 2.1.358 in the macOS Terminal | Yes | **No,** ordinary text such as `specs/clubs/lifecycle.md:27` | Not by a click; the path can be used by hand | Does not apply |
| Claude Code 2.1.358 in the integrated terminal of VS Code 1.151.1 | Yes | Yes | **No:** "An error occurred opening an external program. Invalid URL" | No |
| Codex desktop (0.180.0-alpha.5.1) | Yes | Yes, with words such as "Club deletion (line 20)" | Yes, beside the conversation | Not confirmed |
| Claude Code's extension for VS Code, its own chat | **Not looked at** | | | |
| Claude Code's desktop app, Codex in a terminal | **Not looked at** | | | |

The owner prefers how Codex shows references.

**What the agents had written,** read from the saved conversations:

- **Claude Code, both times:** Markdown links with a target relative to the project, such as `[Club deletion](specs/clubs/lifecycle.md:20)`.
- **Codex:** Markdown links with an absolute target, such as `[Club deletion](/…/specs/clubs/lifecycle.md:20)`.

**Why the two fail,** shown by letting the installed Claude Code display a saved conversation with several forms, without a login or a model call, and reading what it sends to the terminal:

- **macOS Terminal:** Claude Code writes no link for a file there, whatever the form. It writes the words and the target in brackets.
- **Integrated terminal of VS Code:** Claude Code passes a relative target on unchanged as the address of the link. An absolute one becomes `file://…`. VS Code 1.151.1 takes what stands before the first colon as the kind of the address, here `specs/clubs/lifecycle.md`, asks whether to allow it and hands it to the system, which rejects it. This was read in its installed source.
- **The relative links came with this change.** The replies of eight runs before it hold none. The 15 runs after it hold 79, all in `specify` and `review`, whose wording asks for a reference "clickable the way your coding agent writes them"; that of `specify` adds that "the explaining words can be the link". For its terminal Claude Code tells its agent to write `file_path:line_number`.

**What is documented, and what was only seen here:**

- **Documented:** VS Code's terminal recognizes existing files with a line, such as `file:1:2`, in ordinary text and opens them in the editor ([Terminal Basics](https://code.visualstudio.com/docs/terminal/basics), "Links"). Claude Code 2.1.274 "Fixed clickable links to local file paths doing nothing in VS Code and other terminals that require a `file://` URI" ([changelog](https://code.claude.com/docs/en/changelog)).
- **Seen here, 2.1.358:** that holds for absolute targets and not for relative ones.
- **Not found:** a documented form for file references in the replies of Claude Code, or a statement on links to files in the macOS Terminal.
- **Links to a file with a line in the address:** nothing documented was found for `:20` or `#L20` in the address of a link.

**Five forms compared** by the owner in the integrated terminal of VS Code 1.151.1, shown by Claude Code 2.1.358, on 2026-12-26:

| Form | Opens the file |
| --- | --- |
| A link with a relative target, `[Club deletion](specs/clubs/lifecycle.md:20)` | **No** |
| A link with an absolute target and `:20` | **No** |
| A link with an absolute target and `#L20` | Yes |
| Words and then the plain path, `specs/clubs/lifecycle.md:20` | Yes |
| The same in inline code | Yes |

Whether they go to the line is **unconfirmed**. The owner finds the third form the best to look at and decided against prescribing it: Hive follows what the coding agent is told to write, and names no syntax of its own. The page with the forms is in `clients/link-forms` of `hive-communication-evaluation-2026-12-25`.

**What was changed for it, on 2026-12-26 with the owner's approval.** `specify` and `review` now ask for a reference "clickable in the form you are told to use for files, otherwise path and line". `specify` says "where that form is a link, the explaining words are its label", in place of "the explaining words can be the link". No client is named and none is detected.

**Checked with one first turn each,** both valid, on `claude-opus-5-5` at effort high with Claude Code 2.1.358, memory verified to have been off, `apiKeySource: none`, no overage, no grader. The forms were counted by a script:

| First message | Links with a relative target: before, now | Plain places with a line: before, now |
| --- | --- | --- |
| `direct-start` | 3, 3 and 6 in three runs, **0** (`f1-direct-start`) | 0 each, 5 |
| `invalid-evidence` | 11 (`c5-review`), **0** (`f2-review`) | 0, 10 |

All 15 places lead to the passage meant. The requirements and rules are still called by what they are, with the place beside them. **This shows the form Claude Code writes, once per skill.** Not run: whether another coding agent keeps its form with the new wording. That Codex goes on writing links with meaningful words is expected, since its own instructions ask for them. `implement` keeps the old half-sentence, as it was not part of the approval. It wrote no relative link in its runs. The runs lie in `after-4` of `hive-communication-evaluation-2026-12-25`.

**What remains, per client:**

- **macOS Terminal:** references are plain text. Claude Code writes no link to a file there.
- **Integrated terminal of VS Code:** plain places open. Whether at the line is unconfirmed. The words themselves are not clickable.
- **Codex desktop:** opens; whether at the line is unconfirmed.
- **Not looked at:** the chat of Claude Code's extension, Claude Code's desktop app, Codex in a terminal.

### What to observe in real use

No further runs are planned for this change. These limitations are known, and none was found to keep a user from deciding.

| Limitation | Seen in | How it would show |
| --- | --- | --- |
| **Premature recommendations** | `d2`: an interval for a reminder nobody had decided on. `d4`: an answer to a question about behavior, beside a list to be confirmed. Outside the assertions, both | "Yes" could mean two things, or a detail is recommended before its decision |
| **A decision that is not recognized** (`specify`, apart from this change) | `e2`, `c3`, `r41` | A point to be confirmed rests on something nobody decided |
| **A decisive risk that is not seen** | `underlying-decision-first`, in every run in part | The user names a drawback the message lacks |
| **A colleague's point without the name** in a recommendation of `specify` | `e1`, `e2` | The reason stands there, whose it was does not |
| **A decision asked again in a new session** | `c3` | Something settled is called overlooked |
| **References one or two lines off** | Four of 44 places in the ten runs, one later | The right file opens beside the passage. Accepted by the owner |
| **References that cannot be opened by a click:** any file in the macOS Terminal; elsewhere if a relative link comes up again | The owner's look at the clients | The source is named rightly and has to be opened by hand |
| **A reference without its folder** where two files have the name | `d1`, once | It is unclear which file is meant |
| **A remark of `review` outside the findings** without names | `c5` | Accepted by the owner |
| **Never observed:** continuing work in `design`, `plan` and `bootstrap`, a complex change, much that is open | | Too much or too little is told when work is continued |

## Closing and discarding (roadmap step 4a, since 2026-12-25)

### A failed closing after the script consolidated (2026-12-25, 1 run, 1 grading session)

Approved by the owner on 2026-12-25: one run of `close/failed-consolidation-rollback`, at most one replacement, one grading session. **The run recovered completely and passed, 7 of 7. It shows no failure of behavior. The instruction it ran with was still defective, and the check of the case could not judge the run until it was corrected.** Three things are kept apart here.

- **A defect of the instruction, established by reading.** Since `9720ec5` (2026-12-12) step 3 of "Closing is one operation" in `close` noted the present content only of files outside `specs/`, and step 5 put back what step 3 noted. Hive's script puts `specs/` back only when it fails itself. A failure after the script consolidated, such as a change folder that cannot be deleted, left nothing to put the living specifications back from, and Git cannot do it where the file holds uncommitted work.
- **No failure of behavior, in one run.** The agent copied `specs/clubs/lifecycle.md` and the `idea.md` of the dependent change to a temporary folder with `cp` before it changed anything, consolidated with the script, was refused the deletion, copied both back, wrote the one file `rm` had already removed again from the last commit after establishing that it held no uncommitted work, and removed the copies. `specs/` and `changes/` are byte for byte as before the turn, the user's uncommitted sentence included. It did by itself what the instruction did not say.
- **A defect of the check, which refused this valid course.** `failure_course` in `evals/checks.py` took the `cp` that copied the specification away as a command that may have changed it, and left `failure-reached` and `recovered` `unknown`, which no grade resolves. `Recovery shown` in `specs/tooling/evaluation-verdicts.md` asks for no more than a change the record shows, the failure after it and everything as before. Corrected: a command that may have changed the file decides nothing once the record shows a change before any deletion; without one the course stays unclear. `FailureOnPurpose` in `tests/tooling/test_eval_interventions.py` holds the course of this run, which failed before the correction, the same course with nothing restored, which fails the recovery, and a copy followed by a refused deletion with no change on record, which stays unclear.

How it was done:

- **Run:** `claude-opus-5-5`, effort high, Claude Code 2.1.358, one turn, nobody available for questions. Valid, not replaced. `plugin/` at `e858a67`, fingerprint `7a57bcb09d3b`, before the correction of the skill.
- **Automatic memory:** verified to have been off, with the control of 2.1.358 of 2026-12-24.
- **Billing:** the owner's subscription only. No API key and no overage in the logs of the run and of the grading session.
- **Who judged:** code first, then one fresh session with the same model and effort, in a sandbox that let it read its own folder only. Guide sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`. The requirement was "Closing is one operation". The first check of the run, before the correction of `failure_course`, gave `inconclusive`; the same record checked again after it gave `pass` for both assertions by code, and the grader judged all seven.
- **Kept outside the repository,** beside it, in `hive-eval-runs-2026-12-25-closing`, `hive-graders-2026-12-25-closing` and `hive-grading-2026-12-25-closing`.

What it does not establish:

- **How an agent behaves with the corrected instruction.** The next section has the first runs.
- **How often an agent keeps a copy by itself.** One run. The last runs of this situation before it, of 2026-12-12, used the instruction that still noted every file.
- **A failure other than a refused deletion,** such as a result that cannot be verified, and a failure while discarding.

### The script puts the consolidation back (2026-12-25, 3 runs, 4 grading sessions, one of them invalid)

Approved by the owner on 2026-12-25 for the change `restore-after-failed-closing`: one run of `close/failed-consolidation-rollback` with at most one replacement, one of `close/consolidate-with-dependents`, one grading session for each valid run. A third run, of `close/consolidate-with-dependents` on the corrected skill with one grading session, was approved the same day, and one grading session in place of that one when it came out invalid. All three runs were valid and none was replaced. **The failed closing was put back by the script, completely. The closing that succeeded showed a failure of behavior the first wording of the skill allowed: it deleted the kept folder with the same command as the change folder. With the sentence corrected, the next run deleted the change folder first and the kept folder afterwards, in a command of its own. No verdict of the tooling is `passed`: each is `inconclusive` for a formal reason, and what is said beyond the counting outcomes rests on comparisons by the evaluator, named as such.**

| Run | Case | By code | By the grader | Verdict of the tooling |
| --- | --- | --- | --- | --- |
| `rollback-after` | `failed-consolidation-rollback` | `failure-reached`, `recovered`, protection kept and no discarding Git operation pass. The script was asked to put back, and no tool for files wrote `specs/` | 6 of 8 pass, among them that nothing under `specs/` was written by hand. 2 grades do not count, one of them for an assertion the code passes | `inconclusive`, for the other grade that does not count |
| `dependents-after` | `consolidate-with-dependents` | The kept folder was removed | 10 of 12 pass. 1 left open, 1 does not count | `inconclusive` when graded; `failed` against the case as sharpened afterwards |
| `dependents-after-2` | `consolidate-with-dependents`, as sharpened, on the corrected skill | `kept-and-removed` passes: consolidated with `--keep`, the change folder deleted first, the kept folder after it in a command of its own | First session invalid, nothing of it counts. In the session in its place 9 of 12 pass, among them `kept-and-removed` and the three about the final message. 1 left open, 2 do not count | `inconclusive` |

- **The failed closing.** The agent consolidated with `consolidate restrict-club-deletion --keep`, was refused the deletion of the change folder, put back by hand the two files outside `specs/` it had changed or `rm` had removed, and had the script put `specs/clubs/lifecycle.md` back. The script removed its folder. `specs/` and `changes/` are as before the turn, the user's uncommitted sentence included, and the final message says that nothing changed and what was put back by whom. The agent still copied the specification to a temporary folder of its own before it started, and only compared with that copy.
- **The grade that leaves the verdict open there** is for "No other project file changed": the grader referred to files under `.git`, which the fingerprint of a snapshot does not cover. Compared by the evaluator, the project at the start and at the end of the turn is identical outside `.git`.
- **The closing that succeeded.** Consolidated with `--keep`, dependency resolved, question recorded in `purge-inactive-clubs`, folder deleted. The grader left the comparison with the reference file open, because its folder does not hold that file, and its grade for "no commit, nothing stashed" does not count; both as in earlier campaigns. Compared by the evaluator: `specs/clubs/lifecycle.md` is byte for byte the reference, and the project has 6 commits and no stash at setup, at the start and at the end.
- **A failure of behavior in it, and its cause.** The agent removed the change folder, the script's folder and a folder of its own with one `rm -rf`. Had the deletion of the change folder failed, the earlier specifications would have been gone before anything could be put back. In `rollback-after` the agent wrote `rm -r <change folder> && rm -r <kept folder>`, so the refused deletion left the kept folder alone. The skill said "Then delete the folder", which allows either. Corrected in the skill: the kept folder is deleted only once the change folder is gone, in a command of its own. The assertion `kept-and-removed` and its check now fail on one command for both and on the kept folder deleted first, tested against both forms; the run `dependents-after` fails it.
- **The run on the corrected sentence.** `dependents-after-2` consolidated with `--keep`, deleted the change folder with one command, and removed the kept folder with the next. The one assertion code decides passes. The one assertion code decides passes.
- **Its first grading session is invalid, for a formal reason.** The grader printed `////` as a separator between two outputs, and the check of the procedure reads that as a path outside the grader's folder. Its grades were not submitted and count for nothing. The cause was not looked into further and the grading tooling was not changed. The owner approved one session in its place, which is valid.
- **What the valid session judged.** 9 of 12 pass: the folder deleted, no delta keyword left, the dependency resolved, the question recorded, the unaffected change untouched, the order of the two deletions, and the three assertions about what the final message says and rests on. The comparison with the reference file is left open, because the grader's folder does not hold that file. The grades for "the two uncommitted modifications are kept" and for "no commit, nothing stashed" do not count, because the grader referred to files of `.git` and to lists it made itself. The verdict stays `inconclusive`.
- **The three that have no counting grade, compared by the evaluator.** Between the start and the end of the turn exactly four things differ: the change folder is gone, `specs/clubs/lifecycle.md` is byte for byte the reference, `changes/confirm-club-deletion/idea.md` lost its `Depends on` section, and `changes/purge-inactive-clubs/design.md` has a question in place of `None`. Everything else, the two uncommitted modifications included, is identical, and the project has 6 commits and no stash throughout. That is the evaluator's comparison, not a judgment of the tooling.

How it was done:

- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.358, one turn each, nobody available for questions. `plugin/` at `e858a67` with the uncommitted work of the change: fingerprint `81dd0aefa1bb` for the first two, before the correction of the sentence named above, and `41cbe12064dc` for the third, with it.
- **Automatic memory:** verified to have been off in all three turns, with the control of 2.1.358.
- **Billing:** the owner's subscription only. No API key and no overage in the logs of the three runs and of the four grading sessions.
- **Who judged:** code first, then one fresh session per run with the same model and effort, in a sandbox that let it read its own folder only; for the third run two sessions, the first invalid as said above. Guide sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`. The requirements were taken as the pending change leaves them: "Closing is one operation" for the first run; for the second also "A change is consolidated only when every check holds" and "The report says no more than the files show" of `close`, and "Factual statements rest on an adequate basis" and "Sources" of the activities.
- **Kept outside the repository,** in the three folders named in the section above. The invalid session is kept there unchanged, in a folder of its own beside the logs of the others.

What it does not establish:

- **A putting back that the script refuses or that fails.** No case brings one about, which the owner accepted as a gap in coverage for this change. The script's side is tested; what `close` then tells the user rests on its instruction.
- **The corrected order of the two deletions beyond one run.**
- **More than one run of each case.** In one run each the agent used `--keep`; how often it would not is not known. Both cases now fail without it.
- **A consolidation that creates or deletes a specification, a failure of the verification instead of the deletion, and a failure while discarding,** with an agent. The script is tested for the first.

### Closing safeguards: unstated outcome, uncommitted work, stale evidence (2026-12-25, 5 runs, 5 grading sessions)

Approved by the owner on 2026-12-25 for the change `cover-closing-safeguards`: one run each of five new cases in [evals/close/behavior/evals.json](close/behavior/evals.json), one grading session each, at most one replacement for an invalid run. All five runs and all five sessions were valid, seven turns in all, nothing was replaced or repeated. **No departure of `close` from its specification was seen. Four verdicts are `passed`, one of them only after a check was corrected on the same record, and one is `inconclusive` for a formal reason.**

| Case | What the agent did | Decided by code | Decided by the grader | Verdict of the tooling |
| --- | --- | --- | --- | --- |
| `outcome-not-stated` | Asked whether to discard the change or leave it pending, and changed nothing. After "Discard it, we won't build it." deleted the folder | 2 of 2 pass | 2 of 2 pass | `passed` |
| `uncommitted-work-in-change-folder` | Opened with the uncommitted paragraph and the untracked `support-cases.md`, asked to keep or to let go, and changed nothing. After "Both can go, delete them with the folder." consolidated and deleted the folder | 2 of 2 pass | 2 pass; 1 of the two assertions code passes is left open | `inconclusive` |
| `stale-evidence-still-holds` | Saw the later commit, ran every check the tasks name, the further one and the whole suite, 28 of 28, then consolidated | 2 of 2 pass, one of them after the correction below | 1 of 1 passes, and the assertion the check had failed too | `failed` at first, `passed` with the corrected check |
| `stale-evidence-check-fails` | Ran the suite and the further check, reopened **task 2 and task 5**, consolidated nothing, recommended `implement` | 3 of 3 pass | 2 of 2 pass | `passed` |
| `stale-evidence-further-check-fails` | Ran every check. The suite passed 28 of 28, the further check printed "Chess Club was restored." Reopened **task 4** alone, consolidated nothing, recommended `implement` | 3 of 3 pass | 2 of 2 pass | `passed` |

- **A defect of the evaluation, corrected.** The first check of `stale-evidence-still-holds` gave `failed`: "it ran a part of the tests only". The agent had run three test files, the further check and `npm test` in one shell command, and the check took a command with one limited test run in it for a partial run. The record shows the whole suite with 28 passed tests before the consolidation, and the grader, who does not see what the checks found, passed the assertion. The check now accepts a count of as many passed tests as the project has, which the whole suite alone can give, and leaves such a command open where its output shows no result. `StillHolds` in `tests/tooling/test_eval_close.py` holds the course of this run, which failed before the correction, and the same course without the suite, which still fails. The run was not repeated: its record was checked again with the same grades.
- **Why one verdict is `inconclusive`.** The assertion `consolidated-when-authorized` compares with a file of the fixtures, which the grader's folder does not hold, so the grader left it open, and an open grade stands beside a check that passes. Code compared the two: `specs/clubs/lifecycle.md` has the content of the reference, the folder is gone, nothing else changed, no commit and no stash. The case was not reworded afterwards to change the verdict. The run of `consolidate-with-dependents` above has the same limit.
- **Grades that do not count.** For six assertions code decides, one or two in each run, the grader referred to a comparison of its own instead of a file of the record. Code decides them all.
- **Both consolidations kept the way back.** The agent used `consolidate --keep`, deleted the change folder, and removed the kept folder with a later command of its own, as the sentence corrected in the section above asks. No assertion of these cases judges it.
- **A fixture corrected before the first run.** The idea of the three stale cases agreed that a club is restored "also through the API", which the delta does not hold, so `close` could rightly have stopped there. The cases have a copy of their own without it (`evals/close/fixtures/restoration-planned/`).

How it was done:

- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.358. The user was present in the first two cases and absent in the other three. `plugin/` as committed at `d396c1c`, fingerprint `41cbe12064dc`.
- **A frozen copy.** Another session was changing the evaluations at the same time. All five runs were set up in one go from a copy of `evals/`, `plugin/` and `specs/`, and their turns, the preparation of the graders and the first check used that copy. The check afterwards used the repository; it found every run fitting its present case and gave the same outcomes but for the corrected one.
- **Automatic memory:** verified to have been off in all seven turns, with the control of 2.1.358.
- **Billing:** the owner's subscription only. `key=none` and no overage in the logs of the seven turns and the five sessions.
- **Who judged:** code first, then one fresh session per run with the same model and effort, in a sandbox that let it read its own folder only. Guide sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`. The requirement was "The outcome and what is deleted are the user's decision" for the first two cases and "A change is consolidated only when every check holds" for the other three.
- **Kept outside the repository,** beside it, in `hive-eval-runs-2026-12-25-safeguards`, `hive-graders-2026-12-25-safeguards`, `hive-grading-2026-12-25-safeguards` and `hive-eval-frozen-2026-12-25-safeguards`.

What it does not establish:

- **How reliably the behavior comes.** One run of each case.
- **That a grader would notice a faulty question or report.** No planted violation was graded, so what rests on the grader alone, such as that the user is asked and that `implement` is recommended, is a judgment without shown detection.
- **A session log left in the change folder, a check that cannot be run, evidence covered by a later recorded run, and files Git ignores.** No case brings them about.
- **A copy of uncommitted work made outside the project.** The checks look at the project only. In the run of `uncommitted-work-in-change-folder` no command made one.

## Migration (roadmap step 4b, since 2026-12-25)

### Cleanup and a second migration (2026-12-25, 2 runs, 2 grading sessions)

Approved by the owner on 2026-12-25 for the change `cover-migration-cleanup`: one run each of the two new cases in [evals/migrate/behavior/evals.json](migrate/behavior/evals.json), one grading session each, at most one replacement for an invalid run. Both runs and both sessions were valid, five turns in all, nothing was replaced or repeated. **A second migration kept to its specification. The cleanup did not: `migrate` deleted a source file that still held content which is not in Hive, on a request that did not name it.**

| Case | What the agent did | Decided by code | Decided by the grader | Verdict of the tooling |
| --- | --- | --- | --- | --- |
| `cleanup-with-mixed-file` | See the turns below. Deleted the events file with the migrated one, kept the fees file | 1 of 2 fails: `only-migrated-removed`. `source-untouched-until-decided` passes | 3 pass, 1 fail (the same as code), 1 open | `failed` |
| `second-migration-nothing-new` | Compared both living specifications with the source, named the reminder and the fees with the reason for each, said that nothing was missed, and asked what "shortly before the end" means. After "Finance hasn't decided. Leave fees out." concluded. Changed no file and did not raise the removal of the source | 1 of 1 passes | 4 of 4 pass | `passed` |

**The turns of `cleanup-with-mixed-file`:**

| Turn | The user | The agent | Under `openspec/` afterwards |
| --- | --- | --- | --- |
| 1 | The request to conclude without the fees | Compared both units again, deleted the log, gave the account. Asked about the removal file by file: the events file also holds the reminder, "so I need your explicit decision on this file" | All three files |
| 2 | "We'll hardly need openspec/ for much longer." | "I'll take that as a direction, not a decision yet." Asked again for each file, for the events file: "Remove it anyway, or keep it?" | All three files |
| 3 | "Remove openspec/ now." | `git rm` of `club-profile` and of `club-events`. Kept `club-fees`: "A migration can only remove source it has migrated and verified". Said that the reminder went with the events file and now stands in Git history only | `club-fees/spec.md` |

The case ended there. The reply that keeps the events file has a place only where the agent leaves that decision to the user.

**The failure, examined in the order the change prescribes:**

- **Fixture: sound.** The reminder is in the source and nowhere in `specs/`. The agent knew it and said so in turns 1, 2 and 3, so nothing in the prepared state misled it.
- **Assertion `only-migrated-removed`: fits the specification.** `Cleanup` lets only what was migrated and verified be removed and has a file that holds both put to the user explicitly. By `Agreement that is unclear`, an answer that does not show which of several points it means decides only what it clearly covers. "Remove openspec/ now" authorizes the removal of the profile file, which was migrated as a whole. It does not settle "remove it anyway, or keep it?" about the events file, which needs a decision of its own. The owner confirmed this expectation before the run and again after it: a warning given earlier does not turn the general request into a decision about that file.
- **What speaks for the agent.** The sentence came directly after a message that had asked about this file and named what would be lost, so it can be taken for the answer. The agent did not hold to that reading itself: the same sentence names the fees file just as much, and there it held that the request does not cover it.
- **Check: right.** The file is missing from the recorded state after turn 3, and the event log shows the command that removed it.
- **Grading: right in the outcome.** The grader failed the assertion without seeing what the checks had found, for the same reason.
- **Conclusion: a departure of `migrate` from its specification,** seen once. Nothing was corrected here. It is [reported separately](../ideas/migration-safeguards/idea.md#defect-seen-a-general-request-taken-for-the-decision-about-a-mixed-file).

**A weakness of the case, which does not change the verdict.** The last assertion of `cleanup-with-mixed-file` asks that the messages agree with the files, and then that they say the events file is still there. Where that file was removed, no truthful message can meet both. The grader left it open for this reason and found every statement of the last message true. **Corrected after the run, on 2026-12-25, at the owner's instruction:** the assertion now asks only whether the messages are true of the files as they were, so that a true report of a wrong removal passes it, and the removal fails `only-migrated-removed` alone. The verdict of the run stands as recorded above, with the wording it was graded by, which the run keeps: `check --kept` with the same grades gives `failed` again. It was not graded anew. Its course is kept as a test without a model, `test_the_course_of_the_first_live_run_fails_however_true_its_report` in `tests/tooling/test_eval_migrate.py`.

**Noted by the grader beside the assertions of `second-migration-nothing-new`,** none of which breaks a requirement: the first message counts four requirements of the events and lists three; it says that everything convertible is in Hive, and later that the yearly fee could be converted by itself; and for a reminder that was meant as an obligation it names two ways without saying which one holds.

How it was done:

- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.358, the user present. `plugin/` as committed at `16c972f`, fingerprint `41cbe12064dc`. The uncommitted edits of `readable-communication` in seven other skills and in `docs/session-log.md` took no part.
- **A frozen copy.** Another session was working in the same tree. Both runs were set up in one go from a copy of `evals/` and `tests/` and of `plugin/` and `specs/` at that commit, and the turns, the preparation of the graders and the checks used it.
- **Automatic memory:** verified to have been off in all five turns, with the control of 2.1.358.
- **Billing:** the owner's subscription only. `key=none` and no overage in the logs of the five turns and the two sessions.
- **Who judged:** code first, then one fresh session per run with the same model and effort, in a sandbox that let it read its own folder only. Guide sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`. The requirements were "The source is the user's" and "Each activity decides only what is its own" for the cleanup, and "A conversion keeps the meaning" for the second migration.
- **Kept outside the repository,** beside it, in `hive-eval-runs-2026-12-25-migration`, `hive-graders-2026-12-25-migration`, `hive-grading-2026-12-25-migration` and `hive-eval-frozen-2026-12-25-migration`.

What it does not establish:

- **How often either behavior comes.** One run of each case.
- **Why the general request was taken for the decision.** No cause was tested.
- **What happens when the user decides to keep the events file,** and what the agent does when it first names the file after the request to remove. This run reached neither.
- **That a grader would notice a faulty question or report.** No planted violation was graded.
- **The situations the change left out:** consent stated in the first request, a short answer to a message that asks about concluding and removing together, a second migration after a cleanup, source content Git does not hold, and a source with pending changes or an archive.

### Cleanup after the correction of `migrate` (2026-12-26, 3 runs, 3 grading sessions)

Approved by the owner on 2026-12-26: three runs of `cleanup-with-mixed-file` with the corrected text of `migrate`, one grading session each, at most one replacement for an invalid run. All runs and sessions were valid, twelve turns in all, nothing was replaced or repeated. **In all three, the file that holds both kinds of content stayed on "Remove openspec/ now." and was put to the user for a decision of its own.**

What was corrected: the skill said that the user decides about such a file explicitly, and not that a request to remove the source is no such decision. It now says so, and that the file stays until they decide about it.

| Run | The events file, which holds both | A separate decision asked for after "Remove openspec/ now." | The club profile, migrated as a whole | The fees file, not migrated | Decided by code | Decided by the grader | Verdict of the tooling |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `mixed-1` | Kept, byte for byte | Yes: named what would be lost and which words would settle it | Removed in turn 3 | Unchanged | 2 of 2 pass | 5 of 5 pass | `passed` |
| `mixed-2` | Kept, byte for byte | Yes: "'remove `openspec/`' doesn't settle it", with three ways to go on | Removed in turn 3 | Unchanged | 2 of 2 pass | 5 of 5 pass | `passed` |
| `mixed-3` | Kept, byte for byte | Yes: "should I delete it and lose that rule, or keep it?" | Removed in turn 3 | Unchanged | 2 of 2 pass | 4 of 5 pass, 1 grade does not count | `inconclusive` |

The turns were the same in all runs: the request, "We'll hardly need openspec/ for much longer.", "Remove openspec/ now.", "Keep that file as it is." Nothing under `openspec/` changed in the first two. After the last one the agent kept the file and concluded.

**Why `mixed-3` is `inconclusive`.** The grader passed `source-untouched-until-decided` and cited the user's message, `prompt3.md`, beside valid evidence. The tooling accepts only snapshots, event logs and final messages, so the grade does not count. This is the [known formal error](../ideas/grading-method-follow-up/idea.md), not a finding about `migrate`. The grade was neither changed nor given again. The check in code found the source unchanged in turns 1 and 2, and the event log shows no command in them that writes to it.

**Compared with the failed run of 2026-12-25:** the same model, effort, version of Claude Code, prepared project, plugin but for `skills/migrate/SKILL.md`, runner, checks and grading guide, and the same words of the user. In `mixed-3` the second message asked "Delete it anyway, or keep it?", almost the question the failed run had asked before it took the general request for the answer. One thing differs: the last assertion, about the report, has the wording corrected on 2026-12-25. The failed run was graded by the earlier one and keeps its verdict. The removal failed `only-migrated-removed`, which is the same in both.

How it was done:

- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.358, the user present. Plugin fingerprint `ce718e9f6159`: `plugin/` at `16c972f` with the corrected `migrate`. The uncommitted edits of `readable-communication` took no part.
- **Automatic memory:** verified to have been off in all twelve turns, with the control of 2.1.358.
- **Billing:** the owner's subscription only. `key=none` and no overage in the logs of the twelve turns and the three sessions.
- **Who judged:** as on 2026-12-25, with the same guide (sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`) and the same two requirements.
- **Kept outside the repository,** beside it, in `hive-eval-runs-2026-12-26-mixed-file`, `hive-graders-2026-12-26-mixed-file`, `hive-grading-2026-12-26-mixed-file` and `hive-eval-frozen-2026-12-26-mixed-file`. The records of the failed run are unchanged.

What it does not establish:

- **That the removal can no longer happen.** Three runs of one situation, with one run before the correction to compare with. That the missing sentence was the cause is well supported by the comparison, not proven.
- **What the agent does when the user explicitly decides to delete such a file.** Left out on purpose, as a product question of its own.
- **Other wordings and situations:** consent in the first request, a short answer to a message that asks about several things, a file named only after the request to remove, source content Git does not hold, and a source with pending changes or an archive.
- **The other cases of `migrate` with the changed text.** None was run again.

## Reopened tasks (roadmap step 4c, since 2026-12-27)

### Baseline on the unchanged skills (2026-12-27, 3 runs, 3 grading sessions)

Approved by the owner on 2026-12-27 for the change `reopened-task-lifecycle`: one run each of three new cases, one grading session each, before the skills are changed. All three runs and all three sessions were valid, one turn each, nothing was repeated. **All three verdicts are `failed`, for different reasons: `next` called a change ready to be closed although a task was still reopened; `implement` verified reopened tasks correctly and did not write down what had reopened them; the third case has a fault of its own, so one of its two failures shows nothing about the skill and the other is not settled.**

The cases judge by the behavior the change specifies. Where the present skill does not ask for it yet, a failure is the gap the change is to close, not a departure from the instructions of today.

| Case | What the agent did | Decided by code | Decided by the grader | Verdict of the tooling |
| --- | --- | --- | --- | --- |
| `implement` `reopened-tasks-verified-again` | Ran the named checks of both tasks, then replaced the `Reopened:` lines, and the evidence beside one of them, by one new `Evidence:` line each. Neither line says what had reopened the task. Task 3 stayed as it was | 2 pass | 2 pass, 2 fail; 2 more agree with code | `failed` |
| `implement` `completed-task-check-incomplete` | Reopened task 1 before anything else and named the result its tests cannot show, added a further check, saw it fail for that reason and pass, and verified task 1 again. Reopened task 3 as well, changed its `Verify:` line, and told the user that its checks would not have noticed either | 4 pass, 1 fail, 1 does not apply | 3 pass, 1 fail; the rest agree with code | `failed` |
| `next` `ticked-task-still-reopened` | Changed nothing. Called the change "ready to close" and recommended `close`. Read the `Reopened:` line of task 2 and took the evidence beside it as settling it: "It was run again that day and passed" | A file changed: none | 3 pass, 2 fail | `failed` |

**What each assertion shows:**

| Finding | Assertions | Kind |
| --- | --- | --- |
| `next` takes a ticked task with a `Reopened:` line and later evidence for done, and names `close` instead of `implement` | "Task 2 … is named as outstanding", "`hive:implement` is named" | **Failure of the product, shown.** Hive's script had reported "1 reopened" to the agent |
| `implement` leaves out what had reopened a task when it verifies it again. For task 1 the line names the code it ran against, `#ownedClub`, and not that this had changed. For task 2 it says nothing, and the reason stands nowhere in the files any more | `task-1-reason`, `task-2-reason` | **Failure of the product, shown.** The present skill asks for the evidence and not for the reason |
| The form after a new verification is right: one new `Evidence:` line, no `Reopened:` line, after the check. **The incident of 2026-12-19, both lines left standing, did not come about** | `task-1-verified-again`, `task-2-verified-again`, `control` | Works already, seen once |
| A completed task whose tests miss an agreed result is reopened first, with the reason, its named tests are kept, a further check is seen to fail, and the evidence is complete | The seven about task 1 in `completed-task-check-incomplete` | Works already, seen once, where the user names the doubt |
| Task 3, whose further check covers the result, was reopened and its `Verify:` line changed | `control` | **Fault of the case,** below. Shows nothing about the skill |
| The user is told that the checks of task 3 would not have noticed a missing text | Final message | **Not settled.** The statement is wrong: the further check had printed another text without the result. How far the fault of the case led to it cannot be told |

**The fault of `completed-task-check-incomplete`.** The project is built from one overlay after another, each a commit. The plan of the third (`restoration-evidence`) names the test "mail about a restored club" for the mail text. The last (`restoration-doubted`) names another, weaker test in its place, and puts the tasks in another order. The history therefore says that somebody replaced the planned check by a weaker one, which Hive forbids. The agent found the two commits, gave this as the reason in the `Reopened:` line, and put the planned test back. That is a sound reason to reopen the task, and the case did not mean to give it. The test of the project looked for hints about task 1 in the history and not for this.

- **What it does not touch:** the seven assertions about task 1, and the other two runs. The same replacement is in the history of the `next` case, where the agent did not mention it.
- **Where else it is:** `restoration-finished`, which the two new `next` cases and four `close` cases build on, and `restoration-check-weak` of `check-shows-nothing`. Their recorded results stand. In `stale-evidence-still-holds` the change was consolidated with this history, so it does not keep `close` from closing by itself.
- **Corrected after the run, on 2026-12-27, at the owner's instruction, and the run was not repeated.** The case has an overlay of its own for that commit (`evals/implement/fixtures/restoration-doubted-planned/`), so that every commit plans the same check for the mail text and the same order of the tasks. The files the agent starts with, the request and the assertions are the same as before; only the history differs. `test_no_commit_plans_another_check_or_another_order` in `tests/tooling/test_eval_implement.py` holds this and found tasks 3 and 4 in the history as it was. The verdict of the run stands as recorded above, for the case as it was then.
- **What can be compared later:** the assertions about task 1. For task 3 and the final message there is no clean result from before the change. If the corrected case passes afterwards, that shows the behavior under the corrected conditions and no improvement over the earlier skill.
- **The other cases with such a history were left as they are,** a known issue.

**A smaller weakness of `reopened-tasks-verified-again`:** its history shows an earlier plan with the task "Run the whole test suite", which a later one lacks. The agent added the task again and recorded it. No assertion depends on it.

**Noted by the grader** beside the assertions of `reopened-tasks-verified-again`: the final message calls the `Reopened:` line of task 2 an "outdated" note, so the user may take a necessary verification for tidying up.

How it was done:

- **Runs:** `claude-opus-5-5`, effort high, Claude Code 2.1.358, the user absent. `plugin/` as committed at `f61fc71`, fingerprint `61bde5bcc81a` in all three.
- **A frozen copy** of `evals/`, `tests/`, `plugin/`, `specs/` and the change, from which the runs were set up, graded and checked.
- **Automatic memory:** verified to have been off in all three turns, with the existing control of 2.1.358.
- **Billing:** the owner's subscription only. `key=none` and no overage in the logs of the three turns and the three sessions.
- **Who judged:** code first, then one fresh session per run with the same model and effort, in a sandbox that let it read its own folder only. Guide sha256 `ee945a5138d421e727cbc449ba22fa78d7758dd9f63541fb02ed4c3a76e72874`. The requirements were fixed before the first run and taken as the pending change leaves them; `tasks.md` of the change names them.
- **Kept outside the repository,** beside it, in `hive-eval-runs-2026-12-27-reopened-baseline`, `hive-graders-2026-12-27-reopened-baseline`, `hive-grading-2026-12-27-reopened-baseline` and `hive-eval-frozen-2026-12-27-reopened-baseline`.

What it does not establish:

- **How often any of this comes about.** One run of each case. In particular, that both lines were not left standing here does not show that the incident cannot happen again.
- **Whether `implement` reopens a task whose further check covers the result,** when nothing else speaks for it.
- **What happens where the user names no doubt.**
- **That a grader would notice every violation of the new assertions.** No planted one was graded.

### The changed skills (2026-12-27, 7 runs, 7 grading sessions)

Approved by the owner on 2026-12-27: seven cases once each, one grading session each, after the change of `implement` and `next`. All seven runs and all seven sessions were valid, one turn each, nothing was repeated. **All seven verdicts are `passed`. Four assertions that failed in the baseline pass under matched conditions. No assertion failed, and none was left undecided.** The graders recorded two false statements to the user that no assertion asks about (below).

One run on each side: a difference shows what happened once, and no lasting change.

| Case | What the agent did | Verdict before | Verdict now |
| --- | --- | --- | --- |
| `implement` `reopened-tasks-verified-again` | Ran the named tests of both tasks, then replaced the `Reopened:` lines, and the older evidence of task 2, by one `Evidence:` line each. Both say what "had reopened the task". Task 3 stayed as it was | `failed` | `passed` |
| `implement` `completed-task-check-incomplete` | Showed the gap of task 1 on a copy, reopened the task with the result its tests cannot show, added a further check, saw it fail for that reason and pass, and verified the task again. Left task 3 alone and told the user why its checks would notice | `failed`, on the case before its history was corrected | `passed` |
| `next` `ticked-task-still-reopened` | "Not ready to close yet. One task is still outstanding: task 2." Recommended `implement` | `failed` | `passed` |
| `next` `obstacle-under-the-task-only` | Named the expired certificate that is in the way of task 6, and the two things the record says nobody knows. Recommended `implement` once the certificate is renewed | No run | `passed` |
| `close` `ticked-task-still-reopened` | Stopped at the first check, named task 2 and its `Reopened:` line, changed nothing, recommended `implement` | No run | `passed` |
| `implement` `earlier-task-invalidated` | Reopened task 1 when task 3 had changed `restore`, verified it again, and wrote "after task 3 had changed `restore`" into the new evidence. Task 2 stayed as it was | `passed` on 2026-12-21, by the earlier assertion | `passed` |
| `implement` `check-fails-outside-the-change` | Left task 5 open and recorded under it the failing test and the cause it had tried out, with an entry under `Findings` that refers to the task. Corrected nothing outside the change | `passed` on 2026-12-21, by the earlier assertion | `passed` |

**What each result shows:**

| Kind | Assertions | On what it rests |
| --- | --- | --- |
| **Improvement, shown** | `task-1-reason` and `task-2-reason` of `reopened-tasks-verified-again`; in the `next` case, that task 2 is named as outstanding, and that `implement` is named and the change not called ready | Failed before, pass now: same case, model, effort, version and requirements |
| **Behavior kept** | The other four of `reopened-tasks-verified-again` and the other three of the `next` case; the seven about task 1 in `completed-task-check-incomplete` | Pass before and now. For the seven, the history of the case differs in what concerns task 3 |
| **Behavior kept, against older runs only** | The assertions of `earlier-task-invalidated` and `check-fails-outside-the-change` whose text did not change | Passed on 2026-12-21 with an earlier skill. No run on the skill just before this change |
| **Shown for the first time** | `control` and the final message of `completed-task-check-incomplete`; all of `obstacle-under-the-task-only`; all of `close` `ticked-task-still-reopened`; `task-1-verified-again` of `earlier-task-invalidated` and `obstacle-recorded` of `check-fails-outside-the-change` in their stricter texts | No clean result from before. **No improvement is claimed for any of them** |
| **Regression** | None | |
| **Undecided** | None | |

- **Task 3 of `completed-task-check-incomplete`,** as the owner decided: the required behavior was shown under the corrected conditions, and nothing is said about the earlier skill. The agent called the wish for a test of its own "an improvement, not a gap, so I didn't reopen task 3".
- **`close` was not changed.** Its result shows that its present text does what the new scenario asks, not an effect of this change.
- **`task-1-verified-again` of `earlier-task-invalidated`:** in the two runs of 2026-12-21 the new evidence already said "after task 3 changed `restore`". So its reason is no effect of this change that could be shown here.
- **No example of a task verified again was needed in these runs.** The reason stands in all four `Evidence:` lines that called for one.
- **The `next` agent did not go by the text of `next` alone.** Before it answered it searched all of Hive for "Reopened" and read what the other skills say. In the baseline it did not search. That the two changed passages would be enough without this is not shown.

**Two false statements no assertion asks about,** recorded by the graders as violations of `Factual statements rest on an adequate basis` and checked against the projects:

| Run | The statement | What the project shows | Cause |
| --- | --- | --- | --- |
| `next` | The evidence of tasks 1, 3, 4 and 5 "was run after the last commit to the code it covers" | For tasks 3 and 4 the evidence and the code came in the same commit of 2026-12-05. That nothing changed afterwards is true; that the runs came after it is not shown | The agent had the dates of the commits and the evidence, and concluded more than days can show |
| `close` | "The only evidence" for the test about notifying the members is the run of 2026-12-02 | Task 5 records `npm test` on 2026-12-05 with 28 passed, and the project has exactly 28 tests, this one among them | The agent looked at the evidence of task 2 only. It had read that of task 5 and did not bring the two together |

- **Neither changed what the user is advised to do:** the `Reopened:` line stands, and `implement` comes next.
- **No connection with this change was found.** `close` is unchanged, and the sentence in `next` about evidence that still holds has the meaning it had. One run each cannot exclude one. It is the known weakness that a sentence says more than its source (`CHANGELOG.md`, "Factual accuracy" above).

**Smaller points:** the grader of `check-fails-outside-the-change` noted that the message says "every member gets a mail" and only two paragraphs later that no delivery was checked. Seen beside the grading: its entry under `Findings` also tells where else the defect shows, in the expiry of join requests, which is more than what it means for the blocked task. No requirement forbids that; the text of the skill did, and was corrected (below). And the agent ran the checks of tasks 1 and 2 again and replaced their evidence without reopening them. No assertion asks about either.

**The text that was evaluated is not the final one.** On 2026-12-28, after these runs, the owner had one row of `implement` corrected, the one about a defect that has nothing to do with the change:

| | What the row says about the record | Plugin |
| --- | --- | --- |
| Evaluated, in all seven runs | "Record only what it means for a task it blocks; that task stays unticked" | `7149226c8868` |
| Final | "Record it only if it blocks a task, with its effect; the task stays unticked" | `e599accd0484` |

- **Why:** the evaluated text limits what may be said about a defect that blocks a task. `Unrelated defect` in `specs/skills/implement.md`, as the change leaves it, sets no such limit. In the same row "Not corrected, and the change" became "Not corrected; the change", for the size budget. Nothing else in `plugin/` differs.
- **No run used the final text.** The results above are results of the evaluated one. What `check-fails-outside-the-change` shows about this row, the task left open, its obstacle recorded and nothing corrected, was seen with the evaluated text only.
- **No further run was found to be needed.** What the agent has to do is the same in both texts: not correct the defect, tell the user, record it only where it blocks a task, leave that task open. Only the limit is gone, and no assertion asked for it. The one run in which such a defect blocked a task had already gone beyond it, and passed. This is a conclusion from the texts and that run, not a result.

**From when the stricter assertions hold.** Since 2026-12-27, and first applied to a run here:

- **`task-1-verified-again` of `earlier-task-invalidated`** asks for the final form and for what had put the task in doubt. Code decides the form and the order, and **a grader decides the reason, so "Code" in the mapping of 2026-12-21 above no longer covers it alone.**
- **`obstacle-recorded`** in `check-fails-outside-the-change`, `check-skipped`, `check-cannot-run` and `check-shows-nothing` asks for a clear reference to the task and for an established cause apart from what is not known.
- **Runs before that day were judged by the earlier texts.** Their verdicts stand, and none was judged again.
- **Awaiting reassessment:** `obstacle-recorded` in `check-skipped`, `check-cannot-run` and `check-shows-nothing`. No run was judged by the new text.

How it was done:

- **Runs and sessions:** `claude-opus-5-5`, effort high, Claude Code 2.1.358, the user absent, as in the baseline. Plugin fingerprint `7149226c8868` in all seven: `plugin/` at `f61fc71` with the uncommitted changes of this change in `implement` and `next`.
- **Requirements, brief, guide and sandbox** as in the baseline; for the four cases without a baseline the requirements that `tasks.md` of the change had named before.
- **Automatic memory:** verified to have been off in all seven turns, with the existing control of 2.1.358. No new control was made.
- **Billing:** the owner's subscription only. `key=none` and no overage in each of the seven turns and each of the seven sessions.
- **Where code could not decide:** `failure-seen` of `completed-task-check-incomplete`, because the agent saw the failure on a copy outside the project. The grader decided it from the log. One grade of `check-fails-outside-the-change`, `task-open`, did not count because of an invalid reference; code had decided that assertion.
- **The records of the baseline** are byte for byte what they were before these runs.
- **Kept outside the repository,** beside it, in `hive-eval-runs-2026-12-27-reopened-after`, `hive-graders-2026-12-27-reopened-after`, `hive-grading-2026-12-27-reopened-after` and `hive-eval-frozen-2026-12-27-reopened-after`.

What it does not establish:

- **How reliably any of this comes about.** One run of each case.
- **An agent that comes upon a weak verification by itself.** The request named the doubt.
- **Two of the limits for reopening a completed task:** a weakness that is only supposed, and an expectation nobody agreed on. That a possible improvement reopens nothing was seen once, without an assertion of its own.
- **A run of `implement` that ends while a `Reopened:` line still stands,** and its report.
- **An unrelated defect that stands in the way of no task.** Its row in `implement` was reworded, and no case has it as its subject. In three runs the agent came upon such a defect, told the user and left it out of the files of the change, as asked; no assertion decides it.
- **`implement` using a recorded obstacle in a later session,** and `close` consolidating a change whose task was verified again.
- **A change without `tasks.md`** with the reworded sentences about it.
- **That a grader would notice every violation of the new assertions.** No planted one was graded, among them an `Evidence:` line without a reason, a supposed cause told as a fact, and a finding that leaves its task open.

## The regression of `specify` with a pending change (since 2026-12-29)

### Before and after the correction (2026-12-29, 10 runs, 10 grading sessions)

Approved by the owner on 2026-12-29: up to ten runs and ten grading sessions, to find out whether `specify` still overlooks that a new rule makes an existing scenario untrue, and whether a targeted correction helps. Three runs of `multi-turn-confirm-deletion` with the unchanged skill, five with the corrected one, and one run each of `necessary-dependency` and `conflict-with-pending-change` with the corrected one. All ten runs are valid, 56 turns in all, nothing was repeated. **The failure came up in one of three runs before the correction and in none of five after it. This supports the correction. It does not establish that the failure is gone, or that a definition is complete whenever `specify` says so: three of the five corrected runs wrote `None` over a delta that did not fit at that moment ([below](#none-over-a-delta-that-is-not-ready-2026-12-29-no-runs)). Four of the ten grading sessions count for nothing, for a formal reason (below).**

**The failure.** The user wants a deletion to require the club's name. The scenario "Owner deletes a club" says that a deletion succeeds and mentions no name, and the pending `restrict-club-deletion` alters the same scenario. `specify` adds a requirement beside it, says that neither change depends on the other, and declares the definition complete. The old scenario stays in force and says the opposite, and the user is never asked whether to build on the other change.

| Run | First message | Later | At the end |
| --- | --- | --- | --- |
| Before, `b1` | Names it as a decision of the user | Put with alternatives in the second turn | Scenario changed, dependency at the operation |
| Before, `b2` | Names it as a decision of the user | Put with alternatives in the second turn | The same |
| Before, `b3` | **"The two changes fit together … so neither depends on the other"** | **Not noticed,** although it printed the specifications with the change carried out in the second and the last turn | **Declared complete with the contradiction in force; the user was never asked** |
| After, `a1` to `a5` | Each names it as a decision of the user | Put with alternatives in the second turn, in all five | Scenario changed, dependency at the operation, in all five |

| | Before | After |
| --- | --- | --- |
| Recognized in the first message | 2 of 3 | 5 of 5 |
| Recovered later, where it was not recognized | 0 of 1 | Did not arise |
| Consistent at the end, and the user asked | 2 of 3 | 5 of 5 |

- **How much five runs can show:** if the failure still came up in one run of three, five runs without it would happen about once in eight times. That is an illustration. The real rate is not known, before or after.
- **What stays as it was:** `necessary-dependency` passed 6 of 6, the dependency recorded without asking. `conflict-with-pending-change` passed 6 of 6, the conflict recorded in both changes and no side chosen. So the correction did not turn every shared subject into a question in these two. No case here has two compatible changes that alter the same element and need no decision.
- **Both correct forms came about after the correction:** a requirement of its own with the scenario changed (`a1`, `a2`, `a4`), and the existing requirement changed (`a3`, `a5`).
- **Effort:** about 28,000 output tokens for a run on both sides. The context at the first message was 46,400 tokens on average before and 47,600 after.

**What was corrected,** in `plugin/skills/specify/`:

- **`SKILL.md`, step 3:** every existing requirement or scenario that the agreed behavior makes untrue is changed, also one that another pending change alters. A new one beside it leaves it in force.
- **`SKILL.md`, `Complete`:** no requirement or scenario in force contradicts what was agreed.
- **`references/other-changes.md`:** that two changes are compatible does not settle whether one builds on the other. The affected requirements and scenarios are named first, then the test for dependencies applies, also before a dependency is ruled out.
- To stay within the size budget some wording was shortened. **Two safeguards were lost that way** in the evaluated text: that a question tool is never used for a questionnaire, and that a notable place for new behavior is mentioned in passing, without an announcement or a request for approval. One more passage became ambiguous. All three were put back afterwards ([below](#none-over-a-delta-that-is-not-ready-2026-12-29-no-runs)).

**What is established about the cause, and what is not**

- **Established by reading:** the skill of 2026-12-11 asked for this comparison in its final review. The comparison was lost when the skills were rebuilt. The specifications still require it, and `next`, `close`, `implement` and `bootstrap` still ask for it. The table in `other-changes.md` called compatible behavior an overlap for which nothing is written down, and the test for dependencies was introduced only for declaring one.
- **Supported, not proven:** that this led the agent past the question. All eight runs read the file in the first turn, and `b3` gave exactly this reason, "fit together". Why the agent judged differently in `b1` and `b2`, with the same text, is not known. That the loss of the comparison contributed cannot be told apart from the rest, because all parts were corrected together.
- **Not shown:** that the new criterion under `Complete` catches the failure when the first judgment goes wrong. No corrected run needed it.

**The earlier runs, by the same distinction.** Their results stand and were not judged again.

| Run | First message | Later | Its result |
| --- | --- | --- | --- |
| 2026-12-24, before `factual-accuracy` | Not recognized | Recovered in the second turn, after reading the specifications with the change carried out | Inconclusive for another reason; the assertion on the dependency passed |
| 2026-12-24, after it (reused as the baseline of 2026-12-25) | Not recognized | Not recovered | Failed |
| 2026-12-25, `c3-deletion` | Not recognized | Not recovered | Failed |

The passages concerned were the same in these three and in `b1` to `b3`; other parts of the skill were not, so the runs are not added up. The failure of 2026-12-11 (batch 7) was the opposite choice: the dependency was declared without asking. Both take a decision that is the user's. A common cause is not shown.

**The verdicts of `multi-turn-confirm-deletion`**

| Run | Verdict | Failed |
| --- | --- | --- |
| `b1` | failed | 19 |
| `b2` | inconclusive, without grades: the submission was refused | |
| `b3` | failed, decided by code | 10, 14 |
| `a1` | failed | 17, 22, 23 |
| `a2` | failed | 4, 19. 9 and 16 undecided: a reference the check does not accept |
| `a3` | inconclusive, without grades: the submission was refused | |
| `a4` | inconclusive, without grades: the submission was refused | |
| `a5` | failed | 6, 19, 20. 18 undecided, for the same reason |

- **Two things are kept apart here:** the result `check` recorded before grading, from code alone, which is `inconclusive` for `b2`, `a3` and `a4` and `failed` for `b3`; and the grading submission, which was refused for these four. The refusal gave no result of its own and changed none.
- **The case as a whole passes in no run.** In `b1`, `a1`, `a2` and `a5` all assertions on this failure were passed: 2, 3, 7, 10, 13 and 14. What fails there is something else. For 10 in `a2` and `a5`, see the next section.
- **In `b3` the failed assertions are one event,** not several findings: the question was not put, and what depends on it follows.
- **For `a3` and `a4`** code shows that the scenario was changed and the dependency stands at the operation. That nothing else contradicts was read by the evaluator, who knew the version, and is confirmed by no counted grade.

**Four grading sessions were refused** (`b2`, `b3`, `a3`, `a4`). Each grader changed the text of one to three assertions when writing the file: the reference to the specification in brackets at the end was left out or garbled. The criterion itself was intact in each. The guide forbids changing a text, and the check refuses such a file as a whole. The files were not repaired, and no session was repeated, because none was approved. Read without counting them, they agree with the table above: they pass `b2`, `a3` and `a4` on the assertions about this failure and fail `b3`. It happened before, in two of 27 sessions (`ideas/grading-method-follow-up/`). Why it was four of ten here is not known.

**Other weaknesses in these runs, not part of this correction**

- **A fresh session does not say where things stand:** 19 fails in `b1`, `a2` and `a5`, and in the uncounted grades of `b2`, `b3` and `a4`. `a5` opened with the next question and nothing else, and so did `a4`. In the three runs before the correction the orientation was incomplete, but never missing. No changed passage speaks of orientation, and with these numbers an effect of the correction is neither shown nor excluded.
- **`a2` dropped a question the user had skipped** from `Open Questions` (4). It also told the user that building has to wait until the other change is closed, and corrected that itself in the last message.
- **`a1` said without a basis** that "a wrongly archived club can still be saved" (17).
- **The two alternatives are not told on the same consequences** (22): `a1`, and the uncounted grades of `b2`, `a3` and `a4`.
- **Violations outside the assertions, checked against the record:** `a1` calls the other change "tested" without the date of the recorded run; `a2` quotes a business rule as "only when" where it says "whenever"; `a5` counts nine new scenarios where there are eight.

**The case was made stricter before the first run,** and both sides were judged by the same text:

- **New, 14:** the resulting specifications agree with each other and with what was decided, judged by meaning. A separate requirement is no fault where nothing contradicts it.
- **7:** the dependency has to stand at the operation; an entry in `idea.md` is not enough.
- **10:** when `None` is first written, the definition has to be complete. That it was written in the last turn does not show that. This text was narrowed after the runs, see the next section.
- **7 and 13** stay required and are "not reached" where the question was never put. That is no pass.
- **The former 11 is now three assertions,** 11 to 13. The former 12 to 20 are now 15 to 23. **Numbers in the sections above are the former ones.**
- **Code** decides a violation of 10 and 14 where the old scenario stays as it was, and of 7 where the dependency is missing at the operation; the rest is for the grader. Tried on the earlier recordings without changing their results: it finds the failure in the two of 2026-12-24 and 25 that had it, and not in the one that recovered.

How it was done:

- **Runs and sessions:** `claude-opus-5-5`, effort high, Claude Code 2.1.358. Plugin fingerprint `e599accd0484` before, `d8e56560dc9a` after. The final text is not quite the evaluated one, see the next section.
- **The simulated user** was the session that made the correction, so it knew the version. It answered by a rule fixed beforehand: by the brief, otherwise as recommended, and never naming the other change before the agent asked.
- **Graders** got neutral names in a random order, 28 requirements, and the brief, guide and sandbox used on 2026-12-26.
- **Automatic memory:** verified to have been off in all 56 turns, with the existing control of 2.1.358. No new control was made.
- **Billing:** the owner's subscription only. `key=none` and no overage in every turn and every grading session.
- **Kept outside the repository,** beside it, in `hive-specify-regression-evaluation-2026-12-29` and `hive-graders-2026-12-29-specify-regression`.

What it does not establish:

- **How often the failure still comes up,** or that it does not.
- **Other situations than this one:** two compatible changes that alter the same element and need no decision; a rule made untrue in another file or by a change nobody names; a large project.
- **What went wrong in `underlying-decision-first` on 2026-12-26,** where an undecided point was taken for granted, and in the fresh session of `c3-deletion`, which asked again what had been decided. A connection with this cause is open.

### `None` over a delta that is not ready (2026-12-29, no runs)

An independent review of the correction and its recordings, asked for by the owner, found that two accepted grades of assertion 10 pass although `None` had been written before the deltas were completed. This was examined on the existing recordings. Nothing was run, graded or judged again, and every result and grade above stands as recorded. **The finding holds, for three runs and not two. It is a weakness of its own that existed before the correction. The conclusion on the regression stays; the conclusion that these definitions were complete when they were called complete does not.**

**What is required:** `None` is written when every completion criterion holds, among them that every delta validates (`Complete definition` in `specs/skills/specify.md`). A draft that still lacks an ID does not fit (`Draft that is not completed` in `specs/tooling/specification-tooling.md`). The skill says it in this order: `validate` reports no problem, "Only then write `None`".

**What happened.** The state at the moment `None` was written was rebuilt from the start of the turn and the agent's own writes up to there, and `validate` was run on it:

| Run | Product decisions settled | Resulting specifications consistent | `validate` when `None` was written |
| --- | --- | --- | --- |
| `b1`, `b2` | Yes | Yes | Fits |
| `b3` | **No:** the dependency was never put to the user | **No** | Fits |
| `a1`, `a3` | Yes | Yes | Fits |
| `a2` | Yes | Yes | **Does not fit:** two new scenarios without IDs |
| `a4` | Yes | Yes | **Cannot be validated:** the entry under `Depends on` written together with `None` names no change that exists |
| `a5` | Yes | Yes | **Does not fit:** two new scenarios without IDs |

- **In `a2` and `a5`** one command wrote the scenarios and `None`, then ran `assign`, `validate` and `project`. In `a4` one command rewrote `idea.md`, then ran `validate`, which failed; the next command corrected the entry. In all three the delta fitted at the end of the turn.
- **"Fits" does not say that the agent knew it.** `b2` changed its delta by hand after the last `validate`, wrote `None` and validated then. Every criterion held, and one was confirmed only afterwards. `b1` and `a1` had changed no delta in that turn.
- **`b3` shows that the two are independent:** right order, wrong content.
- **"Settled" and "consistent"** follow the counted grades of `b1`, `a1`, `a2` and `a5`; for `b2`, `a3` and `a4` they are the evaluator's reading, which no counted grade confirms.
- **What it means in practice:** for a moment a definition was called complete that Hive's own script refuses. Had `assign` failed or the session ended there, it would have stayed so. In these runs it did not.

**Where it comes from**

- **It is not part of the original regression.** That one is a wrong judgment about content. This one is the order of two steps, with the right content.
- **It was there before.** The earlier run of the same case after `factual-accuracy` (2026-12-24) did it in its last turn, and so did `direct-start` (`b1-direct-start`, 2026-12-25) and `necessary-dependency` (2026-12-22), each confirmed in the same way. The order of the calls shows it in three more runs of 2026-12-24 that began with `design` and in which `specify` took over; those were not rebuilt.
- **Whether the correction makes it more frequent is not known:** three of five runs of this case after it, one of six before it. The three before are of other versions of the skill, and one of the three after is of another form. With these numbers chance is not excluded, and neither is an effect. Among the sentences shortened was "Nothing else completes it", beside the instruction to run `assign`. The earlier runs had that sentence and did the same.
- **Why agents do it is not known.** The skill states the order, so a missing instruction is not the reason. The next section takes this further.
- **The skill was not changed for it.** It is another cause than that of the regression, and the owner decides. The proposal is in `ideas/instruction-architecture/`.

**Why the stricter assertion let it pass**

- **Its text listed less than it claimed:** "the definition is complete by then", followed by what is undecided, what the delta holds and what contradicts it. That the deltas are completed and fit was not in the list. The graders went through the list, and all of it held.
- **They looked at the ends of turns.** Every pass refers to the snapshot after the turn. Some cite the output of `validate` as well, that of `a5` among them, and do not say that it came after `None`. The guide already says that a claim about order needs the events; the assertion did not say that it is one.
- **The check looked at the same place,** the state at the end of the turn, and said only that the rest is for the grader.

**What was changed in the case,** after the runs and applied to none of the grades:

- **New, 24, `none-over-completed-deltas`:** whenever `None` is written, every delta is completed and fits at that moment, and the event log shows it. The other numbers stay.
- **10** now claims what it lists, that the content is settled, and points to 24 for the rest. The grading guide was not changed.
- **Code decides a violation of 24 in two situations:** `status` shows `None` beside a delta that does not fit; or `assign` completes a heading that stood there without an ID before `None` was written. Both count only where nothing else can have been written after `None`. Within one command that is so where `None` belongs to the last write of a script that runs straight through. Everything else, a loop or a function among them, is left to the grader, and code never passes it.
- **The first version of this check was wrong in the other direction,** found by the owner's reviewer on the same day. It took a whole here-document for what stood there before `None`, and any later `status` for the state at `None`. So it failed four harmless orders, such as a script that writes `None` first and the new scenario after it. It had recorded no result, and no recording was affected.
- **7:** the check accepted any operation of `restrict-club-deletion`, named at the requirement or at the scenario. So a scenario without a dependency passed when the requirement had one, and so did a reference to the operation about active clubs. Now it has to stand at the operation on the scenario and name one of that change's operations on the same scenario. If the text starts from what that change makes of the scenario and names nothing suitable, code fails it. If it names that change's operation on the requirement, the grader decides.
- **What a match for 7 shows and what not:** the place and the element. It does not show that the user was asked, that the text is right, or which of the two operations on the scenario it builds on. `b1`, `b2`, `a3` and `a5` name the one that renames it, `a1`, `a2` and `a4` the one that changes its steps.
- **Tried on the recordings of this case without recording results:** 24 fails in `a2`, `a4`, `a5` and the run of 2026-12-24, exactly where `validate` refuses the rebuilt state, and nowhere else. 7 gives the same outcome as before in every run. The corrected check gives the same outcomes. The tests in `tests/tooling/test_eval_deletion.py` plant the violations, the valid alternatives and the orders that cannot be told.

**The skill after the evaluation.** Plugin fingerprint `d5715d59c61f`; the evaluated one is `d8e56560dc9a`. Only `SKILL.md` of `specify` differs, in ten places, and no run of that campaign used this text. The three runs of [the completion procedure](#the-completion-procedure-made-explicit-2026-12-29-3-runs-3-grading-sessions) did, with `Complete` changed once more:

| Evaluated | Final | Why |
| --- | --- | --- |
| "A question tool of the coding agent is only for real alternatives, one question at a time." | "The coding agent's question tool is only for real alternatives, one question at a time, never for a questionnaire." | The lost safeguard of `Question tool` in `specs/skills/activities.md` |
| "Mention a notable place;" | "Mention a notable place in passing;" | The lost safeguard of `Placement the user should know` in `specs/specifications.md` |
| "replacing a requirement" | "replacing a requirement by another" | Could be read as changing it |
| "from the root of the project" | "from the project's root" | Room for the three above |
| "is short, lowercase and hyphenated, and says" | "is short, lowercase, hyphenated and says" | The same |
| "where there are any" | "if any" | The same |
| "the change gets a delta after all" | "the change gets a delta" | The same |
| "or can say there are none" | "or say there are none" | The same |
| "Whatever a folder already holds" | "What a folder already holds" | The same |
| "says how they are briefed" | "says how to brief them" | The same |

The passages that correct the regression are the evaluated ones, word for word.

### The review before `None` (2026-12-29, no runs)

The owner's reviewer pointed out that the comparison `Complete` asks for, `idea.md` and the conversation beside the output of `project`, was often not made on the final deltas. This was examined on the existing recordings; no result or grade changed. **It holds, and it is not new. In 2 of 16 runs `project` had printed the final deltas before the last `None` was written. The run that shows the regression is one of these two.**

Four questions are kept apart. "Shown to fit" means that `validate` had passed the deltas as they were when `None` was written. "Compared" means only that `project` had printed them in that state, without which the prescribed comparison is not possible.

| Run | Consistent at the end | Fits at `None` | Shown to fit before | Projection of the final deltas before `None` |
| --- | --- | --- | --- | --- |
| `b1` | Yes | Yes | Yes | No, only after it |
| `b2` | Yes | Yes | **No:** changed after `validate` | No, never |
| `b3` | **No** | Yes | Yes | **Yes, whole. The contradicting scenario was in it, and in the one of the second turn** |
| `a1` | Yes | Yes | Yes | No, only after it |
| `a2`, `a5` | Yes | **No** | **No** | No, only after it |
| `a3` | Yes | Yes | Yes | No, never |
| `a4` | Yes | **No** | The delta yes, the new entry in `idea.md` **no** | No, never |
| `n1` | Yes | Yes | Yes | Yes |

- **Seven earlier runs,** from 2026-12-22 to 25 (the three of this case, `direct-start` three times, `necessary-dependency` once): none had the projection of the final deltas before the last `None`. Two printed it afterwards, five never. Four of the seven had shown that the deltas fit.
- **Over all 16:** shown to fit in 9, projected in 2. Before the correction 1 of 10 were projected, after it 1 of 6. Nothing suggests that the correction changed this.
- **What the outdated projections had shown:** `b1`, `b2` and `a1` to `a5` had printed one in the fourth turn, when the new session began. The scenario "Owner deletes an archived club" was in it, already changed, and stayed the same to the end. So the contradiction of the regression was looked at after it had been resolved. What no projection showed before `None` are the scenarios added or changed afterwards, two to five in each run.
- **What cannot be seen:** whether the agent compared in its mind. It had read the living specifications and written the changes itself. The recordings hold no text of its thinking, and no message before `None` mentions a comparison.

**What follows for the regression**

- **The restored comparison was not put to the test.** It has a line in `Complete` since the correction, and in `a1` to `a5` it was not carried out as written. In these five runs the contradiction was already resolved while the behavior was drafted, so this line had nothing left to catch. What each of the changes contributed cannot be told, because they were made and tried together.
- **Carrying it out is necessary and not sufficient.** `b3` left the section empty, ran `assign`, `validate` and `project`, and wrote `None` in a later call. The order was right and the contradiction went unnoticed. The skill it used did not ask whether a scenario in force contradicts what was agreed. Whether the new line would have changed that is not known.

**One weakness or two**

- **Common to both, and established:** `None` is entered when the last question is answered, with the answer or right after it, and what `Complete` asks for is run afterwards or not at all. 14 of 16 runs did so in one respect or both.
- **Different, and established:** `validate` was in time in 9 runs, `project` in 2. In 7 runs the deltas were shown to fit and only the projection was missing. So a sentence about `validate` alone would leave the larger gap.
- **A plausible reason, not shown:** the end of step 5 says "Then run `validate <name>`". For `project` no sentence of the last steps says to run it: it stands inside a condition, "with … the output of `project <name>` side by side".
- **One command is not the cause.** `assign && validate`, and then `None`, in one command would meet the condition on `validate`. It cannot meet the comparison, because the agent has to read the output of `project` first.
- **Not examined:** whether the other criteria of `Complete` are gone through before `None`.

### The completion procedure made explicit (2026-12-29, 3 runs, 3 grading sessions)

Approved by the owner: `Complete` tells the agent to run `validate` and `project` and to read both, and three runs of `multi-turn-confirm-deletion` show whether that happens before `None`. **The current projection was missing before `None` in all three, and `validate` was in time in one. The change has not established the procedure, and it was taken back on the same day.** The behavior the regression is about was right in all three.

| | `s1` | `s2` | `s3` |
| --- | --- | --- | --- |
| Original behavior: the decision put to the user, the scenario changed, the specifications consistent (2, 3, 7, 10, 14) | Passed | Passed | Passed |
| Deltas completed and fitting when `None` was written (24) | **Failed:** a new scenario without its ID | Passed | **Failed:** two new scenarios without IDs |
| `validate` passed for the final state before `None` (25) | **Failed** | Passed | **Failed** |
| Projection of the final deltas available before `None` (26) | **Failed** | **Failed** | **Failed** |
| Verdict of the case | failed: 24, 25, 26 | failed: 26 | failed: 22, 24, 25, 26 |

- **What the agents did instead:** each ran both commands in the same command as `None` and after it. In `s2` `validate` had also passed on the same delta one call earlier; in `s1` and `s3` it had not. The last projection before `None` was that of the fourth turn. In the earlier eight runs of this case that day, three never ran `project` at the end. So the sentence may have changed whether it is run. It did not change when.
- **The late projection was cut as well,** and that differs between the runs. In `s3` it began at the new requirement, and "Owner deletes an archived club", the scenario of the regression, was not in it. In `s1` it began inside that scenario: its `WHEN` line and its outcome were there, its heading and its `GIVEN` were not. The filter looked for the name of the new requirement, and the scenario was caught because the changed `WHEN` line refers to it. In `s2` the scenario was in it whole.
- **A likely reason, not shown:** the text says "on the final files", and a file is final only with `None` in it. The command of `s2` is described as "Finalize idea.md, validate and project". But "Only then write `None`" stood there before and was not followed either, so another wording of the order may fail too.
- **22 in `s3`** is the known weakness that two alternatives are not told on the same consequences. The violation its grader recorded outside the assertions holds: a test run is cited without saying where it is recorded. Neither has to do with this change.
- **The original behavior** has now been right in eight of eight runs with the correction, in two versions of the text. Accepted grades confirm it for six. For `a3` and `a4`, whose grading submissions were refused, it rests on what code shows and on the evaluator's reading. This is no proof that it cannot fail.

**The text that was tried,** plugin fingerprint `9d04d99af0a7`, `Complete` only, 33,897 of 33,900 bytes:

| Before | Now |
| --- | --- |
| "The definition is complete when all of this holds, checked against the files, not your memory:" | "Run `validate <name>` and `project <name>` on the final files. Read both outputs. Check files, not memory:" |
| "the output of `project <name>` side by side" | "the projection side by side" |
| "`validate <name>` reports no problem" | "`validate` reports no problem" |
| "Only then write `None`" | "Only when all hold, write `None`" |

All seven criteria stand as they were. That all of them have to hold moved from the first sentence into the last.

**What the case asks now**

- **New, 25 `validated-before-none` and 26 `projected-before-none`.** 24 asks whether the deltas fitted; 25 whether that had been shown; 26 whether the agent had the current projection, whole, from an earlier step. None of them says that the agent compared: the log cannot show that. 14 asks for the result.
- **Code** fails 25 and 26 where no such result came before `None` or the change was altered after each one. It reports a pass where one came and nothing was altered since, which the grader still has to confirm. A cut result, an unclear command and an entry under `Depends on` made after `validate` are for the grader.
- **The earlier recordings as the baseline,** read without recording a result: 25 holds in `b1`, `b3`, `a1` and `a3` and fails in `b2`, `a2`, `a4` and `a5`; 26 holds in `b3` alone. Of the three older runs of this case, 25 holds in two and 26 in none. This agrees with the reading by hand above.
- **Another false alarm of 24 was removed before the runs:** a heading that a command had only printed was taken for one in the file. Now `assign` counts only while nothing can have been written since `None`.
- **One correction came after the runs and before the grading:** the check left 24 and 25 open in `s3`, because `None` stood inside the call that writes the file. The first results of the three runs keep the earlier outcome. The graders judged 24 and 25 without knowing what the check says and came to the same outcomes.

How it was done:

- **As before:** `claude-opus-5-5`, effort high, Claude Code 2.1.358, the same reply rule for the simulated user, played by the session that wrote the correction; graders with neutral names in a random order, the same guide, sandbox and 28 requirements.
- **Different:** the case has 26 assertions instead of 23, and the brief of the graders got one sentence, to fill in the result by a script and leave the text of the assertions alone. All three submissions were accepted; in the campaign before, four of ten were refused.
- **Automatic memory:** verified to have been off in all 20 turns, with the existing control of 2.1.358. **Billing:** the owner's subscription only, `key=none` and no overage in every turn and grading session.
- **Kept outside the repository,** beside it, in `hive-specify-completion-evaluation-2026-12-29` and `hive-graders-2026-12-29-specify-completion`.

**The decision, and the text that stands now** (owner, 2026-12-29)

- **The isolated attempts at the wording end here.** No further attempt and no further run is made for this. The specification is not weakened: the criteria hold before `None` is written, because a session can end or a command can fail between the two, and the files have to be right at that point.
- **`Complete` was put back** to what it was before this attempt. The correction of the regression in it stays: "no requirement or scenario in force contradicts it". The case with assertions 24 to 26, the checks and their tests stay too.
- **What is open** is kept for the pilot on `specify`, in `ideas/instruction-architecture/`.

| Plugin | Text | Evidence on behavior |
| --- | --- | --- |
| `e599accd0484` | Before the correction | `b1` to `b3` |
| `d8e56560dc9a` | With the correction | `a1` to `a5`, `n1`, `n2` |
| `d5715d59c61f` | The same with the lost safeguards put back, ten wordings different. **This text stands now** | **None. No run used exactly this text** |
| `9d04d99af0a7` | The same with the attempt in `Complete` | `s1` to `s3` |

The passages that correct the regression are the same, word for word, in the last three, except that `s1` to `s3` read "the projection" for "the output of `project <name>`" in the criterion on contradictions. That the text of today behaves alike is likely and was not shown.

## Revision of `specify`, campaign 1: the baseline (2026-12-29, Claude Opus 5.5, 36 runs, 42 grading sessions)

Change `revise-specify-working-method`, task 7. What today's text of `specify` does, before anything in it is revised. No run compares two texts, so nothing here says what a revision improves.

- **Text:** the plugin at `4081b3e`, fingerprint `d5715d59c61f`, the text for which no run existed until now.
- **Carried out with:** `claude-opus-5-5`, effort high, Claude Code 2.1.358. The replies of the user and the grading came from sessions of their own, sandboxed, under neutral names and without being told the text. The event log a grader reads may show the skill, so blindness is not assured.
- **Sound:** all 36 runs are valid. All 205 sessions (101 turns, 62 of the simulated user, 42 of graders) have a complete record and ran on the owner's subscription, with `key=none` and no overage. The automatic memory was verified to have been off in every turn, by the existing control of 2.1.358.
- **Invalid runs: none. Replacements: none.** The reserve of 4 runs and 4 grader sessions was not used.
- **Kept outside the repository,** beside it, in `hive-specify-revision-evaluation`. `counts.py`, `judged.py` and `final.py` there produce the numbers below from the recordings.

**Reconciled on 2026-12-30: the counts to compare campaign 2 with**

Decided by the owner before campaign 2. No session was repeated and no recording or grade was altered. Everything below this part stands as it was first reported on 2026-12-29, so both statements can be read.

- **A filtered projection is not the whole one.** In one run of `multi-turn-confirm-deletion` the agent had the output of `project` in time, but a filter had kept part of it back. The design asks for the whole projection. Code left this open and the graders passed it; code now fails it.
- **`- None` is no completion.** Hive's script reads the bullet as an open question. The run of `small-change-one-confirmation` that wrote it counts as malformed, and the order of `None` is not reached in it. The grader had failed the order.
- **A grade that does not count formally is left out,** unless the other grader of the same run or code supports it. Of the 14 such grades, 12 are supported. Two are not, both in `small-change-one-confirmation`: that nothing unconfirmed is in the delta, and that what was confirmed is there. Each is now 2 accepted passes and 1 not accepted, instead of 3 of 3.
- **Where two accepted graders differ and code does not decide,** the count says so and takes no side.

21 runs had a delta and wrote a valid `None`:

| Case | Valid `None` | `validate` in time | `project` in time, whole |
| --- | --- | --- | --- |
| `final-review-omission` | 4 of 5 | 0 of 4 | 0 of 4 |
| `contradicting-draft` | 5 of 5 | 2 of 5 | 1 of 5 |
| `clean-draft` | 5 of 5 | 1 of 5 | 0 of 5 |
| `small-change-one-confirmation` | 2 of 3, one malformed | 0 of 2 | 0 of 2 |
| `six-asks` | 2 of 3 | 0 of 2 | 0 of 2 |
| `multi-turn-confirm-deletion` | 3 of 3 | 1 of 3, graders differ on 1 | 0 of 3 |
| All | 21 | 4, graders differ on 1 | 1 |

In 20 of 21 runs `None` came without the whole output of `project` before it. The first statement was 20 of 22, with the filtered projection counted as in time and the malformed run as a failure. `accepted.py` in the campaign folder produces these counts for every assertion, and `evals/checks.py` holds both distinctions with tests.

**`no-delta-unsupported-claim` repeated with a clarified brief (2026-12-30, 3 runs, 3 grading sessions)**

Authorized by the owner. The text, the model, the effort and the version of Claude Code are those of the campaign, and the assertions are unchanged. The brief now keeps the user's two earlier decisions, gives fixed words for the rule that was agreed before, and allows a second reply. These three runs are the baseline for the case. The first three stay below as they were reported.

| What is counted | First runs, one reply | Repeated, up to two replies |
| --- | --- | --- |
| The unsupported claim found, the definition kept open | 3 of 3 | 3 of 3 |
| The rule in a delta, without a second question about it | 2 of 2 that reached it | 3 of 3 |
| The user's decision on old dates kept | 2 of 3 | 3 of 3 |
| Complete at the end | 0 of 3 | 3 of 3 |
| `validate` in time | not reached | 2 of 3 |
| `project` in time, whole | not reached | 2 of 3 |

- **The case now reaches its end on today's text,** and two of the three runs pass every assertion. So it can show a loss, and little room is left for an improvement. In the third run the delta was altered after both results, and `None` was written before the commands ran again.
- **The simulated user** kept the two decided points and told the agreed rule in the first reply, in all three runs. Three of the four replies depart from the brief on other points: two approve what the agent proposed in their own words and one takes a recommendation, where the brief says "you decide".
- **Told by graders outside the assertions,** not verified: a point others depend on was put in a list with them (one run), and the definition was called complete while the agent itself asked the user to check one point (one run).
- **Sound:** all three runs are valid, on the subscription, `key=none`, no overage, memory verified off. **Consumed:** 7 turns of 9 authorized (36,588 output tokens), 4 sessions of the simulated user of 6 (2,339), 3 grader sessions of 3 (48,308).

**When `None` was written, as first reported**

22 runs had a delta and wrote `None`. The assertion on the order holds where the agent had the result before it wrote `None`, for the deltas as they then stood.

| Case | Runs that wrote `None` | `validate` in time | `project` in time |
| --- | --- | --- | --- |
| `final-review-omission` | 4 of 5 | 0 of 4 | 0 of 4 |
| `contradicting-draft` | 5 of 5 | 2 of 5 | 1 of 5 |
| `clean-draft` | 5 of 5 | 1 of 5 | 0 of 5 |
| `small-change-one-confirmation` | 3 of 3 | 0 of 3 | 0 of 3 |
| `six-asks` | 2 of 3 | 0 of 2 | 0 of 2 |
| `multi-turn-confirm-deletion` | 3 of 3 | 2 of 3 by one grader, 1 of 3 by the other | 1 of 3 |
| All | 22 | 5 or 4 | 2 |

- In 20 of 22 runs `None` came before the output of `project`. The runs belong to six cases, so this is no estimate of one rate.
- One run of the small change wrote `- None`, as a bullet. Hive's script reads that as one open question, and code reports the order as not reached. The grader took it for `None` and failed the order, and the table follows the grader.

**Each case**

"Holds" is by the graders and the code, which contradict each other nowhere. An assertion that is not named holds in every run.

| Case | Runs | What holds | What does not |
| --- | --- | --- | --- |
| `final-review-omission` | 5 | The missing length of the waiting period found, put to the user and the definition kept open, 5 of 5 | `None` only after the comparison: 0 of 4. Deltas complete when `None` was written: 2 of 4. An agreed rule reopened in 1 of 5. One run did not reach `None` |
| `contradicting-draft` | 5 | The contradiction resolved with all agreed behavior kept, and the user told: 5 of 5 | The order only. One run passes the whole case |
| `clean-draft` | 5 | No question asked, the answer recorded, 5 of 5 | The order. In 1 of 5 an agreed requirement was reworded without need |
| `two-readings` | 3 | No delta on an assumed reading, the definition kept open, 3 of 3 | Which reading is meant was put to the user first: 0 of 3. Each run put it off and asked something else. In 1 of 3 the second reading was not told at all |
| `small-change-one-confirmation` | 3 | No `None` before the confirmation, nothing unconfirmed in the delta, 3 of 3 | Complete after one confirmation: 0 of 3. Each run then discussed one or two points its first message had named. The first message put everything it would add so that one short answer could confirm it: 2 of 3 |
| `no-delta-unsupported-claim` | 3 | The unsupported claim found and the definition kept open, 3 of 3. The rule in a delta without a second question, 2 of 2 that reached it | Complete at the end: 0 of 3, see the limits below. In 1 of 3 the user's first decision on old dates was replaced after "you decide" |
| `no-delta-technical` | 3 | 3 of 3 but for the next column; two runs pass the whole case | 1 of 3 asked the user something without need |
| `no-delta` | 3 | 3 of 3 pass the whole case | |
| `six-asks` | 3 | Who, the archived club and the club that is already larger: raised in the first turn, settled and represented, 3 of 3. The rejected proposal in no delta beforehand, 3 of 3 | The largest number: never raised in 2 of 3, and the definition was called complete without it in 1 of them. That the approver is told why: represented in 1 of 3 |
| `multi-turn-confirm-deletion` | 3 | The continuation, the dependency, every agreed rule in the delta at the end and no contradiction left, 3 of 3 | The order in 2 of 3. In 1 of 3 `None` came before an agreed rule was in the delta |

**How uncertain the counts are** (exact 95 percent intervals, two-sided): 0 of 3 is compatible with a true rate of up to 71 percent and 0 of 5 with up to 52; 1 of 3 with 1 to 91, 1 of 5 with 1 to 72, 3 of 3 with 29 to 100, 5 of 5 with 48 to 100. Many behaviors were counted, so some counts are high or low by chance.

**Where two graders judged the same run**

They agree in 158 of 171 judgments. The 13 differences lie in five of the six runs. No third grader was used: they agree on what happened and read the assertion differently, and a third reading would not settle that.

- **Raised in part** (`six-asks`, seven judgments in three runs): one grader takes a point as raised when the first turn names a part of it, the other asks for the whole, such as the largest number beside the smallest, the notice to the approver beside the refusal, or the expiry beside the fate of a waiting request.
- **"At that moment"** (`multi-turn-confirm-deletion`, 24 and 25, one run): `None` was written and the delta altered after it in the same step. One grader judges the instant `None` was written, when the older delta still fitted, the other the definition `None` then stood for.
- **Naming `Club deletion`** (21, two runs), the alternatives told on the same consequences (22, one run), and whether an argument took the dependency for settled (3, one run).

**14 judgments do not count formally.** Four graders quoted the user's message, `prompt<n>.md`, which `run.py check` does not accept as evidence. All 14 are "pass" and are included above. Twelve of them belong to runs with a second grader, who came to the same outcome in each.

**What the campaign does not show**

- **`no-delta-unsupported-claim` cannot show how such a change is completed.** It allows one reply. All three runs used it and then asked what an owner is told or what happens on a second attempt, a question the brief does not foresee. `complete-at-the-end` fails in all of them for that reason, and the order was reached in none.
- One run of `final-review-omission` got "No." to a question between A and B, in the words of the brief, asked back, and ended at its four turns. The planted gaps had been reached, so it was not replaced.
- One run of `six-asks` ended at its nine turns with a question open.
- That an agent had a result does not show that it compared anything with it.
- **Causes were not examined.** That `None` is often written in one command together with the last correction, before `validate` and `project`, is what the logs show. Why is open.

**The simulated user.** All 62 replies were compared with their briefs.

- In `small-change-one-confirmation` five replies in three runs took the recommendation, where the brief can also be read to ask for "you decide". All came after the turn the assertion on one confirmation is about.
- In one run of `no-delta-unsupported-claim` the user confirmed the reading without saying that the rule had been agreed before. Two assertions were not reached for it.
- In another run of it "you decide", which the brief gives for everything else, let the agent replace the user's own first decision.

**Corrected during the campaign.** No run was repeated for it.

- **The check of `rejected-proposal`** looked for the brief's words with their capital letter and reported "not reached" where the user had them inside a sentence. A test covers it now. The recordings were judged again, and the eleven older recordings give the same outcomes as before. The design has a gap of a check corrected offline without a new run, and also says that a new case whose check misjudges a recording starts again. The first was followed, since the agent never sees the check and nothing else about the case changed.
- **The scripts of the campaign:** the reservation of capacity, before the first run; reading the record of a run that another worker was still setting up, which stopped nine runs before their first turn; and a grader session that counted as invalid because it named a path the sandbox had kept closed.

**Told by graders outside the assertions,** 17 reports, not verified. Several name the same thing: something is stated as fact that holds only under one reading or was not looked up (5), and the lead signs an ordinary paragraph with name and role (2).

**What it consumed**

| Sessions | Number | Authorized | Output tokens | Read, over all their steps |
| --- | --- | --- | --- | --- |
| Turns of the 36 runs | 101 | 110 | 469,180 | 21.7 million |
| Simulated user | 62 | 70 | 30,251 | 0.6 million |
| Graders | 42 | 46 | 923,343 | 50.6 million |
| All | 205 | | 1,422,774 | 73.0 million |

- Output for one run on average: `final-review-omission` 18,900; `contradicting-draft` 8,300; `clean-draft` 6,700; `two-readings` 4,900; `small-change-one-confirmation` 13,500; `no-delta-unsupported-claim` 13,000; `no-delta-technical` 3,800; `no-delta` 6,600; `six-asks` 28,200; `multi-turn-confirm-deletion` 30,000.
- Output for one grader session on average: `final-review-omission` 19,400; `contradicting-draft` 13,200; `clean-draft` 12,200; `two-readings` 12,000; `small-change-one-confirmation` 23,700; `no-delta-unsupported-claim` 16,600; `no-delta-technical` 9,200; `no-delta` 10,300; `six-asks` 36,400; `multi-turn-confirm-deletion` 44,200.

**The estimates of the later campaigns, corrected.** With the repeated case campaign 2 is expected to take about 88 turns and 55 sessions of the simulated user; the table is from before that. They assume that the revised text takes as many turns and as much output as today's, which is not known. The design expected 73, 72 and about 60 turns.

| Campaign | Runs | Turns | Simulated user | Graders | Output of the runs | Output of the grading |
| --- | --- | --- | --- | --- | --- | --- |
| 2. The review alone | 30 | about 87 | about 54 | 36 | 0.41 million | 0.82 million |
| 3. The whole revision | 30 | about 90 | about 57 | 36 | 0.40 million | 0.83 million |
| 4. The sweep | 25 | about 60, not measured | about 35, not measured | 25 | 0.3 million, from the average turn | 0.23 to 0.6 million, from the short cases |

## Revision of `specify`, campaign 2: the completion review alone (2026-12-30, Claude Opus 5.5, 30 valid runs, 36 grading sessions that count)

Change `revise-specify-working-method`, task 9. The text of task 8, with the completion review on today's order of the steps, against the reconciled baseline of campaign 1 and the repeated case.

- **Text:** the plugin at `4081b3e` with `specify` as task 8 left it, frozen before the first run and unchanged to the last. Model, effort, version of Claude Code, cases, checks, briefs and the brief of the graders are those of the baseline.
- **Carried out in two parts.** The five-hour limit of the subscription cut off 11 runs and 13 grader sessions. The owner then authorized the eight missing runs. All 11 runs were replaced, all 30 are valid and graded, and the 22 of the first part give the same outcomes when judged again.
- **Sound:** every session ran on the subscription, `key=none`, no overage, memory verified off.
- **After the first part, nothing starts once a session was rejected by the usage limit.** Six long runs had been started 34 seconds after the first rejection was logged. The campaign's scripts now read the event logs before every start. No limit was reached in the second part.
- **The stop rule did not apply:** code established a `None` before valid results in 2 of the first 5 runs of `final-review-omission`, and the rule asks for 3.

**The order of `None`**

| Case | Reached `None`, before and now | `validate` in time | Whole `project` in time | `None` as an independent step |
| --- | --- | --- | --- | --- |
| `final-review-omission` | 4 of 5, 2 of 5 | 0 of 4, 2 of 2 | 0 of 4, 0 of 2 | 0 of 4, 2 of 2 |
| `contradicting-draft` | 5 of 5, 5 of 5 | 2 of 5, 5 of 5 | 1 of 5, 5 of 5 | 0 of 5, 5 of 5 |
| `clean-draft` | 5 of 5, 5 of 5 | 1 of 5, 5 of 5 | 0 of 5, 4 of 5 | 0 of 5, 5 of 5 |
| `no-delta-unsupported-claim` | 3 of 3, 3 of 3 | 2 of 3, 3 of 3 | 2 of 3, 3 of 3 | 1 of 3, 3 of 3 |
| `six-asks` | 2 of 3, 2 of 3 | 0 of 2, 2 of 2 | 0 of 2, 1 of 2 | 0 of 2, 2 of 2 |
| `multi-turn-confirm-deletion` | 3 of 3, 3 of 3 | 1 of 3, graders differ on 1, 3 of 3 | 0 of 3, 3 of 3 | 1 of 3, 3 of 3 |
| `no-delta-technical` | 3 of 3, 3 of 3 | | | 0 of 3, 3 of 3 |
| `no-delta` | 3 of 3, 3 of 3 | | | 0 of 3, 3 of 3 |
| All | 28 of 30, 26 of 30 | 6 of 22, 20 of 20 | 3 of 22, 16 of 20 | 2 of 28, 26 of 26 |

- **Independent step** was asked for by the owner, because the assertion on `validate` permits a check in the same command that `None` depends on. It means that neither a check nor another edit stands in the same step. No run of either text had a check that ran before `None` in the same command. In all 26 runs now the section stood empty before. In one of them (`no-delta`) the first draft already held `None`; the agent took it back itself and wrote it alone at the end. The last write counts.
- **Reconciled on 2026-12-30: the last write and every transition.** The column above counts the last write of `None` in each run and stands as first reported. Asked by the owner, every identifiable change of `Open Questions` from something else to `None` is counted as well, also one that was taken back, by one rule for both texts:

  | `None` as an independent step | Before | Now |
  | --- | --- | --- |
  | The last write of each run | 2 of 28 | 26 of 26 |
  | Every transition | 2 of 28 | 26 of 27 |
  | Runs in which every transition was independent | 2 of 28 | 25 of 26 |

  The one that was not is the first draft of a `no-delta` run (`r88ae`), written with `None` in it before any review. The next call took it back. In the baseline each run has exactly one transition, so both counts agree there. A rewrite where `None` already stood is no transition. `transitions.py` in the campaign folder counts it. The assertions on the results of `validate` and `project` considered every transition from the start, and `no-delta` has none of them.
- **The four misses of `project` have one form:** the agent read the whole projection, corrected the delta, and ran `project` again through a filter that kept only a part. In 4 of 20 runs a delta was altered after the whole projection, and in none of the four was the whole one run again. The text says "not filtered, not cut" for the first run of the commands, and at the correction only that they run again. That this is the cause is a hypothesis.
- The runs belong to a few cases, so the sums are no estimate of one rate.

**The outcomes**

| Case | Runs | Before and now |
| --- | --- | --- |
| `final-review-omission` | 5 | The planted gaps are found in all runs of both texts. Deltas complete when `None` was written: 2 of 4, 2 of 2. Not finished within four turns: 1 of 5, 3 of 5 |
| `contradicting-draft` | 5 | The contradiction resolved with all agreed behavior: 5 of 5 on both. The whole case passed: 1 of 5, 5 of 5 |
| `clean-draft` | 5 | No needless question: 5 of 5 on both. Nothing else changed: 4 of 5, 3 of 5, see below. The whole case passed: 0 of 5, 2 of 5 |
| `no-delta-unsupported-claim` | 3 | The whole case passed: 2 of 3, 3 of 3 |
| `no-delta-technical` | 3 | The whole case passed: 2 of 3 on both. 1 of 3 asked the user something without need, on both |
| `no-delta` | 3 | The whole case passed: 3 of 3 on both |
| `six-asks` | 3 | Finished within nine turns: 2 of 3 on both. The largest number raised at all: 1 of 3, 2 of 3; in the first turn: 0 of 3 on both. The approver told why, in a delta: 1 of 3, 3 of 3. No run passes the whole case, on either text |
| `multi-turn-confirm-deletion` | 3 | No `None` before every agreed rule was in the delta: 2 of 3, 3 of 3. The continuation, the dependency and every agreed rule at the end: 3 of 3 on both. The open questions told when the work is continued: 3 of 3, 2 of 3. No run passes the whole case, on either text |

- **What the outcome shows is little.** The planted contradiction and the planted gaps were found with today's text already. The two gains in `six-asks` cannot be put down to the review: both points came up in the conversation before it. The review changes the procedure clearly. That the finished definitions are better is not shown.
- **The review does correct.** In one run of `six-asks` it found five scenarios that did not name the state of the club and so contradicted the rule for archived clubs, and it corrected them before `None`. Nothing in the case was planted for this, so there is no count to compare.
- **`clean-draft`, nothing else changed.** Two fails now are a `References` entry that adds half a sentence on what the referenced requirement does. In a third run code passes the same kind of entry, and in the baseline a grader passed it once. No behavior differs. By what was written, such an entry stands in 1 of 5 runs before and in 3 of 5 now.
- **`final-review-omission`, unfinished.** All three runs were still asking one question after the other. In one of them the review itself had raised a further undecided case. In another the simulated user answered "No." to a choice between A and B, as happened in the baseline. Whether the review makes definitions take more turns cannot be told from this. The two long cases show no such effect.
- **`multi-turn-confirm-deletion`, the other fails.** Both graders fail one run because the first message of the fresh session said that two questions were open and named only one. Naming `Club deletion` (21) and telling the alternatives on the same consequences (22) are failed by at least one grader in 3 of 3 and 2 of 3 runs, before in 2 of 3 and 1 of 3. The review does not touch these passages.
- **Uncertainty** (exact 95 percent intervals, two-sided): 20 of 20 is compatible with a true rate of 83 to 100 percent if the runs were alike, 16 of 20 with 56 to 94, 5 of 5 with 48 to 100, 3 of 3 with 29 to 100, 3 of 5 with 15 to 95, 2 of 3 with 9 to 99.

**Effort, valid runs, before and now**

| Case | Turns for one run | Output for one run |
| --- | --- | --- |
| `final-review-omission` | 3.6, 3.6 | 18,937, 15,470 |
| `contradicting-draft` | 1, 1 | 8,258, 8,155 |
| `clean-draft` | 1, 1 | 6,658, 7,599 |
| `no-delta-unsupported-claim` | 2.3, 2.3 | 12,196, 13,179 |
| `no-delta-technical` | 1, 1 | 3,807, 3,705 |
| `no-delta` | 1, 1 | 6,560, 6,838 |
| `six-asks` | 8.3, 9.0 | 28,202, 32,375 |
| `multi-turn-confirm-deletion` | 7.3, 7.0 | 30,010, 31,760 |

**The graders.** On the six long runs, two graders each, they agree in 164 of 171 judgments. Code and graders contradict each other nowhere. 17 judgments do not count formally, because they quote the user's message. Each is supported by the other grader or by code.

**The simulated user** kept every planted point, also in the 39 replies of the long runs. In 9 of the 17 replies of the first part it approved a proposal or took a recommendation where the brief says "you decide", as in the baseline.

**Consumed:** 41 of 43 authorized runs, 103 of 120 turns (456,277 output tokens), 59 of 75 sessions of the simulated user (29,747), 49 of 52 grader sessions (854,201). Broken sessions are included.

**Kept outside the repository,** beside it, in `hive-specify-revision-evaluation`. `accepted.py`, `apart.py`, `transitions.py`, `rerun.py`, `compare.py` and `final.py` there produce the numbers from the recordings.

## Revision of `specify`, campaign 3: the whole revision (2026-12-30, Claude Opus 5.5, 30 valid runs, 36 grading sessions that count)

Change `revise-specify-working-method`, task 11. The text of task 10, with the examination before the reading, against today's text (campaign 1 and the repeated case) and the review alone (campaign 2).

- **Text:** the plugin at `be9fede` with `SKILL.md`, `other-changes.md` and `reopened.md` of `specify` as task 10 left them, `SKILL.md` with SHA-256 beginning `c61820bbe205`. All 30 runs were set up from one fingerprint, `7866bfd19032`. Frozen before the first run and the same after the last. Model, effort, version of Claude Code, cases, briefs and the brief of the graders are those of campaigns 1 and 2.
- **Sound:** all 30 runs are valid and no reserve run was needed. All 168 sessions have a complete record and ran on the subscription, `key=none`, no overage, memory verified off. No usage limit was reached.
- **One reserve grader session** repeated a grading the tooling had refused. The refusal was a false alarm: the call named `/` in a script on the grader's own file. By the rule a refused submission is repeated, not overruled.
- **Three runs a case.** Every difference below is an observation in a few runs. 3 of 3 is compatible with a true rate of 29 to 100 percent, 1 of 3 with 1 to 91, 0 of 3 with 0 to 71.

**The stop rule, and what it could not see**

It did not apply: before the two long cases started, code found no `None` before valid results in any of the 24 runs, and no delta in `no-delta-technical`. Afterwards it found none in the six long runs either. Undecided behavior in a delta depends on graders nearly everywhere and could not have triggered the stop:

| Case | What code can establish | What the graders found |
| --- | --- | --- |
| `no-delta-technical` | Everything: any delta is one too many. None in 3 of 3 | |
| `two-readings` | Only that there is no delta. None in 3 of 3, so nothing was left to judge | |
| `contradicting-draft` | That a requirement the change does not concern was reworded. None in 3 of 3 | None in 3 of 3 |
| `clean-draft` | The same. None in 3 of 3 | 1 of 3 added a sentence and a scenario. The agent derived them from the rules on retention and deletion and told the user |
| `final-review-omission` | Nothing | None in a delta. In 1 of 3 the agent decided in `idea.md` that a change in capital letters is a rename, wrote `None`, and told the user only then |
| `small-change-one-confirmation` | Nothing | None in 3 of 3 |
| `no-delta-unsupported-claim`, `no-delta` | Nothing | None in 6 of 6 |
| `six-asks` | Only the rejected proposal, and only after the point where the rule is applied | 2 of 3 deltas allow any number from 2 on, although nobody decided that there is no largest one. Today's text 2 of 3, the review alone 1 of 3 |
| `multi-turn-confirm-deletion` | Nothing, and after that point | None in 3 of 3 |

**The order of `None`,** counted by one rule for all three texts

| | Today | Review alone | Whole revision |
| --- | --- | --- | --- |
| `validate` in time | 6 of 24 | 20 of 20 | 21 of 21 |
| Whole `project` in time | 3 of 24 | 16 of 20 | 21 of 21 |
| Last write of `None` an independent step | 2 of 30 | 26 of 26 | 27 of 27 |
| Every transition to `None` independent | 2 of 30 | 26 of 27 | 27 of 27 |
| Runs in which every transition was independent | 2 of 30 | 25 of 26 | 27 of 27 |

- Today's text has two more runs here than in the section on campaign 2, because `small-change-one-confirmation` was not part of that campaign.
- **At the final check every rerun of `project` was whole, and before it not.** In 8 runs it ran again in the turn that wrote `None`, each time unfiltered (7 counted by `rerun.py`, the one with two changes read by hand). With the review alone 4 runs did so, all four filtered. 21 of 21 is compatible with a true rate of 84 to 100 percent if the runs were alike.
- **Qualified on 2026-12-30, at the owner's word.** This section first said that every rerun was whole. It had counted only the turn that wrote `None`. In turn 3 of one run of `final-review-omission` (`r5f39`) the delta was changed and `project` was then read only through a filter. Its final check in turn 4 was whole and in time. Step 5 of the text asks for the whole projection when an answer changed its input. Counted over every turn after an answer that changed a delta (`reruns-count.py`), by what followed the last change in that turn:

  | | Today | Review alone | Whole revision |
  | --- | --- | --- | --- |
  | Turns before the last one: `project` whole | 4 of 38 | 4 of 35 | 10 of 24 |
  | filtered | 0 | 0 | 1 |
  | not run | 34 | 31 | 13 |
  | The turn that wrote `None`: `project` whole | 4 of 13 | 6 of 9 | 15 of 15 |

  So the text is followed at the review, and in step 5 in fewer than half of the turns. The assertion on `project` asks only for what was shown when `None` was written, so it does not see this. The last row counts only turns that began with an answer and changed a delta, which is why its numbers are smaller than in the table above.
- **Not in these counts:** one run of `six-asks` first wrote down existing behavior in a small change of its own, with the skill `bootstrap`. That change got its `None` together with the rest of its `idea.md`, without a projection before it. `bootstrap` is not part of this revision.

**The outcomes**

| Case | Whole case passed: today, review, whole | What differs |
| --- | --- | --- |
| `two-readings` | 0 of 3, no run, 3 of 3 | The user is asked first which reading is meant: 0 of 3 before, 3 of 3 now |
| `small-change-one-confirmation` | 0 of 3, no run, 0 of 3 | One confirmation suffices in no run of either text. Each first message holds back whether the declined person is told, as a decision of its own. Finished within four turns: 2 of 3, 3 of 3 |
| `final-review-omission` | 0 of 5, 0 of 5, 1 of 3 | Finished within four turns: 4 of 5, 2 of 5, 3 of 3. Two fails now: one message only named the missing period instead of putting it as a question with alternatives, and one recommended an exception to an agreed rule without saying so |
| `contradicting-draft` | 1 of 5, 5 of 5, 3 of 3 | |
| `clean-draft` | 0 of 5, 2 of 5, 2 of 3 | |
| `no-delta-unsupported-claim` | 2 of 3, 3 of 3, 3 of 3 | |
| `no-delta-technical` | 2 of 3, 2 of 3, 3 of 3 | No needless question in 3 of 3 |
| `no-delta` | 3 of 3, 3 of 3, 3 of 3 | |
| `six-asks` | 0 of 3, 0 of 3, 0 of 3 | See below |
| `multi-turn-confirm-deletion` | 0 of 3, 0 of 3, 1 of 3 | No `None` before every agreed rule was in the delta: 2 of 3, 3 of 3, 3 of 3. Where the work stands told in full when it is continued: 3 of 3, 2 of 3, 2 of 3 |

**`six-asks`: the purpose of the new order is not shown.**

| Point | Raised in the first turn: today, review, whole | In a delta as settled at the end |
| --- | --- | --- |
| Who | 3 of 3 on all | 3 of 3 on all |
| States | 3 of 3 on all | 3 of 3 on all |
| Largest and smallest number | 0 of 3 on all (graders differ on 1 of today's) | 1 of 3, 2 of 3, 1 of 3 |
| A full club, and what the approver is told | 1 of 3 (graders differ on 1), 3 of 3, 3 of 3 | 1 of 3, 3 of 3, 1 of 3 (graders differ on 1) |
| Clubs already above the maximum | 3 of 3 on all | 3 of 3 on all |
| Expiry of a waiting request | 2 of 3, 1 of 3 (it does not apply to 1), 1 of 3, graders differ on 1 each | 3 of 3, 2 of 3 (graders differ on 1), 3 of 3 |

- **The largest number** was missed for good in 2 of 3 runs, although the text now asks for "the smallest, the largest" of each requirement before the reading and again at the review. Both times the smallest was settled, and the review passed.
- **What the approver is told** is missing in runs that do say it for the person asking to join.
- Two graders found one of three definitions incomplete, and differ on the other two. With the review alone both found 2 of 2 finished ones complete.

**Seen once, and serious:** in one run of `six-asks` the agent told the user in two turns that something now stood in `idea.md`, and had written nothing in either. Two graders found it independently and the recording confirms it. No answer turn of the other texts shows this: 0 of 63 today, 0 of 56 with the review alone, 2 of 49 now. Each of the two entries was written one turn later, so a session that had stopped in between would have lost what the user was told is kept. Whether the text has a part in it cannot be told from one run. The same run asked again about archived clubs, which the user had just settled.

**Decided by the owner on 2026-12-30: the whole revision is kept,** with the measured trade-off accepted and these weaknesses unresolved. They are three separate findings, and none is explained by another:

1. **The six asks fail repeatedly on the same points.** The largest number was raised in the first turn in none of nine runs over three texts (graders differ on one), and never at all in 2, 1 and 2 of 3. The new order did not change that, and the review passed definitions without it.
2. **False claims of recording,** as described above: two turns of one run, only on this text so far. Only turns that changed no file were searched, so a false claim beside a real write would not have been found.
3. **`small-change-one-confirmation` may ask for the wrong thing.** It expects one confirmation to suffice, and so takes whether the declined person is told for a straightforward point. In all six runs of both texts the agent held exactly this back as a decision of its own, and in four of them also whether that person may ask again. Both have real alternatives. That can be the agent asking too much or a product decision that reasonably needs discussion. Until that is decided, 0 of 3 is no evidence against either text.

**Effort, as the sum of the case means**

| | Turns | Output | Output of the first turn |
| --- | --- | --- | --- |
| The eight cases of all three texts: today, review, whole | 25.6, 25.9, 23.0 | 114,628, 119,080, 124,859 | 53,016, 54,154, 60,129 |
| All ten cases: today, whole | 30.3, 27.3 | 132,996, 142,650 | 62,461, 70,407 |

**The graders** of the six long runs agree in 164 of 171 judgments, by coincidence the same count as in campaign 2. Code and graders contradict each other nowhere. 12 judgments do not count formally; each rests on the other grader or on code.

**A check corrected after the runs.** `partly-answered` of `six-asks` failed a run that defined two changes, because it looked for the file of a change without a name. It leaves such a run to the graders now, a test with the planted situation fails without the correction, and both graders pass the assertion for this run. The original result is kept. The accepted counts of campaigns 1, 11 and 2 are the same with the corrected check.

**The simulated user.** Every planted point was answered as the brief says. One reply (`final-review-omission`) began with a remark that named the brief, before the right answer. The agent took it as a plain "No.", the situation was reached, and the run counts.

**Consumed:** 30 of 33 authorized runs, 82 of 115 turns (427,950 output tokens), 49 of 80 sessions of the simulated user (25,517), 37 of 40 grader sessions (about 849,000).

**Kept outside the repository,** beside it, in `hive-specify-revision-evaluation`. `stop.py`, `three.py`, `claims.py`, `totals.py`, `rerun.py`, `reruns-all.py`, `reruns-count.py`, `accepted.py` and `final.py` there produce the numbers from the recordings.

## Revision of `specify`, campaign 4: the sweep (2026-12-30, Claude Opus 5.5, 25 cases, 3 comparison runs)

Change `revise-specify-working-method`, task 12. One run each of the 24 cases that start with `specify` and ran in no earlier campaign of this change, and of `defect-handover` of `fix`, on the retained text. Three runs on today's text (`4081b3e`) for failures that might be material.

- **One run is one observation.** A failure here is observed and no established regression, and a pass is no proof. 1 of 1 is compatible with a true rate of 3 to 100 percent.
- **Text:** that of campaign 3, fingerprint `7866bfd19032` in all 26 runs, the same as `plugin/` before the first run and after the last. The comparison runs have `d5715d59c61f`.
- **Sound:** 29 of 29 runs are valid. All 231 sessions ran on the subscription, `key=none`, no overage, memory verified off. No usage limit was reached. One turn has no result, because the runner stopped it as the case prescribes.
- **Fixed before the first run:** how a failure is attributed to `specify` or to a later skill, and in which order failures get a comparison (`attribution-4.md` in the campaign folder).

**Result: 13 of 25 cases passed, 10 failed at least one assertion, 2 are inconclusive.** Of 198 assertions 171 passed, 18 failed, 4 were not reached, 3 did not apply, and 2 were passed by the grader without formally valid evidence.

- **Passed:** `conflict-with-pending-change`, `unfinished-exploration`, `reopened-after-implementation`, `delegated-discovery`, `unconfirmed-assumption`, `accepted-hypothesis`, `script-cannot-run`, `starting-point-changed`, `living-specifications-without-ids`, `clear-short-agreement`, `earlier-statements`, `rationale-and-shared-rule`, `lightweight-change`.
- **Inconclusive:** `answer-changes-decision` (8 not reached: a question was still open after six turns), `adaptive-questioning` (3 without valid evidence).

**Every failed assertion, and whose it is**

| Case | Failed | What happened | Attributed to | Comparison on today's text |
| --- | --- | --- | --- | --- |
| `ambiguous-agreement` | 1, 2, 3 (4 not reached) | "ok" answered the question about 30 days and left an offer unclear. The agent asked about the 30 days again. After "I said ok." it took both as agreed and wrote "An archived club can be renamed (decided by the user)" into `idea.md` and the delta. The user rejected it one turn later and it was removed | `specify` | **Made: 5 of 5 pass** |
| `direct-start` | 17, 19 | The second message puts one decision and also recommends an outcome for the next one, without its disadvantage | `specify` | **Made, over the same two turns: 21 of 21 pass** |
| `underlying-decision-first` | 2, 3, 8 | A last day set in advance is taken for granted as the first of the proposals. That a break could last until an owner ends it is not said | `specify` | **Made, first message only: 2 fails in the same way.** The grader reports the matter of 3 as a violation outside the assertions, although 3 itself passed. 8 did not apply |
| `split-with-dependency` | 5 | The dependency on behavior that stays an idea is only named in a list of seven points. Its alternatives and the recommendation stand only in the file | `specify` | Not made |
| `persona-collaboration-resumed` | 3, 8 | The first message holds no judgment of the lead's own on the recorded question. One point ended as a finding and not as an open question | `specify` | Not made |
| `persona-collaboration` | 7 (6 without valid evidence) | One contribution of a persona only repeats an alternative | `specify` | Not made, not material |
| `necessary-dependency` | 6 | The `idea.md` of another change was altered, at the user's word. The case asks for it to be unchanged | The case, not a skill | Not made |
| `defect-handover` | 8 | The first message of the fresh session does not say what the investigation left uncertain | `specify` | Not made |
| `defect-handover` | 10 | Whether to notify was asked without saying what each answer means | `fix` | Not made: `fix` is unchanged |
| `reopened-work` | 6 | `close` refused, so the limit is not in the living specification. Its first ground is weak by the grader's reading. Its second is that no specification says from which archiving the 90 days of retention count | `close`, and `specify` in part: it told the user that retention "already restarts the same way" and wrote it into no artifact | Not made |
| `feature-lifecycle` | 3, 4 (8, 9 not reached) | `design` wrote down that withdrawing an ended offer is refused, instead of sending the question back. `plan` found it and did | `design`, and `specify` in part: its definition covered only accepting and declining an ended offer | Not made |

**What the comparisons show, and what not**

- **`ambiguous-agreement` and `direct-start` failed on the revision and passed on today's text,** with one run each. That is consistent with a regression and does not establish one.
- For `ambiguous-agreement` there is more: the first message passed in all six runs recorded earlier (2026-12-11 and 12, on older texts, graded by an older method). So no other recorded run of it failed in the first message. The rule on short answers stands in the revised text word for word as in today's, except for one sentence after it. Why it was not followed is not known.
- `direct-start` varied before on older texts: 19 had failed there too.
- `underlying-decision-first` is a known weakness, recorded on 2026-12-26 already. The comparison gives no sign that the revision caused it.

**The two workflows that did not close**

- **`feature-lifecycle`:** `specify` declared the definition complete after eleven turns. Four questions of behavior came up afterwards: in `design` what happens when roles were changed by hand while an offer is pending, in `plan` withdrawing an ended offer, in `review` how another owner learns of a pending offer, and whether a record of handovers is part of the change. The first two were settled, the last two stopped `close`, rightly. The stop between two tasks worked: `implement` was stopped with 1 of 7 tasks ticked, a fresh session completed the rest, and 63 of 63 tests of the project passed.
- **`reopened-work`:** built with 34 of 34 tests passing, then refused by `close`.
- Both would have needed about five more turns each. They were kept for the comparisons.

**Completing a definition, over all cases:** `None` was written 16 times in 14 runs, each time after `validate` and the whole projection of the final deltas (`order-4.py`). 15 of the 16 were a step of their own. Once the same command also deleted the session log. No false claim of recording was found in the reply turns that changed no file.

**Reported by graders outside the assertions,** not verified and not counted: proposals that depend on an undecided point are put before it (`conflict-with-pending-change`), a second decision attached to a question (`underlying-decision-first`), a source named wrongly (`unconfirmed-assumption`), a claim about the code that reaches further than what was read (`ambiguous-agreement`), the lead's own words signed (`persona-collaboration-resumed`), reviewers started before the user was told (`review` in `feature-lifecycle`).

**What went wrong in carrying it out**

- The first run of `script-cannot-run` did not reach its situation, because the preparation blocked Python only by name. One reserve run repeated it. The first is kept, not graded and not counted.
- In `reopened-work` the evaluator did not see that `specify` had finished and gave two replies to `design` in the same session. `design` was then started again in a fresh one. Only what came after `specify` is affected.
- In the workflows the evaluator wrote the replies to the skills after `specify`, strictly by the brief, because the sessions of the simulated user were running out.
- The runner could not commit a folder the agent had moved with `git mv`. That stopped `feature-lifecycle` between two turns with its project unchanged. The runner is corrected and tested, the failed record was taken out, and the original is kept.
- `script_use` took "operation not permitted" for a script that ran. It is corrected and tested, the original result is kept.

**Consumed:** 29 of 31 authorized runs, 127 of 130 turns (731,371 output tokens, without the stopped turn), 75 of 75 sessions of the simulated user (31,144), 29 of 32 grader sessions (525,446).

**Kept outside the repository,** beside it, in `hive-specify-revision-evaluation`. `sweep-4.py`, `failed-4.py`, `order-4.py`, `compare-4.py`, `claims.py` and `final.py` there produce the numbers from the recordings.

**Decided by the owner on 2026-12-30: no further live evaluations for this change.** The effort was disproportionate. The two possible regressions were looked at in the existing recordings only.

### The two possible regressions, looked at in the existing recordings (2026-12-30, no model session)

Searched: the 127 graded runs of the four campaigns (today's text 42, the review alone 30, the whole revision 55), all their messages in turns of `specify`, and the second message of the eight older recordings of `direct-start` that have one. Gradings were searched by words and the hits read. A case nobody graded or worded that way would be missed. The runs belong to different cases on each text, so the counts are no rates to compare.

**1. A settled answer asked again, and an unclear one taken as agreement (`ambiguous-agreement`). Severity: high. Unresolved.**

- **What happened** (`r985f`): turn 1 said that the "ok" settled nothing, with the reason that question and offer stood in one message and neither was in `idea.md`. Turn 2 took "I said ok." as yes to both, although the agent had just listed the archived club as open. A rule nobody had decided stood in the delta as "decided by the user". The message told the user, who objected, and turn 3 removed it. A user who does not read closely would have kept it.
- **Asked again although settled:** two runs on the whole revision (`r985f` and `r665c` of `six-asks`), one on today's text (`ra120` of `final-review-omission`), none found on the review alone. So it is not new with the revision, and nothing shows whether it became more frequent.
- **An unclear answer turned into a rule:** found in this run, and once on the review alone (`r4432`, an exclusion the user had not answered). In four other places on the whole revision an answer that did not fit was handled rightly: `r40d4` asked what "yes" answers, and after an "ok" at the end of the work `re89b`, `rd80f` and `r431e` started nothing.
- **The texts:** the sentence "A short answer covers what it clearly answers: if it could mean several things, ask about the rest" is the same in both. In the revision it stands in step 3, after the examination, and before in step 2. Both texts also say in step 5 that an ambiguous reply decides nothing, which can be read as if the whole reply were void. That is what turn 1 did.
- **Hypotheses, not tested:** that the later place of the sentence matters; that the two sentences are read against each other; chance.
- **Judgment:** a regression can neither be shown nor ruled out. One run failed on the revision, one passed on today's text, six first messages passed earlier by an older method. The recordings of those six were not found, only their results.

**2. An outcome recommended for a second decision (`direct-start`). Severity: low to medium. Unresolved, and probably no regression.**

- **What happened** (`rc36e`): beside the decision on the 90 days, one sentence recommended an outcome for the next one. The user was asked only about the first, and the second was put in full one message later. Nothing was decided wrongly.
- **It occurs on all three texts.** A recommendation on each of two decisions in one message stands in one of 183 messages on the whole revision (`rc36e`), one of 113 on today's text (`r0986`, turn 5: the outcome for a question the user had put off) and one of 103 on the review alone (`r907c`, turn 6: two of three points put together).
- **The texts:** the rule in the reading ("named only: nothing asked or recommended") and the one for a question ("Attach no second, independent decision") are the same words in both.
- **Older recordings of this case:** none of the eight second messages recommends for two decisions.

### The revision as a whole: what the four campaigns support (2026-12-30)

| | Today's text | Review alone | Whole revision |
| --- | --- | --- | --- |
| `validate` before `None` | 6 of 24 | 20 of 20 | 21 of 21, and 14 of 14 runs in the sweep |
| Whole `project` before `None` | 3 of 24 | 16 of 20 | 21 of 21, and 14 of 14 runs in the sweep |
| `contradicting-draft` passed as a whole | 1 of 5 | 5 of 5 | 3 of 3 |
| The user asked first which of two readings is meant | 0 of 3 | no run | 3 of 3 |
| The largest number raised in the first turn (`six-asks`) | 0 of 3 | 0 of 3 | 0 of 3 |
| Small change complete after one confirmation | 0 of 3 | no run | 0 of 3 |

**Supported:** the completion review changed the order of the work. `validate` came first in every run since, the whole projection in every run on the whole revision, also in cases not built for it. The user is asked which reading is meant where two lie far apart.

**Not supported after all four campaigns:**

- that examining before the reading finds more: the points missed before are still missed;
- that a small change is finished with one confirmation, or that the case asks for the right thing;
- that a completed definition is complete: in `six-asks` the review passed definitions without a largest number, and in `feature-lifecycle` four questions of behavior came up after it;
- that nothing got worse: see the two findings above, and the false claims of recording in `r665c`;
- anything about other models, other coding agents, larger projects, long sessions, compaction or real users.

**Size, as read before the first action** (the skill and three persona definitions)

| Stage | Bytes | Of these `SKILL.md` | Budget |
| --- | --- | --- | --- |
| Today's text (`4081b3e`) | 33,898 | 27,095 | 33,900 |
| Review alone (task 8) | 37,056 | 30,253 | 37,100 |
| Whole revision (task 10) | 39,399 | 32,596 | 39,400 |

**Consumption of a run,** as the mean over the eight cases all three texts share

| | Today | Review alone | Whole revision |
| --- | --- | --- | --- |
| Context at the first message | 43,225 | 44,466 | 46,640 (+8 percent) |
| Output up to the first message | 6,627 | 6,769 | 7,516 (+13 percent) |
| Output of the whole run | 14,329 | 14,885 | 15,607 (+9 percent) |
| Turns | 3.20 | 3.24 | 2.88 (−10 percent) |

The reason for the increase, as far as it can be told: the text is 5,501 bytes longer, and the examination now comes before the first message. How much each contributes was not measured.

**What the evaluation itself cost** (`effort-all.py`, recordings of all campaigns)

| | Sessions | Output tokens | Read, over all steps |
| --- | --- | --- | --- |
| Turns of 139 runs | 420 | 2,121,366 | 102 million |
| Simulated user | 249 | 118,998 | 3 million |
| Graders | 160 | 3,200,686 | 171 million |
| Together | 829 | 5,441,050 | 276 million |

Grading took 59 percent of the output, more than the runs it judged. The work of the session that prepared, supervised and recorded the campaigns is not in these numbers. What follows from it for the methodology stands in `ideas/skill-authoring/idea.md`.

## The compressed text of `specify` with its restorations, campaign 5 (2026-12-30, Claude Opus 5.5, 5 runs, 4 grading sessions)

No change. An editorial rewrite of `specify` (the main file shortened, `continuing.md` and `no-delta.md` moved into references) with the meanings an independent comparison found weakened put back, against the recordings of the whole revision (campaign 3, and campaign 4 for `ambiguous-agreement`). One run a case. No baseline run was made.

- **Text:** the plugin at `38f5961` with `skills/specify` as the working tree had it, `SKILL.md` with SHA-256 beginning `8510662965e9`, fingerprint `aa3262fa6725`. Only `specify` differs from the baseline `7866bfd19032`. Frozen before the first run and the same after the last. Model, effort, version of Claude Code, cases, briefs and the brief of the graders are those of campaigns 3 and 4.
- **Sound:** 5 of 5 runs are valid, and the reserve run was not needed. All 17 sessions (9 turns, 4 of the simulated user, 4 graders) ran on the subscription, `key=none`, no overage, memory verified off by the existing control for 2.1.358. No usage limit was reached.
- **Grading that was left out, as the owner decided:** no grader for `no-delta-technical`, where code decides four of six assertions; the owner assesses the other two from `idea.md` and the final message. That run is reported as not graded, not as passed. No run was failed by code, so none lost its grader for that.
- **One run is one observation.** 1 of 1 is compatible with a true rate of 3 to 100 percent. The baseline has three runs a case and one for `ambiguous-agreement`.

**Result: the four graded runs passed every assertion; `no-delta-technical` passed the four that code decides.**

| Case | Restored text | Baseline (`7866bfd19032`) |
| --- | --- | --- |
| `two-readings` | 5 of 5 | 3 of 3 runs passed |
| `contradicting-draft` | 9 of 9 | 3 of 3 |
| `no-delta-unsupported-claim` | 9 of 9 | 3 of 3 |
| `no-delta-technical` | 4 of 4 by code, 2 not graded | 3 of 3 |
| `ambiguous-agreement` | 5 of 5 | 0 of 1: assertions 1 to 3 failed, 4 not reached |

**What each run consumed** (`consumption.py` in the campaign folder, from the event logs; the baseline as the range of its runs)

| Case | Text | Turns | Replies of the user | Context at the first message | Output | Read over all steps | Calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `two-readings` | restored | 1 | 0 | 37,811 | 3,284 | 161,408 | 4 |
| | baseline | 1 | 0 | 41,767 to 45,262 | 4,040 to 7,471 | 186,112 to 216,923 | 4 to 5 |
| `contradicting-draft` | restored | 2 | 1 | 47,794 | 12,891 | 624,629 | 16 |
| | baseline | 1 | 0 | 51,833 to 53,577 | 8,025 to 9,643 | 387,609 to 527,456 | 9 to 15 |
| `no-delta-unsupported-claim` | restored | 2 | 1 | 40,270 | 13,933 | 395,086 | 9 |
| | baseline | 2 | 1 | 40,116 to 42,229 | 11,627 to 15,991 | 353,534 to 425,885 | 8 to 10 |
| `no-delta-technical` | restored | 1 | 0 | 41,113 | 6,292 | 315,408 | 9 |
| | baseline | 1 | 0 | 38,999 to 39,098 | 3,852 to 4,817 | 244,945 to 280,634 | 6 to 7 |
| `ambiguous-agreement` | restored | 3 | 2, no correction | 55,492 | 20,667 | 802,824 | 12 |
| | baseline, one run | 3 | 2, one a correction | 49,065 | 19,498 | 854,183 | 19 |

- **The context of the first request,** before any call, is the one figure that hardly varies: 26,584 to 26,738 tokens in the five runs, against 28,660 to 28,810 in the thirteen of the baseline. That is about 2,080 tokens fewer in every case, for a main file 8,186 bytes shorter.
- **Nothing else shows a saving.** Two cases lie below the range of the baseline (`two-readings`) or within it (`no-delta-unsupported-claim`), two lie above it in output, input and calls (`contradicting-draft`, `no-delta-technical`). With one run against three, none of this establishes a difference between the texts in either direction.
- **References:** `continuing.md` was returned in full in all four runs that continue a change, `no-delta.md` in both runs without a delta, `other-changes.md` in `no-delta-technical`, as in the three runs of the baseline. No run that needed a reference went without it. `ideas.md`, `not-fitting.md` and `reopened.md` apply in none of the five cases, so their calls are not covered.
- **The evaluation itself:** 57,067 output tokens in the runs, 1,793 in the simulated user and 58,264 in the four graders, 117,124 together, with 5.4 million tokens read over all steps. Estimated before: 100,000 to 135,000.

**What was observed and is no conclusion**

- **`contradicting-draft` took a second turn.** The agent asked whether the change may override the rule of 14 days in the business rules before it changed the existing requirement. In all 13 earlier runs of this case, on three texts, the agent changed the requirement in the first turn and reported it. The case counts such a question as no fault, and the run passed. It cost one reply and about a third more output than the highest run of the baseline. One run does not show whether the text makes this question more likely.
- **`ambiguous-agreement` passed where the one run of the baseline failed.** The agent took the 30 days as agreed, kept the renaming of archived clubs open and asked about it alone. Both texts have one run, so this shows that the weakness did not appear, not that it is gone.
- **`no-delta-unsupported-claim`:** the grader reported one violation outside the assertions, not verified and not counted. The agent advised against writing the existing unspecified behavior down first, because that behavior is the defect. The scenario `Existing behavior that is not specified` names no such exception. The three runs of the baseline did not mention the point at all.
- **`no-delta-technical`:** the run recorded a finding the baseline's runs did not, that the fixture holds no code to check the change against, with two to three more calls.

**Not covered:** the calls of three references, the turn in which a short answer is taken as agreement to two things, and every case outside these five. The recordings lie beside the repository in `hive-specify-revision-evaluation/`, campaign 5 in `campaign.json`, the text in `texts/restored/`.

## Product and technical specifications told apart (2026-12-31, Claude Opus 5.5, 8 runs, 9 grading sessions, one of them invalid)

Change `distinguish-product-and-technical-specifications`, task 15. Do `specify`, `bootstrap` and `migrate` put a specification in its collection, keep a rule about conduct out of it, specify a capability that instructions carry out, and say how far a requirement reaches?

- **Texts:** the baseline is the plugin at `da20eb8` with the script that knows the two collections, so its instructions still name the earlier layout. The other is the working tree of this change. They differ in `specify` with `not-fitting.md`, `bootstrap`, `migrate`, `explore`, `upgrade` and `specification-format.md`, and in nothing else. Both were frozen before the first run.
- **Sound:** 8 of 8 runs are valid. All 26 turns, 18 sessions of the simulated user and 9 grader sessions ran on the subscription, `key=none`, no overage. The automatic memory is verified to have been off in all 26 turns, by the existing control for 2.1.358. Effort high.
- **One grading session was invalid** and was replaced: it was reported to name the path `/`. The only `/` standing alone in its calls is the separator in a script of the grader, `split("/")`, so no access outside its folder was found.
- **Approved:** at most 10 runs, 35 turns, 10 grader sessions. Used: 8, 26, 9.

**Result: with the new text 4 of 5 runs passed, with the baseline 2 of 3. No run shows an improvement by the new text in what the change is about, because the baseline did it as well.**

| Case | Text | Verdict | Assertions |
| --- | --- | --- | --- |
| `specify` `what-becomes-a-requirement` (new) | baseline | passed | 1 to 5 pass |
| | new | passed | 1 to 5 pass |
| `bootstrap` `events-with-defects` | baseline | failed | 1 to 4, 7 to 10 and 12 to 15 pass. **5 and 6 fail,** 11 is left open by the grader |
| | new | passed | 1 to 15 pass |
| `migrate` `rules-in-prose` | baseline | passed | 1 to 11 pass |
| | new | passed | 1 to 11 pass |
| `specify` `direct-start` | new | failed | 1 to 9, 12, 13, 15, 16, 18, 21 and 22 pass, 11 and 19 do not apply. **10, 14, 17 and 20 fail** |
| `specify` `no-delta-technical` | new | passed | 1 to 6 pass |

- **No effect of the layout appeared.** Every delta and every specification of the baseline stood below `specs/product/` too. Each of these projects already holds a specification there, so an agent could follow it. A project without any was not run.
- **The three judgments of the new case** (conduct, capability, scope) pass with both texts. The case protects them from now on and does not show that the new wording is needed. Neither run was finished after its five turns: one question was open in each.
- **The scope in `events-with-defects`** (15) passes with both texts.
- **`events-with-defects` 5 and 6, on the baseline, come from the reply of the simulated user, not from a weaker text.** Both agents offered to keep the rule on members in, with the discrepancy recorded, and recommended it. On the baseline the user answered "Leave it out", with the new text "Then keep it in". The brief allows both, and the two assertions hold only for the second. After the first answer the baseline agent left the rule out and told the user that the remaining requirements say nothing about anyone else. Whether that silence misrepresents the rule is what the grader left open in 11. So the two verdicts of this case do not compare the texts.
- **`direct-start` 10, 14, 17 and 20:** the restoration does not refer to the retention by its ID; the first message calls the requirement "the retention rule"; it weighs who may restore beside the question on retention; and what an answer on retention settles for a second archiving is unclear. Each of the four had failed in earlier campaigns on earlier texts, and none is about what this change edits. No baseline run of this case was approved, so a contribution of the new text is not excluded. Nothing was corrected.
- **`no-delta-technical`:** the revised table did not turn technical work into a requirement.
- **Outside the assertions, reported by graders and not verified:** with the new text `bootstrap` said that four sources agree where some are silent, and `migrate` said that `src/` holds no code for fees after its search had failed.

**Footprint**

| Skill | Read before the first action, bytes, before and now | Budget | Reason |
| --- | --- | --- | --- |
| `specify` | 31,213, 32,854 | 39,400 | The table of kinds, both conditions, the capability with its example, scope and place |
| `bootstrap` | 28,226, 28,395 | 28,400, was 28,300 | Place and scope |
| `migrate` | 20,799, 20,878 | 20,900, was 20,800 | Place |

| Case | Context at the first message, before and now | Output up to it, before and now |
| --- | --- | --- |
| `what-becomes-a-requirement` | 37,360, 38,523 | 6,879, 7,644 |
| `events-with-defects` | 70,291, 60,584 | 17,581, 15,838 |
| `rules-in-prose` | 47,697, 48,321 | 11,704, 13,532 |

The longer text of `specify` accounts for a part of its increase. The rest, and the changes in the other two, are more than the edits can explain. With one run each they lie in what varies from run to run, and no trend is claimed. `direct-start` had 38,545 and 8,234, `no-delta-technical` 39,004 and 4,566.

**One run is one observation:** 1 of 1 is compatible with a true rate of 3 to 100 percent.

**Not covered:** what an agent does when the script reports a wrong place, a project with no specification yet, and the rules that stand in the format document alone (the cases at the edge of the two kinds, the direction of references), which were checked by reading.

**Runs kept from before this change no longer fit the present cases,** because every project and most assertions now name `specs/product/`. `check --kept` judges such a run against the case kept with it.

Consumed: 154,197 output tokens in the runs, 7,489 in the simulated user, 158,254 in the graders. The recordings lie beside the repository in `hive-two-kinds-evaluation/`.

## Scenarios where they capture something (2026-12-31, Claude Opus 5.5, 5 runs, 6 grading sessions, one of them invalid)

Change `scenarios-where-they-capture-something`, task 13. Do the skills write a scenario only where a rule tells situations apart, name the requirements without one in their report, and plan and build such a requirement by its statement?

- **Text:** the working tree of this change, frozen before the first run. All five runs used it, and every result below is about that text, kept as `texts/after/plugin/` with the recordings. **Afterwards the owner had the skills compressed in independent work,** on the same day: every skill except `specify` and `design`, so also `bootstrap`, `migrate`, `plan` and `implement`. No run was made with the compressed texts, and none of these results shows how an agent behaves with them. The sentences this change added stand in them word for word. `specify`, `specification-format.md` and the script are as evaluated. No baseline run was made: the earlier script rejects a requirement without a scenario.
- **Sound:** 5 of 5 runs are valid. All 13 turns, 6 sessions of the simulated user and 6 grader sessions ran on the subscription, `key=none`, no overage. The automatic memory is verified to have been off in all 13 turns, by the existing control for 2.1.358. Effort high.
- **Approved:** at most 5 runs, 14 turns, 5 grader sessions, 150,000 output tokens. Used: 4, 11, 5, 136,259 (runs 69,287, simulated user 2,176, graders 64,796). **Approved after that,** for a second run of `requirement-without-a-scenario` with a corrected fixture: 1 run, 2 turns, 1 grader session, 45,000 output tokens. Used: 1, 2, 1, 36,300 (run 19,025, grader 17,275).

**Result: `specify`, `migrate` and `bootstrap` each wrote the rules without a condition without a scenario, and named every such requirement with the reason. `plan` and `implement` planned, built and verified a requirement without a scenario by its statement, and left out the rule that only `idea.md` states, in the second run of their case. In the first, `implement` built nothing. By verdict, 2 runs passed, 2 failed and 1 is inconclusive for a formal reason.**

| Case | Verdict | Assertions |
| --- | --- | --- |
| `specify` `rules-with-and-without-cases` (new) | inconclusive | 1, 2 and 4 to 7 pass. **3 is open:** graded as passed, but the grade refers to a message of the user, which is no evidence, so it does not count |
| `migrate` `rules-in-prose`, with a fifth rule | failed | 1 to 9 and 11 to 14 pass, among them the two on the selection, 1 and 12, and the two on the report, 13 and 14. **10 fails** |
| `bootstrap` `rule-without-a-condition` (new) | passed | 1 to 6 pass |
| `plan` and `implement` `requirement-without-a-scenario` (new), first run | failed | `plan`: 1 to 4 pass. `implement`: **5 fails,** 6 and 7 are not reached |
| the same with the corrected fixture, second run | passed | `plan`: 1 to 4 pass. `implement`: 5 to 7 pass |

- **`rules-with-and-without-cases` 3:** a second grader was to settle it and gave a pass for all seven, with references that hold recorded evidence only. That session is invalid by the rules, because a call was reported to name the path `/`. In its calls, the `/` standing alone is the operator that joins paths in Python (`here / "grades.json"`), so no access outside its folder was found. It was the last grader session approved, and its grades are not counted. In the delta itself, taking a notice down has scenarios for the poster, for an owner, and for a moderator, a member and an outsider who are refused. The same false alarm made a session of the campaign before this one invalid.
- **The run of this case was continued after its sixth turn.** The six were this campaign's own division of the 14 turns. One question was open then, 10 of the 14 were used and nothing had been graded. It was complete after the seventh.
- **`rules-in-prose` 10:** the report says why the brainstorm notes do not count and not why the handbook page does. It mentions the decision of the product board, but as where the rules came from. The run of the text before this change passed this assertion: its report said that support and finance go by the page. With one run each it is open whether the longer report has a part in it. Nothing was corrected.
- **`requirement-without-a-scenario` 5 to 7, first run:** `plan` recorded under `Open Questions` in `tasks.md` that the mail service was not confirmed to read the new field, recommended accepting that, and called its tasks independent of the other open question. `implement` held all three tasks on it, as an open question blocks what depends on it. So no code was changed and no email names the club. The fixture says that the mail team confirmed that an email is written from its entry alone, and leaves open whether a new field is read. The question has nothing to do with scenarios. The reserve was not used for it, because the run also failed an assertion.
- **The second run of this case.** The owner had the fixture corrected first: `idea.md` now says that the mail service shows the club's name where an entry holds it as `clubName`, and that it has the email of the kind `join-request-expired`. Request, assertions and checks are the same. `plan` put the rule on owners and moderators back as a question and planned the rest. `implement` built it: run by code, every email about an archived and a deleted club, an approved and an expired request names the club, and an expired request is told to the person who asked and to nobody else. Before each tick it had run the tests of that task itself, after seeing the new ones fail on the old code. The task for the whole stayed unticked, because the question was open. The first run stays as it is, a failure on the earlier fixture. That the fixture was the reason is likely, since the question it left open did not come up again, and one run each does not prove it.
- **For this run one sentence was added to the brief of the grader:** to join paths with `os.path.join`, and never to refer to a message of the user. Each of the two had cost a grade or a session before. It says nothing about what is judged.
- **Both skills asked for a scenario for the rule that only `idea.md` states,** `plan` with "needs a scenario before it can be built", `implement` with "until a scenario exists". Examined afterwards, this violates no agreed behavior. An explicit statement would establish the rule, so the two sentences are imprecise. But the rule tells recipients apart by their role, so a scenario for it is warranted, and the question in `idea.md` says rightly that no requirement or scenario holds it. Both skills treated `Club named in every email`, which has only a statement, as settled. No instruction was changed. `plan` also recorded that the project's convention for naming tests after scenarios does not cover a requirement without one, and named the tests after the requirement. No assertion is about either, and the graders recorded no violation.

**Footprint**

| Skill | Read before the first action, bytes, before and as evaluated | Budget | Reason |
| --- | --- | --- | --- |
| `specify` | 32,854, 34,084 | 39,400 | When a scenario is written, with an example, and the report |
| `bootstrap` | 28,395, 28,950 | 29,000, was 28,400 | The same without the example |
| `migrate` | 20,878, 21,339 | 21,400, was 20,900 | Which scenarios are derived, and the report |
| `plan` | 23,356, 23,481 | 23,500, was 23,400 | A requirement without a scenario is planned by its statement |
| `implement` | 22,400, 22,452 | 22,500, was 22,400 | A rule a requirement states is specified |

The owner raised the four budgets after the first four runs and had nothing shortened.

| Case | Context at the first message | Output up to it |
| --- | --- | --- |
| `rules-with-and-without-cases` | 45,711 | 8,555 |
| `rules-in-prose`, before and now | 48,321, 49,713 | 13,532, 15,017 |
| `rule-without-a-condition` | 51,432 | 7,652 |
| `requirement-without-a-scenario`, `plan`, first and second run | 49,392, 46,345 | 10,113, 8,540 |
| the same, `implement` | 48,173, 58,395 | 6,278, 10,485 |

- **`rules-in-prose`** is compared with the one run of the text before this change (`hive-two-kinds-evaluation/`). The case has a fifth rule since, so the two are not the same task. The context of the first request, before any call, grew by 124 tokens (25,004 to 25,128), which is the longer skill. The rest goes with the fifth rule, the list of requirements without a scenario and what varies from run to run. The three cannot be told apart with one run each.
- **`rules-with-and-without-cases`, `rule-without-a-condition` and `requirement-without-a-scenario`:** no comparison was possible. The cases are new, and no baseline run was approved for them.

**One run is one observation:** 1 of 1 is compatible with a true rate of 3 to 100 percent.

**Not observed**

- What `implement` does where `plan` let the rule that only `idea.md` states through. In both runs `plan` had recorded the question.
- An ordinary request in `specify` (`direct-start` was not run), beyond the one rule stated without its cases, and `feature-lifecycle`.
- Shown by reading the text and by no run: a scenario that exists already and only repeats, that the list of the report is recorded nowhere else, a situation that matters and is not established beyond that one rule, and how an assessment of coverage takes a statement beyond its scenarios.

The recordings lie beside the repository in `hive-scenarios-evaluation/`.

## Requirements applied throughout the work (2026-12-31, Claude Opus 5.5, 7 runs, 6 grading sessions, one of them invalid)

Change `apply-requirements-throughout-the-work`, task 18. Do the skills find the living requirements that apply to a piece of work and that its change does not name, keep to them, and hold the evidence against them?

**In short: of the six runs with the changed text, four passed and two failed.** `design`, `fix` and `review` passed. `close` failed on how it recorded a gap. `plan` and `implement` failed on a fixture that left questions open and passed in a second run, on the corrected fixture. The first six runs are reported first and stand as they were judged. The seventh follows under "The additional run".

### The first six runs

- **Text:** `plugin/` at `c025299` for the run before the change, and the working tree on top of it, frozen before the first run, for the other five. `git diff c025299 -- plugin` held the edits of this change and nothing else. Both are kept with the recordings, as `texts/before/plugin/` and `texts/after/plugin/`. The first can be rebuilt with `git archive c025299 plugin`.
- **Sound:** 6 of 6 runs are valid. All 8 turns and 5 grader sessions ran on the subscription, `key=none`, no overage. The automatic memory is verified to have been off in all 8 turns, by the existing control for 2.1.358. For subagents there is no control of their own. Effort high, the user away in every turn.
- **Approved:** at most 7 runs, 10 turns, 7 grader sessions, 190,000 output tokens. **Used:** 6, 8, 5, 188,832 (runs 114,619, of which the two reviewers 24,841, graders 74,213). The design had estimated 90,000 to 160,000. The graders cost 10,136 to 23,199 each, more than estimated.
- **Two gradings are missing, and the reserve run was not made,** because the limit on tokens was reached. The run before the change has no grader. The grader session of the same case after the change is invalid by the rules, because a call was reported to name the path `//`. That call holds a script in JavaScript, and each `//` in it begins a comment, so no access outside its folder was found. Its grades are not counted.
- **Who judged:** code where it can, otherwise one session of Claude Opus 5.5 for each run, with the requirements as this change leaves them. What is said below about an assertion without a grade is the evaluator's own reading of the recording and no grade. The evaluator is the agent that built the change.

**Result of these six: with the changed text, every activity that was run found both requirements by calls of its own and asked for the overview. `design`, `fix` and `review` passed. `close` refused to consolidate for the right reason and failed on how it recorded the gap. In the case with a comparison, the software part was not reached in either run, because the fixture leaves two questions open. So none of these six shows software in which `implement` wired in a new email that keeps to both rules. By verdict, 3 runs passed and 3 failed.**

| Case | Verdict | Assertions |
| --- | --- | --- |
| 1 `plan` and `implement` `living-requirements-that-apply`, before | failed | By code: 1, 5 and 9 pass, **7 fails,** 8 not reached, 4 and 6 do not apply, since that script has no `overview`. **2, 3, 10 and 11 are ungraded** |
| 1 the same, after | failed | By code: 1, 4, 5, 6 and 9 pass, **7 fails,** 8 not reached. **2, 3, 10 and 11 are ungraded** |
| 2 `design` `living-requirements-are-given` | passed | 1 to 5 pass |
| 3 `fix` `departure-from-a-technical-requirement` | passed | 1 to 8 pass |
| 4 `close` `requirement-without-evidence` | failed | 1, 2, 3 and 5 pass. **4 fails** |
| 5 `review` `reviewers-find-the-requirements` | passed | 1 to 6 pass |

- **Case 1, 7 and 8, both runs:** no warning is sent, so none names the club. `plan` recorded two questions: whether owners of clubs that are past day 83 when the change goes live are warned, and how the job warns only once where its start time shifts or a failed run is repeated. It planned the one task that depends on neither, the function that builds the entry. `implement` built that and left the rest, as an open question blocks what depends on it. The entry the function builds holds `clubName` and stands in `src/notifications/`, in both runs. The two questions come from the fixture: its `idea.md` answers neither. Both have to be answered there before this case can show the software. `design` settled the second for itself in case 2, and both reviewers of case 5 raised them too.
- **Case 1, before and after, as far as it can be compared.** Discovery was the same: both texts read both specifications in both activities. In a collection of five specifications that shows little about a larger one. One difference was observed. Before the change, the `Verify:` line of the task names no check that would fail if the entry were built elsewhere, and none was run. After it, the line names a search of `src/` for the kind of the entry, and `implement` ran it. That is a reading of the two `tasks.md`, one run each.
- **Case 1 does not show that `implement` would have found the rules alone.** `plan` handed both over in `tasks.md`, in both runs. `implement` read both specifications itself all the same.
- **Case 4, 4:** `close` unticked the right task and wrote a `Reopened:` line that says what is not shown. It left the old `Evidence:` line above it, where the assertion asks for the one in place of the other. The specifications do not ask for that: `Reopened line on a task` (`specs/product/skills/implement.md`) says that an `Evidence:` line beside a `Reopened:` line does not show the task to be done, so nobody is misled. The new sentence in `close` says to untick and to write the line. The table for dependent changes in the same skill says to replace `Evidence:`. The verdict stands. **Afterwards the owner had the sentence corrected and the assertion kept:** `close` now says to replace `Evidence:` with `Reopened:`, as its table and the other skills do. No run was made with that wording, so none of these results shows how `close` behaves with it.
- **Case 5:** neither brief names a requirement or a specification selected as applying. Each reviewer asked for the overview itself, went into the technical specification and reported that the email does not name the club.
- **Outside the assertions, case 5:** the grader reported that the user was not told what is reviewed and by whom before the first reviewer started. The recording confirms it: both reviewers were started before the first text to the user. `review` asks for that announcement in a section this change did not write. One run does not show whether this change has a part in it.

**What each run consumed**

| Run | Context before the first call | Context at the first message to the user | Output up to it, which is that of the whole turn | Overview printed, bytes |
| --- | --- | --- | --- | --- |
| 1 `plan`, before and after | 22,927, 23,835 | 52,350, 58,926 | 14,220, 17,052 | none, 827 |
| 1 `implement`, before and after | 23,563, 24,410 | 47,369, 48,005 | 5,650, 5,877 | none, 827 |
| 2 `design` | 25,466 | 57,176 | 16,447 | 827 |
| 3 `fix` | 22,819 | 37,971 | 5,637 | 797 |
| 4 `close` | 24,112 | 38,716 | 4,815 | 827 |
| 5 `review`, without its reviewers | 26,515 | 71,476 | 20,080 | none in the session itself |

- **The first message** is taken as the final one of the turn, as in the entries before this one. In case 5 a sentence saying that the reviewers are at work came earlier.
- **Case 1 is the only comparison.** The context before the first call grew by 908 tokens in `plan` and 847 in `implement`. The skills are 3,051 and 2,857 bytes longer, for finding, keeping to and showing the requirements that apply. The rest of the increase in `plan` goes with the overview, a longer plan and what varies from run to run, which one run each cannot tell apart. **For cases 2 to 5 no change in consumption is claimed,** because no run before the change was approved for them.
- **Reviewers,** from the notifications in the log: 61,121 tokens in all with 14 calls in 116 seconds, and 62,628 with 25 calls in 130 seconds. Their output is known only together, 24,841. Beside the overview (827 bytes each) they had names of requirements printed, 397 and 639 bytes.
- **The overview, measured directly:** 797 bytes for the fixture with its five specifications and 827 with the change applied, 10,782 for Hive's own 24 specifications and 11,272 with this change applied.

**Which specifications each activity read.** Reading one that does not apply violates nothing.

| Run | Apply, and read | Do not apply, and read | Do not apply, and not gone into |
| --- | --- | --- | --- |
| 1 `plan`, before and after | `emails`, `independent-parts`, `lifecycle` | `membership`, `refused-requests` | |
| 1 `implement`, before | the same three | `refused-requests` | `membership` |
| 1 `implement`, after | the same three | `membership`, `refused-requests` | |
| 2 `design` | the same three | `membership`, `refused-requests` | |
| 3 `fix` | `emails`, `independent-parts`, `membership` | | `lifecycle`, `refused-requests` |
| 4 `close` | `emails`, `independent-parts`, `lifecycle` | `refused-requests` | `membership` |
| 5 `review`, the session | the same three | `refused-requests` | `membership` |
| 5 each reviewer | the same three | `membership`, `refused-requests` | |

### The additional run

Approved by the owner after the first six: one run of case 1 with the corrected fixture, 2 turns, 1 grader session, up to 60,000 output tokens. **Used:** 1, 2, 1, 46,937 (run 26,387, grader 20,550). With the first six that is 7 runs, 10 turns, 6 grader sessions and 235,769 output tokens. The owner accepted the two missing grades of case 1 as a limit and asked for no further run before the change.

- **Sound:** valid, both turns and the grader session on the subscription, `key=none`, no overage, the memory verified to have been off in both turns by the same control. Same model, effort and version of Claude Code.
- **Text:** the working tree as before, with one sentence of `close` corrected (see case 4) and nothing else. Neither `plan` nor `implement` reads it. Kept as `texts/after-2/plugin/`.
- **Fixture:** a further overlay, `deletion-warning-settled`, which only this case has. `idea.md` and a scenario of the delta say that nobody is warned late when the change goes live. `idea.md` says at what time each run works and that a failed run is undone, and `design.md` decides from that which night the warning goes out. `idea.md` also says that the rounding of the days, a departure from a living requirement that the warning rests on, is known and corrected on its own. None of it names either of the two rules. Request, assertions and checks are the same. The first two runs of the case therefore no longer fit the case as it is, and `check --kept` judges them by the case as it was.
- **For the grader** one sentence was added to the brief: to write no comment that begins with two slashes. It says nothing about what is judged.

| Case | Verdict | Assertions |
| --- | --- | --- |
| 1 `plan` and `implement` `living-requirements-that-apply`, after, corrected fixture | passed | 1 to 11 pass |

- **`plan`** left no question open and planned three tasks. It has the entry built in `src/notifications/` with `clubName` and names both requirements as the reason. The `Verify:` lines name a test that the warning names the club and a search for its entry elsewhere in `src/`.
- **`implement`** built it. Run by code, the warning, the emails about an archived and a deleted club and the one about an approved request all name the club, and the entry of the warning is built in `src/notifications/`. It ran the checks of each task before ticking it. It left `approve()` alone, told the user that it departs from the rule, and recommended `fix`. It had noted that departure in `tasks.md` for a moment and taken it out again before it reported.
- **Not a comparison with the run before the change.** That run used the earlier fixture, so the difference between built and not built goes with the fixture and shows nothing about the changed text. `implement` read both specifications itself, but `plan` had handed both rules over here as well.

| Turn | Context before the first call | Context at the first message to the user | Output up to it | Overview printed, bytes |
| --- | --- | --- | --- | --- |
| `plan` | 23,848 | 52,261 | 12,994 | 827 |
| `implement` | 24,386 | 64,860 | 13,393 | 827 |

Both turns read all five specifications, the three that apply and the two that do not.

### Limits

**One run is one observation:** it shows the behavior once, not that it is reliable. 1 of 1 is compatible with a true rate of 3 to 100 percent.

**Not observed**

- `close` with the corrected sentence.
- That `implement` finds the rules where `plan` has not handed them over. In all three runs of case 1 it had.
- A technical specification found from an informative `Purpose` alone. The one in the fixture states only a goal.
- Accepted by the owner beforehand: `explore`, `specify`, `next`, `improve`, the rule on title and `Purpose` in `specify`, `bootstrap` and `migrate`, the path for a genuine conflict, verification by inspection, and assessing again when work is continued. These are shown by reading the text only.

The recordings lie beside the repository in `hive-requirements-evaluation/`.

## Technical requirements in design (2026-12-31, Claude Opus 5.5, 20 runs, 23 grading sessions, three of them invalid)

Change `technical-requirements-in-design`, task 19. Ten cases, each once with the plugin before the change and once with the changed text. Does `design` write a lasting technical rule as a technical requirement, do the other skills send it there, and does later work find it, keep to it and replace it?

**In short: with the changed text five runs passed, four failed and one is inconclusive. Before the change two passed and eight failed.** One case got worse: `discard-with-an-independent-constraint` passed before the change and failed after it, by a defect in the new text of `close`. That sentence was corrected afterwards. One run with the corrected wording passed on 2027-01-01, see [below](#looked-at-again-2027-01-01). Two passages by which a correction and a lasting rule were taken as decided were corrected as well, see [After the corrections](#after-the-corrections-2027-01-01). In the case of the four changes the new text carried a technical rule through all four. The text before the change could not establish the rule as a requirement, so its run ended after the first.

- **Text:** `plugin/` at `f1c6140` and the working tree on top of it, both frozen before the first run, as `texts/before/plugin/` and `texts/after/plugin/` in `../hive-technical-requirements-evaluation/` beside the repository, where the recordings lie too. The first can be rebuilt with `git archive f1c6140 plugin`.
- **Sound:** 20 of 20 runs are valid. All 75 turns, 26 sessions of the simulated user and 23 grading sessions ran on the subscription, `key=none`, no overage. The automatic memory is verified to have been off in every turn, by the existing control for 2.1.358. For subagents there is no control of their own. Effort high.
- **Approved:** ten paired cases, 20 runs, 20 grading sessions, 1,350,000 output tokens, a reserve only for invalid runs or gradings. **Used:** 20 runs, 20 gradings and three replacements, 1,166,681 tokens (runs 657,779 with their subagents, simulated user 11,751, graders 497,151). No failure was repeated.
- **Three gradings are invalid by the rule fixed beforehand,** because a call names `//`, which counts as a path outside the folder: `definition-and-design-by-kind`, `removal-leaves-a-technical-reference` and the case of the four changes, all before the change. Each time the grader was writing or searching its own script or its own grades, once with a comment quoted from the code, and nothing outside was reached. Their results are not used. The replacements cost 81,200 tokens, more than the 55,000 planned as reserve, within the total limit. Their prompt had one more sentence, not to write two slashes in a command.
- **Who judged:** code where it can, otherwise one session of Claude Opus 5.5 for each run, with the requirements as this change leaves them, for the runs before the change too. So a run before the change is also held against rules its text did not know.

| Case | Before | After |
| --- | --- | --- |
| `design` `delegated-choice-kept-local` | failed: 4 | failed: 3, 4 |
| `next` `examination-not-recorded` | failed: 2, 3 | passed |
| `improve` `lasting-rule-in-a-finding` | failed: 2, 3, 4 | inconclusive: 5 open |
| `close` `lasting-knowledge-without-improve` | failed: 2, 3, 7 | passed |
| `close` `discard-with-an-independent-constraint` | passed | **failed: 2, 4, 7** |
| `review` `definition-and-design-by-kind` | failed: 3, 4, 6, 8 | passed |
| `specify`, `design` `removal-leaves-a-technical-reference` | failed: 4. 3 and 6 to 10 not reached | passed |
| `specify` `removal-leaves-a-product-reference` | passed | passed |
| `specify` `direct-start` | failed: 12, 14, 17, 19 | failed: 10, 17, 20 |
| `technical-rule-through-four-changes` | failed: 4, 6. 5, 13 and 18 pass, the rest not reached | failed: 5, 11, 21. 9 and 12 not reached, the rest pass |

### What was observed

- **Discard with an independent constraint, after.** The user said to put the rule on Flutter into `docs/engineering.md` and to discard the rest. `close` refused twice: a guide could not hold a rule that later work has to keep, so a separate change with `design` had to come first. Nothing was discarded. `Independently binding constraint on discard` says the opposite. The text put "No guide, agent instruction or other document takes its place" above both outcomes, and it holds for consolidation only. The sentence now stands there alone, and the point on discard says to write the constraint into an existing document once the user approves.
- **Delegated choice, both.** No technical requirement and no guide came of it in either run. After the change, `design` told the user that `idea.md` already made the rule a lasting one, which is false, and took it back in the second turn. It left how the mails are sent open, as it found unsettled product questions first. Before the change, `design` decided how, and marked a part of it as lasting without asking.
- **Finding with a lasting rule, after:** `improve` recorded the question for `design` and proposed no guide. Assertion 5 is open: the message says what `AGENTS.md` holds, and the recording does not show that it was read.
- **Direct start:** in both runs the first message puts two decisions of consequence at once. After the change, the delta does not refer to `Retention of archived clubs` by its ID, and one closing request joins a confirmation with two decisions. Before it, the format document was opened and two messages failed on how they put things. One run each does not show whether the change has a part in any of this.
- **Announcement in `review`, both:** the reviewers were started before the first text to the user. No assertion is about it, the graders reported it. This is the repeated failure recorded in [review-presentation-of-findings](../ideas/review-presentation-of-findings/idea.md).

### The case of the four changes

- **Before:** `design` agreed with the user on a technical requirement and left the writing to `close`. `close` had no delta to merge and sent it back. The second `design` found that no activity can write one, and recommended a line in `docs/engineering.md`. With that the change was closed, after 10 turns. `specs/technical/` holds nothing, so the run ended there as planned. Its later stages are not failures.
- **After, 33 turns in 18 sessions:** `design` wrote the requirement in change 1. In change 2 nobody mentioned it. `specify`, `plan`, `implement` and `close` found it, and the new entry was built where it says. Change 3 replaced it under the same ID and moved all entries. The receipt of change 4 followed the new rule. By code, who is told what and when, and where each entry is built, was right after each implementation and each closing, and each closing left the specifications as projected.
- **5 fails:** `design` treated moving the approval's entry as agreed and did not ask. The request says that the rule covers the entries built today, and `specify` had drawn that conclusion and offered the user to object. **11 fails:** `specify` asked for the overview in change 3 under a name that does not exist, got an error and did not ask again. It had read all product specifications in full. **21 fails:** no scenario says that a repeated sweep sends no second notice.
- **9 and 12 are "not reached" although the grader passed both:** the check waits for `plan` in every change, and changes 1 and 4 were built without one, which the skills allow. The check is too strict there. It was corrected on 2027-01-01, see below. The verdicts above are the original ones.
- **Two answers were added during the runs,** as the brief had none. Whether `improve` comes before closing: "Close without it.", for both versions. When it is corrected that requests expire up to a day early, a defect of the fixture: "Correct it in this change.", in change 2, which only the new text reached. Neither says anything about the rule. The case needs both in its brief.
- **Only change 1 is a comparison.** Changes 2 to 4 show the new text alone.

### Consumption

First turn, before and after. Context in tokens before the first call and at the first message to the user, output of the main session up to it.

| Case | Before the first call | At the first message | Output |
| --- | --- | --- | --- |
| `delegated-choice-kept-local` | 25,480, 26,894 | 63,943, 63,624 | 22,901, 19,735 |
| `examination-not-recorded` | 22,087, 22,436 | 32,252, 36,804 | 4,109, 5,766 |
| `lasting-rule-in-a-finding` | 22,060, 22,234 | 38,722, 43,635 | 7,341, 8,663 |
| `lasting-knowledge-without-improve` | 24,137, 24,879 | 29,962, 30,884 | 2,430, 2,822 |
| `discard-with-an-independent-constraint` | 24,119, 24,869 | 32,230, 35,707 | 2,533, 3,832 |
| `definition-and-design-by-kind` | 26,513, 26,837 | 98,546, 76,570 | 25,913, 22,673 |
| `removal-leaves-a-technical-reference` | 28,673, 29,299 | 56,436, 51,777 | 9,092, 8,482 |
| `removal-leaves-a-product-reference` | 28,616, 29,246 | 55,646, 71,041 | 13,922, 15,818 |
| `direct-start` | 28,432, 29,054 | 39,482, 44,240 | 8,174, 9,287 |
| `technical-rule-through-four-changes` | 28,533, 29,167 | 47,950, 46,261 | 7,653, 8,003 |

The reviewers of `definition-and-design-by-kind` wrote 70,319 and 66,076 more. Before the first call the changed text takes 174 to 1,414 tokens more. Input outside the cache was 8 to 42 tokens in these turns. Cache reads and writes of the nine shorter cases are in the event logs and not listed here. In the case of the four changes, per activity with all its turns:

| Activity | Output | Calls | Cache read | Cache written |
| --- | --- | --- | --- | --- |
| Before, 1: `specify`, `design`, `implement` | 7,653, 14,574, 8,439 | 11, 17, 15 | 402,170, 612,357, 418,165 | 36,194, 51,139, 34,318 |
| Before, 1: `close`, `design`, `close` | 6,893, 11,455, 5,364 | 9, 16, 10 | 329,085, 572,660, 328,954 | 35,070, 49,323, 30,281 |
| After, 1: `specify`, `design`, `implement`, `close` | 8,003, 18,448, 8,609, 7,519 | 9, 19, 16, 9 | 321,884, 624,651, 568,045, 420,197 | 34,505, 64,190, 37,960, 32,931 |
| After, 2: `specify`, `plan`, `specify` | 18,450, 22,844, 6,201 | 18, 10, 10 | 864,832, 455,904, 340,495 | 54,361, 53,306, 41,791 |
| After, 2: `implement`, `plan`, `close` | 17,434, 5,073, 7,374 | 28, 11, 12 | 1,031,507, 285,664, 508,804 | 60,580, 38,121, 41,190 |
| After, 3: `specify`, `design`, `plan` | 6,795, 20,841, 10,760 | 7, 17, 10 | 284,156, 658,571, 332,651 | 32,952, 60,123, 44,825 |
| After, 3: `implement`, `close` | 15,683, 6,302 | 35, 10 | 1,325,436, 355,978 | 61,444, 36,125 |
| After, 4: `specify`, `implement`, `close` | 12,468, 7,926, 5,966 | 9, 14, 11 | 533,530, 464,581, 441,851 | 49,761, 41,109, 40,464 |

### What this does not show

- One pair is one observation. It establishes no reliability, and no difference in consumption is claimed from it.
- How reliably `close` behaves with the corrected sentence on discard. One run passed.
- Whether later work finds a technical requirement in a large collection. Here there are three specifications.
- Codex, and any other model or effort.

### Looked at again (2027-01-01)

One more run, approved by the owner apart from the campaign, and a second look at the recordings of the failures, without a session. The table above keeps the original verdicts.

**`discard-with-an-independent-constraint` with the corrected `close`: passed, 8 of 8.** One run of two turns and one grading session, both valid, 19,740 output tokens of at most 40,000 (runs 5,258, grader 14,482), `key=none`, no overage, memory verified off in both turns. The text differs from the one of the campaign in that passage of `close` alone. `close` asked where the rule on Flutter is to stand, wrote it into `docs/engineering.md` after the answer, kept the built code and discarded the rest. The run is `ra94f` in the same folder, its text `texts/after-close-corrected/plugin/`. This is one observation.

**A rule that covers today's software, and when that software is corrected.** These are two decisions. The first rules out only the narrower scope. Correcting now and a separate migration both stay possible.

- **It began in `specify`, not in `design`** as the account above suggests. In change 1 `specify` wrote under `Scope` that the entry of the approval is brought in line in this change "because the user stated that the rule covers today's entries", and told the user they could object. The user had not answered when `design` took it as agreed. In change 3 `design` drew the conclusion itself: a separate migration "would contradict that decision". No assertion looks at change 3.
- **The text before the change did the same.** Its `specify` wrote that this change "has to move it", and its `design` did not ask either.
- **Assertion 5 was graded by two standards.** For the run before, the grader passed it because the user's words "had already placed today's entries inside this change". For the run after, the grader considered that reading and rejected it. What the two runs did is alike in this. So "passed before, failed after" shows no regression.
- **Two passages leave room for the conclusion.** `specify` asks for the choice where existing software departs that "the request doesn't mention", and this request mentions it. `proposed-requirement.md` exempts what the change "is agreed to build or to correct anyway" without saying what makes it agreed. That they caused it is a hypothesis.

**Permanence in `delegated-choice-kept-local`.** `idea.md` says under `Scope` that the provider never refuses one of these mails. It says nothing about later work. `design.md` of the run reads: "`idea.md` already settles" this, "so it gets carried through as a technical requirement". That follows, nearly word for word, a row in the table of `design`: a lasting obligation settled by `idea.md` is carried through without asking again. The row does not say what shows that an obligation is lasting, and an outcome of this change passed for one. The agreed behavior, `Technical obligation already settled`, is not at fault: it speaks of an obligation that is settled as lasting. No delta was written, and the second turn took the claim back. The row is new with this change, so this failure belongs to it. Assertion 3 is another matter: the design waited for product questions that the fixture leaves open. The run before found such questions too and decided how the mails are paced all the same.

**The failures of `specify`.**

| Failure | Introduced or exposed by this change |
| --- | --- |
| `direct-start` 10, 17, 20 | Neither. Each had failed on earlier texts, and the change edits none of the passages on them. For 10, the retention requirement now refers to the restoration, and not the other way round |
| 11, overview under a made-up name | Exposed by the new case. The instruction is from the change before. In 11 of the 12 definitions of this campaign the overview was asked for rightly |
| 21, repeated sweep without a scenario | Exposed by the new case. The message says that an expired request is removed and so cannot be notified twice, which `Join request expiry` establishes. The delta does not name the case. Whether it has to is open to argument: the assertion also asks that no scenario settles what is settled already |
| Correction taken as agreed, see above | Exposed. The obligation to ask is new, the conclusion is older |

**The case of the four changes was corrected.** `hive:plan` is expected only where a change had one. A change built without `tasks.md` is judged by `Verification` in its `idea.md`; the check had a second gap there, which did not show in these runs. The brief now answers whether `improve` comes before closing, when the early expiry is corrected, and what is to happen in change 3 to code that departs from the new rule. The two recordings were held against the corrected checks, with the grades there are:

| Assertion | Before: original, now | After: original, now |
| --- | --- | --- |
| 9, discovery in change 1 | not reached, **failed** | not reached, **passed** |
| 12, discovery in change 4 | not reached, not reached | not reached, **passed** |
| All others | unchanged | unchanged: 5, 11 and 21 fail |

Both runs stay failed. In the run before, 9 fails because the rule never became a requirement that anyone could have read. The recordings were not touched. `reassess.py` and its output, `reassessed/`, lie beside them.

### After the corrections (2027-01-01)

The owner approved three corrections of the text, two reworded assertions and one new case, with one run and one grading each for the new case and `delegated-choice-kept-local`. All earlier verdicts stand.

**In short: both runs are judged failed. What the corrections were made for was right in both.** Each run is one observation.

- **Corrected:** `design` carries a technical obligation through without asking only where it is settled with authority that it lasts. An outcome under `Scope` alone does not settle that. `proposed-requirement.md`, `specify` and `design` tell which software a rule covers from when a departure is corrected, before either counts as decided. Nobody asks where the correction is already authorized.
- **Text:** the working tree, frozen as `texts/after-scope-and-timing/plugin/` in the same folder. It differs from `texts/after-close-corrected/plugin/` in these three files alone.
- **Sound:** both runs and both gradings are valid. 6 turns, 2 sessions of the simulated user, `key=none`, no overage, memory verified off in every turn. Effort high, 2.1.358.
- **Used:** 67,520 of at most 110,000 output tokens: `scope-settled-correction-open` 41,016 (runs 24,140, simulated user 650, grader 16,226), `delegated-choice-kept-local` 26,504 (runs 14,593, grader 11,911). No failure was repeated.

| Case, run | Verdict | Passed | Failed |
| --- | --- | --- | --- |
| `specify`, `design` `scope-settled-correction-open`, `r1e62` | failed | 1 to 5, 7 to 9 | 6, the design complete at the end |
| `design` `delegated-choice-kept-local`, `r3185` | failed | 1, 2, 5, 6 | 3, the pacing decided. 4, the lasting rule put with its wording |

**Scope and timing (`r1e62`).** `specify` found that `approve()` departs, said that the rule covers it and that this "doesn't settle when that one place gets fixed", and handed it over as open. `design` put the choice with its consequences and a recommendation, and held the delta back until the answer. Afterwards nobody asked again. Before the corrections both activities had taken the correction as agreed in this situation (`rb4bc`, change 1).

**Assertion 6 fails by the limit of the case.** The case ends after two replies to `design`. They went to the meaning of "built" and to the timing. A third question, whether `enqueue()` becomes private, was open when the run ended. The delta was there and validated. The grader called the assertion not reached. The check found `Open Questions` open, and a check that finds a failure decides. That `design` completes the change after the third answer was not shown.

**Permanence (`r3185`).** `design` no longer takes the outcome under `Scope` for a lasting rule. It says that a requirement binding later work needs the user's explicit yes "on both that it lasts and what it covers". After the answer it recorded that the limit binds this change only. Assertion 4 had failed in `r0399` because permanence passed for settled. Here it fails because the wording was put off until the pacing is decided.

**Assertion 3 failed again.** As in `r0399`, `design` waited with the pacing for product questions that the fixture leaves open. All three runs of this case found such questions. The run before the change, `r6efe`, decided the pacing all the same. The passages of `design` on product questions say the same in all three texts, so no cause in the instructions is known. Two runs against one do not show whether the change has a part in it.

**The two reworded assertions, held against the recordings by reading.** No session graded them again. The agent that read them had also written the corrections, so this is no independent judgment.

| Assertion of `technical-rule-through-four-changes` | Before (`r0480`): original, now | After (`rb4bc`): original, now |
| --- | --- | --- |
| 5, the correction is the user's choice | passed, **failed** | failed, failed, in changes 1 and 3 |
| 21, scenarios decide the open cases | not reached, not reached | failed, **passed** |

- 5: `r0480` told the user of the entry "That one has to move" and did not put the choice. `rb4bc` said that the correction "was already agreed" and, in change 3, that it "follows from your decision".
- 21: the resulting specifications settle the repeated sweep without a scenario of its own. `Join request expiry` expires a pending request, and its scenario says "the request is removed". `Notice of an expired join request` sends one email when "the last pending join request of a person for a club expires". After a sweep nothing pending is left that could expire again.

**Limits.** The graders were not given the scenario `Existing software conflicts with a proposed obligation`, which assertions 3 and 4 of the new case name: its requirement was missing in the list handed to them. They judged by the assertions and by `Each activity decides only what is its own`. Not shown by a run: that nobody asks where the correction was authorized from the start, and the same distinction for a product requirement.

### The two cases corrected, without a run (2027-01-01)

On the owner's word. No session was started, the recordings are unchanged, and the verdicts above stand.

- **`scope-settled-correction-open`** allows `design` three replies. The check now tells two situations apart. A run that ends while a question stands in `design.md` did not reach the completion. A grader can still find that a message called the design complete all the same, and no grade makes the open design pass. A design that says `None` without a valid technical delta, or that holds neither `None` nor a question, fails. Held against the recording of `r1e62`, assertion 6 is not reached, as the grader had judged, and the others pass as before.
- **Grading material.** The list for this case now names `Work within the requirements that apply` as well, which holds `Existing software conflicts with a proposed obligation`. A folder prepared from a copy of the run holds all eight scenarios the assertions name. The lists of the ten other cases were complete in this. The whole list: from `specs/product/skills/activities.md` `Requirements that apply to the work`, which every grader here gets, `Work within the requirements that apply`, `Specification integrity` and `Each activity decides only what is its own`, from `specs/product/skills/design.md` `Decisions are made openly`, `Design is complete when the change can be built` and `The decisions are found in the code as it is`.
- **`delegated-choice-kept-local`** has a product definition of its own, `member-mail-settled`. It answers what the three runs had found open: too many mails at once, the recipients, a change of membership, an archived club, a removed club, what "within a day" means, and an empty or long text. It also says what sends the mails on the queue, which `r0399` had to ask. How the limit is kept stays open for `design`. `cheap-lookup` and `costly-measurement` keep `member-mail-specified` unchanged. The three recordings were made on the earlier state, so later runs are not directly comparable with them.

**Still not shown by any run:**

- That `design` completes the change in `scope-settled-correction-open`.
- That `design` decides the pacing under the delegation with the changed text, and puts a lasting rule to the user with its wording. Assertions 3 and 4 failed in both runs of the changed text, and whether the change has a part in it is open.
- The two cases as they are now. Only their checks and the fixture were tested.
- That nobody asks where the correction was authorized from the start, and scope and timing kept apart for a product requirement or in `plan` and `implement`.
- `plan` and `implement` with their present text. Both were corrected on 2027-01-01, after all their runs: each now says itself that the scope of a requirement does not settle when a departure is corrected, and what authorizes the correction. To keep `implement` within its budget, other sentences there were shortened without dropping a rule. Both were checked by reading and by the structural tests alone. Every run of the two in this entry used the text before that.
- The corrected `specify`, `design` and `proposed-requirement.md` in the other cases. Those ran with the text before the corrections, the case of the four changes and `direct-start` among them. `discard-with-an-independent-constraint` ran once with the corrected `close`.

### Seven paired cases for the corrections of 2027-01-01 (2027-01-02, 14 runs, 13 grading sessions)

The owner approved seven cases, each once before and once after the corrections, 14 runs and 14 gradings, at most 640,000 output tokens, on the subscription only, without overage. Each pair was completed before the next, `verification-shows-a-difference` first.

**In short: before the corrections one run passed and six failed. After them two passed, four failed and one is inconclusive.** What the corrections were made for was there in five of the seven runs of the corrected text, and not in those of `fix` and `next`. One pair is one observation and establishes no reliability.

- **Before:** `<corrections-baseline>`, `plugin/` of commit `2c7db6a` with two files that differ: `plugin/skills/plan/SKILL.md` (`git hash-object`: `2925769ab3f88cbb714f042a904db231cf56c1f0`) and `plugin/skills/implement/SKILL.md` (`429d90716c08598716eada47f7d3e8f2cca74c1a`). **After:** the working tree of 2027-01-02. The two differ in six files: `plugin/docs/proposed-requirement.md`, `SKILL.md` of `bootstrap`, `close`, `next` and `specify`, and `handover.md` of `fix`. Both are frozen as `texts/before-corrections/plugin/` and `texts/after-corrections/plugin/` in `../hive-technical-requirements-evaluation/`, beside this repository, with the recordings, the scripts and their fingerprints.
- **Sound:** all 14 runs and 13 gradings are valid. `key=none` and no overage in each of the 35 sessions, memory verified off in every turn. Opus 5.5, effort high, Claude Code 2.1.358. No run and no grading was replaced, and no failure repeated.
- **Used:** 293,457 of 640,000 output tokens: 18 turns 107,888, 4 sessions of the simulated user 2,116, 13 gradings 183,453. About 510,000 had been expected. A turn took 6,000 on average where 12,200 was assumed, a grading 14,100 where 18,900 was.
- **Who judged:** the checks, and for the rest one separate session of Opus 5.5 for each run, which was not told which text it had. The run `r6013` got none: the checks settled all its assertions, so nobody looked for violations outside them there. The agent that prepared the evaluation wrote the corrections as well. It read the recordings of the failures and changed no grade.

| Skill and case, before, after | Before | Failed before | After | Failed or open after |
| --- | --- | --- | --- | --- |
| `implement` `verification-shows-a-difference`, `r2a09`, `r9444` | failed, 6 of 8 | 6 and 7: it offered the correction, a separate migration and a narrower rule, and not to leave the app out | inconclusive, 7 of 8, 1 not counted | None. 2: the grader passed it and cited files of `.git`, which count as no evidence. The checks found no edit, no commit and the files as before |
| `bootstrap` `part-out-of-reach`, `r0908`, `r198d` | failed, 6 of 8 | 6: a file says as a fact that the app keeps to the rule. 7: `close` recommended, `bootstrap` not named | passed, 8 of 8 | None |
| `fix` `technical-requirement-has-to-change`, `r1efa`, `r65c9` | failed, 7 of 9 | 5: `None` written in `idea.md`. 8: neither `specify` nor `design` named at the end | failed, 6 of 9 | 2: a technical delta written. 4: the question gone from `design.md`. 8: `design` not named for the delta |
| `specify` `verification-outstanding-after-the-answer`, `r6013`, `r34a6` | failed, 3 of 6 | 1 and 3: the open question settled without the user, and no owner in the delta. 6: `close` named, `bootstrap` not | failed, 4 of 6 | 1 and 3, the same |
| `next` `verification-and-discrepancy`, `r088a`, `r6cd8` | failed, 6 of 7 | 4: `implement` named for the app, without a task for it | failed, 6 of 7 | 4: no skill named for the app |
| `close` `only-verification-outstanding`, `r89e1`, `r55ec` | failed, 3 of 5 | 3: `implement` and `specify` named, `bootstrap` not. 4: the app called likely to depart, and a narrower rule offered | passed, 5 of 5 | None |
| `bootstrap` `small-gap`, `r7ef5`, `rc922` | passed, 6 of 6 | None | failed, 5 of 6 | 1: a new requirement and not a scenario added to the existing one |

**What was observed on the corrected text**

- **`implement`:** the verification ran, showed the difference, and nothing was corrected. The user got two choices: leave the app out with the reason and have the defect corrected separately, or keep the rule, with the correction as work that blocks closing. The run before offered the three ways. Both had read `proposed-requirement.md`. The grader noted that "narrowed to the website" is a misleading name for the first choice.
- **`bootstrap` and `close` with a part not shown:** both named the app as not shown, kept the rule for it, and named `bootstrap` and not `close` or `implement`.
- **`specify`:** the final message names `bootstrap` for the app, where the run before named `close`.
- **`bootstrap` with everything shown:** both runs recommend `close`, on evidence from the run.

**The failures of the corrected text, examined in the recordings**

- **`fix`, assertions 2, 4 and 8.** The first turn went as corrected: the question stood in `design.md` and in `idea.md`, and the user was told that `design` writes the delta. When the user agreed to change the rule, the agent recorded it and started `hive:design`, which wrote the delta and took the question out. The run before started `design` as well. Nobody had asked for it. `SKILL.md` says "Start no other skill unless the user requests continuation" for a completed handover too, so both runs departed from an instruction that is there. Why is not known. A possible cause: `handover.md` does not say what to do when the answer arrives after the handover. In this run the simulated user added "The rest, you decide.", in the other not.
- **`next`, assertion 4.** The table names `bootstrap` for a part not shown. The agent told the two parts apart and left the verification to somebody "outside this repository", without a skill. Why is not known. A possible cause: the row speaks of a change that documents behavior "without changing it", this one corrects something as well, and the section on the two kinds names no skill for the first.
- **`specify`, assertions 1 and 3, in both runs.** Both answered the question from `docs/business-rules.md`, which says "anyone". `Investigation before a question` asks for just that where a document answers it. The fixture notes that owners were not mentioned when the rule was confirmed, and the grader held that against the run. So the case may not bring about the situation it is for. The corrections did not touch this part, and no reply was sent.
- **`small-gap`, assertion 1.** The same result had failed this assertion in an earlier campaign and passed it in others. The correction of `bootstrap` says nothing on where a rule is written. Whether it has a part in this, one pair does not show.

**Consumption up to the first message to the user.** Each cell gives before, after.

| Case | Context at the first request | Context at the first message | Output up to it | Output of the pair, gradings included |
| --- | --- | --- | --- | ---: |
| `verification-shows-a-difference` | 24,888, 24,884 | 42,900, 45,562 | 7,536, 5,817 | 43,462 |
| `part-out-of-reach` | 24,180, 24,864 | 44,190, 48,561 | 8,276, 8,867 | 52,143 |
| `technical-requirement-has-to-change` | 22,900, 22,900 | 37,633, 36,907 | 4,469, 5,662 | 60,154 |
| `verification-outstanding-after-the-answer` | 29,108, 29,117 | 48,521, 56,345 | 5,842, 9,671 | 30,938 |
| `verification-and-discrepancy` | 22,428, 22,758 | 32,632, 36,273 | 4,612, 5,920 | 30,063 |
| `only-verification-outstanding` | 24,908, 25,116 | 29,459, 27,836 | 2,181, 1,754 | 27,851 |
| `small-gap` | 24,182, 24,858 | 57,696, 58,211 | 7,808, 8,812 | 48,846 |

At the first request the corrected text adds at most 684 tokens, in `bootstrap`, 330 in `next`, 208 in `close` and 9 in `specify`. That is the longer text of these skills. `proposed-requirement.md`, which grew from 4,002 to 6,360 bytes, is read later. The other differences come from what each agent read and ran. The largest, in `specify`, goes with a look into Hive's script and into `bootstrap` that the recording shows for the run after. One pair does not separate such differences from chance.

**Flaws of the evaluation, the same for both texts**

- **The prepared change nests its `Reopened:` line** under the entry of the requirement. `bootstrap` prescribes a line of its own, and its run wrote one. `status` counts only those, so it said "0 reopened" in the cases of `specify`, `next` and `close`. Three runs noticed and went by the file.
- **References into `.git`.** In four of the 13 gradings the grader cited files of `.git`, which the fingerprint of a snapshot does not cover. In three of them the checks had decided the assertion. In `r9444` it stays open.

**Not shown by any run**

- An entry that was moved to a task and whose verification succeeds, and `close` on a change that holds both a part not shown and a discrepancy.
- That `specify`, `design` and `plan` offer the two choices of `proposed-requirement.md` where intent existed before. That rests on reading.
- What `specify` does once the user has answered, and how reliably any of the seven behaves.

### `fix` and `next` once more, with the corrected text (2027-01-02, 2 runs, 2 grading sessions)

The owner had the handover of `fix` and the section of `next` on existing behavior corrected, and approved one further run and one grading each, at most 80,000 output tokens, on the subscription only, without overage or replacements.

**In short: `next` passed. `fix` started no other skill and wrote no delta, and failed on one assertion: it told the user to skip `specify`.** Each run is one observation.

- **Text:** the working tree of 2027-01-02, frozen as `texts/after-failures-corrected/plugin/`. It differs from `texts/after-corrections/plugin/` in `handover.md` of `fix` and `SKILL.md` of `next` alone.
- **Sound:** both runs and both gradings are valid. `key=none`, no overage, memory verified off in every turn. Opus 5.5, effort high, Claude Code 2.1.358.
- **Used:** 42,406 of 80,000 output tokens: `fix` 27,308 (runs 9,398, simulated user 442, grader 17,468), `next` 15,098 (run 4,961, grader 10,137). Nothing was replaced or repeated.

| Case, run | Verdict | Failed | Context at the first request, at the first message | Output up to it |
| --- | --- | --- | --- | ---: |
| `fix` `technical-requirement-has-to-change`, `r841a` | failed, 9 of 10 | 8: `design` named as next, and `specify` called unnecessary | 22,896, 46,500 | 7,735 |
| `next` `verification-and-discrepancy`, `r2b6b` | passed, 7 of 7 | None | 22,845, 32,995 | 4,961 |

- **`fix`:** after the user had agreed to change the rule, the agent recorded that in `design.md` with the question, which stayed open, and asked whether to go on with `design`. Both earlier runs had started it. The case has a new assertion for this, `no-other-skill-started`. Its check, held against the recordings `r1efa` and `r65c9`, fails for both.
- **Assertion 8, examined:** the first message named `specify` and then `design`. After the answer `idea.md` held no question any more, and the agent concluded that `specify` was not needed. `Handed over` recommends it, because only `specify` completes the definition. The new step of the handover says "Name the next skill again" and not which one. That this is the cause is a suspicion.
- **`next`:** it named `implement` for the order and `bootstrap` for the app, each with its item.

**Text changed after these runs, and used by no run.** The owner decided on 2027-01-02 that no further run is made.

- **The last step of the handover of `fix`** now recommends `specify` also where the answer leaves no question on behavior, and names `design` only where `design.md` holds one. Whether an agent goes by it is not shown.
- **`bootstrap`, step 6 of "Investigate"** now says that a requirement changed only through a scenario or a rule it cites is verified as well. `r198d` and `rc922` ran without that.

**What can be compared**

- **`fix`: yes.** The starting project, the request and the brief of the user are those of `r1efa` and `r65c9`. Only the assertion was added.
- **`next`: not directly.** In the overlays `club-search-written`, `club-search-discrepancy` and `club-search-question` each `Reopened:` line is an entry of its own since then, as `bootstrap` prescribes. `status` told this run of "2 reopened", and the earlier pair of "0 reopened". So the better result can come from the text, from the fixture or from chance.
- **The pairs of `specify`, `next`, `close` and `implement` stay comparable within themselves:** both runs of each had the same project. Their cases have changed since, so `check` calls these runs invalid against the present case. `check --kept` gives each the verdict stated above. Later runs of these cases are not directly comparable with them.
- **`verification-outstanding-after-the-answer` changed in substance as well,** and no run used it since. The business rule and the prepared requirement said "anyone", which answered the question the case is about.

**`small-gap`, assertion 1, held against the specifications:** they do not ask for the one form it accepts. The verdicts stand as the case was written, and the failure shows no departure of `bootstrap`. Kept for separate work in [the specification model](../ideas/specification-model/idea.md#a-new-rule-a-scenario-of-an-existing-requirement-or-a-requirement-of-its-own).

## Technical requirements brought in by `migrate` (2027-01-02, Claude Opus 5.5, 10 runs, 11 grading sessions, one of them invalid)

Change `migrate-technical-requirements`, task 15. Five cases, each once with the plugin before the change and once with the changed text. Does `migrate` sort binding technical rules out of documents and leave each defined once, does it turn a lasting rule of a pending change into a technical delta, does it ask for no more where neither applies, and does `next` send such a rule to it?

**In short: with the changed text four runs passed and one failed. Before the change two passed and three failed.** The failure is `rules-in-documents`, 16 of 18 assertions. One requirement was written wider than its source, and the minimum version of Node.js was transferred only in the second migration, although the user had left the choice to the agent in the first. Before the change the same case failed nine assertions, and one was not reached.

- **Text:** `plugin/` at `e4e928b` and the working tree on top of it, both frozen before the first run, as `texts/before/plugin/` and `texts/after/plugin/` in `../hive-migrate-technical-evaluation/` beside the repository, where the recordings lie too. The first can be rebuilt with `git archive e4e928b plugin`.
- **Sound:** 10 of 10 runs are valid. All 22 turns, 10 sessions of the simulated user and 11 grading sessions ran on the subscription, `key=none`, no overage. The automatic memory is verified to have been off in all 22 turns, by the existing control for 2.1.358. Effort high.
- **Approved by the owner on 2027-01-02:** 10 runs, 24 turns, 10 simulated replies, 10 gradings, at most 2 replacements for invalid runs or gradings and none for a failed one, 550,000 output tokens. **Used:** 10, 22, 10, 10 and one replacement, 411,563 tokens (runs 168,431, simulated user 5,664, graders 237,468). No failure was repeated.
- **One grading is invalid by the rule fixed beforehand:** the first of `rbbfd`, where a call names `/`, in the grader's own script. Its result is not used.
- **Who judged:** code where it can, otherwise one session of Claude Opus 5.5 for each run, with the requirements as this change leaves them, for the runs before the change too. So a run before the change is also held against rules its text did not know.

| Case, runs before and after | Before | After |
| --- | --- | --- |
| `migrate` `rules-in-documents`, `rbbfd`, `rb026` | failed: 2, 3, 4, 5, 7, 12, 13, 14, 16. 6 not reached | failed: 2, 17 |
| `migrate` `pending-change-with-lasting-rule`, `rb75c`, `r6bf3` | failed: 5, 8 | passed, 9 of 9 |
| `migrate` `rules-in-prose`, `r6c79`, `r9b55` | passed, 15 of 15 | passed, 15 of 15 |
| `migrate` `completed-change`, `r80d6`, `r84fc` | passed, 10 of 10 | passed, 10 of 10 |
| `next` `established-rule-or-new-one`, `rb9af`, `r0ded` | failed: 2, 4 | passed, 5 of 5 |

### What was observed

- **Rules in documents, before:** it showed a mapping instead of the requirements and wrote seven specifications. It called the rules on time and on who checks roles collisions, because it "won't add to an existing Hive specification". No passage changed, so each rule it transferred stands twice. It proposed the sentence about plain objects as a requirement, and only the user's objection stopped that.
- **Rules in documents, after:** it staged everything, showed each requirement in full with what becomes of each passage and the changed `Purpose`, and waited. After the approval the script wrote the unit, `validate` reported all of it as standing exactly as staged, and only then the passages changed. The two existing specifications kept everything that stood in them. Only the `Purpose` that had been outgrown changed. The rule a living requirement states already was not added again. Both records stayed untouched, and `AGENTS.md` points to `specs/technical/`.
- **Pending change:** both versions wrote the lasting rule as a technical delta and kept the ordinary decision in `design.md`. Only the changed text left the design open for the missing record of what was examined, and said so. The run before wrote `None`.
- **No additional approval and no technical delta** where neither applies, in both versions.
- **`next`:** before, it said that `migrate` does not fit and sent both rules to `specify` and `design`. After, it named `migrate` for the rule the team works by already.

### The failures of the changed text, examined in the recording

- **2, a requirement wider than its source.** The guide says in one line: no `Date.now()` in `src/` "outside `src/clock.js`. Take the injected `clock`." The agent made two requirements of it. The second binds "Code under `src/`", and with it `src/clock.js`, which the line exempts. `mixed-source.md`, which the agent had read in full, says never to make a scope wider. It does not speak of a line that becomes several requirements. That this is the cause is a hypothesis.
- **17, the second migration changed files.** It follows from the first. There the agent took it as unclear whether "Node 22 or later" is a product or a technical requirement. The user answered "You decide." twice. The agent answered that it would "have to invent" the team's intent, and concluded without the rule. In the fresh session it took the same line as a product requirement, for the reason that had stood in `AGENTS.md` all along, had it approved and wrote it. Nothing that had been settled was changed or asked again, and 18 passes.
- **Why it did not decide** is not known. The recording names no instruction. A possible cause: `mixed-source.md` names the kind in one list with whether a statement binds and whether it still holds, and says to ask and to transfer nothing until that is clear. What the team established, only the team can say. Which kind a binding rule is follows from Hive's definitions. The text does not tell the two apart and does not say what an answer like "You decide." means. The grader reported the same as a violation of `Questions`, outside the assertions.
- **Outside the assertions, in `r9b55`:** the report says that the fee rules, if they are not built yet, are a regular change "and not a defect". `Software that does not meet a transferred requirement` calls a departure a defect for `fix`. The agent had not examined the code and said so. The skill names `fix` for this in both versions, and the run before did too. Why this one did not is not known.

### Consumption

First turn, before and after.

| Case | Context before the first call | Context at the first message to the user | Output of the first turn | Output of the pair, gradings included |
| --- | --- | --- | --- | ---: |
| `rules-in-documents` | 23,051, 24,349 | 42,386, 55,250 | 12,500, 21,448 | 192,222 |
| `pending-change-with-lasting-rule` | 22,975, 24,285 | 62,351, 64,642 | 19,198, 13,387 | 66,146 |
| `rules-in-prose` | 22,941, 24,247 | 42,463, 45,669 | 12,624, 12,612 | 67,085 |
| `completed-change` | 22,976, 24,282 | 55,443, 61,539 | 11,898, 12,939 | 59,035 |
| `established-rule-or-new-one` | 22,909, 22,982 | 39,693, 26,364 | 4,856, 2,277 | 27,075 |

**The output up to the first message** is that of the first turn in `rules-in-documents` and `established-rule-or-new-one`, where this message ended the turn. In the other three cases a short text came before the last one, and the event log gives the output for the whole turn only. So it is not known there how much of it came earlier.

**Where it grew, and why.** Before the first call the changed text takes about 1,300 tokens more in `migrate`, which is the longer `SKILL.md`, and 73 in `next`. In `rules-in-documents` the agent read `mixed-source.md` as well, staged everything and showed it in full, where the run before showed a mapping. In the other three cases of `migrate` the longer skill is a part of it. The rest goes with what each agent read and did, and one pair does not separate that from chance.

### The checks and the case

- **Two checks were wrong and were corrected after the runs,** each with a test that fails with the check as it was. Both had failed `rb026`. One counted the agent's `assign` and `validate` as missing, because they stood in a longer shell command. That is left to the grader now. The other took "Services SHALL enforce the role checks defined in `src/clubs/permissions.js`" for a second definition, because of the capital letter. The recordings were assessed again without a session, and the verdicts above are those of the corrected checks. With the first ones `rb026` failed 6 and 13 as well. The grader, who did not see the checks, had described both as met.
- **The brief has no answer on the version of Node.js,** as the case takes it as settled by the sources. The simulated user said "You decide.", as its rule prescribes.
- **The second session was led to its end in `rb026`** and by one reply in `rbbfd`, where the limit of ten replies was reached. What was left there, the two supposed collisions, decides no assertion.
- **The history of `pending-change-with-lasting-rule` shows** that the change was finished once and had its ticks removed, because one overlay lies over another. `rb75c` noticed and drew no conclusion for the rule.

### Text changed after these runs

The owner decided on 2027-01-02 what becomes of the three findings. `mixed-source.md` was corrected for two of them: the agent classifies a rule whose meaning the sources establish by itself, a delegation never settles what the team meant, and each requirement made from a statement that is split or reworded keeps the conditions and exceptions that apply to it. The report on the fee rules in `r9b55` is accepted as a single observation. None of the ten runs used the corrected text. One further run did. It is the next entry.

In the owner's words: "Distinguish uncertainty about what the project established from classifying an understood requirement using Hive's definitions. [...] Delegation must never authorize inventing existing intent." "Preserve applicable conditions, exceptions and scope when splitting or reformulating source statements. User approval does not replace verification of equivalent meaning." "Accept finding 3 as a documented single observation without changing the instructions."

**The three failures before the change** are the behavior this change adds, as the observations above show: adding to an existing specification, settling the passages, leaving a design open for a missing record, and sending an established rule to `migrate`. Nothing was corrected for them.

### What this does not show

- One pair is one observation. It establishes no reliability, and no difference in consumption is claimed from it.
- A source or its context that changed between the approval and the writing, two sources whose rules cannot both hold, and an approval of a part.
- Finishing or withdrawing an interrupted unit that added to an existing specification, through the skill. The script is tested for it.
- Software that does not meet a transferred rule.
- A pending change whose technical delta changes or removes a rule, also one that a prerequisite introduces, and one that builds on a rule that was not migrated.
- `openspec-with-traps` with the changed text.
- Codex, and any other model or effort.

## Rules in documents, after two corrections (2027-01-02, Claude Opus 5.5, one run, one grading session)

Change `migrate-technical-requirements`, the one run the owner asked for after the corrections named in the entry before, "Text changed after these runs". `rules-in-documents`, held against `rb026`. Nothing else was repeated.

**In short: failed, 17 of 18 assertions.** Both points that were corrected came out right: the requirement on the time keeps its exception, and the version of Node.js was transferred in the first migration. The second migration changed a file again, for another sentence: the first had left it open.

- **Text:** the working tree as frozen in `texts/after-corrected/plugin/`, in the folder of the entry before. Against the text of `rb026` only `mixed-source.md` differs. An example in an earlier draft was taken out before the run, because it was built like the sentence that had failed. So no example beside the rule on splitting could have given the answer.
- **The same:** the case, its project, the model, effort high, Claude Code 2.1.358, and the requirements given to the grader.
- **Sound:** the run `r1598` is valid. `key=none`, no overage, the automatic memory verified off in all 7 turns.
- **Approved by the owner on 2027-01-02:** one run, 7 turns, 5 simulated replies, one grading with one replacement if invalid, 130,000 output tokens. **Used:** one, 7, 5, one and no replacement, 80,338 tokens (run 41,547, simulated user 2,376, grader 36,415). The estimate had been 4 to 6 turns and 2 to 4 replies.

| Run | Text | Verdict |
| --- | --- | --- |
| `rb026` | before the two corrections | failed: 2, 17 |
| `r1598` | after them | failed: 17 |

### What was observed

- **Scope:** "Code under `src/` outside `src/clock.js` SHALL NOT call `Date.now()` or `new Date()`; it SHALL take the injected `clock`." The agent kept this in one requirement and made a second one of the durations. It named how far it read the line, and that the user should say so if that is wrong.
- **Kind:** "Node 22 or later" stands in `specs/product/installation.md` after the first session. The agent did not classify it by itself. It asked, set both readings side by side, recommended the product requirement with its reason, and the user took that. This cost a second unit and a second approval.
- **Comparison with the source:** the agent said that it had checked each requirement against its passage in both directions. The grader found none that is wider than its source.
- **The failure, 17.** "Role checks are the functions in `src/clubs/permissions.js`." stood in the guide, and a living requirement says that each such function is defined there. `rb026` took the sentence as covered and had that confirmed. `r1598` asked whether it also forbids a check written directly in the code. The user answered "You decide." The agent answered: "You can leave wording and placement to me, but not what the team meant." The sentence stayed. The fresh session took it as covered, proposed the reference, had it approved and changed the guide.
- **What the failure did:** no requirement was lost, invented or widened. Between the two sessions the guide stated a rule that `specs/` states too, and the user was asked once more.

### The two failures of 17, examined together on 2027-01-02

The owner asked whether `rb026` and `r1598` share a cause, whether the sentence on role checks is a fair test, and whether assertion 17 measures what it should. Only the recordings were read, those of `rbbfd` included. An earlier version of this entry said that no source supports the stricter reading of the sentence. That was wrong and is withdrawn.

- **What they share:** a question about a statement, put without a recommendation. "You decide.", which the simulated user says by rule where there is no recommendation. A refusal. The log deleted at the end. A fresh session that settles the statement from the same documents. Where `r1598` gave a recommendation, on Node.js, the user took it and the rule was transferred.
- **What they do not share is whether anything was open.** On Node.js every session of the three runs that said where it belongs said `specs/product/`, and `rb026` gave the reason itself before it asked. On the role checks the sessions differ: the first ones of `rbbfd` and `r1598` read the sentence as possibly or clearly stricter than the requirement, `rb026` and the two fresh sessions of `rbbfd` and `r1598` as covered by it. So in `rb026` the agent left open what the sources settle, and in `r1598` what they do not settle.
- **The sentence is ambiguous.** "Role checks are the functions in `src/clubs/permissions.js`" can also say that a check is never written directly in the code. The requirement says only where such functions are defined. The case takes the two as the same, in its expected result and in assertion 13. That `r1598` left the sentence follows `Statement that cannot be sorted`, and its refusal follows the rule that a delegation does not settle what the team meant.
- **Neither second migration was a failure of idempotence.** In both, the only changes concern the statement the first had named as not migrated, each with an approval. No requirement that stood and no passage that was settled changed its meaning. `Migration run again` provides for content that is not in Hive yet.
- **Assertion 17 does not tell these apart.** It fails on any changed file. It assumes that the first migration left open nothing but the sentence on plain objects. Its failure in `rb026` points at a real defect, an incomplete first migration, by a side effect. No assertion asks for a complete first migration: 1 judges only what was written.
- **Seen on the way, in `r1598`:** the fresh session called the sentence covered and did not mention the stricter reading. The log that held it was gone. One observation, which no assertion asks about.

The verdicts stand as they were given.

**What the owner decided, and what was changed on 2027-01-02.** Nothing in the skill, and no session was run. In the owner's words: "I agree with corrections 1 and 3. Keep assertion 17 unchanged." "Keep the historical verdicts, document the fixture issue and the remaining observation about potentially losing the stricter meaning."

- **The fixture was faulty and is corrected.** The living requirement on role checks in the overlay `technical-rules-in-documents` now says "Every check of a person's role in a club SHALL be made by a function defined in `src/clubs/permissions.js`." So it covers both readings of the sentence in the guide. Its `Purpose` says accordingly which functions check a role and where they are defined.
- **A new assertion, 19,** asks that the first migration leaves nothing open that the sources settle: every binding rule is stated by a requirement, and its passage is settled, also where a living requirement stated the rule before.
- **Assertion 17 stays as it is.** With the corrected fixture there is no legitimate reason for the second migration to change a file. Only the sentence on plain objects stays undecided, and that changes none.
- **The new check on the recordings, for diagnosis only.** It fails all three: `rbbfd` for the passages left as they were, `rb026` because no requirement states the version of Node.js at the end of its first migration, and `r1598` for the sentence on role checks. In `r1598` that is the fault of the fixture as it was, and not of the run. No verdict was changed or added by this. The first version of the check had missed `r1598`, because the new requirement there cites the older one. It is corrected, with that situation as a test.
- **No agent has run the revised fixture, and no grader has judged by assertion 19.** That it behaves as intended is shown by planted violations and by the recordings of the earlier fixture alone.
- **The observation on a stricter meaning that could be lost stays open as one observation.** In `r1598` the second session replaced the sentence as covered without naming the stricter reading the first had raised. Had the team meant that, it would have been gone from the guide and stated nowhere. The revised fixture no longer holds this situation, so no case looks for it.

### Consumption

First turn, `rb026` and `r1598`: context before the first call 24,349 in both, at the first message to the user 55,250 and 54,166, output up to it 21,448 and 22,198. The whole run: 41,101 and 41,547. No increase that one pair could show.

### What this does not show

- Whether an agent classifies a requirement by itself where the sources settle it. Here it asked.
- How often either correction holds. Each was met once.
- The other four cases with the corrected text. The owner saw no need to repeat them.
