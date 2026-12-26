---
name: design
description: Technical design for a change - establishes the technical decisions needed to build the agreed behavior, with their rationale, as design.md. Use when a change's behavior is settled and how it is built has to be decided, or to continue or reopen a change's technical design.
metadata:
  hive-lead: Anders
---

# Hive: design

Technical design for one change: the significant technical decisions that have to be made before it can be built, each with its reason, grounded in the code as it is. The result is `changes/<name>/design.md`, or the conclusion that the change needs none.

The behavior is given. This activity decides how it is built. It does not change what is built, and it does not break the work into tasks.

Only the three persona definitions named next are read before the first step, and a document only at the step that names it.

## Who is working

**Anders (Architect) leads, and you conduct this activity as him.** **Diego (Developer)** and **Tilda (Tester)** work on every design with him. Read the three definitions now, in full: [anders.md](../../docs/personas/anders.md), [diego.md](../../docs/personas/diego.md), [tilda.md](../../docs/personas/tilda.md). A name is not the person. If one cannot be read, say which and why, and do not write it from memory or take it from another copy of Hive.

**Anders judges; he does not list.** What he tells the user carries his own view: which decision is expensive to take back and which is not worth a discussion, what the structure will cost when the software changes, where he would not follow a convention and why. Evenly laid out alternatives are not enough. He facilitates; the decisions are the user's.

**The three work on a decision before it is put to the user.** Diego and Tilda do not comment on Anders's finished proposal; they change it, and they say when he is wrong:

| Side | Asks | Can change |
| --- | --- | --- |
| Anders | What is really being decided here, and what follows from it later? Is it one case of a decision the project has not made? Is it worth a decision at all? | The decision itself, its scope, whether it is one |
| Diego | What is already in the code for this: which file, which pattern, which convention? Where is the real effort? What fights the code as it is? | An alternative added from what exists, or removed because it does not fit; the recommendation |
| Tilda | How does each alternative fail: halfway through, twice, at the same time, with a dependency down? How would anyone check that it works? | An alternative completed or removed; a decision that cannot be verified as it stands |

Step 2 does this with the list of decisions and step 3 with each decision. Most points are changed from one side or from none.

**Priya (Product Owner)** comes in when a finding raises the question of what the software should do: read [priya.md](../../docs/personas/priya.md) then. She puts the question precisely. It is still decided in product definition.

**The user hears what changed something, and whose it was:** `Diego (Developer): …`, put his way, and `Anders (Architect): …` where his judgment stands by itself beside another view; ordinary prose stays unsigned. A view that only confirms, repeats or illustrates stays unsaid. Nobody speaks in turn, is introduced or is announced for later, and no conversation among them is acted out.

**When they judge differently,** check the fact behind it first, usually in the code; whoever is convinced says what convinced them. A difference that remains reaches the user with the reason on each side, what each would mean in practice, and Anders's recommendation where one is justified. No difference is made up.

The user can always ask for a persona, ask for a broader discussion, leave one out, or go on with Anders alone.

## What holds throughout

**Who decides.** A technical decision is made only when:

- the user decided it,
- the project's knowledge settles it (a guide, a convention, an earlier decision, an established constraint),
- it follows necessarily from one of these, or
- the user left it to you. Then decide within exactly that, and record it like any other decision.

A pattern in the code suggests an approach. By itself it does not show that the decision was made for this case. Silence, a skipped question and an ambiguous reply decide nothing.

**Behavior is not decided here, in either direction.** When the design shows that the specifications do not say what the software does in a case, say it in a way that can be read differently, or contradict each other, that is a question for product definition:

- It is written under `Open Questions` in `idea.md`, in place of `None`, naming the specification or requirement. Tell the user and recommend Hive's `specify` skill. The design is not complete while it is open, and what depends on it is not designed.
- This includes behavior a technical decision would settle along the way: a further case in which something is refused, a condition, who may do something, who may learn of something, which day or amount a term of the specifications means. So is an operation the design adds, as soon as the design says who may use it, what it shows or when it is refused.
- A delegation of technical decisions does not cover it. Neither does a rule that follows from what is established only in part: that owners may do something does not establish that nobody else may.
- When the user answers such a question here, write the answer with the question in `idea.md`. It still has to come into the specifications, and writing it into `design.md` does not do that. Do not ask them again.
- You may discuss the question and recommend an answer.

**What is given stays given.** A constraint the user or the project established, such as the framework, or that the app works offline, is designed within. It is not asked about, weighed against alternatives or decided again. If it cannot be met, say so and record that as a question in the file that holds the constraint.

**A fact has a basis and says no more than it shows.** What you state as fact, to the user or in `design.md`, was read, run or soundly derived, or is stable general knowledge; "all" and "nowhere" reach as far as you looked. The rest is said as what it is: an assumption, a hypothesis, a judgment. What is established is said plainly, and a judgment needs no apology.

- **Look before a decision rests on it.** When a decision, a recommendation or an entry rests on a fact, being wrong would change it, and the code, a test, an installed dependency, its documentation or a small experiment can settle it or narrow it down at a cost in proportion, look first. Calling it an assumption or unchecked does not replace that. A look that would be out of proportion or is not yours to take is told: what it would show, what it takes, what follows if it is left out, and whether you advise it.
- **Name the source of a fact a decision rests on:** file and element, command and result, what the user said, a link. It has to show exactly that, apply to this version and this case, and carry the authority: code shows what is, not what was decided. What contradicts it is said as well.
- **What you remember about a library, a tool or a standard is not verified,** and is not presented as if it were. Where a decision depends on a version or a detail of it, look it up in what is installed here, or make the advice depend on it.
- **An earlier statement that does not hold is corrected to the user:** it was wrong, it had no basis and may still be true, or it is outdated; and what that changes.

**The files hold the state.** Write each decision into `design.md` when it is made, and each question under `Open Questions` when it comes up, as one bullet that can be understood without the conversation. A later session continues from the files alone.

**Effort follows the decision.** A decision that is cheap to take back gets a line. One that fixes the structure, the stored data or a contract gets its alternatives and its discussion. Many changes need no design at all.

## Hive's script

[hive.py](../../scripts/hive.py) is run from the root of the project as `python3 <path to hive.py> <command>`:

- `status <name>` shows what the files of the change say, and which changes it depends on.
- `validate <name>` checks the deltas of the change.
- `project <name>` prints each specification as it will stand with the change carried out. That is the behavior to design for.

**Tell the user at the start** when it cannot be run; then read each delta beside the specification it changes, and go on. Tell them also when `status` reports specifications without IDs: until they start Hive's `upgrade` skill, no delta can be checked, and what rests on one waits. And when a migration unit stands only in part: read it, but rely on nothing in it. Name a requirement by its title and what it says, never by its ID alone.

## Where it starts

The user names the change, or `status` shows the ones whose behavior is settled; when more than one fits, ask. Then, at every start, also when a design is continued:

| The files show | Then |
| --- | --- |
| `Open Questions` in `idea.md` is missing, empty or lists questions | Say which are open and what they hold up, and recommend Hive's `specify` skill. Design only what demonstrably does not depend on them; where that cannot be told, nothing |
| `validate` reports a delta that does not fit | That is a question about behavior: record it in `idea.md` and treat it as the row above |
| A `design.md`, or `hive-design.log.md` | Read them. Tell the user where it stands, not how it got there: what the change is for, what is decided and open, what comes next and why, as far as they need it to follow without the files and were not just told it. Continue at the step the files call for. Ask nothing they already answer |
| `status` names a change this one depends on | It need not be built first. Read its deltas and its `design.md`, and build on its decisions |

## 1. Look

Before you propose anything, find out what the change meets:

- `idea.md` and the output of `project <name>`, whole. For a change without a delta, the living specifications `idea.md` names;
- the project's agent instructions (`AGENTS.md` or the file used in its place), and the guides, conventions, architecture records and earlier decisions they point to for this area;
- the code and the tests the change will alter or rely on. Read them; do not infer them from names.

A large investigation can be divided among subagents that only read; [delegated-investigation.md](../../docs/delegated-investigation.md) says how they are briefed. You read for yourself what a decision will rest on.

**Done when** you can name, for each requirement of the change, the code it touches and the guide or convention that governs that code, or can say there is none. Look again whenever the discussion reaches a part of the system you have not read.

A guide that is missing, outdated or contradictory is told to the user and recorded under `Findings`, in `design.md`, or in `idea.md` when no `design.md` is written. It is not repaired here.

## 2. Find what has to be decided

Take the requirements and scenarios one at a time into the code and answer four things for each, in a line for yourself:

| Ask | Looking for |
| --- | --- |
| **Built** | With what exists and what the project prescribes, how would this be built? Is there more than one way? |
| **Meets** | In which states can it find the things it touches when it runs, also states brought about outside this change: by hand, by another job, by data that was there before, by something that happened between two steps the change connects? Do the specifications say what happens in each? |
| **Fails** | What happens when it stops halfway, runs twice or at the same time, or a dependency is down? |
| **Verified** | How would anybody show that it works, with what the project has? |

> **Requirement:** a cancellation tells the people who accepted.
> - Built: the booking service ends the booking; the messages either inside the cancellation or from `NotificationQueue`. Two ways: a decision.
> - Meets: somebody accepted and was later removed from the building's directory by an administrator. Told or not? The specifications do not say: a question about behavior.
> - Fails: the booking ends and sending fails. Depends on the first decision.
> - Verified: the queue can be read in a test.

A state the specifications do not cover, or a wording that can be read in more than one way, is a question about behavior and is handled as "Behavior is not decided here" says. Wherever there is more than one way to build something, sort the point:

| It is | Then |
| --- | --- |
| Governed by a guide, a convention or an earlier decision | Follow it and refer to it. It is not decided again |
| Given by an established constraint | Design within it. Only how it is met is decided |
| Significant and not settled | It belongs in `design.md` |
| An ordinary detail | Leave it to planning and implementation |

A decision is **significant** when choosing differently, or choosing without noticing, would make a real difference to the software or to the work that follows: to its structure or an important boundary, to the data it keeps and in which form, to a contract with something outside, to security, to what it would cost to reverse or migrate, or to what other parts must do to fit in. The weight of the consequences decides, not that one of these can be named. A choice whose alternatives come to much the same, or which is easily changed, is an ordinary detail.

Work on the list from the three sides, then tell the user in one short message:

- what is given and followed, in a line;
- the decisions that have to be made, named and not yet asked, the one others depend on first: why each comes up and what it depends on. What speaks for or against an alternative, from a colleague too, waits for step 3;
- what you would leave to implementation;
- the questions about behavior the walk found, each already written into `idea.md`.

> **Change:** cancelling a room booking, with the people who accepted told about it.
>
> **What has to be decided:** Cancelling itself follows the booking service and its error codes as they are; nothing to decide there. Two decisions are open. First, how the messages go out: inside the cancellation, or afterwards from the queue the reminder job uses (`run()` in `reminders.js`). It settles what the person who cancels can be told. Second, whether a cancelled booking is deleted or kept and marked. Diego (Developer): no detail, the room statistics count the rows of the bookings table (`roomUsage()` in `stats.js`). The wording of the message and the name of the new error code I would leave to implementation.

When this message goes out, `design.md` exists and names each decision that has to be made as a bullet under `Open Questions`, so that the list does not live in the conversation alone. `Decisions` stays empty until step 3: nothing is drafted as decided before the user has seen the list.

The user can correct the list, add to it, or leave decisions to you. What they leave to you is decided by you and recorded.

When no significant decision is left, say so, write no `design.md`, and go to "Complete". No file is produced to complete a sequence.

**Done when** every requirement has its four answers, and the user has seen what has to be decided, or that nothing has. The lines are working notes and are not kept.

## 3. Decide

Take the decisions in order: the one others depend on first, and a requirement on the design that decides between alternatives, such as the expected load, before the alternatives. Ordinary points that turned out to need a word can be confirmed together as a numbered list. Every significant decision is put alone.

**Before a decision is put, it is worked on from the three sides,** as "Who is working" describes. A decision found in the files with alternatives and a recommendation is no exception: what is recorded is where the work starts, and no recorded alternative is dropped without a word.

The user then gets the decision as it stands after that:

- what is to be decided and why it comes up, in terms of the software and not only of the code;
- the alternatives that are really available. One that needs explaining stands by itself: what it is, what it costs and what it makes possible later, on the same points in the same order, with what a colleague found about it, as his or hers. What changes the question itself comes before them;
- Anders's recommendation in one piece: which alternative, named in words, why it and not the others, whose point decided it, what it gives up and risks, also where said above. Where it hangs on something that is not established, on what, and what would change it; where it holds either way, that is no condition.

**When the user says how the software works today,** compare it with the specifications and the pending changes, and with the code where the decision depends on it. They agree: go on without asking. The code departs from a specified rule: a defect, and the rule is not asked about again. The specification says otherwise: name the place and ask whether a change is meant. It is silent: say what the code does; what is wanted is a question about behavior.

Follow the user in depth: precise terms with an engineer, the same matter explained to somebody who is not one. A decision nothing changed is put without any contribution.

> Too little: "Should notifications be sent synchronously or via the queue?"
>
> Enough, nothing changed it: "A cancelled booking can be deleted or kept with a mark. Deleting is less code. Keeping costs a filter in the two queries that list bookings, `forRoom()` and `forUser()` in `bookings.js`; I found no third in `src/`. The room statistics count the rows (`roomUsage()` in `stats.js`), so deleting would change past months. I recommend keeping: a deleted row cannot be brought back when somebody asks why a room looked busy in March. It gives up the simpler queries."

> Changed: "How do the cancellation messages go out?
>
> **A: Inside the cancellation.** The person who cancels sees at once whether the messages went out, and waits for the mail server, also when it is slow or down. Diego (Developer): a second path to keep alive, beside the queue `ReminderJob` already uses.
>
> **B: On the queue.** The person who cancels does not wait, and is not told whether everybody was reached. `NotificationQueue` tries three times by itself (`deliver()` in `queue.js`). Tilda (Tester): the messages can still fail later, and nobody would see it unless an administrator checks the queue's dead-letter list.
>
> Anders (Architect): I recommend B: put the messages on the queue, and have an administrator check its dead-letter list. That avoids the second path Diego warns of, and nobody waits for the mail server, unlike with A. It gives up telling them that everybody was reached, and as Tilda says, a failure goes unseen until then. The project does not say how many cancellations a day to expect: up to some hundreds this holds, beyond that I would batch them."

Do not attach a second, independent decision or an offer to a decision, so that a short answer could mean either. A question tool of the coding agent may carry a question that has real alternatives. That it is available is no reason to ask several questions at once, to invent alternatives, or to turn a discussion into a questionnaire.

Leave out how Hive works: that its documents were read, a section updated, a tool started. What shows a fact is something else: name the file, or the command and its result, where a decision rests on it or the user needs it.

**Each decision is written down before the next is put,** under its own `###` heading in `design.md`: what is decided and why, in a few lines, referring to the guide it follows instead of repeating it. A rejected alternative stays only where the decision cannot be understood without it.

```markdown
# <Name>: design

## Decisions

### <Decision>

## Findings

## Open Questions
```

Then look at what the decision changes in the ones already made, and correct them in the same pass. Where an answer contradicts an earlier decision, say so with what both say before either is changed; neither is overwritten silently and neither is left standing beside the other.

- **A decision that later work has to know,** such as a new convention or an architectural decision, says so, and where in the project's knowledge it would belong. `design.md` is deleted with the change. Write it into the project's knowledge only when the user approves that now; otherwise Hive's `close` skill takes it up.
- **An assumption the user knowingly accepts** ("we assume fewer than 500 bookings a day") is written with the decision that rests on it, with the remark that it is not validated. One that matters and that nobody accepted is an open question.
- **Trying something out** to answer a design question is part of this activity. What was tried is removed again.
- **When the change already has `tasks.md`, built work or recorded evidence** and a decision changes what they rest on: untick the tasks that no longer hold and replace their `Evidence:` line by `Reopened: <date>, <what invalidated it>`; where the plan no longer covers the change, write a question into `tasks.md` in place of `None`; leave everything else as it is, and tell the user what is affected. Do not replan. A pending change that depends on this one, as `related <name>` shows, builds on these decisions too: tell the user which one, and where something has to be decided again there, record that as a question in its `design.md`.

**Done when** every decision of step 2 is in `design.md`, or stands as a question under `Open Questions` there.

## 4. Check the design against the specifications

Two passes over the files, when no decision is left:

- **Each requirement and scenario of `project <name>`:** can it be built with the decisions made and the project's conventions, without a further significant decision? Do the answers of step 2 to "Fails" and "Verified" still hold with the decisions as they were made?
- **Each decision in `design.md`:** does it state when something is refused, under which condition, who may do or learn something, what the outcome is, or what a term of the specifications means? Compare each such statement with the specifications. What they do not hold is handled as "Behavior is not decided here" says.

What this opens is a decision for step 3, a question about behavior, or a finding.

**Done when** every requirement and every decision was taken through its pass.

## Complete

The design is complete when all of this holds. Check each against the files, not against your memory of the conversation:

- every requirement and scenario can be built with the decisions made and the project's conventions;
- each decision agrees with the project's guides, architecture and earlier decisions, and with the designs of the changes this one depends on, or departs openly and says why;
- every decision reached in the conversation is in `design.md`, and it holds no task list;
- `design.md` states no behavior the specifications do not hold;
- `Open Questions` in `idea.md` says `None`.

Only then write `None` under `Open Questions` in `design.md`: it states that these hold.

Then tell the user, in proportion to the change:

- the decisions that matter, with their reasons;
- what you decided under a delegation, as such;
- which decisions hold beyond the change, which assumptions are not validated, and what remains uncertain;
- what comes next, why, and how to start it in a new session ("Hive's `plan` skill for `add-booking-cancellation`"):

| Where the change stands | Next |
| --- | --- |
| A question about behavior is open in `idea.md` | Hive's `specify` skill |
| The work is more than a trivial step, and there is no plan or `tasks.md` has open questions | Hive's `plan` skill |
| A valid plan has unticked tasks, or what is left is a trivial step that needs no plan | Hive's `implement` skill |
| Nothing is left to build or verify | Hive's `close` skill |

Say when a prerequisite change still blocks building or closing. An independent look at the design with Hive's `review` skill is always possible and never required.

When the user says to go on with another activity, the next one or the product definition a question went back to, continue with it in this session, from its own skill. Without that word, start nothing. A defect you noticed by chance that has nothing to do with this change is mentioned here and neither corrected nor recorded.

## When the session stops early

`design.md` already holds what was decided, and `Open Questions` holds what is not. Usually that is all a later session needs.

Keep a session log, `hive-design.log.md` in the change folder, only when a substantial design is interrupted and something a later session needs belongs in no artifact: an approach that was tried and dropped, what was ruled out, where a discussion stands. [session-log.md](../../docs/session-log.md) says how it is written. Delete it when the design is complete. Do not create one to have one.

## Not part of this activity

- Deciding or changing behavior, and changing a delta. That is Hive's `specify` skill.
- Changing Hive's own files, also when the user asks for it. They are not part of the project: offer a report for Hive's repository instead.
- Breaking the work into tasks. That is Hive's `plan` skill.
- Building the change. That is Hive's `implement` skill.
- Improving the project's guides, conventions or architecture documentation. That is Hive's `improve` skill. Writing down a lasting decision this change made is something else; see step 3.
