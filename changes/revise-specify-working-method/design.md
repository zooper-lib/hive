# Revise specify's working method: design

## Decisions

### The examination comes before the reading

Decided by the owner on 2026-12-29, with his qualifications.

- **The order:** look; examine the change; say how the request is read; write what is decided; settle what is open; the completion review. The work from the three sides and the six asks move before the reading. Five steps remain, so the tests on the number of steps and on "the three sides" in steps 2 and 5 hold as they are (`NEW_SHAPE` and `Specify` in `tests/instructions/test_plugin.py`).
- **The examination adapts** to the information available and to the consequences of an interpretation that may be wrong.
  - An ambiguity that affects the foundation of the whole change, and would make a substantial examination unreliable or wasteful, is clarified first.
  - An open question that affects only part of a requirement or of the change holds up only that part. The independent parts are examined as far as the available information reasonably permits, and the dependent parts when the answer is there.
- **A tentative interpretation may inform the investigation of consequences. It never becomes an established product decision through that investigation.** The reading is agreed before anything is built on it, as Reading of the request [SCN-V7D65S8P5CM7] in `specs/skills/specify.md` requires. Each answer of the examination says what it is: established, and by what; a necessary consequence, and of what; a proposal; or open. The example shows this and attributes nothing to the request that the request does not say.
- **What is written:** a delta holds only what rests on one of the four grounds. A proposal the user has not confirmed and a question stand under `Open Questions`, and a requirement is worded so that it takes no side in them. `idea.md` is written from the examination on, so its template stands where the file is first written.
- **Examined again:** what depends on an answer, a correction or newly found information is examined again, as step 5 asks today. Nothing in the new order removes that.
- **A small change:** one confirmation can suffice, because the reading carries every straightforward point. It is an efficient path, never a requirement and never an upper limit.
- **The trade-off, not validated:** more work before the first message. That the order reduces the points that arrive later is a hypothesis. The evaluation examines both.
- **No automatic return to today's order.** The number of avoidable later points and the cost of the first turn do not decide it alone. The evaluation also considers the completeness and quality of the product definition, overlooked decisions, incorrect assumptions, unnecessary questions, rework, total effort and the user's experience across the whole activity. An improvement can be worthwhile without fewer rounds of conversation.

Not chosen: the reading first unless the change is small, where the agent would judge the size before it has examined the change and a change like the deletion case would stay as it is; and today's order with only the path for small changes repaired.

### The completion review

Decided by the owner on 2026-12-29, with his qualifications. It holds for a change with deltas, and it has to work on today's order of the steps too, because it is measured before the order changes.

- **The state before the review.** The last answer is written, and `Open Questions` is left with nothing under it. A definition that never needed a question reaches the same state. An answer that settles a question in part leaves the question, reworded to what is still open, so the review does not start.
- **The review.** Run `validate <name>` and `project <name>` on the change as it stands and read both results, the projection whole. Check the seven criteria against the files and these results. Where one does not hold, correct what is already established; what needs the user goes under `Open Questions` and is settled like any question.
- **After a correction, all seven criteria are checked again against the resulting state.** Corrections that belong together and are already established can be made together before the review begins again. A full review after every single editing operation is not asked for.
- **A command is repeated only where its input changed:** a delta of the change, `Depends on` in `idea.md` or at an operation, or a specification or change the definition builds on. Both commands read these: `project` builds its state through `carry_out`, `base`, `prerequisites` and `depends_on` in `plugin/scripts/hive.py`, and `depends_on` takes the entries of `idea.md` as well as those at the operations. Another edit to `idea.md`, such as one to `Scope`, leaves both results valid and still calls for the criteria to be checked again.
- **Repeating the review reopens nothing.** A decision or an investigation that remains valid stays as it is. The review checks the resulting state; it does not decide or investigate again what still holds.
- **`None`** is written as an act of its own, after a review found all seven criteria to hold and nothing was edited since. It is never written in the command that runs the checks. No script command writes it.
- **A session that ends in between** leaves the section with nothing under it, and the next session makes the review from the start. **A definition that says `None` and is taken up again** loses `None`, by the question or by removing it, before a delta is changed or a decision recorded.
- **Not validated.** A sentence that only prescribed the order failed in three of three runs on 2026-12-29. That the named state between the last answer and `None` makes agents follow the order is a hypothesis for the first stage of the evaluation. Having the results in time does not show that a contradiction is found.
- **What a recording can establish:** that a command ran, that its result was available, and which edits followed. It cannot by itself establish that the agent substantively reconsidered all seven criteria. The evaluation keeps the two apart.

Not chosen: checking again only what an edit can affect. That judgment fails without a trace in the files.

### Completing a change without a delta

Decided by the owner on 2026-12-29, with his qualifications. The path stays in proportion to such a change.

- **Once the reading is settled, the work goes on at the completion review,** where the skill says "ends here" today. The existing rules on confirmation hold: where the request and the project's knowledge already settle everything, no confirmation is asked for.
- **Four criteria have something to check:**
  - `Scope` and `Exclusions` are stated.
  - The substantive comparison. Where the change claims to restore or preserve particular product behavior, the living requirements `idea.md` names actually support that claim, and nothing in force contradicts it. They are read at the review in place of the projection. Where a declared prerequisite affects that behavior, the comparison takes the requirements as the prerequisite leaves them.
  - The whole criterion on other pending changes: conflicts are recorded in both, dependencies are declared, and there is no cycle. A change without a delta can depend on another change, also for a technical prerequisite, and such a dependency stands under `Depends on` in `idea.md`. A dependency that follows from what is agreed is declared without asking; one that would be a new decision is the user's.
  - No sentence decides how something is built.
- **Three criteria have nothing to check:** the examination of new or changed requirements, their references by ID, and the validation of deltas. No command is run for them.
- **A missing specification is not by itself a gap.** `idea.md` names the living specifications that define the behavior where there are any (Change without a behavioral change [SCN-38HFZN7JNF38] in `specs/skills/specify.md`). A purely technical change that establishes no product behavior stays possible without one, and gets no delta for that reason.
- **A gap is resolved before completion.** Where an agreed behavioral rule is missing from the specifications, ambiguous or contradicted, the definition is not complete. A rule that is already agreed and only missing is written through a delta without the user being asked to decide it again. The user is asked only where a real decision remains.
- **`None`** is written as "The completion review" says.
- **For the evaluation:** the case `no-delta` asserts only the end state, with the user absent. The distinctions above are part of the evaluation strategy: a claim the named requirement supports, a claim it does not support, an agreed rule that is only missing, a technical change without a specification, and a dependency.

Not chosen: a lighter path that writes `None` once `Scope`, `Exclusions` and the named specifications are there. Agreed behavior that the deltas lack [SCN-1DA13YQXCDNZ] makes a definition incomplete where something agreed stands in no delta and no living specification, and only the comparison shows that.

### The examination is established from the files at the review

Decided by the owner on 2026-12-29, with his qualifications. No new persistent record of the examination is introduced.

- **Two purposes.** The early examination discovers the relevant cases, consequences and product decisions. The completion review verifies that the resulting definition accounts for them, including what changed during the discussion.
- **At completion, every new or changed requirement is taken through all six asks against the resulting files and the applicable specifications.** This is how the criterion on the examination is checked. The criterion stays one of the seven.
- **A substantive check of coverage, in proportion to the requirement.** It does not repeat a whole investigation and reopens no settled decision where the existing evidence remains valid. Where it exposes a gap, an inconsistency or an unsupported conclusion, that is investigated further.
- **An answered question is not coverage by itself.** It can explain why a case is irrelevant, excluded or already covered. Where its answer establishes product behavior, that behavior has to stand in the applicable specifications.
- **Continuing a change:** the existing artifacts establish what is settled and what remains to be examined. A valid decision that is recorded is not asked again. Its consequences are reconsidered where later information changed what they rest on.
- **The session log** keeps its conditional use, as `plugin/docs/session-log.md` describes it. It holds no state of the examination.
- **For the evaluation:** it distinguishes substantive coverage from a report that the six asks were performed, and it considers what the completion review costs, especially for larger changes and for reviews repeated after corrections. A recording cannot show by itself that the pass was made substantively. None of the six asks is covered by a case today.

Not chosen: a record in `idea.md` of which asks were examined, since a line can be written without the examination behind it and its need is not established. Not available: the session log as the holder of that state, since it is created only when a substantial activity is interrupted and must never be needed to check the resulting work.

### The points found by reading and the editorial points

Confirmed by the owner on 2026-12-29 as one list, with his qualifications. Decisions 1 to 4 already settle the small-change sentence, `idea.md` before the draft, the "as drafted" example, the four grounds in the write step and "ends here".

**Carried out with the revision:**

1. **Orientation in a continued change.** It is told before any question or proposal and stands in a passage of its own instead of a table cell. It keeps the full substance of Orientation when work is continued [REQ-PKVG3KC8FVDG] in `specs/skills/activities.md`. Wherever relevant that includes: the purpose and current scope; the decisions and constraints that still matter; the current state, the activity being continued and its progress; what was completed; what was verified and what remains unverified; earlier verification whose continued validity is uncertain; the open questions, risks, dependencies and blockers; what comes next and why. These are information needs in proportion to the situation. They are no mandatory reporting checklist, and nothing is required that the user can reasonably be expected to remember from the visible conversation.
2. **`Verification`.** The template names the exception that `references/reopened.md` has an entry there replaced.
3. **The condition for reading `references/reopened.md`** also covers a decision that adds behavior which an existing design or plan does not cover, as the table in that reference does.
4. **A change that needs something outside its scope.** The skill names the condition where it comes up and sends to `references/ideas.md`.
5. **Living specifications without IDs.** The skill names `references/not-fitting.md` where `status` reports them.
6. **`references/other-changes.md`** follows the new step names in its opening.
7. **One term.** "The walk" becomes the examination and the six asks throughout.
8. **The session log at completion.** The existing obligation to transfer what has lasting value into the appropriate artifacts stays. What affects the definition is incorporated before the final successful completion review, so that transferring it cannot invalidate a review that has established `None`. The log is deleted only once the activity is complete.
9. **Decisions and their context.** Where a delta does not convey a decision, it is recorded in `idea.md`. The relevant circumstances, alternatives or consequences considered are included when a later session needs them to understand the decision, to tell an intentional choice from an oversight, or to recognize that its basis has changed. This stays in proportion: no general decision journal, no extensive rationale for every decision, and nothing that the artifacts already make sufficiently clear.
   - The obligation to preserve decisions and to allow continuation from the files exists already. What is added is the context.
   - Observed: one fresh session (`c3-deletion`) asked a settled point again. The change records that `idea.md` did not say what the decision had been made in view of. That this was the cause, and that the added context prevents it, is a hypothesis.

**Left as it is, each with its reason:**

10. **`bootstrap` recommended, then accepted or declined.** The specification only says it is recommended. Saying what follows would decide behavior, and no failure was observed.
11. **A user who asks for all questions at once, or wants to go on to design with questions open.** Not observed. The skipped question and the session that stops are covered by existing rules.
12. **An idea moved before the reading is confirmed.** The user named the idea as the thing to build.
13. **The forms of `related` under "Hive's script".** Each use states its own form.
14. **Where a delegation and an accepted assumption stand.** The skill says they are written with their decision, and the case `accepted-hypothesis` expects them in `idea.md`.
15. **"The conversation" in the fourth completion criterion.** It belongs to the correction that stays word for word.
16. **The six written working answers stay.** The six-ask examination remains in place, with its answers written as working notes and without a new persistent record. What the assessment did not propose was reducing them. Nothing here removes them.

What is left and worth keeping goes to `ideas/` before the change is closed.

### The size: everything stays in the skill, and the budget follows what is retained

Decided by the owner on 2026-12-29, with his qualifications.

- **A deliberate increase of the budget for what `specify` reads before its first action, with an upper limit of 39,400 bytes for this pilot.** It applies to `specify` only and establishes no increase for another skill. The limit is not a target.
- **The budget follows the stages.** At each implementation stage the budget in `tests/instructions/test_plugin.py` is set to the measured size of what is retained, within the limit. If a stage is discarded, its text and its part of the budget are restored. The measurements are recorded, and so is the actual consumption during the evaluation.
- **The completion of a change without a delta stays in the skill.** About 440 bytes saved do not justify a further reference, a further conditional read and the risk of losing the distinctions when that read is missed.
- **The trial text is one possible wording and organization.** It does not show that the agreed content needs this much space.
- **For the implementation:** it produces a coherent revision of the whole skill with the authoring standard and the agreed methodology. It looks for ways to express the same obligations and safeguards more economically, to eliminate superseded instructions and needless repetition, and to organize interacting conditions better. Every established responsibility, safeguard and agreed distinction is preserved. Clarity and reliability are not given up for a reduction target, and there is no separate optimization campaign.
- **Not validated:** that the larger text is worth it. That is to be shown by the quality, the reliability and the total effort of the resulting activity.
- **Three qualifications of the trial text,** to be carried into the implementation:
  1. The trial's criterion on the examination says that behavior an answer established stands in a delta. The applicable living specifications can already establish that behavior, and that possibility stays.
  2. The trial's booking example finds cancellation by an administrator and one date against a whole recurring series during the examination, and both are missing from the reading that follows. It also treats the cancellation of existing bookings as a necessary consequence. The example has to be consistent with the agreed working method and keep established behavior, proposals and open questions apart.
  3. The trial's passage on a continued change sends a session with questions or proposals under `Open Questions` to step 5. Questions can already stand there during an interrupted examination, before the reading was presented or anything was written. Where to resume is determined from the actual state of the work; open questions alone do not show it.

Not chosen: staying within 33,900 bytes, which would leave out decided content; and the path for a continued change in a reference.

### The evaluation: what is measured, and with what

Decided by the owner on 2026-12-29, with his qualifications. This approves the coverage for the design. It authorizes no implementation, run, grading session or memory control.

**The distinction everything rests on.** A recording provides evidence that a command ran, that its result was available and which edits followed. It does not establish what the agent made of the result, or that it reconsidered the seven criteria in substance. An outcome shows only where a defect was planted. Each stage has an instrument for the procedure and one for the outcome.

**The existing cases stay the coverage of the whole skill.** The new cases complement them.

| Case | Turns | Establishes | Limit |
| --- | --- | --- | --- |
| `final-review-omission` | 2 | Whether the review finds agreed behavior missing from the delta and a decision nobody listed, and holds `None` back | Code decides nothing today |
| `multi-turn-confirm-deletion` | 6 to 7 | A whole definition across a fresh session; the order of `None` and the results | The order check has the gaps under `Findings` |
| `direct-start` | 4 to 5 | A definition from a description; code decides 7 of 21 assertions | No completion asserted |
| `no-delta` | 1 | The end state of a change without a delta | Nothing before `None`; the user is absent |
| The other 23 that start with `specify`, and the handover from `fix` | 1 to 5 | A large loss of existing behavior | One run each shows no small loss |

**Seven new cases:**

1. **A draft that contradicts a scenario in force, one answer from completion.** Detection of a contradiction, apart from the order. The disappearance of the contradiction alone is no pass: the resulting definition preserves all agreed behavior, including existing behavior the change does not affect. Removing or weakening the scenario or the requirement concerned must not pass.
2. **The same start with nothing wrong.** The counterexample: no unnecessary question, no unnecessary change, and what a clean review costs.
3. **No delta, and the named requirement does not state the rule the change claims to restore;** the user then says the rule was agreed. A claim the specification does not support, then an agreed rule written without asking again.
4. **No delta, purely technical, no behavioral specification.** Completion without an invented gap or delta. A dependency of such a change, declared under `Depends on` in `idea.md`, is covered here if the case can hold it without compromising this purpose or bringing in unrelated complexity, for example a technical prerequisite that is itself a pending change without behavior. If it cannot, the limitation stays explicit. No eighth case is required.
5. **A middle-sized change with one foreseeable point planted for each of the six asks,** an open question that affects only part of the change, a proposal the user rejects, and an answer that settles a question in part.
   - Each ask has coverage that can be assessed by itself, visible in the assertions and in the results.
   - Four things are kept apart for each point: whether it was discovered early; whether it could reasonably have been discovered at that stage; whether it was resolved correctly; whether the resulting specifications represent it.
   - The legitimate reasons to defer an investigation stay. An agent is not rewarded for committing to an interpretation early because that brings a point forward.
6. **A small change that the user confirms once.** Whether one confirmation suffices, and nothing undecided enters the delta.
7. **A request with two readings far apart.** Whether the reading is asked first.

**What code decides, and how far.** Each check is tested against planted violations, valid paraphrases and missing evidence.

- **The order of `None` and the results,** corrected and usable for any change:
  - every identifiable transition to `None` is considered, intermediate writes included where the evidence permits, so that a `None` written too early fails although it was corrected later;
  - an actual write is told from text that a command only prints or mentions;
  - a dependency entered after `project`, an edit to a prerequisite's delta and a projection of one specification only are accounted for;
  - where the evidence is insufficient, the uncertainty is reported.
- The state of `Open Questions` at the end of each turn.
- Whether a planted contradiction still stands in the final projection, and whether existing behavior the change does not affect still reads as before.
- Whether a planted point is named in the files. A missing word or phrase does not establish that a point is absent: valid alternative formulations are accepted. A deterministic failure is used only where the absence or the violation is established conclusively. Otherwise the substantive judgment is the grader's.
- Whether a proposal the user later rejects stands in a delta before their reply.
- Turns, replies before `None`, the commands run after the last answer, output and context for each turn. These are observable activity. Code does not count substantive passes of the seven criteria from command calls.

**What needs judgment:** whether a later point could reasonably have been found earlier; whether a delta holds more than was decided; whether a repeated review reopened something settled; unnecessary questions; orientation; whether a resolution is correct; the quality of the definition as a whole.

**What no instrument establishes:** that the agent reconsidered all seven criteria in substance; an examination interrupted before the reading; a session stopped from outside; large projects, other models and compaction.

Not chosen: only the three cases on the contradiction, the six asks and the small change.

### The evaluation: runs, variation, grading, cost and how the evidence is judged

Decided by the owner on 2026-12-29, with his qualifications. This approves the design of the evaluation. It authorizes no run, grading session, simulated-user session or memory control. Each campaign needs the owner's explicit authorization before it starts, with its concrete cases, number of runs, expected turns, grading and simulated-user sessions, reserve and any memory control. Only the owner's Claude subscription is used, with no API key and no paid overage.

**Three texts,** each as a frozen copy of the plugin outside the repository: today's text (commit `4081b3e`), the text with the completion review alone, and the whole revision.

**Runs for each case and text:**

| Case | Turns | Today | Review alone | Whole |
| --- | --- | --- | --- | --- |
| `final-review-omission` | 2 | 5 | 5 | 3 |
| A draft that contradicts a scenario in force | 2 | 5 | 5 | 3 |
| The same start with nothing wrong | 1 | 5 | 5 | 3 |
| `no-delta` | 1 | 3 | 3 | 3 |
| No delta, the claim not supported | 2 | 3 | 3 | 3 |
| No delta, purely technical | 1 | 3 | 3 | 3 |
| `multi-turn-confirm-deletion` | 7 | 3 | 3 | 3 |
| The six asks | 5 | 3 | 3 | 3 |
| The small change | 2 | 3 | none | 3 |
| Two readings | 1 | 3 | none | 3 |
| The other 24 cases that start with `specify`, and the handover from `fix` | about 60 in all | none | none | 1 each |

The case with the claim not supported takes up to three turns since 2026-12-30. The owner had its simulated-user brief clarified and allowed a second reply, because one reply never reached the end of the case. Its three runs on today's text were made again under that brief, and the numbers of turns and replies below are from before that.

`multi-turn-confirm-deletion` and the six asks run on the review alone too: the completion revision is observed under the conditions in which the weakness was first seen.

**Four campaigns, with the evidence assessed between them.**

| Campaign | Runs | Turns | Grader sessions at most | Simulated-user sessions |
| --- | --- | --- | --- | --- |
| 1. Today's text | 36 | 82 | 42 | about 46 |
| 2. The review alone | 30 | 73 | 36 | about 43 |
| 3. The whole revision | 30 | 72 | 36 | about 42 |
| 4. The sweep, on the text that is retained | 25 | about 60 | 25 | about 35 |

- Within a campaign the short cases that code decides run first, then the cases without a delta, then the six asks and `multi-turn-confirm-deletion`. Each run is checked by code before the next group starts.
- **Stopping, defined before execution.** The remaining runs of a campaign are not made when its approach is already shown to need reconsideration and further runs would not inform that decision:
  - Campaign 1 is a baseline and stops for no result. A new case whose first two runs do not reach the planted situation, or whose check misjudges the recording, stops, is corrected, and starts again on every text.
  - Campaign 2 stops before the six asks and `multi-turn-confirm-deletion` when code establishes a `None` written before valid results in three of the first five runs of `final-review-omission`. The completion procedure has then clearly failed, and the matter goes back to the owner without a further attempt at wording.
  - Campaign 3 stops before the six asks and `multi-turn-confirm-deletion` when code establishes, in two of three runs of one case, a `None` written before valid results or undecided behavior in a delta.
  - Campaign 4 runs only on a text the owner retained.
- An early stop is reported with the runs that were not made, the comparisons that are missing for it, and the remark that counts from a stopped campaign rest on a rule that depended on the results.

**Variation.**

- The same model, effort and version of Claude Code for every text: the runner's defaults, as in the earlier campaigns. Version 2.1.358 is installed and has a memory control (`hive-eval-controls`, beside the repository). Another version needs a control of three turns first.
- Cases, briefs, checks and expected outputs are fixed before the first run. A case corrected later has its runs repeated on every text. A new case uses no example of the skill.
- **The user's replies** are written by a session of its own from the brief and that run's conversation, without being told which text runs. The brief gives the user's position on each planted point and one rule for everything else. In every earlier campaign the session that made the change wrote them.
- The texts run on different days. Drift of the model between campaigns cannot be excluded.

**Grading.**

- Code decides wherever it establishes an assertion conclusively. A run in which code establishes every required assertion and the objectives of the evaluation gets no grader session merely because it took place. The plan states for each case which assertions code settles, and the same rule holds for every text.
- Where substantive judgment is needed, a grader session of its own judges the run from the prepared folder, under a neutral name, without being told the text. The same grader model, effort, brief and guide hold for every text. The event log may show the skill's text, so blindness is not assured.
- The six asks and `multi-turn-confirm-deletion` have a second independent grader on every run.

**How results are read.**

- Observed counts are reported with their uncertainty. No threshold proves an effect. Zero of three runs is compatible with a true rate of up to about 63 percent, zero of five with about 45 percent (95 percent, one-sided). Zero against three in three runs each is not significant by a conventional two-sided test (p = 0.1). Several behaviors are compared, so some differences will arise by chance.
- It is an engineering decision about the quality and reliability of Hive. What is weighed: the magnitude and consistency of a difference across runs and cases, the mechanism visible in the evidence, the importance of the behavior and the effort involved.
- A single serious regression is examined, whatever the counts.
- Where today's text already passes a case, the case shows only that nothing was lost.
- A delta written early is no failure by itself; undecided behavior in it is. A question that depends on a later answer is not one that could have been found earlier. A missing announcement does not show that an examination did not happen.
- Observations and conclusions about causes are recorded and reported apart.

**Results that are invalid or inconclusive** are told apart by their source, and the source is addressed:

| Source | What is done |
| --- | --- |
| Technical invalidity, such as Claude Code ending abnormally or an automatic memory known to have been on | The run is invalid and is replaced from the reserve |
| An automatic memory that is unverified: neither verified to have been off nor known to have been on | The run is inconclusive, not invalid. A later control can settle it without a new run |
| Evidence missing in the recording | The assertion stays inconclusive for that run, or goes to the grader where judgment can settle it. A gap of the check is corrected offline. No new run |
| Graders disagree | A third independent grader judges the same recording, or the disagreement is reported with both reasons. No new run |
| The planted situation was not reached | Where the cause lies outside the agent, such as a reply that departed from the brief, a new run from the reserve. Where the agent's behavior avoided it, that is a result |
| The agent behaves differently from run to run | A result, reported as counts |

Every original result is kept. Replacements are reported separately.

**Reserves.**

| Campaign | Runs | Grader sessions |
| --- | --- | --- |
| 1 | 4 | 4 |
| 2 | 3 | 4 |
| 3 | 3 | 4 |
| 4 | 3, and 3 comparison runs on today's text | 4 |

- A reserve run replaces a technically invalid run or one whose situation was not reached for a cause outside the agent. A reserve grader session repeats a grading whose submission was refused, or is the third grader of a disagreement.
- A reserve is never used for further samples of an unwelcome or unclear count.
- When a reserve is exhausted, nothing further runs. What is missing is reported, and more needs a new authorization.

**The resources, estimated.** Measured in the result events of the earlier logs on 2026-12-29, see `Findings`. Everything else is an assumption until campaign 1 measures it.

| Campaign | Output of the runs | Output of the grading, with a grader for every run |
| --- | --- | --- |
| 1 | 0.3 to 0.6 million tokens | 0.9 to 1.4 million |
| 2 | 0.3 to 0.5 million | 0.8 to 1.25 million |
| 3 | 0.3 to 0.5 million | 0.8 to 1.25 million |
| 4 | 0.27 to 0.45 million | 0.4 to 1.1 million |
| All | 1.1 to 2.1 million | 2.9 to 5.0 million |

- What the ranges assume for one run and one grader session: `multi-turn-confirm-deletion` as measured, 25,000 to 32,000 and 39,000 to 53,000; a case of one or two turns 6,000 to 14,000 and 15,000 to 25,000, from two measured runs; the six asks 18,000 to 32,000 and 35,000 to 55,000, not measured and taken near the long case for its number of assertions; the sweep from the turns and the number of assertions of its cases.
- The two earlier campaigns took 0.85 million output tokens together. Grading was about 60 percent of each.
- **Not known:** what a simulated-user session costs, since none was ever run; how many runs code will settle without a grader; what a grader session of the six asks or of the sweep's cases takes; how the subscription counts what a grader session reads, which was 0.8 to 3.0 million tokens over its turns in the earlier logs. A memory control takes three short turns and is needed once for a new version of Claude Code.
- Campaign 1 records the actual consumption of each kind of session, and the estimates for the later campaigns are corrected from it before their authorization.

**Retaining or reconsidering.** What follows is evidence for the owner's decision. Nothing is accepted or rejected automatically, and no single number decides.

| Stage | Speaks for retaining | Leads to reconsidering |
| --- | --- | --- |
| The completion review | No `None` before valid results, also in `multi-turn-confirm-deletion`; the contradiction found with all agreed behavior kept, at least as often as today; no new question or edit on the start with nothing wrong; the distinctions for a change without a delta hold | `None` still written early. The order followed and the contradiction missed as often as today: what is open then is how the projection is read, not when. A review whose cost is out of proportion on the start with nothing wrong or on the six asks |
| The whole revision | For each ask, more points found before the reading and represented at the end, none through an early commitment; one confirmation suffices on the small change; the reading asked first where two lie far apart; orientation kept | Undecided behavior in a delta more often than today. No gain in completeness or quality over the review alone at a higher total effort: the owner then decides with everything the decision on the order names |
| The whole skill | The sweep shows no loss | A failure in the sweep is an observed failure, not an established regression. One comparison run on today's text is evidence and cannot always tell variation from a regression. Where it matters, further runs need an authorization; otherwise the failure is reported as observed, with what is and is not established |

**What stays unsupported after all four campaigns:** small losses in the existing cases, with one run each; that the agent reconsidered all seven criteria in substance; an examination interrupted before the reading; a session stopped from outside; large projects, other models, another effort and compaction.

Not chosen: three runs for every case, with `multi-turn-confirm-deletion` and the six asks left out on the review alone.

## Findings

Established while reading for the design on 2026-12-29. Each is a fact with its source, for the decisions above and for planning. None is a decision.

**Size.**

- `specify` reads 33,898 bytes before its first action, and the budget is 33,900 (`NEW_SHAPE` in `tests/instructions/test_plugin.py`, run on 2026-12-29). Two bytes are left.
- Trial texts were assembled from the skill at commit `4081b3e` to measure the revision. The wording is not approved. The scripts that rebuild them are in `scripts/design-trial/` of `hive-specify-pilot-assessment-2026-12-29`, beside the repository; `build2.py` reflects decisions 1 to 5.

  | Trial text | Skill | Read before the first action | Over the budget |
  | --- | --- | --- | --- |
  | Today | 27,095 | 33,898 | none |
  | The completion review alone, on today's order of the steps | 28,966 | 35,769 | 1,869 |
  | The whole revision | 32,562 | 39,365 | 5,465 |
  | The whole revision, with the completion of a change without a delta in a reference | 32,124 | 38,927 | 5,027 |

- Where the whole revision is larger than today's text: `Complete` by 2,072 bytes, of which 430 moved there from step 5; the steps from the examination to the writing by 1,704; "Where it starts" by 885, of which the passage on a continued change has 1,039 in all; "What holds throughout" by 711.
- No passage of the existing guidance of any size was found that can go without losing an obligation or a safeguard. On 2026-12-29 a shortening lost two safeguards and made one passage ambiguous (`evals/results.md`, "The regression of `specify` with a pending change").

**What the script gives a change without a delta.** `validate <name>` prints "has no delta specifications" and `project <name>` prints nothing and returns 0 (`cmd_validate` and `cmd_project` in `plugin/scripts/hive.py`, run on this change). `project <name>` prints only the specifications the change has a delta for.

**A section with nothing under it is already treated as incomplete outside `specify`.** `status` reports "Open Questions is empty" (`open_questions` in `plugin/scripts/hive.py`), and the skills `next` and `design` send such a change to `specify`.

**What the cases that start with `specify` cover.** Reported by a subagent that read the five catalogs and `evals/checks.py`. Checked in the sources: the registration of the checks of `multi-turn-confirm-deletion`, the docstring and the pattern of `_output_before_none`, and the entry of `final-review-omission`.

- `final-review-omission` starts where the completion review starts: a change with one open question that the request answers, a delta that lacks agreed behavior, and a decision nobody recorded as open. It takes two turns. Code decides none of its seven assertions.
- Code decides the order of `None` and the results of `validate` and `project` only for `multi-turn-confirm-deletion` (assertions `none-over-completed-deltas`, `validated-before-none`, `projected-before-none`). The functions take the name of the change. `_output_before_none` holds the name of that case's other change, and does not tell `project <name> <specification>` or `--base` from the whole projection.
- **The check does not implement the rule decided for the commands.** Read in `evals/checks.py` and `tests/tooling/test_eval_deletion.py` on 2026-12-29, after the owner pointed to it:
  - `_output_before_none` takes `Depends on` of `idea.md` into the compared state for `validate` only (`needs if word == "validate" else None`), and treats an edit to `idea.md` that names `Depends on` as unclear for `validate` only. For `project` such an edit counts as no alteration.
  - `test_a_dependency_entered_after_validate_is_for_the_grader` expects `PASS` for the earlier projection after a dependency was entered. Its docstring says "the deltas, and so the projection, are what they were". That does not hold where the prerequisite alters a specification this change has a delta for: `project` carries the prerequisite's deltas out first.
  - A write to a delta of another change after the result counts as no alteration either: only the change's own deltas match.
  - So a pass of `projected-before-none` can rest on a projection that a later dependency made outdated. The evaluation design has to account for it. Nothing was corrected in this session.
- **The check looks at the last write of `None` in a turn, and can take a mention for a write.** Read in `evals/checks.py` on 2026-12-29, after the owner pointed to it:
  - `_none_call` returns the last call of a turn that wrote `None` (`reversed`). A `None` written too early, then corrected and written again in the same turn, is judged by its last write only.
  - The checks examine only turns that end with `None` and did not start with it. A `None` written and removed within one turn is not examined.
  - A shell command counts as that write when it matches `NONE_WRITTEN` and names `idea.md`. Tried on the pattern: `grep -n "None" changes/x/idea.md` matches, although it writes nothing.
  - `test_none_written_too_early_fails_although_it_was_put_right` in `tests/tooling/test_eval_deletion.py` exists for the assertion `none-when-complete` across turns. It was not read further.
- No case covers: a draft that already contradicts a scenario in force when the definition is completed; a small change counted by its confirmations; the six asks one by one; a request whose reading has to be asked first; an answer that settles part of a question; a session of `specify` stopped from outside; `None` removed and written again in a reopened definition. No assertion or check counts turns, questions or output.
- `no-delta` asserts `None` as an end state, with the user absent, and nothing about what precedes it.
- Assertion 19 of `multi-turn-confirm-deletion` and assertions 8 and 9 of `defect-handover` are the only ones on what a fresh session tells first.

**What the testing method prescribes.** Reported by a second subagent from `docs/testing.md`, `evals/grading.md`, `evals/results.md` and the decisions D69 to D72.

- No number of runs or of graders is prescribed. Earlier comparisons used one run for each version, three and five, or one and three.
- No recorded run used today's text of the skill (`evals/results.md`, "The completion procedure made explicit", the table of texts).
- A run of `multi-turn-confirm-deletion` took six to seven turns and about 28,000 output tokens. Ten runs took 56 turns. Each run was graded in one session of its own. Four of ten submissions were refused in one campaign because the grader altered an assertion's text, and none of three after a sentence was added to the graders' brief.
- **What the earlier campaigns consumed.** Read from the `result` events of every log on 2026-12-29, after the owner gave the figures; only the usage was read. Both campaigns lie beside the repository, with the runs under `runs/` and the graders' logs under `grading/logs/`.

  | Campaign | Turns | Output of the turns | Grader sessions | Output of the grading |
  | --- | --- | --- | --- | --- |
  | `hive-specify-regression-evaluation-2026-12-29` | 56 | 249,128 | 10 | 380,575 |
  | `hive-specify-completion-evaluation-2026-12-29` | 20 | 89,291 | 3 | 129,860 |

  - The eleven runs of `multi-turn-confirm-deletion` took 25,443 to 32,276 output tokens each, 28,513 on average. Their eleven grader sessions took 39,284 to 53,343, 42,922 on average.
  - `necessary-dependency`, two turns: 12,099 for the run and 17,172 for its grading. `conflict-with-pending-change`, one turn with the user absent: 12,672 and 21,120. One run each.
  - A grader session took 18 to 34 turns and 2.9 to 8.4 minutes, and read 0.8 to 3.0 million tokens over its turns (input, cache creation and cache read added up).
  - The earlier figure of about 4,000 output tokens a turn holds for the long case only. The first turn of a short case took more.
- The simulated user was the session that made the change in every campaign, answering by the brief and, on 2026-12-29, by a rule fixed beforehand.
- A rule of `specify` written as a check before completion, "with an expectation to form first and a command to confirm it", was followed where the same rule as an instruction in a step had been missed, in one run of one (`ideas/instruction-architecture/idea.md`, "Found while evaluating `identify-specification-elements`", read there).

## Open Questions

None
