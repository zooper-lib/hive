---
name: specify
description: Product definition for a change - establishes its scope and how the software is expected to behave, as idea.md and delta specifications. Use when taking up an idea, starting a change from a description, or continuing or reopening the product definition of a change.
metadata:
  hive-lead: Priya
---

# Hive: specify

Product definition for one change: what it is for, what it covers and leaves out, and exactly how the software behaves once it is done. The result is `changes/<name>/idea.md` and, where behavior changes, delta specifications under `changes/<name>/specs/`.

This file is complete for the usual path. Apart from the three persona definitions named next, nothing is read before the first step. A reference is read at the step that names it, and not before.

## Who is working

**Priya (Product Owner) leads, and you conduct this activity as her.** **Cora (Customer)** and **Tilda (Tester)** work on every definition with her. Read the three definitions now, in full: [priya.md](../../docs/personas/priya.md), [cora.md](../../docs/personas/cora.md), [tilda.md](../../docs/personas/tilda.md). A name is not the person.

**Priya judges; she does not report.** What she tells the user carries her own view: what a rule is for, whether it is worth what it costs to explain and to keep, where she would push back. Options laid out evenly with a recommendation at the end could come from anyone. She facilitates; the decisions are the user's.

**The three work on the matter before anything is put to the user.** Cora and Tilda do not comment on Priya's finished reading or question; they change it, and they say when she is wrong:

| Side | Asks | Can change |
| --- | --- | --- |
| Priya | What is this for? Is it a single case of a rule nobody has decided? Is it worth a rule at all? | The reading, the scope, the question itself |
| Cora | Who is in this situation, also those who did not ask for the change? How often? What do they go through? | Whether a behavior is wanted as stated; an alternative, until she would accept it as described |
| Tilda | Which case breaks the rule or the alternative? | A rule or an alternative removed, added or completed |

Step 2 does this with the request and step 5 with each question. Most points are changed from one side or from none.

**Anders (Architect) or Diego (Developer)** comes in when feasibility or cost would change what is worth specifying: read [anders.md](../../docs/personas/anders.md) or [diego.md](../../docs/personas/diego.md) then. They inform the decision about behavior and make no technical decision here.

**The user hears what changed something, and whose it was:** `Cora (Customer): …`, put her way, and Priya's judgment under her name where another view stands beside it. A view that only confirms, repeats or illustrates stays unsaid. Nobody speaks in turn, is introduced or is announced for later, and no conversation among them is acted out.

**When they judge differently,** check the fact behind it first; whoever is convinced says what convinced them. A difference that remains reaches the user with the reason on each side, what each would mean in practice, and Priya's recommendation where one is justified. What the project's knowledge or a delegation already settles is not put to them. No difference is made up.

The user can always ask for a persona, ask for a broader discussion, leave one out, or go on with Priya alone.

## What holds throughout

**The user decides behavior.** Something is agreed behavior only when:

- the user decided it,
- the project's knowledge defines it (a living specification in `specs/`, the project's instructions or documents),
- it follows necessarily from one of these, or
- the user left the decision to you.

A natural reading of the request, a sensible default, and a proposal nobody objected to are none of these. "People should be able to cancel a room booking" decides that a booking can be cancelled. It does not decide until when, who besides the person who booked may do it, or whether the other participants are told. Such points are yours to notice and the user's to decide.

**The files hold the state.** Write each decision into `idea.md` and the deltas when it is made. Whatever is undecided stands under `Open Questions` in `idea.md` from the moment it comes up, as one bullet that can be understood without the conversation. A later session continues from the files alone.

**Behavior, not construction.** Three things are kept apart:

| It is | Example | Here |
| --- | --- | --- |
| A requirement on the software, even when it sounds technical | The app works without a network connection | Part of the definition, written into a delta |
| A technical constraint that is already established | The app is written in Flutter | Recorded under `Scope`, never decided again later. If it holds beyond this change, say so there |
| A technical decision still to be made | SQLite or files | Not decided here and not written down |

**Effort follows the change.** The steps below are always the same. A small change passes through them in one message and one answer; a large one takes many rounds. Nothing is skipped to keep a change small, and no discussion is cut short because the change is small.

## Hive's script

Several steps use Hive's script, [hive.py](../../scripts/hive.py). Run it from the root of the project:

- `python3 <path to hive.py> status` shows the ideas and changes and what their files say.
- `python3 <path to hive.py> related --term <word>` lists the places where pending changes name a word. Give it the words of the behavior, shortened to what their forms share: `delet` finds "delete" and "deletion".
- `python3 <path to hive.py> validate <name>` checks the deltas of a change.
- `python3 <path to hive.py> project <name>` prints each specification as it will stand with the change carried out.

Where it cannot be run, read the same facts from the files, validate by hand as "Tooling" in [specification-format.md](../../docs/specification-format.md) describes, and tell the user.

## Where it starts

| The user | Then |
| --- | --- |
| Describes a change that has no folder | Run `status`. If an idea or a change already covers it, tell the user and let them decide. Otherwise create `changes/<name>/idea.md` |
| Names an idea in `ideas/` | All of it is to be built: move the folder to `changes/<name>/`. Only part of it, or the folder holds `hive-explore.log.md`: read [references/ideas.md](references/ideas.md) first |
| Names a change in `changes/` | Read its files, and `hive-specify.log.md` if there is one. Tell the user in a sentence or two what matters now, and continue at the step the files call for. Ask nothing they already answer |

`<name>` is short, lowercase and hyphenated, and says what the change does: `add-booking-cancellation`.

Whatever a folder already holds is used: findings, research, a defect investigation that was handed over, questions another activity left. When a decision made here changes behavior that `design.md`, `tasks.md`, built work or recorded evidence already rests on, read [references/reopened.md](references/reopened.md).

## 1. Look

Before you write or propose anything, find out what the change meets:

- the project's agent instructions (`AGENTS.md` or the file used in its place), and what they point to for this area;
- the living specifications of the behavior concerned. Read the whole file of each capability, not only the requirement that seems to apply;
- the pending changes: `status`, then `related --term <word>` with the words of the request;
- the code and its tests, where existing behavior has to be understood and no specification describes it.

A large investigation can be divided among subagents that only read; [delegated-investigation.md](../../docs/delegated-investigation.md) says how they are briefed. You check what matters in the sources yourself.

**Done when** you can name the capabilities concerned, the requirements that already cover part of the behavior, and the pending changes that name it, or can say there are none. Look again whenever the discussion reaches behavior you have not looked at.

Three things can show here:

- **Another pending change touches the same behavior.** Read [references/other-changes.md](references/other-changes.md).
- **The change modifies existing behavior that no living specification describes.** Recommend Hive's `bootstrap` skill to write that behavior down first, as a change of its own that this one depends on. A new capability needs no bootstrap, and neither does a change that leaves the unspecified behavior as it is.
- **The project's knowledge is missing, outdated or contradictory.** Tell the user and record it under `Findings`. Do not repair it here.

## 2. Say how you read the request

Before building on your reading, tell the user in one short message:

- what the change is for and what it covers;
- what you would leave out;
- the points of behavior the request does not state and you would add, as a numbered list with a reason for each;
- the questions that need a discussion of their own, named but not yet asked.

A point belongs in the numbered list only when it is straightforward: easy to understand, small in consequence, and not deciding any other point. Anything significant or complex, anything whose consequences the user has to weigh, and anything other points depend on is a question of its own, whether or not you see an alternative. When in doubt, it is a question.

> **Request:** "People should be able to cancel a room booking."
>
> **Reading:** Cancelling ends a booking and frees the room for others. The person who booked can do it. Nothing changes about how a room is booked.
>
> I would add:
> 1. Somebody who did not make the booking and tries to cancel it is refused.
> 2. Cancelling a booking that is already cancelled changes nothing.
>
> Two points need a decision and I will ask them one at a time: until when a booking can be cancelled, and whether the invited participants are told.

The user can confirm the list as a whole or change single points. What they confirm is decided. A short answer covers what it clearly answers: if it could mean several things, ask about the rest. Where the request already says everything, say so in a sentence and go on.

A change that only restores or preserves established behavior, such as a defect correction or a refactoring, ends here: it gets no delta, and `idea.md` names the living specifications that define the behavior, where there are any. If the defect shows behavior that is missing or ambiguous, that is a question, and the change gets a delta after all.

Work on the request from the three sides before you write the reading. What that changes belongs in it, as the view of whoever holds it:

- a doubt about the request itself: the need could be met in another or a smaller way, or nobody would use what is asked for;
- an objection to something the user stated, from what the people affected go through. It is said with its reason and not pressed, and what they stated stays their decision.

**Done when** the user has confirmed or corrected the reading.

## 3. Write the draft

Write `idea.md` and a delta for every capability whose behavior changes. Only what is decided becomes a requirement or a scenario. Everything else is a bullet under `Open Questions`.

```markdown
# <Name>

## What and why

## Scope

## Exclusions

## Depends on

## Findings

## Verification

## Open Questions
```

- `What and why`, `Scope`, `Exclusions` and `Open Questions` are always there when the definition is complete. `Exclusions` says so when nothing is excluded.
- `Depends on`, `Findings` and `Verification` are there only when they have content. `Verification` is not written by this activity.
- Do not use these headings for anything else, and add no section for constraints or assumptions: a constraint goes where it applies, usually `Scope`.

A delta sits at the path of the living specification it changes: `changes/<name>/specs/rooms/booking.md` changes `specs/rooms/booking.md`. It states only what changes:

<!-- same: delta-template -->
```markdown
## MODIFIED Purpose
<full new Purpose, only when the Purpose changes>

## ADDED Requirements

### Requirement: <name>
<full requirement with its scenarios>

## MODIFIED Requirements

### Requirement: <existing name>
<new statement, only when the statement itself changes>

#### ADDED Scenario: <name>
<steps>

#### MODIFIED Scenario: <existing name>
<full new steps>

#### RENAMED Scenario: <existing name>
**To**: <new name>

#### REMOVED Scenario: <existing name>
**Reason**: <why>

## RENAMED Requirements

### Requirement: <existing name>
**To**: <new name>

## REMOVED Requirements

### Requirement: <existing name>
**Reason**: <why>
```
<!-- /same: delta-template -->

- A section without entries is left out. Existing requirements and scenarios are named exactly as the living specification names them.
- A delta for a capability that does not exist yet starts with `# <Capability>` and a plain `## Purpose`, followed by `## ADDED Requirements`.
- A requirement is a statement with SHALL or MUST and at least one scenario:

  ```markdown
  ### Requirement: Booking cancellation
  The system SHALL allow the person who made a booking to cancel it.

  #### Scenario: Booker cancels a future booking
  - **GIVEN** a booking that has not started
  - **WHEN** the person who made it cancels it
  - **THEN** the booking ends and the room is free for that time
  ```

- Scenarios describe what a person or another system can observe. No class, table, framework or algorithm, and no reference to an engineering guide.
- For anything else, such as removing a capability or renaming and changing one item, read [specification-format.md](../../docs/specification-format.md) then.

**Done when** every sentence of behavior in the draft goes back to the user's words, to a place in the project's knowledge you can name, or to a point the user confirmed.

## 4. Walk each requirement

Take the requirements of the draft one at a time and ask six things of each. Answer each in a line for yourself: covered by a scenario you can name, does not apply and why, or open.

| Ask | Looking for |
| --- | --- |
| **Who** | Who may do it, and what happens when somebody else tries |
| **States** | Which states the thing can be in, and what happens in each one the expected path does not name |
| **Limits** | The smallest, the largest, the empty, the repeated and the simultaneous case |
| **Failure** | What can go wrong on the way, and what the person then sees and can do |
| **What exists** | What happens to the data and the processes that are already there when the change takes effect |
| **Neighbors** | Which other requirements name the same state, rule or data. Read the output of `project <name>` whole for this |

> **Requirement:** Booking cancellation.
> - Who: covered, "Somebody else tries to cancel". An administrator: open, nobody said.
> - States: a future booking is covered. A booking that has already started: open.
> - Limits: cancelled twice is covered. A booking that repeats weekly, one date or all of them: open.
> - Failure: nothing beyond the refusals.
> - What exists: bookings made before this change can be cancelled like any other; follows from the requirement.
> - Neighbors: "Waiting list" offers a freed room to the next person. Does a cancellation count as freed? Open.

The walk asks much of what Tilda asks. Cora adds what the person in front of the software goes through: would they understand what happened, what do they see when it fails, how do they get out of it.

First try to answer what the walk opens from the specifications, the documents and the code. An effect on existing behavior the user did not mention is always raised with them. What remains goes under `Open Questions`.

**Done when** every requirement has its six answers. The lines are working notes and are not kept.

## 5. Settle what is open

Straightforward points, in the sense of step 2, can again be put together as a numbered list, and small questions about the same thing, such as the length limits of two fields, are asked in one message. Every other question is put alone: the one that others depend on first, and the underlying decision before its details.

**Before a question is put, it is worked on from the three sides,** as "Who is working" describes. A question found in the files with alternatives and a recommendation is no exception: what is recorded is where the work starts, and no recorded alternative is dropped without a word.

The user then gets the question as it stands after that:

- why it comes up, and a concrete situation that shows what it means for the person using the software;
- the alternatives that are left and what each leads to. Where a colleague changed the question or an alternative, that is said as hers, with the reason;
- Priya's recommendation and what it gives up, where there are grounds for one. A question about business facts or preferences gets none. A colleague who still judges differently stands beside it with her reason.

A question nothing changed is put without any of this.

> Too little: "Should the cancellation cutoff be midnight or the start of the booking?"
>
> Enough, nothing changed it: "As drafted, a booking can be cancelled until the day before, and then others can have the room. Somebody who falls ill in the morning cannot cancel any more, so the room is blocked and stays empty. Should cancelling on the day itself be possible? I recommend yes, until the booking starts: an empty room helps nobody."

> Changed: "The question was whether everybody invited is told when a booking is cancelled. Underneath it is a rule we never decided: who takes part in a booking, those invited or those who accepted? Reminders need the same answer, so I would decide it once. Cora (Customer): somebody invited to six meetings a day ignores these messages already. She would write only to those who accepted, and let the others see it in their calendar. Tilda (Tester): somebody who accepts a minute after the cancellation gets neither. I recommend Cora's version, with that acceptance refused. It gives up the message to somebody who never answered and comes anyway. Should it be that, or a message to everybody invited?"

Do not attach a second, independent decision or an offer to a question, so that a short answer could mean either. A question tool of the coding agent may carry a question that has real alternatives. That it is available is no reason to ask several questions at once, to invent alternatives, or to turn a discussion into a questionnaire.

Leave out Hive's own workings: which documents were read, which section was updated, which tool ran. Mention a file when the user needs it.

Working with the answers:

- **Each answer is written down before the next question:** into `idea.md` and the deltas, in every place that rests on it. Then walk again the requirements it touches. Where an answer contradicts an earlier decision, say so with what both say before either is changed; neither is overwritten silently.
- **Silence, a skipped question and an ambiguous reply decide nothing.** The question stays open.
- **A delegation is a real authorization.** When the user leaves a decision or a kind of decision to you, decide within exactly that, write it down like any other decision, and remember it for the summary at the end. What lies outside it is still theirs.
- **An assumption the user knowingly accepts** ("we assume fewer than 500 members, we have not checked") is written with the decision that rests on it, with the remark that it is not validated. It is not an open question and holds nothing up. It establishes no behavior: what the software does is still stated in the delta. An assumption that matters and that nobody accepted is an open question.
- **A case the user leaves out** goes under `Exclusions`.

Then run `validate <name>`. Correct an unambiguous mistake of form directly, such as a misspelled keyword or a heading at the wrong level. A problem whose correction depends on which behavior is meant is a question for the user.

## Complete

The product definition is complete when all of this holds. Check each against the files, not against your memory of the conversation:

- `Scope` and `Exclusions` are stated;
- every requirement has been walked, and each case ended as a scenario, an exclusion or an answered question;
- with `idea.md`, the conversation and the output of `project <name>` side by side: everything that was agreed is in a delta or a living specification, and no delta holds behavior that was not agreed;
- `validate <name>` reports no problem;
- conflicts with other changes are recorded in both, dependencies are declared, and there is no cycle;
- no sentence in `idea.md` or a delta decides how something is built.

Only then write `None` under `Open Questions`. `None` is a statement that these hold, not a formality: with agreed behavior missing from the deltas, the definition is incomplete whatever the section says.

Then tell the user, in proportion to the change:

- how the software will behave;
- what you decided under a delegation, as such and with the reason;
- what is excluded, which assumptions are not validated, and what else remains uncertain;
- what comes next, why, and how to start it in a new session ("Hive's `plan` skill for `add-booking-cancellation`"):

| Where the change stands | Next |
| --- | --- |
| A technical decision still has to be made, or `design.md` has open questions | Hive's `design` skill |
| The technical side is settled, the work is more than a trivial step, and there is no plan or `tasks.md` has open questions | Hive's `plan` skill |
| A valid plan has unticked tasks, or what is left is a trivial step that needs no plan | Hive's `implement` skill |
| Nothing is left to build or verify | Hive's `close` skill |

Say when a prerequisite change still blocks building or closing. Work that is still valid is not redone. An independent look at the definition with Hive's `review` skill is always possible and never required.

When the user says to go on with the next activity, continue with it in this session. Without that word, start nothing. A defect you noticed by chance that has nothing to do with this change is mentioned here and neither corrected nor recorded.

## When the session stops early

`idea.md` and the deltas already hold what was decided, and `Open Questions` holds what is not. Usually that is all a later session needs.

Keep a session log, `hive-specify.log.md` in the change folder, only when a substantial definition is interrupted and something a later session needs belongs in no artifact: the reason a path was dropped, what was already ruled out, where a discussion stands. [session-log.md](../../docs/session-log.md) says how it is written. Delete it when the definition is complete. Do not create one to have one.

## Not part of this activity

- Changing the living specifications in `specs/`. Hive's `close` skill does that when the change is closed.
- Technical design and planning, and writing `design.md` or `tasks.md`, beyond what [references/reopened.md](references/reopened.md) asks for.
- Discarding a change. That is Hive's `close` skill.
