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
