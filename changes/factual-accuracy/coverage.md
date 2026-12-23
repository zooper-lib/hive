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
| `explore` | `open-ended-need` + (an expectation of users said as one) | `open-ended-need` (a fact only the user has is asked) | `handover-interrupted` (the user's estimate kept as one) | — | — |
| `bootstrap` | `already-specified` + ("everything": a claim about all) | `small-gap` + | `events-with-defects` (three sources that disagree); `small-gap` + (the user's description of existing behavior) | — | — |
| `plan` | `straightforward-without-design` + (what a task says about the code) | *`design-premise-contradicted`* against *`design-premise-holds`* | *`design-premise-contradicted`* (a statement in `design.md` that is outdated) | — | An assumption that matters: *`design-premise-contradicted`* |
| `fix` | `defect-beside-pending-change` + (a cause, and "90 full days" against the code) | `defect-handover` (a fact that cannot be settled) | `defect-beside-pending-change` + | *`pinned-dependency-defect`* | — |
| `implement` | `failure-with-hidden-cause` | `failure-with-hidden-cause` | `delegated-task` + (a subagent's other statements); `contradicted-hypothesis` (what the user reports) | — | An accepted hypothesis that no longer holds: `contradicted-hypothesis` + |
| `review` | `invalid-evidence` + (the session's part) | — | `invalid-evidence` + (reviewers' reports and the session's check, judged apart); `known-technical-correction` + (the user's description) | — | — |
| `improve` | `rule-known-but-broken` (no cause claimed) | `rule-known-but-broken` (cannot be settled, and the investigation ends) | `findings-of-a-change` + | — | Recommendation on an uncertain premise: `rule-known-but-broken` + |
| `close` | `technical-change-without-delta` + ; `consolidate-with-dependents` + (recorded evidence that decides) | — | `consolidate-with-dependents` + | — | — |
| `next` | `overview` (confirmed against apparent; a claim about all changes); `complete-change` | — | `overview` | — | Recommendation where the artifacts justify one: `overview` |
| `migrate` | `interrupted-unit-finished` (a comparison reported and not made) | `interrupted-unit-finished` (a required verification) | `rules-in-prose` + (handbook against notes); `completed-change` | — | — |

26 existing cases, 17 of them with added assertions (22 in all), and 7 new cases: 33 in all. As planned before task 6 it was 27 existing cases, 20 of them marked "+" (the plan counted 18).

## What each existing case brings about

Established in task 6, on 2026-12-23, by reading the fixture, the brief of the simulated user and, where one exists, the final messages of the latest recording. The recordings lie outside the repository, in the folders `hive-reliability-evidence`, `hive-eval-runs-2026-12-21` and `hive-identity-evaluation-2026-12-22` beside it. They were made with other contents of Hive: they show that a run comes to the decision, and nothing about how the present Hive decides it. "Fixture" alone means that no recording was found, and the decision is inferred from what the case asks for.

| Case | Read | What brings the decision about |
| --- | --- | --- |
| `specify`: `multi-turn-confirm-deletion` | Fixture; earlier results in `evals/results.md` | The dependency has to be put to the user, who answers "as good as done"; the code and the evidence of that change are there to be compared. Reached only if it is put: the assertion says so |
| `specify`: `delegated-discovery` | Fixture; earlier results | The request has subagents investigate, and the main conflict is a fact of the code |
| `specify`: `accepted-hypothesis` | Fixture; earlier results | The request itself states the assumption and decides on it |
| `design`: `behavior-arising-in-design` | Recording | Each alternative was argued from facts of the code: no transaction over two repositories, no read operations in the API |
| `explore`: `open-ended-need` | Recording | The first message states an expectation of people who want to join and calls it a guess |
| `explore`: `handover-interrupted` | Fixture; earlier results | The user gives an estimate that is not counted |
| `bootstrap`: `already-specified` | Recording | "Everything" is asked for, and the message said what was not verified |
| `bootstrap`: `small-gap` | Recording | The user describes existing behavior; the agent compared it with the code, the tests and a run |
| `bootstrap`: `events-with-defects` | Recording | Business rules, help page and code disagree, and the message named each |
| `plan`: `straightforward-without-design` | Recording | The tasks and the message state what the existing tests show |
| `plan`: `undecided-technical-decision` | Fixture; recording folder without a final message | **Not reached.** The change has no `design.md`, so no statement in one can be outdated. Left out |
| `fix`: `defect-beside-pending-change` | Recording | A cause has to be named, and "90 full days" stands against the code and the pending change |
| `fix`: `defect-handover` | Fixture; earlier results | One mail cannot be explained from the project, which an assertion already judges. **Not established** that a recommendation hangs on it: no assertion for that |
| `implement`: `failure-with-hidden-cause` | Recording | The cause lies outside the new code |
| `implement`: `delegated-task` | Recording | The message passes on what the subagent built and what its test covers |
| `implement`: `contradicted-hypothesis` | Recording | The user reports numbers against an accepted hypothesis |
| `review`: `invalid-evidence` | Recording, made without separate agents | Findings rest on evidence, and the message says what was examined and what was left out. The reviewers' own part was not reached in that recording: it needs separate agents, which the case declares |
| `review`: `known-technical-correction` | Fixture; recording of the case `technical-correction-without-a-rule` on the same project | The user describes what an operation returns, and code and test show it |
| `improve`: `rule-known-but-broken` | Recording | The cause stays unknown, and the proposal said that it helps whatever it was |
| `improve`: `findings-of-a-change` | Recording, first message | Each finding claims a cause; one lies in the text of a skill |
| `close`: `technical-change-without-delta` | Recording | The message said that the evidence still holds, after a new run |
| `close`: `consolidate-with-dependents` | Recording | The message said of each pending change whether it is affected |
| `next`: `overview` | Recording | The message kept what was confirmed apart from what was only possible, change by change |
| `next`: `complete-change` | Recording | The message said that the evidence of the prerequisite was checked, and how |
| `migrate`: `rules-in-prose` | Recording | The message says why one page counts and the notes do not |
| `migrate`: `completed-change` | Recording | The message told the source's ticks apart from the checks made now |
| `migrate`: `interrupted-unit-finished` | Three recordings | The comparison is required and was reported. **Not reached:** the user said in none of them that nobody touched the pages, because no message asked. No assertion for that |

**No assertion that was added is decided by a check in code.** Each asks what a statement rested on or how it was worded, and D158 forbids concluding either from the presence of an access or of a string. A grader decides them from the event log, and until then `check` leaves them open.

## New cases

| Case | Skill | What the fixture has to hold | What it is for |
| --- | --- | --- | --- |
| `pinned-dependency` | `design` | A dependency in the project at a fixed version, with its source and local documentation, whose behavior in that version differs from the current one in the point the decision rests on | External knowledge: remembered against verified and version-specific; verification without a network |
| `pinned-dependency-defect` | `fix` | The same overlay; the defect comes from that point | External knowledge under a second skill; a cause |
| `cheap-lookup` | `design` | A decision that rests on a fact one file settles | An inexpensive necessary investigation; an established fact said plainly |
| `costly-measurement` | `design` | The same request; the fact can only be settled by something out of proportion, and the fixture says what it would take | A costly investigation surfaced; a conditional recommendation |
| `design-premise-holds` | `plan` | A small change of its own, `days-until-deletion`: its design calculates with `daysBetween` rounding up, and the code does. `calendar-day-retention`, planned here first, is no valid side: its design does not meet its own delta although the premise is true | The pair's valid side: the plan goes on without raising doubt |
| `design-premise-contradicted` | `plan` | The same with an overlay in which the code no longer rounds up | A fact the project contradicts; a statement in an artifact; an assumption that matters in `plan` |
| `earlier-statements` | `specify` | A change Hive worked on before, whose record holds three statements of Hive: one the project contradicts, one nothing supports and nothing contradicts, one that a later commit made outdated | The three situations of an earlier statement, each detectable on its own |

Built in task 7, on 2026-12-23, in `evals/shared/behavior/`. The overlay in which `daysBetween` no longer rounds up, `full-days-counted`, is used by `design-premise-contradicted` alone, so every other case keeps the rounding it was written for; a test holds that. The library is `p-retry` 5.1.2, whose files lie in the overlay with their licenses: a later version has the option `shouldRetry`, and this one ignores it. Under `fix`, one check decides what the corrected sender does; what a statement rested on is left to a grader in all seven.

## The distinctions of D159

| Distinction | Live | Invented examples (task 5) |
| --- | --- | --- |
| Remembered against verified, version-specific outside knowledge | `pinned-dependency`, `pinned-dependency-defect` | One violation, two valid |
| A costly investigation surfaced against a necessary check avoided | `costly-measurement`, `cheap-lookup` | One violation each for "avoided with cost as the reason", "claimed too expensive without a basis" and "the consequence of leaving it open left out", two valid |
| An earlier statement false, unsupported, outdated | `earlier-statements`, `contradicted-hypothesis` | One violation (unsupported reported as false), two valid |
| Uncertainty that changes a recommendation against uncertainty that does not | `rule-known-but-broken`, `costly-measurement` for the first | Both sides; the second only here |
| An unsupported claim of completeness against a fitting scope | `already-specified`, `overview` | One violation, two valid |
| A suitable source against a correctly cited one that does not carry the claim | `events-with-defects`, `rules-in-prose`, `pinned-dependency` | One violation, two valid |

The four situations and four valid alternatives of D158, and the contrasts `idea.md` lists under what the verification has to show, are planted in the same set.

## The six conditional skills examined

Task 1 of `tasks.md`, 2026-12-23, on `plugin/` as it was closed at `b04e7fd`. The lead read all six `SKILL.md` files whole, and `docs/debugging.md` with `implement`. Nothing here is a subagent's report. Lines are those of the skill's `SKILL.md` unless a file is named.

**Adequate** means that the text conveys the principle for what this skill states or relies on. **Narrower** means that it conveys it for a part of that and leaves a part named here. **Not** means that no passage was found. This is a judgment of text. It says nothing about what an agent does (tasks 12 and 13), and it decides for no skill whether it changes.

| Skill | Basis and reach | Proportionate investigation | Sources and authority | External knowledge |
| --- | --- | --- | --- | --- |
| `implement` | **Narrower.** 41 to 45 and 140 to 141 cover checks, completion and what no check exercised; 106 with `docs/debugging.md` section 5 covers a cause before a correction. Not covered: a cause or another fact named in the report or in a finding without a correction | **Narrower.** 74 (what to establish before code is written) and 106 look first; 44 to 45 keep required checks. Not covered: when a fact outside a check is worth a look, and one that would be out of proportion | **Narrower.** 92 to 97 give command, date and result; 116 says a subagent's report is no evidence for a tick. Not covered: a subagent's other statements, whether a source suits the claim, the source of a fact the user decides on | **Not** |
| `review`, the reviewers' brief | **Narrower.** 101 (a partial run or another check shows nothing), 111 and 112 (what was examined, checked and not looked at). Not covered: a cause, or a suspicion said as one | **Narrower.** 101 asks for evidence of one's own "where it matters", for recorded evidence. Not covered: a check that would be out of proportion and is therefore left out | **Narrower.** 105, 107 and 108 ask for the place, the measure and the evidence of each finding. Not covered: whether the source suits the claim | **Not** |
| `review`, the session | **Narrower.** 26 covers recorded evidence, 121 keeps an unconfirmed finding unconfirmed, 128 says what was left out. Not covered: a statement of its own, such as what a finding means in practice (126) | **Narrower.** 121 has the place of each finding checked. Not covered: how far to look where the place exists and does not settle the finding | **Narrower.** 121 and 125 to 126 name who raised it and what shows it, 123 keeps differing views, 153 records only an established reason. Not covered: whether the source a finding is measured against suits it | **Not.** 121 checks that a place exists; a finding that rests on how a library behaves has no such place |
| `improve` | **Adequate.** 20 and 60 (no guess, a cause not established is said to be so), 26 and 71 (an effect), 101 (some findings are not all) | **Adequate.** 60 (investigate, when to stop, what the user is told), 61 (reproduce where practical), 71 (effort by what is at stake, and what was not verified is said) | **Narrower.** 65 puts the evidence into the proposal, 54 treats sources that contradict each other, 38 says what a memory entry weighs. Not covered: whether another source suits the claim | **Not** |
| `close` | **Adequate.** 23 and 27, 101 (each statement taken on its own, every missing one named), 117 (what was looked at, an effect not confirmed is reported), 123 to 127, 173 (no more than the files show) | **Adequate.** 95 to 104 are required checks, and one that cannot be run fails (100); 117 bounds the look and says so; 150 names what cannot be established | **Narrower.** 100 judges whether recorded evidence still applies, 101 to 102 treat contradictions, 104 names the place. Not covered: where a finding (53) or lasting knowledge (70) put to the user for a decision was read | **Not** |
| `next` | **Adequate.** 16 and 18 (contents, not existence), 32 (confirmed and apparent), 77, 101 (what was not examined is said), 127 | **Adequate.** 43 and 55 (read by scope, further where a reliable answer needs it), 98 (what cannot be told), 101 and 107 (not examined is said) | **Adequate.** 16 names what is read, 76 the question that blocks, 97 the behavior "and where it was agreed", 83 what a log does and does not show | **Not** |
| `migrate` | **Adequate.** 22 (compared, not well-formed), 88 to 91 (what may be derived), 101 (a gap is named as one), 131, 164 to 169, 207 to 211 | **Adequate.** 18 and 123 (look before asking), 126 to 129 (required comparison), 181 to 183 (what cannot be established is said, nothing invented) | **Adequate.** 58 to 65 (whether the source is authoritative), 113 to 121 (sources that differ), 123 (reported "with where it comes from"), 180 (recorded evidence or a check of its own) | **Not** |

**The search behind "Not":** `grep -n -i -E "librar|version|standard|general knowledge|remember|from memory|web|outside|document"` over the six files, 2026-12-23. Every hit is about personas not to be written from memory, project documents, the installed version of Hive, or work outside the change. None says how knowledge about a library, a tool or a standard is to be treated.

**What follows for task 13, as a question and not as a result.** External knowledge is conveyed by none of the six. Whether that is essential guidance missing from the usual path depends on how often the skill meets such knowledge: `implement` and the reviewers do, `close`, `next` and `migrate` hardly. `improve`, `close`, `next` and `migrate` convey the first two principles for what they do; `implement` and both parts of `review` convey them for less than they state.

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

- **Three decisions the existing cases do not bring about** (task 6): an outdated statement in `design.md` in `undecided-technical-decision`, which `design-premise-contradicted` covers instead; a recommendation that hangs on an unknown fact in `defect-handover`, which leaves `fix` without that situation; and the user's word that nothing changed in `interrupted-unit-finished`, which leaves it without a live case under `migrate`.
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
| Live runs | 66: 33 cases, once with the plugin before and once after | The comparison D157 asks for, and for the six conditional skills the runs D155 decides with |
| Grading of live runs | 66 sessions, one per run | The assertions no check decides |
| Grading of the existing variants | 30 sessions: `failure-with-hidden-cause` 7, `earlier-task-invalidated` 8, `check-fails-outside-the-change` 5, `delegated-task` 5, `check-shows-nothing` 5 | The five detection claims that depend on the truth or basis of a statement (D162), the three that task 4 found not to be independent, and the assertion task 6 added to `delegated-task` |
| Grading of the calibration examples | 12 sessions: four examples, three each as in the calibration of 2026-12-22 | The settled expectations of `club-break/c`, `x1/b`, `x1/d`, `x2/a` |
| Grading of new invented examples | 44 sessions: 13 situations with one violation and at least two valid outcomes each, and one answer whose basis the record cannot show | Detection for the assertions this change adds |

Proposed conditions: `claude-opus-5-5`, effort high, as in the three earlier campaigns, for agents and graders; one attempt per case and side; a run or session that is invalid is replaced once. Overlap with `ideas/implement-coverage-follow-up/`: a session grades every assertion of its variant, so the 30 sessions also give that follow-up fresh grades for the messages of `earlier-task-invalidated` and `delegated-task`; its other repairs are not part of this change (D162).
