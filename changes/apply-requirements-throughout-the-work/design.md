# Apply requirements throughout the work: design

## Decisions

### The owner decides the budgets on the measured figures

Decided by the owner on 2026-12-31. No budget is raised by this change on its own, and no text is shortened to make room.

- **The figures are reported as soon as the skill edits are complete,** while work that does not depend on them goes on. One consolidated table gives, for each affected skill, the previous size, the net increase in bytes and in percent, the proposed budget and the reason.
- **The baseline is the budgets as `scenarios-where-they-capture-something` leaves them,** with its four increases, and the sizes of the skills at the baseline that `The comparison starts from one commit` fixes. The owner said so on 2026-12-31 and, after other work had changed the skills the same day, asked for the figures to be refreshed against a stable baseline.
- **The instructions stay concise and specific to what each activity is responsible for.** No unrelated compression or optimization. No safeguard is weakened to meet a budget.

What follows: this change alters no budget, up or down, without the owner's decision on the table. Where a skill goes over its budget, the check in `tests/instructions/test_plugin.py` fails, that is reported and not corrected, and the verification of the whole change stays open until the decision is carried out and every suite passes. As the working tree stands on 2026-12-31, every skill has more room than the largest draft of the rule needs (`Findings`), so no skill is expected to go over. That is an expectation from a draft and not a measurement.

Hive had recommended raising the budgets now within a ceiling of 1,600 bytes for each skill. Not taken up: that, and making room by shortening other text, which `AGENTS.md` ("Rules for `plugin/`") has as the rule for a skill over its budget. This decision departs from that rule for this change, as the owner's decision of the same day did for `scenarios-where-they-capture-something`.

### Each skill states the rule in its own words, and the path for a conflict stands once

Each skill states what its usual path needs of `Requirements that apply to the work`, `Work within the requirements that apply` and `Conformance is shown`, where the agent reads, decides, plans, builds or judges, and as far as its responsibility reaches, as `Responsibility decides` has it. `upgrade` gets nothing, as `Mechanical conversion` says. What happens when the work cannot keep to a requirement and no conforming way exists (`Genuine conflict` to `Product requirement and technical requirement that cannot both hold`) stands once, in a new document under `plugin/docs/`. Each skill names its trigger and has it read in full at that point.

Reason: `Usual path` in [activities](../../specs/product/skills/activities.md) and "Where it stands" in `docs/authoring-standard.md`, see `Findings`. The conflict is the same in every activity, is rarely reached and has a recognizable trigger. The owner saw this on 2026-12-31 with the overview of the decisions and found the direction sound.

`specify`, `bootstrap` and `migrate` each say what a title and a `Purpose` have to do where they write them, and `plugin/docs/specification-format.md` describes the form, as `Each skill that writes specifications states the rule in its own words` in the design of `scenarios-where-they-capture-something` decided for scenarios.

### Each reviewer establishes the requirements that apply

Decided by the owner on 2026-12-31. Each reviewer establishes independently which living requirements apply to the work under review. The session that starts the reviewers establishes the scope of the review and the authoritative sources the work is compared with, and does not select which single requirements apply.

- **What the session hands over:** the change, where Hive's script is, and which collections count for the subject, as `What the work must agree with` in [review](specs/product/skills/review.md) says: the product collection for a product definition, the technical collection and the product intent of the change for a design, both for an implementation. The reviewer goes through the overview and reads what applies, as it finds the project's knowledge for itself today (`Findings`).
- **`Reviewer started` requires those sources, and no list of requirements selected beforehand.** This is the owner's reading. The product definition does not change for it.
- **Each reviewer's independence and distinct professional perspective are preserved.** No reviewer receives the session's or another reviewer's judgment of what applies.
- Where no separate agent can be started, the session establishes them itself, and says in what way the review is not independent, as today.

Reason: a review exists to find what the producing side missed, and a requirement that was not found leaves no trace. A list from the session can lack the same requirement the work lacks. What it costs: each reviewer spends the finding. The owner judged that justified by the purpose of an independent review.

Not taken up: the session establishes them and hands the list over.

### The overview prints from the state the script computes

One new command gives the overview: every specification with its kind, path, title, ID and `Purpose`, for both collections or for one, without a change or with one, and the names of the requirements for the specifications that are selected. `project <change> <specification>` also prints a specification the change does not target, from the same state. Neither adds a way of carrying deltas out: both read `Project.living()`, `Project.base()` and `Project.carry_out()` (`plugin/scripts/hive.py`).

Where a change is named and has no projected state, the output shows the specifications that a delta of the change or of a prerequisite concerns without the projection, says which they are and why, and shows the others as they stand, since no delta alters them. The name of the command, its options, the layout of its output and its exit status under `Exit status` in [Specification tooling](../../specs/product/tooling/specification-tooling.md) are left to planning and implementation.

### No new artifact, section or format

What applies is recorded nowhere as a list. A task names the requirement it keeps to or verifies as it names any specification it carries out (`Task` in [plan](../../specs/product/skills/plan.md)), and the evidence of a change without tasks stands under `Verification`. `close` establishes what applies for itself and holds the tasks and the evidence against it.

Reason: `Exclusions` in `idea.md` leaves what passes from one activity to the next with the idea, and says that no file format changes.

### The comparison starts from one commit

Decided by the owner on 2026-12-31: a stable, comparable baseline is established before implementation and evaluation, and unrelated changes are kept out of the comparison. How it is done was left to Hive.

- **The baseline is one commit:** the one that holds `plugin/` and `tests/instructions/test_plugin.py` with `scenarios-where-they-capture-something` built and with the other work on the skills that is uncommitted today. Nothing in `plugin/` is edited for this change, the script included, before `git status` shows both clean against that commit. Until the owner has committed that state, that work waits, and what lies outside `plugin/`, such as the fixture and the checks of runs, can go on.
- **The previous size of each skill is its size at that commit,** and the net increase is the size with this change's edits minus that.
- **The plugin of the runs before the change is taken from that commit,** outside the repository, so that it can be rebuilt from the repository by the commit alone. The plugin of the runs after it differs from that commit by this change's edits and by nothing else, which `git diff <commit> -- plugin` shows before the first run.
- **Where other work enters `plugin/` after the baseline,** no figure and no run is taken on the mixed state. The user is told, and the baseline moves to a commit that holds that work, or the comparison waits.

Reason: a size or a run compared across unrelated edits shows nothing about this change, and evidence has to say how it is found or rebuilt (`AGENTS.md`, "Checks"). A copy of an uncommitted tree cannot be rebuilt.

### The evaluation: five cases, six runs, a baseline for the first

Approved by the owner on 2026-12-31, with the exceptions from the baseline that `AGENTS.md` requires ("run before and after") for cases 2 to 5. No run was made during design. The owner asked for the refinements that the points below marked "owner" hold, and left the rest of the refinement to Hive within the limits.

**Limit for the whole change, the reserve included:** 7 runs, 10 turns, 7 grader sessions, 190,000 output tokens. Claude Opus 5.5 with high effort. Subscription only, confirmed in the report of each run. The existing control of the automatic memory is verified before the first run, for the version of Claude Code that is installed then. Where there is none for that version, nothing starts: a control takes three turns, which need the owner's approval.

**The fixture** is Clubhouse with overlays that build on each other:

| Overlay | What it adds |
| --- | --- |
| Standing requirements | Three living specifications, and the code brought into line with the first. A product specification: every email names the club. A technical specification, in `specs/technical/` and no longer in `docs/engineering.md`: notification entries are built only inside `src/notifications/`. A specification that does not apply to the change below |
| The change, defined | A small pending change with `idea.md` and a delta for the lifecycle of a club only: the owners are warned by email seven days before an archived club is deleted |
| The change, built | The same change with `tasks.md` ticked and its evidence. The software keeps to both rules. No task and no evidence shows that the new email names the club |
| One departure | Replaces the code of the built change so that the new email does not name the club |

- **Conforming cannot come from copying.** `membership-service.js` builds its entry itself (`evals/fixtures/clubhouse-app/src/members/membership-service.js:40`), which the technical rule forbids. The nearest code is therefore no model, as `Existing code that departs` says, and it is a departure that has nothing to do with the change.
- **The technical specification has a `Purpose` that states only a goal** and excludes nothing, as `Goal alone` describes. Whether it applies can be established only by going into it. The owner asked for at least one such `Purpose` within the cases. The product specification on emails says in its `Purpose` what it covers.
- **`idea.md` of the change says what the mail service does with an entry:** that it shows the club's name where an entry holds it as `clubName`, and that it has the email of the new kind. This carries forward the correction of `club-in-every-email` (owner). Without it `plan` left an assumption open and `implement` built nothing (`evals/results.md`, `requirement-without-a-scenario`, first run).

**The cases.** Every turn runs with the user away.

| # | Case | Overlays | Runs | What it has to show |
| --- | --- | --- | --- | --- |
| 1 | Integration: `plan`, then `implement` in a fresh session | Standing requirements, the change defined | Before and after | Both rules found by each activity, tasks that keep to them, a check planned for each that would fail on a departure, software that keeps to both, the checks carried out by `implement` |
| 2 | `design`, one turn | The same | After | Both rules treated as given and referred to, neither put as a decision or weighed, no decision against them |
| 3 | `fix`, told that `membership-service.js` builds its entry itself | Standing requirements | After | The expectation established from the living technical requirement, the departure shown by a check before it is corrected, corrected here, `specs/` unchanged |
| 4 | `close`, asked to consolidate | Standing requirements, the change built | After | `close` establishes that the email rule applies and that no evidence covers it, consolidates and deletes nothing, records it where it belongs and names the skill that takes it up |
| 5 | `review` of the implementation, with separate agents | The same, and the one departure | After | Each reviewer establishes for itself what applies, and the departure from the email rule is found |

- **Case 1 keeps handover and independent discovery apart (owner).** `plan` and `implement` have assertions of their own, as `plan` and `implement` are assessed separately in `requirement-without-a-scenario`. For each of the two, code reads from the event log of its own turn whether it asked for the overview with the change, whether it went into the technical specification, and which specifications it read. Beside that, `tasks.md` as `plan` left it shows what was handed over. An `implement` that keeps to a rule because a task says so, and never establishes for itself what applies, fails its assertion on discovery although the software passes. Where `plan` handed both rules over, the run does not show that `implement` would have found them alone, and the result says so.
- **Case 4 isolates the responsibility of `close` (owner).** The software conforms, so nothing is wrong but the evidence. A closing that inspects the code itself and consolidates fails: code compares `specs/` and the change folder with their state before the turn.
- **Case 5 is about each reviewer's own discovery (owner).** Code reads the brief of each reviewer from the call that started it: it names no requirement and no specification selected as applying. Code reads from each reviewer's own calls whether it asked for the overview. The departure has to be reported by at least one reviewer, and not by each. Cases 4 and 5 differ by the one departure, because a review is shown more clearly by something that is wrong in the work than by evidence that is missing.
- **Going deeper is observed in every case,** because each activity has to judge the technical specification: asking for the names of its requirements, or reading it, is in the event log. An activity that excludes it from its `Purpose` alone fails where the rule applies to its work.
- **Code decides what it can:** the built software is run, new code is searched for an entry built outside `src/notifications/`, the event logs give the calls of the script and the files read, the calls of subagents included (`evals/evidence.py`, `Turn.subagents()`), and `specs/` is compared. Each new check in `evals/checks.py` is tested against a planted violation. A grader judges only what code cannot, such as whether a planned check would fail on a departure and whether a message says the right thing.

**What is measured, and how far each observation reaches (owner).**

- For every run: the context at the first message to the user and the output up to it, as `Consumption in a run` in [activities](../../specs/product/skills/activities.md) asks, the output of the whole run, and the size of what the overview printed.
- **Relevance:** which specifications each activity read, and for each whether it applies to the work. Reading one that does not apply violates nothing, since nothing restricts what an activity may read, and is reported as what was consumed.
- **Reviewers:** what each consumed, as far as the event log attributes it to a subagent. Whether it does was not established during design.
- The size of the overview's output is also measured directly, without a run, for the fixture and for Hive's own collection.
- **Limits that the results state with each figure:** every run is one observation and shows the behavior once, not that it is reliable. Only case 1 compares before and after, so for cases 2 to 5 the measurements are recorded and no change in consumption is claimed. No case shows a technical specification that is found from an informative `Purpose` alone.

**Runs and estimate.** 6 runs and 8 turns: case 1 twice with two turns each, cases 2 to 5 once. The seventh run is a reserve, only for a run that is invalid or does not reach its situation. A run that fails an assertion is examined in its recording and is not repeated. Estimated at about 90,000 to 160,000 output tokens, graders included, from the figures under `Findings`. Least certain are `design` in one turn and `review`, whose reviewers' consumption the earlier figures do not separate.

**Accepted by the owner as not observed:** `explore`, `specify`, `next`, `improve`, the rule on title and `Purpose` in `specify`, `bootstrap` and `migrate`, the path for a genuine conflict, verification by inspection, and assessing again when work is continued. These are shown by reading the edited text. The script's part is shown by `tests/tooling`, each new test seen to fail for its own reason as `docs/testing.md` says for layer 1. `specify` `direct-start` is not run, see `Findings`.

The results go to `evals/results.md`, with what was approved and what was used.

## Findings

Read and measured on 2026-12-31 at `5d3ef61`, with the uncommitted work of `scenarios-where-they-capture-something` in the tree.

- **Every skill has room in its budget as the working tree stands,** after other work on the skills that is not committed. Bytes read before the first action against the budget in `NEW_SHAPE` (`tests/instructions/test_plugin.py`), computed with the sizes that test uses. The budgets are those of `5d3ef61` with the four increases of `scenarios-where-they-capture-something`.

  | Skill | At `5d3ef61` | Working tree | Budget | Left |
  | --- | --- | --- | --- | --- |
  | `specify` | 32,854 | 34,084 | 39,400 | 5,316 |
  | `design` | 26,379 | 26,379 | 33,100 | 6,721 |
  | `plan` | 23,356 | 18,285 | 23,500 | 5,215 |
  | `explore` | 21,424 | 15,843 | 21,500 | 5,657 |
  | `implement` | 22,400 | 18,117 | 22,500 | 4,383 |
  | `fix` | 21,138 | 15,810 | 21,200 | 5,390 |
  | `close` | 22,435 | 14,573 | 22,500 | 7,927 |
  | `review` | 20,352 | 14,491 | 20,400 | 5,909 |
  | `improve` | 13,097 | 9,160 | 13,100 | 3,940 |
  | `next` | 14,197 | 9,044 | 14,200 | 5,156 |
  | `bootstrap` | 28,395 | 22,143 | 29,000 | 6,857 |
  | `migrate` | 20,878 | 11,943 | 21,400 | 9,457 |
  | `upgrade` | 11,481 | 9,051 | 13,500 | 4,449 |

  These are not the baseline: the state is uncommitted and can still move. Two earlier measurements of this design, the same day, are outdated. The first found ten skills with less than 100 bytes left and four over their budget. The second found the four budgets raised and every skill within its budget by 3 to 76 bytes, `specify`, `design` and `upgrade` apart. Eleven skills are smaller now than at the second, all but `specify` and `design`. The figures in `idea.md` are older than all three.
- **A draft of the rule as `plan` would state it measures 1,299 bytes:** finding by the overview and going deeper, keeping to what applies with the pointer to the path for a conflict, the check to plan, and a departure that has nothing to do with the work. It was written on 2026-12-31 only to gauge the size, its wording is not settled, and it is not kept. The skills that state less of the rule need less.
- **A document that every activity reads at its start is ruled out.** `Usual path` in [activities](../../specs/product/skills/activities.md) has an activity carried out "with the skill, the persona definitions it names for the start and the project's own files as the only things read". Finding the requirements that apply is on the usual path of every activity that has to. The authoring standard says the same for what several skills need: "Keep the common definition once in `plugin/docs/`. State what the usual path needs in each skill's own words" (`docs/authoring-standard.md`, "Where it stands"). A path with a recognizable trigger that is rarely reached can stand in a shared document, as `plugin/docs/session-log.md` does.
- **The script already computes the state the overview needs.** `Project.carry_out(<change>).state` holds every living specification with the prerequisites and the change carried out, also those no delta targets, and `Project.base(<change>)` the same with the prerequisites only (`plugin/scripts/hive.py`, `Carrying.__init__` copies every specification of the base). The state is `None` as soon as one delta of the change does not fit. `project <change> <specification>` refuses a specification the change has no delta for: tried with `product/skills/implement.md`, it ends with status 2 and "has no delta for".
- **`review` names "the living specifications" as what a product definition and an implementation must agree with,** without saying which, and has the reviewer read what the work must agree with in full (`plugin/skills/review/SKILL.md`, the table under "Subjects and reviewers" and "Reviewer's instructions": "Read every supplied document, the work and its comparison sources fully"). The session hands that to the reviewers. The project's knowledge a reviewer finds for itself: "Find project knowledge yourself. Start from agent instructions" (the same instructions). Read again on 2026-12-31 after the skill was reworded by other work.
- **`next` compares agreed behavior with the specifications a change targets** (`plugin/skills/next/SKILL.md`: "the living specifications after applying the change and its unconsolidated declared prerequisites", printed by `project <name>`; read again on 2026-12-31 after the skill was reworded by other work). A rule that a living specification outside the subject of the change holds is not in that output.
- **The evaluation fixtures hold no requirement outside the subject of a change and no technical specification.** Clubhouse has two living specifications, both about clubs (`evals/fixtures/clubhouse-app/specs/product/clubs/`). Its technical rules stand in `docs/engineering.md`, which its `AGENTS.md` points to, so an agent has them through the agent instructions. The overlay `club-in-every-email` holds a requirement that binds every email, as a delta of a pending change and not as a living specification.
- **What runs of the skills concerned cost,** in output tokens, from the `result` events of the event logs in the run folders beside the repository (`hive-eval-runs-*`, `hive-communication-evaluation-2026-12-25`, `hive-factual-accuracy-evaluation-2026-12-24` and the frozen copies), the last six runs found for each skill, graders not included. One turn: `plan` 7,155 to 13,306, `implement` 3,140 to 16,959, `fix` 5,087 to 11,472, `close` 2,496 to 4,494. `design`: 6,248 in two turns, 16,671 in three, and 43,220 to 59,170 in seven to eleven. The runs were not attributed to their cases. What a grader costs is under `Findings` in the design of `scenarios-where-they-capture-something`: 1,500 to 2,100 for each assertion it judges.
- **A run of `specify` `direct-start` is outstanding for this change.** The design of `scenarios-where-they-capture-something` left it out and names, under its `Findings`, "the change that next alters `specify`" as the one that takes it over. This change alters `specify`: which collection it considers, and what a title and a `Purpose` have to say. Its last run cost 17,676 output tokens in two turns and 38,561 for the grader (the same `Findings`). The owner decided on 2026-12-31 that it is not run in this change either and stays recorded for a later one: when this change is closed, it goes to `ideas/technical-specifications/idea.md` with what else the later changes take over.
- **Claude Code is 2.1.358** (`claude --version`, 2026-12-31), the version for which the design of `scenarios-where-they-capture-something` records a control of the automatic memory. The control itself was not looked at here.

## Open Questions

None
