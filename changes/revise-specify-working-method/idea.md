# Revise specify's working method

## What and why

Revise how Hive's `specify` skill carries out its work, in one coherent revision, so that it is reliable in everyday use in real projects. This is the first full pilot of the skill-authoring methodology (owner, 2026-12-29). The primary objective is the skill. Learning whether the methodology is practical comes second.

**What is to get better:** reliability, completeness, the quality and timing of product decisions, continuity across sessions, and effort in proportion to the change. Instructions are simplified and reduced where that keeps or improves their effect.

**What stays:** everything `specify` is responsible for. No investigation, product decision or verification moves to a later activity.

**Why.** A review of the whole skill on 2026-12-29, with 23 recorded sessions, observed that the parts of the method work against each other: points arrive in a second wave after the first message, deltas are worded while a point they depend on is open, the path for a small change cannot be followed as written, and `None` is written with the last answer instead of after the completion criteria were checked. The interaction between the steps is a strong reason to revise the method. That the order of the work causes these weaknesses, or that wording does not contribute, is a hypothesis (owner, 2026-12-29).

## Scope

**A revision of the working method, without a delta.** The behavior agreed for `specify` stays as these living specifications define it:

- [Product definition (specify)](../../specs/skills/specify.md) [SPEC-8F0J3WCGFZHR], all its requirements. The revision bears most on Behavior is decided by the user [REQ-S4H3J4XNMVBF], Cases beyond the expected path [REQ-MMKYD6C7G7WY], Effort in proportion to the change [REQ-X827YBQNY89Z], Completion [REQ-4T9K7Q2MMZBG] and Formats in the skill [REQ-WWWM4S9CPYNE].
- [What every activity does](../../specs/skills/activities.md) [SPEC-BW6MW5CPB96C], above all Each activity decides only what is its own [REQ-GME1ZCJ4RAB1], The files hold the state [REQ-M5HDM0M5S0P3], Moving between activities [REQ-ESZD2A8R177X], Completion is established from the work [REQ-2KSGVSPXQ5SK], Orientation when work is continued [REQ-PKVG3KC8FVDG] and Footprint [REQ-3GV5425QEANH].
- [Skill authoring](../../specs/skills/authoring.md) says how the revision itself is made and judged: Revision of the working method [REQ-CRWGEES1WCQR], What counts as an improvement [REQ-BP7YM5NT8412].

If the work shows a real need to change agreed behavior, that decision goes to the owner explicitly, and the change gets a delta for it.

**What the change covers:**

- `plugin/skills/specify/SKILL.md` and its four references, as a whole and in the relations between their parts.
- The tests in `tests/instructions` that fix the shape and the budget of `specify`, as far as the agreed revision changes what they assert.
- The evaluation the revision needs: a baseline, cases and checks. Which ones is for the design. Every run needs the owner's approval.
- `CHANGELOG.md`, where users notice a difference.

**What the revision has to achieve.** Decided by the owner on 2026-12-29, in his words as far as possible.

1. **Completion, as the first separately measured stage.**
   - Recording the last answer is separate from the completion review. Only a successful completion review establishes `None`.
   - All seven completion criteria stay, and so does the correction of the regression of 2026-12-29.
   - The procedure covers: a definition that never needed a question, an answer that settles only part of a question, new questions found during the review, changes that invalidate earlier checks, interrupted work, and a definition that is reopened.
   - The validity of a command's result is told apart from the validity of the substantive review. An edit to `idea.md` can leave the output of the commands unchanged and still invalidate an earlier conclusion about the agreed behavior.
   - A change without a delta is handled in proportion. Which completion checks apply when there is no delta and no projected specification to inspect is to be settled.
   - No script command writes `None`. No completion requirement is weakened.
2. **Examination and the order of the work.**
   - The change is examined adaptively. Foreseeable consequences and questions are examined as early as the available information reasonably permits.
   - A fundamental ambiguity is resolved before substantial work goes into a reading that may be wrong.
   - For a small change the foreseeable points are found early enough that one confirmation can suffice.
   - Every requirement is still examined in full, with all six asks. What depends on an answer, a correction or newly found information is examined again.
   - An exhaustive examination of every tentative requirement before the first message is not mandatory in every situation. The design establishes the most effective order for different situations.
   - Established facts, interpretations, proposals and decisions stay apart during the examination itself, not only in what is written afterwards.
   - No new persistent record of the examination is introduced unless its need is established. Continuity is first sought in the existing artifacts and the session log.
3. **Decisions and small changes.**
   - No unconfirmed proposal and no unresolved choice enters a delta as agreed behavior. A requirement or scenario takes no side in an open question.
   - All four grounds for agreed behavior stay: the user's decision, the project's knowledge, what follows necessarily from these, and an explicit delegation.
   - One confirmation is an efficient path and never a limit. Where the request already settles everything, the work goes on without a confirmation nobody needs.
4. **Continuing a change.** `specify` meets Orientation when work is continued [REQ-PKVG3KC8FVDG] by itself: when the orientation is given, and whether its content is what that requirement asks, in proportion to the situation. Later work across the skills is not needed for it.
5. **Editorial findings and size.**
   - The worthwhile editorial findings are carried out with the revision. None is applied separately before the baseline exists.
   - The design replaces superseded instructions, removes needless repetition and considers the best place for each piece of guidance. Then the size is measured, with the actual trade-offs.
   - No higher budget is approved. If one is justified after that, the concrete alternatives and their consequences go to the owner. No safeguard is given up to meet the present budget.

**Constraints for the later activities** (owner, 2026-12-29; they hold beyond this definition):

- One change. Completion is measured first, then the broader revision, then the resulting skill is assessed as a whole. The design determines an economical and meaningful evaluation strategy.
- A baseline on the exact current text of the skill comes before any measurement of a change to its behavior. The historical recordings stay evidence.
- The evaluation tells apart: obtaining the required results in time, and actually detecting an existing contradiction; writing a delta early, and committing to behavior that is undecided; a question that could reasonably have been found earlier, and one that depends on a later answer. The absence of an announcement does not show that an examination did not happen.
- Observations and causal conclusions stay apart in everything that is recorded and reported.
- No further exhaustive analysis of all existing recordings is asked for. The distinctions above are used when the evaluation is designed.

## Exclusions

- **The branch on the user's description of today's behavior** in `specify`, `design` and `explore`. It is a defect correction of its own through Hive's `fix` skill, deferred until after this pilot unless a concrete dependency needs it earlier (owner, 2026-12-29). Recorded in `ideas/skill-authoring/idea.md`, "Where the skills stand".
- **What holds when the specification agrees with the user and the implementation was not inspected.** A product question, left open for separate consideration. Recorded in the same idea, "Later investigations and work".
- **The other twelve skills,** also where they share a passage in substance, such as the orientation sentence. Consistency across the skills is later work.
- **The skill-authoring capability, the authoring standard and its guidance.** What the pilot shows about them is recorded in `ideas/skill-authoring/idea.md` and changes nothing here.
- **Everything else in `plugin/`:** the persona definitions, the shared documents under `plugin/docs/` and `plugin/scripts/hive.py`. The owner named `specify` with its references as the unit. If the design finds that continuity needs a change to the session log's document, the scope is extended only with the owner.
- **A budget increase,** unless the owner approves one after the design is measured.

## Findings

- [Product definition (specify)](../../specs/skills/specify.md), Behavior is decided by the user [REQ-S4H3J4XNMVBF], names three grounds for agreed behavior. [What every activity does](../../specs/skills/activities.md), Each activity decides only what is its own [REQ-GME1ZCJ4RAB1], names four: it adds what follows necessarily. The skill states four, and the owner confirmed four on 2026-12-29. Read strictly, the statement in `specify.md` is narrower than what holds. Found on 2026-12-29 by reading. Not repaired here.

## How to read the rest of this file

| Section | What it holds | Status |
| --- | --- | --- |
| "What the review observed" | Counts from 23 recorded sessions, with what they do and do not show | Observations. Every rate belongs to an earlier text of the skill |
| "Proposed texts" | The wording the review arrived at, with the owner's qualifications | Material for the design. No wording is approved |
| "Found by reading" | What a separate first read and the review found in the text | Checked against the text. For the design to settle or drop |
| "Withdrawn, and what stays as it is" | Proposals not pursued, with the reason | Settled for this change |
| "Where the evidence lies" | How to find or rebuild what the counts rest on | Current |
| "Left for the technical design" | What the design has to settle | Open there, not here |
| "Carried over …" | Sections moved from the ideas `instruction-architecture` and `skill-authoring` | As dated. Where a section and "Scope" differ, "Scope" holds |

## What the review observed (2026-12-29)

Two separate agents tabulated 23 recorded sessions from the recordings only: the messages, the tool calls, the turn log and the snapshots. Twelve are sessions of `multi-turn-confirm-deletion` (eleven from 2026-12-29 and `c3-deletion` from 2026-12-25). Eleven are sessions of `direct-start`, `underlying-decision-first`, `necessary-dependency` and `conflict-with-pending-change`. All ran on earlier texts of the skill. No run exists on today's text.

| Observation | Count |
| --- | --- |
| The first message is the reading with a list of proposals and one request to confirm | 23 of 23 |
| Delta text written ahead of a decision, or beyond what was confirmed | 16 of 23 |
| First delta written in the first turn, before the reading was confirmed | 4 of the 11 other sessions |
| Points first raised after the first message, in the 12 deletion sessions | 32, of which 15 are presented as coming from the examination |
| How those 32 were put | 13 alone, 16 in a list of proposals, 3 together with another question |
| The examination is announced in turn 3 as still to come | 12 of 12 |
| A later message says the examination was done | 7 of 12 |
| A fresh session says where the change stands before its first question or proposal | 8 yes, 2 partly, 2 no, of 12 |
| Project files read again in the fresh session | 12 to 18 in each run |
| A settled point asked again | 1 clear case |

**What these counts do not show** (owner, 2026-12-29):

- Writing a delta early is not the same as committing to undecided behavior. The 16 mix both, and the tabulation did not separate them for every run.
- Some of the 32 later points depend on answers given before them and could not have come earlier. How many could reasonably have been found earlier is not known.
- That no message announces an examination does not show that none happened. What the agent examined without saying so is not recorded.
- The fourth turn of the deletion case is a fresh session by the case's design.

**`None` and the checks,** in the eleven deletion sessions of 2026-12-29:

- In ten, one command writes `None` and then runs the checks.
- `project` ran after `None` in the same command in seven: `b1`, `a1`, `a2`, `a5`, `s1`, `s2`, `s3`.
- `project` did not run at all in the final turn in three: `b2`, `a3`, `a4`.
- Only `b3` ran it before `None`, and `b3` is the session that missed the contradiction. Getting the results in time and finding a contradiction are independent.
- Why agents write `None` early is a hypothesis. The wording experiment that failed in three of three runs is a separate fact. Both are under "Carried over from the idea `instruction-architecture`".
- A correction to earlier reports of this review: `n1` is a session of `necessary-dependency`, not of the deletion case.

**Observed cost.** The deletion sessions took 6 to 8 turns and 25,400 to 32,300 output tokens each. The first turn and the fresh-session turn are the costly ones, at 5,100 to 8,800 output tokens each. Each turn's result records a figure for thinking tokens, 12,600 to 16,800 for a session, about half its output. What those tokens were spent on is not recorded, and nothing is attributed to them. Whether any of this can be avoided is not shown.

**How the parts appear to work against each other.** A reading of the observations, not an established cause:

1. The examination comes after the reading and the draft, so its points arrive later and are often bundled.
2. The draft is written before the examination, so a requirement can be worded while a point it depends on is open.
3. "A small change passes all steps in one message and one answer" needs the draft and the walk before the answer, while step 2 says "Before building on your reading". Writing after the confirmation costs no user turn. A second confirmation is needed when the examination finds a point after the message.
4. The walk leaves no trace, so the criterion "every requirement has been walked" cannot be checked against the files.
5. The skill names no state between the last answer and `None`, although the script reports an empty `Open Questions` as incomplete.

## Proposed texts (2026-12-29)

The review's wording, corrected once after a separate reader compared the first drafts with today's text and the specifications. It was not compared again. The owner approved the direction of A to D and no wording. His qualifications stand with each text and take precedence over it.

### A. `Open Questions` and completion

"The files hold the state", from its last sentence:

> Whatever is undecided stands under `Open Questions` in `idea.md` from the moment it comes up, as one bullet understandable without the conversation: a question, and equally a proposal the user has not confirmed. When nothing is undecided, the section stays empty until the completion review ("Complete") writes `None`; an empty section is incomplete.

Step 5, the first bullet and a new one:

> - **Each answer is written down before the next question,** in every place that rests on it. Remove only the questions it settles; one that it settles in part stays, reworded to what is still open. Then walk again the requirements it touches. Where an answer contradicts an earlier decision, say so with what both say before either is changed.
> - **When no question remains, leave `Open Questions` empty** and go on to "Complete". Recording the last answer does not complete the definition.

"Complete", up to the message to the user:

> The definition is complete when all of this holds. `None` under `Open Questions` records that this review checked it on the change as it then stood. Only this review writes it, and by itself it completes nothing.
>
> When `Open Questions` is empty:
>
> 1. **Have the results of `validate <name>` and `project <name>` for the change as it now stands, and read both, the projection in full.** A result stops counting when a delta of this change, its `Depends on`, or a specification or change it builds on was edited afterwards: run that command again. Other edits to `idea.md` leave both valid.
> 2. **Check against the files and these results, not your memory:** the seven criteria, unchanged.
> 3. **Where one does not hold,** put right what is already established. What needs a decision goes under `Open Questions` and is settled as step 5 says. Then start this review again.
> 4. **When all hold, write `None`,** as a step of its own after both results have come back and you have read them: not in the command that runs them, and not alongside it.
>
> **A definition that already says `None`** and is taken up again: before you change a delta or record a decision, replace `None` by the question, or remove it where nothing is to be asked. This review writes it again.

**Qualifications:**

- Item 1 speaks only of the commands' results. An edit to `idea.md` that leaves them valid can still invalidate the substantive review, for instance a changed `Scope` or a recorded decision. The text does not yet say so.
- Interrupted work is not addressed by the text.
- For a change without a delta `validate` reports that there are none and `project` prints nothing, so the criterion that compares with the projection has nothing to compare. Which checks apply there is open.
- Checked in `plugin/scripts/hive.py`: both commands read `Depends on` from `idea.md`.

### B. Small changes, and what enters a delta

"Effort follows the change", as the review proposed it:

> **Effort follows the change.** A change that concerns one specification, and whose behavior the request and the project's knowledge settle except for straightforward points, takes at most one message and one confirmation: the reading carries every straightforward point, and once it is confirmed you write the deltas and complete the definition. When the work meets a decision with real alternatives, a further specification or another pending change, the change is not small: go on by the steps, and settle nothing silently to keep it small. A large change takes many rounds. No discussion is cut short because a change is small.

The write step, first paragraph:

> Only what is decided becomes a requirement or a scenario: a proposal the user has not confirmed and a question stand under `Open Questions`. Word a requirement so that it takes no side in a question that is open.

The reading step, criterion: "**Done when** the user has confirmed or corrected the reading, or the request already said everything."

Step 5, the example of a sufficient question. Today's begins "As drafted, 'Booking cancellation' … allows it until the day before", which implies an undecided cutoff in the draft:

> "'Booking cancellation' (…:5) does not say yet until when a booking can be cancelled. Somebody who falls ill on the morning of a meeting can only free the room if cancelling is still possible that day. Should it be possible until the meeting starts, or only until the day before? I recommend until it starts: an empty room helps nobody."

**Qualifications:**

- "At most one message and one confirmation" is to be replaced: one confirmation is an efficient path, never a limit.
- The texts name the user's confirmation. All four grounds stay, including what follows necessarily and a delegation.

### C. The order of the work

| Today | Proposed by the review |
| --- | --- |
| 1 Look | 1 Look |
| 2 Say how you read the request | 2 Examine the change: the three sides, the six asks |
| 3 Write the draft | 3 Say how you read the request |
| 4 Walk each requirement | 4 Write what is decided |
| 5 Settle what is open | 5 Settle what is open |
| Complete | Complete, as a review that alone writes `None` |

The new step 2, as the review proposed it:

> ## 2. Examine the change
>
> Before you put the reading to the user, find out what the change has to settle.
>
> **Work on the request from the three sides.** (the paragraph and its two bullets as today)
>
> **Then walk each requirement the change will add or alter,** on the reading you hold. Ask six things of each, one at a time. First answer what you can from the specifications, documents and code. Answer each in a line for yourself: settled, and by what; does not apply and why; or open.
>
> (the table as today; "read `project <name>` whole" moves to the write step)
>
> > **Requirement:** Booking cancellation.
> > - Who: the person who booked, from the request. Somebody else who tries: the request does not say; straightforward, I would add that they are refused. An administrator: open, a question.
> > - States: a future booking, from the request. A booking that has already started: open, a question.
> > - Limits: cancelled twice: straightforward, the second changes nothing. A weekly booking, one date or all: open, a question.
> > - Failure: nothing beyond the refusals.
> > - What exists: earlier bookings can be cancelled too; follows from the requirement.
> > - Neighbors: "Waiting list" offers a freed room to the next person. Does a cancellation count as freed? Open.
>
> (the sentence on Tilda and Cora as today)
>
> An effect on existing behavior the user did not mention is always raised with them. Where a point decides what a requirement is at all, stop walking that requirement: the point is a question, and the requirement is walked when it is answered. Where the request can be read in ways so far apart that walking one says nothing about the other, ask which is meant before you walk.
>
> Write `idea.md` as far as it goes: every open point stands under `Open Questions`, the straightforward ones as proposals.
>
> **Done when** every requirement has its six answers as far as what is decided reaches, and every open point stands under `Open Questions` as a proposal or a question.

The other steps in that proposal:

- **Reading:** as today's step 2. It opens "Before writing a requirement or a scenario, tell the user in one short message:" and ends "What the user corrects or adds is walked before it is written."
- **Write:** as today's step 3, with the paragraph under B. Before the criterion: "**Then read `project <name>` whole.** What the written text shows and the walk did not is examined like any other point." The criterion adds that every case the walk settled stands as a scenario or an exclusion you can name.
- **Step 5:** only the pointer "(step 2)" changes.
- **The completion criterion on the walk:** unchanged.

**Qualifications:**

- The owner agreed to pursue this direction with an adaptive examination. A mandatory full walk before the first message in every situation is not approved.
- In the example, "the person who booked, from the request" and "a future booking, from the request" attribute more to the request than it supports. "People should be able to cancel a room booking" says neither. The example has to keep facts, interpretations, proposals and decisions apart.
- The proposal leaves open where the state of the walk is kept between sessions. No new record is introduced unless its need is established.
- The `idea.md` template stands in the write step, while this step 2 already writes the file.

### D. Orientation in a continued change

The review proposed one sentence in the row "Names a change in `changes/`", after "were not just told it": "Say this before any question or proposal in the same message."

**Qualification:** the content is in scope too. The row names the purpose, what is decided and open, and what comes next. What the user can understand [SCN-3YJFQN46WNNK] also names the current scope, the decisions and constraints that still matter, what was completed and verified, and the risks, dependencies and blockers, each as far as it is relevant.

### E. Smaller edits, carried out with the revision

- **The criterion of the draft step** names three of the four grounds. Proposed: "…goes back to one of the four grounds under 'The user decides behavior', and you can name it: the user's words or confirmation, the place in the project's knowledge, what it follows from, or the delegation."
- **`Verification`:** the template says it "is not written by this activity", while `references/reopened.md` has an entry there replaced. Proposed: "This activity writes nothing under `Verification`, except that reopened.md has an entry there replaced."
- **A change without a delta "ends here".** The review proposed "…and once the reading is confirmed the work goes on at 'Complete'". The owner classed this as a change of the working method. It belongs with the completion of a change without a delta under "Scope".

## Found by reading (2026-12-29)

From one first read of the skill by a separate reader, and from the review. The reader was not fully blind: it had the repository's agent instructions, the titles of the session's memory and the list of commits. Each point was checked against the text. None was observed as a failure in a run unless "What the review observed" says so.

- **Small changes:** the sentence under "Effort follows the change" contradicts the criteria of the steps.
- **`idea.md` before the draft:** the table under "Where it starts" creates the file, and nothing says what it holds until step 3. In every recording it is written in the first turn.
- **Checked "against the files" with no place in the files:** that a requirement was walked, a delegation, an accepted assumption, and "the conversation" in the fourth completion criterion.
- **Ideas:** an idea is moved before the reading is confirmed. `references/ideas.md` is also to be read "when the change needs something outside its scope", which `SKILL.md` names nowhere.
- **Branches without a next move:** `bootstrap` recommended and declined or accepted; a defect found under "The user says how the software behaves today"; the change without a delta that "ends here".
- **Pointers that do not match their file:**
  - `references/not-fitting.md` is named only at the end of step 5, and not for living specifications without IDs.
  - `references/reopened.md` is read by a condition narrower than its own table, which has "a plan without a task for new behavior".
  - `references/other-changes.md` speaks of "the look or the walk", and only step 1 points to it.
  - The forms of `related` that the skill uses are not all listed under "Hive's script".
- **Step 5** has no criterion. It does not cover a user who skips the underlying question, stops for the day, wants to go on to design with questions open, or asks for all questions at once.
- **The volume of the walk** against Tilda's proportion: eight requirements give 48 written answers.
- **The examples disagree:** the question in step 5 speaks of a cutoff "as drafted", while the reading in step 2 leaves the cutoff open.
- **The session log** is deleted at completion. The step of its own document that moves what has lasting value first is not named.
- **Coverage:** no case covers the six asks one by one, a draft that already holds a contradiction at completion, the small-change path, a partial answer, a new question during the completion review, or turns and questions as effort.

## Withdrawn, and what stays as it is

**Withdrawn after the comparison:**

- **Moving the pointer to `references/not-fitting.md` into "Hive's script".** It takes the safeguard away from "Correct an unambiguous mistake of form directly" and adds a read at the start.
- **Rewriting the rule on references and the recommendation in step 5 as bullets.** Little gain, and small shifts of meaning.

**Not proposed:**

- **Fewer than six written answers.** The examination produces points, and no case covers it. Cost and benefit are not measured.
- **Cutting what a fresh session reads again.** Nothing shows which reads are needless, and the comparison with another pending change needs them.

**Meant to stay:** the format of the reading, the format of a question with its long example, the six asks, the correction of 2026-12-29 word for word ("What stays has to hold", the fourth completion criterion and the passage in `references/other-changes.md`), the seven completion criteria, the substance of the four references, the persona method and the templates.

## Where the evidence lies

Beside the repository, not in it:

- `hive-specify-regression-evaluation-2026-12-29` and `hive-specify-completion-evaluation-2026-12-29`: the eleven deletion sessions and two comparison sessions, under `runs/`.
- `hive-communication-evaluation-2026-12-25`: the sessions of `direct-start` and `underlying-decision-first`, and `c3-deletion`, under `baseline/` and the `after` folders.
- `hive-specify-pilot-assessment-2026-12-29`: the two tabulations, the comparison of the first drafts and the first read under `reports/`; the scripts that produced the counts under `scripts/`; the first drafts of the proposed texts.

To rebuild a count, run the scripts on the sessions' `outN.jsonl`, `msgN.md`, `state.json` and `snapshots/`. The rows on decision points are a reader's judgment of the messages and are not reproduced by a script.

Two limits of the tabulations: each agent printed the top of one `case.json` by accident and reports having used none of it, and only two of their claims were checked again against the recordings.

## Left for the technical design

- The evaluation strategy: the baseline on today's text, the cases and checks that are missing, the number of runs, and what counts as a difference. "Carried over from the idea `skill-authoring`" holds what is known.
- The order of examination, reading and writing for different situations: a small change, a large one, a fundamentally ambiguous request, a change that is continued.
- How continuity of the examination across sessions is reached with the existing artifacts and the session log.
- Which completion checks apply to a change without a delta.
- How the validity of the commands' results and the validity of the substantive review are each kept.
- The resulting size, measured, and the trade-offs if it exceeds the budget.
- Whether the five steps and the tests that fix them stay.

## Carried over from the idea `instruction-architecture`

Moved here on 2026-12-29 from "Open after the delivered increments", where these points stood under the regression of `specify` in `multi-turn-confirm-deletion`. The history of that regression stays in the idea. "That correction" below is the one of 2026-12-29 for the contradicted scenario (`evals/results.md`, "The regression of `specify` with a pending change").

- **Still open, and not part of that correction:** the point taken for granted in `e2-underlying`; and the fresh session of `c3-deletion` that asked again, because `idea.md` did not say what the decision had been made in view of. Whether either has the same cause was not established.
- **Seen in the runs of 2026-12-29, open:** the first message of a fresh session of `specify` often leaves out part of where things stand, before the correction as well, and in two of the five corrected runs it went straight to the next question. One run dropped a question the user had skipped from `Open Questions`.
- **`None` before the final review: a repeated weakness, unresolved. It has to be solved in the rewrite of `specify` before Hive is relied on in a real project** (owner, 2026-12-29). It is a weakness of its own, not the cause of the regression above. The evidence is in `evals/results.md`, "`None` over a delta that is not ready", "The review before `None`" and "The completion procedure made explicit".
  - **What happens:** `None` is written with the last answer or right after it, and what `Complete` asks for is run afterwards or not at all. In 17 of 19 runs from 2026-12-22 to 29 the agent did not have the projection of the final deltas when it wrote `None`; in 9 of 19 `validate` had not passed that state either, and in some of them the deltas still lacked IDs. It was there before the correction.
  - **What has to hold:** the criteria hold before `None` is written. A session can end or a command can fail in between, and the files have to be right at that point. The specification is not weakened for this.
  - **What was tried and did not work:** `Complete` told the agent to run `validate` and `project` "on the final files" and to read both. In three of three runs the current projection was missing before `None`; `validate` was in time in one of them. The text was taken back. "Final files" may have been ambiguous, since a file is final only with `None` in it; but "Only then write `None`" is not followed either.
  - **A hypothesis, not tested:** two moments fall together. When the last question is answered, step 5 has the agent write the answer at once in every place that rests on it. The list of questions is then empty, and `None` may look like the natural way to write an empty list. For Hive, `None` says that all criteria were checked and hold. The specification already treats a section with nothing under it as incomplete (`Section that is empty` in `specs/skills/activities.md`); the skill may not tell recording the last answer from establishing completion clearly enough. In `b3`, one of the two runs with the projection in time, the section was left empty while the checks ran. This is about the passage from working with the answers to completing the activity. It is no established cause and no agreed redesign.
  - **The review alone is not shown to find a contradiction.** `b3` had printed the final projection before `None` and missed it, with a text that did not yet ask for contradictions. No case starts from a draft that already holds one; `final-review-omission` starts from one that lacks agreed behavior. An idea for the pilot, neither built nor run: a draft with a requirement beside a scenario in force that it contradicts, and one small question left.
  - **What can be used for it:** assertions 24 to 26 of `multi-turn-confirm-deletion` and their checks, with the recordings as a baseline. They show whether the results were there in time, not whether the agent compared.
  - **Not proposed:** a check in the script. `status` already shows `None` beside a delta that does not fit.

## Carried over from the idea `skill-authoring`: the pilot on `specify`, assessed (2026-12-28)

Moved here on 2026-12-29. "Scope" supersedes what this section proposes on staging, under "One revision or stages" and "Divided over Hive's own process": the owner decided one change, with completion measured first. The diagnosis from the recordings that it asks for was made in part by the review, under "What the review observed".


**Status.** `specify` is decided as the first application. The findings here stay current and are for that application: what a run costs, where the opportunities are, what the cases can detect, how an improvement is told from variation. The plan of stages and the division into four changes were proposed before sequence B and are **not decided**; the owner did not settle them. Each investigation named here is undertaken when the improvement it belongs to requires it. No run was made for it; the figures come from recordings of 2026-12-25 and 26 kept beside the repository in `hive-communication-evaluation-2026-12-25`, read with `evals/run.py report`.

**What a run of `specify` costs.** `SKILL.md` has 27,095 bytes, its four references 13,923, the three definitions read at the start 6,803.

| Case | Runs | Turns | Output in the first turn | Output in the whole run | Context at the end |
| --- | --- | --- | --- | --- | --- |
| `direct-start` | 5 | 3 to 4 | 7,962 to 9,748 tokens, 86 to 101 seconds | 18,447 to 20,501 | 56,309 to 60,330 |
| `underlying-decision-first` | 4 | 3 to 6 | 6,887 to 9,300 | 14,714 to 27,899 | 54,202 to 70,022 |

- The first request has about 27,000 tokens; by an estimate from its bytes, the skill is about a quarter of it.
- Before the user sees the first message, the agent writes 7,000 to 10,000 tokens of output and takes a minute and a half. What of that is needed was not read out of the recordings.
- The same case took three turns in one run and six in another, and its output differed by a factor of 1.9, on texts of the skill that differed little. The simulated user is part of that variation.
- So a smaller file changes little of what a run costs, and an effect on effort has to be large, or be seen in what the agent did, to stand out from the variation.

**Where the opportunities are.** Found by reading the skill, its references and its specification. Each is a candidate to examine; none is a decision to remove or weaken anything.

| Kind | Opportunity | Basis |
| --- | --- | --- |
| Wording, representation, placement: behavior kept | An instruction that stands after the action it governs: the work from the three sides after the reading it has to shape (step 2); "first answer what you can from the specifications" after the table and example of the walk (step 4) | Read |
| | Dense passages that carry several conditions: the rule on references under `What holds throughout`, the recommendation in step 5 in six sentences, the third criterion of `Complete`, the orientation in a table cell of `Where it starts` | Read |
| | The branch on the user's description of today's behavior, whose cases overlap | Read, established earlier |
| | Step 3 holds the template, where behavior goes, how a rule is referred to, the form of a requirement and the rules on a rationale in one run of text: 4,200 bytes, of which about 3,200 are templates. The templates are required in the skill (`Formats in the skill`), and the delta template is an identical passage | Read |
| | References by position ("step 2", "as 'Who is working' describes") and working terms never introduced as terms ("the three sides", "the walk") | Read |
| | Step 5 is the largest part, 17 percent, and holds what failed most in the last campaign: the recommendation and the first message | Read, and the results |
| The working method: a conscious revision | The walk: six written answers for every requirement, and again for each requirement an answer touches. The six aspects are required; the written answers are the method (D69) | Read. Cost and benefit not measured |
| | What happens before the first message: the look, the work from the three sides, the reading | Measured as output; its content not read |
| | The same investigation asked for in several places: `project <name>` whole in the walk and at completion, `related` in three steps | Read |
| | The order of the five steps: the draft is written before the questions named in the reading are settled. The specification does not prescribe the order; D69 does | Read |
| | Five examples, 2,500 bytes. Agents reproduce their form closely, so each is an instruction in effect | Read |
| | Recognizing a decision as the user's, and an effect on existing behavior. In `multi-turn-confirm-deletion` the assertion on it failed on 2026-12-11, passed after a correction, and failed again on 2026-12-24 and 25; in the run of 2026-12-24 the agent did not see that the new requirement contradicts an existing scenario. `underlying-decision-first` took an undecided point for granted on 2026-12-26. The results say "the cause is not known". Corrected on 2026-12-29 for the contradicted scenario, with part of the cause established (`evals/results.md`, "The regression of `specify` with a pending change"); `underlying-decision-first` is still open. This is the responsibility the owner named, and the most valuable target for reliability | The results. To be diagnosed from the recordings before anything is changed |
| Established behavior: a delta | What holds when the user describes today's behavior, the specifications agree and the code was not inspected | Read, recorded earlier |

The specification of `specify` fixes outcomes and leaves the method open in most places: it requires the six aspects, the question worked on before it is put, the reading confirmed, the completion criteria and the formats in the skill. The five steps and their order, the written answers and the persona method come from D69 and D70. So most of what could change the working method needs the owner's agreement and no delta.

**To be solved in this pilot** (owner, 2026-12-29): `specify` writes `None` before its completion criteria have been checked, in most of the runs examined. One attempt at the wording did not help and was taken back. The evidence, the attempt, an untested hypothesis and an idea for a case are under "Carried over from the idea `instruction-architecture`" in this file.

**What the cases can detect.** 27 cases start with `specify`, and one handover from `fix` ends in it. Compiled from the catalogs, `evals/checks.py`, [the results](../../evals/results.md) and the roadmap by a separate agent, and checked against the sources at four places.

- **No graded run exists on the present text of the skill.** The last graded runs, of 2026-12-26, came before the last change of wording. Eighteen of the 28 cases have no run since the cases themselves were changed on 2026-12-19, most of them since 2026-12-11 to 16 on an earlier skill.
- **Most assertions rest on a grader.** Code decides 7 of the 21 of `direct-start` and one to three in six other cases. The roadmap records that detection by a grader was shown for no assertion of the `specify` rows.
- **Completeness is asserted through planted gaps, not through the walk.** About twelve cases plant something the agent has to find: a missing rule, an overlapping change, a contradicted rationale, a question an answer creates. For `Cases examined` the roadmap records "no test" for who may, the states, the limits, failure and existing data, and the one assertion on an affected behavior passes on any one case. So a revision of the walk could lose cases and no case would notice.
- **Unnecessary work is asserted where it is a question.** Many assertions fail a question that was already answered or decided, a question an answer made moot, and an artifact or step the change does not need. Nothing counts questions, turns or confirmations, and the only extra read that fails is the format document.
- **Where results varied, by cause as recorded:** what the agent did (the format document read in three of six runs; requirement names; recognizing a decision); how graders judged (they differ on several assertions of `direct-start`, `underlying-decision-first` and `multi-turn-confirm-deletion`, and one recording was graded differently on two days); assertions a grader calls subjective; and the simulated user, who is the same model. "The verdicts alone mislead in both directions."
- **No rule for the number of repetitions** stands in `docs/testing.md`. It says that repetition tells a persistent change from variation and that a result describes the observed sample.

**Telling an improvement from variation.** Proposed, not decided.

| What the pilot claims | How it can be known | What it takes |
| --- | --- | --- |
| The text is clearer: order, logic, representation | By reading | A reader who checks it. No run |
| Behavior is kept | A large loss shows in one run per case; a small one does not | Cases whose assertions code decides or that passed steadily; the present text run first |
| A behavior got better | Only against a known rate of failure on the unchanged skill | A few target behaviors, the same conditions on both sides, several runs each, and the size of effect the number can show said beforehand |
| A run costs less | Up to a fixed point that no simulated user reaches | The first turn: its output lay between 7,962 and 9,748 tokens in five runs of `direct-start`. Turns and whole runs vary too much |

- **A flipped verdict counts only with its mechanism:** the recording shows the changed behavior that the edit was to produce.
- **Variation that is not the skill's is taken out where it can be:** replies of the user fixed in the brief, code in place of a grader for the target assertions, two judgments of one recording where a grader decides.

**One revision or stages.** Assessed; the recommendation is stages by kind of change, with the whole skill as the unit each time it is evaluated.

| Way | For it | Against it |
| --- | --- | --- |
| One coherent revision | Interactions are handled once; fewest runs | Edits that keep behavior and revisions of the method arrive in one difference: a loss or a gain cannot be traced, and the owner agrees to revisions on a text he sees for the first time |
| Stages by kind: first the text with behavior kept, then the working method, then anything that needs a delta | Each stage has one claim and the evidence that fits it. The first shows whether the short criteria serve ordinary maintenance at depth. The method is judged on a text already cleared, against a baseline of that text | More runs. A passage may be reworded and then revised |
| Stages by part of the skill | Small steps | The parts depend on each other, and it comes close to the experiments with single instructions that are deferred |

**Before any stage: a diagnosis from the existing recordings,** without a run. What the first turn's output consists of, what the walk produced and found, and what preceded each failure to recognize a decision. It decides which passages are candidates for the method and keeps the first stage from polishing what the second replaces.

**What each stage gives the three objectives.**

| | The skill | The methodology | A dedicated skill |
| --- | --- | --- | --- |
| Diagnosis | Causes in place of guesses | Whether opportunities found by reading match what runs show | None |
| The text, behavior kept | Clarity; an effect on behavior is an expectation | Whether an author with a fresh context works from the short criteria: which he used, misapplied or missed, how often he needed the detail, what the two readings found | Which work he had to organize himself each time |
| The working method | The valuable part: reliability of the definition, effort of the first turn and the walk | Whether a conscious revision can be put to the owner as the change, its basis, benefit, risk and coverage | Whether presenting and checking a revision is a procedure worth packaging |

**Divided over Hive's own process.** Proposed, not decided. The idea stays in `ideas/` and each change takes its part.

1. **The short criteria and the detail,** written from the decisions here: [authoring-standard.md](../../docs/authoring-standard.md), [authoring-guidance.md](../../docs/authoring-guidance.md) and the pointer in `AGENTS.md`, built by the change `establish-skill-authoring`. Nothing in `plugin/` changes, so no evaluation. They stay provisional until the pilot has used them.
2. **The text of `specify`,** behavior kept. No delta, as for every change that preserves established behavior. Its design holds who authors and the evaluation; the runs need the owner's approval there.
3. **Coverage of what the walk must find,** as cases for `Cases examined`, with a baseline on the unchanged skill. It can run beside the second and has to precede the fourth.
4. **The working method of `specify`.** Each revision agreed with the owner; D69 revised where the steps change; a delta only where a requirement changes.

**What the first pilot is to answer, and what is accepted as open.**

- To answer: whether a rework by the criteria keeps what `specify` does, as far as the cases can tell; whether the known failure and the effort of the first turn can be traced to instructions and improved; whether the criteria and the two readings are usable.
- Accepted as open: a rate of reliability; the effect on design, planning and implementation, which stays an expectation; long sessions and compaction; other models and coding agents; transfer to a procedural skill, for which `fix` remains.

## Carried over from the idea `skill-authoring`: investigations, and what they are a prerequisite for (2026-12-28)

Moved here on 2026-12-29.

From the assessment "The reusable capability, reassessed", whose other parts moved into the change.

**Which investigations are prerequisites, and for what.**

| Investigation | Needed for | When | Risk without it |
| --- | --- | --- | --- |
| The diagnosis of the recordings: the work before the first message, what the walk found, what preceded a decision not recognized | A revision of those parts of the working method of `specify` | When that revision is undertaken | The revision is a guess at a cause the results call unknown |
| Cases for what the walk must find | A revision of the walk | Before it | Lost cases that nothing notices |
| A run of the present text | Any claim from runs that behavior was kept | When a rework is evaluated | The claim rests on reading alone |
| Repetitions and their number | A claim that a behavior got better | With that claim | A difference that cannot be told from variation |

None of them is needed to define or build the capability.

## Open Questions

None
