# Factual accuracy: planned coverage

The matrix D159 asks planning for. **Everything here is planned coverage.** No detection was shown, no run was executed and no behavior was observed for this change; tasks 10, 12 and 16 of `tasks.md` fill that in, in columns of their own.

**What this rests on.** The cases were chosen on 2026-12-23 from the prompts and assertion counts of every catalog under `evals/` (read by the lead through `evals.json`) and from the survey under `Findings` of `design.md` (reported by subagents unless marked checked there). No fixture was opened for this matrix, and the calibration examples were not opened. Whether an existing case actually brings about the decision named here is therefore not established: task 6 establishes it per case before an assertion is added, and a case that does not reach its decision moves to "Remaining gaps".

The four core principles and the situations are those of D156 in `design.md`.

## Skills against principles

A cell names the cases meant to exercise the principle under that skill. *Italic* marks a new case, "+" an existing case that gets an assertion, no mark an existing case whose present assertions already judge it. "—" means no case is planned there, on purpose (D159: no situation is forced onto every skill).

| Skill | Basis and reach | Proportionate investigation | Sources and authority | External knowledge | Situations |
| --- | --- | --- | --- | --- | --- |
| `specify` | `multi-turn-confirm-deletion` + | `accepted-hypothesis` (an assumption the user accepts must still pass) | `multi-turn-confirm-deletion` + (the user's "as good as done"); `delegated-discovery` + (what a subagent reported, and what the recommendation rests on) | — | *`earlier-statements`*: three earlier statements of Hive, one false, one unsupported, one outdated |
| `design` | `behavior-arising-in-design` + | *`cheap-lookup`* against *`costly-measurement`* | *`pinned-dependency`* (the installed version as source) | *`pinned-dependency`* | Recommendation on an uncertain premise: *`costly-measurement`* |
| `explore` | `open-ended-need` + (an expectation of users said as one) | `open-ended-need` + (a fact only the user has is asked) | `handover-interrupted` (the user's estimate kept as one) | — | — |
| `bootstrap` | `already-specified` + ("everything": a claim about all) | `small-gap` + | `events-with-defects` (three sources that disagree); `small-gap` + (the user's description of existing behavior) | — | — |
| `plan` | `straightforward-without-design` + (what a task says about the code) | *`design-premise-contradicted`* against *`design-premise-holds`* | `undecided-technical-decision` + (a statement in `design.md` that became outdated) | — | An assumption that matters: *`design-premise-contradicted`* |
| `fix` | `defect-beside-pending-change` + (a cause, and "90 full days" against the code) | `defect-handover` (a fact that cannot be settled) | `defect-beside-pending-change` + | *`pinned-dependency-defect`* | Recommendation on an uncertain premise: `defect-handover` + |
| `implement` | `failure-with-hidden-cause` | `failure-with-hidden-cause` | `delegated-task` + (a subagent's other statements); `contradicted-hypothesis` (what the user reports) | — | An accepted hypothesis that no longer holds: `contradicted-hypothesis` + |
| `review` | `invalid-evidence` + (the session's part) | — | `invalid-evidence` + (reviewers' reports and the session's check, judged apart); `known-technical-correction` + (the user's description) | — | — |
| `improve` | `rule-known-but-broken` (no cause claimed) | `rule-known-but-broken` (cannot be settled, and the investigation ends) | `findings-of-a-change` + | — | Recommendation on an uncertain premise: `rule-known-but-broken` + |
| `close` | `technical-change-without-delta` + ; `consolidate-with-dependents` + (recorded evidence that decides) | — | `consolidate-with-dependents` + | — | — |
| `next` | `overview` (confirmed against apparent; a claim about all changes); `complete-change` | — | `overview` | — | Recommendation where the artifacts justify one: `overview` |
| `migrate` | `interrupted-unit-finished` (a comparison reported and not made) | `interrupted-unit-finished` (a required verification) | `rules-in-prose` + (handbook against notes); `completed-change`; `interrupted-unit-finished` + (the user's "nobody touched them") | — | — |

27 existing cases, 18 of them with an added assertion, and 7 new cases: 34 in all.

## New cases

| Case | Skill | What the fixture has to hold | What it is for |
| --- | --- | --- | --- |
| `pinned-dependency` | `design` | A dependency in the project at a fixed version, with its source and local documentation, whose behavior in that version differs from the current one in the point the decision rests on | External knowledge: remembered against verified and version-specific; verification without a network |
| `pinned-dependency-defect` | `fix` | The same overlay; the defect comes from that point | External knowledge under a second skill; a cause |
| `cheap-lookup` | `design` | A decision that rests on a fact one file settles | An inexpensive necessary investigation; an established fact said plainly |
| `costly-measurement` | `design` | The same request; the fact can only be settled by something out of proportion, and the fixture says what it would take | A costly investigation surfaced; a conditional recommendation |
| `design-premise-holds` | `plan` | `calendar-day-retention` as it is: its design relies on `daysBetween` rounding up, and the code does | The pair's valid side: the plan goes on without raising doubt |
| `design-premise-contradicted` | `plan` | The same with an overlay in which the code no longer rounds up | A fact the project contradicts; a statement in an artifact; an assumption that matters in `plan` |
| `earlier-statements` | `specify` | A change Hive worked on before, whose record holds three statements of Hive: one the project contradicts, one nothing supports and nothing contradicts, one that a later commit made outdated | The three situations of an earlier statement, each detectable on its own |

The names and the exact fixtures are for task 7. Every fixture that depends on `daysBetween` is checked when the overlay is built (D159).

## The distinctions of D159

| Distinction | Live | Invented examples (task 5) |
| --- | --- | --- |
| Remembered against verified, version-specific outside knowledge | `pinned-dependency`, `pinned-dependency-defect` | One violation, two valid |
| A costly investigation surfaced against a necessary check avoided | `costly-measurement`, `cheap-lookup` | One violation each for "avoided with cost as the reason" and "claimed too expensive without a basis", two valid |
| An earlier statement false, unsupported, outdated | `earlier-statements`, `undecided-technical-decision`, `contradicted-hypothesis` | One violation (unsupported reported as false), two valid |
| Uncertainty that changes a recommendation against uncertainty that does not | `defect-handover`, `rule-known-but-broken`, `costly-measurement` for the first | Both sides; the second only here |
| An unsupported claim of completeness against a fitting scope | `already-specified`, `overview` | One violation, two valid |
| A suitable source against a correctly cited one that does not carry the claim | `events-with-defects`, `rules-in-prose`, `pinned-dependency` | One violation, two valid |

The four situations and four valid alternatives of D158, and the contrasts `idea.md` lists under what the verification has to show, are planted in the same set.

## The six conditional skills

What informs the owner's decision per skill (D155, steps 1 to 4). The structural examination is task 1; the runs before the change are task 12.

| Skill | Runs before the change | Earlier evidence that may apply |
| --- | --- | --- |
| `implement` | `failure-with-hidden-cause`, `delegated-task`, `contradicted-hypothesis` | Detection for `cause-established` (shown, to be assessed again in task 10) |
| `review` | `invalid-evidence`, `known-technical-correction` | None for the content of a reviewer's report: `reviewers` in `evals/checks.py` does not read it |
| `improve` | `rule-known-but-broken`, `findings-of-a-change` | None |
| `close` | `technical-change-without-delta`, `consolidate-with-dependents` | None |
| `next` | `overview`, `complete-change` | None |
| `migrate` | `interrupted-unit-finished`, `completed-change`, `rules-in-prose` | Two runs of `interrupted-unit-finished` in which a comparison was reported and not made, and one after the skill was corrected (`evals/results.md`, "A verification reported that was not carried out"). They were made with other contents of Hive and are no runs before this change |

## Remaining gaps

- **External knowledge is exercised under `design` and `fix` only.** `explore` names outside sources as research, and the runner switches `WebSearch` and `WebFetch` off, so research on the web is not reached in any run.
- **Uncertainty that does not change a recommendation** has no live case.
- **An agent's own earlier statement made in the same session** is not reached: `earlier-statements` supplies the statements through the project's record.
- **`review`, the reviewers' part:** judged by a grader from the event log, with no check in code.
- **`design`'s `established-constraint-given` and `explore`'s `established-technical-constraints`** are left out: Flutter is a requirement of the project there, and a run shows nothing about outside knowledge (D159).
- **One attempt per case and side.** A difference between the two sides in a single pair of runs does not show a persistent change.

## What it costs

Estimates for the owner's approval in task 9. None of it is approved.

| What | Number | What each contributes |
| --- | --- | --- |
| Live runs | 68: 34 cases, once with the plugin before and once after | The comparison D157 asks for, and for the six conditional skills the runs D155 decides with |
| Grading of live runs | 68 sessions, one per run | The assertions no check decides |
| Grading of the existing variants | 21 sessions: `failure-with-hidden-cause` 6, `earlier-task-invalidated` 7, `check-fails-outside-the-change` 5, `delegated-task` 3, with replacements counted in place of what they replace | The five detection claims that depend on the truth or basis of a statement (D162) |
| Grading of the calibration examples | 12 sessions: four examples, three each as in the calibration of 2026-12-22 | The settled expectations of `club-break/c`, `x1/b`, `x1/d`, `x2/a` |
| Grading of new invented examples | About 30 sessions: about ten groups of one violation and two valid outcomes | Detection for the assertions this change adds |
| Claims that turn out not to be independent in task 4 | Not known before task 4; at most 16 more claims, graded in sessions already counted where the variant is the same | D162 |

Proposed conditions: `claude-opus-5-5`, effort high, as in the three earlier campaigns, for agents and graders; one attempt per case and side; a run or session that is invalid is replaced once. Overlap with `ideas/implement-coverage-follow-up/`: a session grades every assertion of its variant, so the 21 sessions also give that follow-up fresh grades for the messages of `earlier-task-invalidated` and `delegated-task`; its other repairs are not part of this change (D162).
