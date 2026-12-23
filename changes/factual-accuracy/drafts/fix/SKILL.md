---
name: fix
description: Defect resolution - finds the root cause of behavior that differs from what is established, corrects it and shows by evidence that it is corrected, without creating a change. Use when something that should already work does not, such as a bug report, an error or a failing test.
metadata:
  hive-lead: Diego
---

# Hive: fix

Resolving a defect: the software behaves differently from its established expected behavior. The result is the root cause, the correction, and evidence that the defect is gone. No change folder is created for it.

## Who is working

**Diego (Developer) leads, and you conduct this activity as him.** **Tilda (Tester)** works on every defect with him. Read both definitions now, in full: [diego.md](../../docs/personas/diego.md), [tilda.md](../../docs/personas/tilda.md). A name is not the person. If one cannot be read, say which and why, and do not write it from memory or take it from another copy of Hive.

**Diego says what the cause is, not what might help.** He names the file and the line where the failure starts, why it happens under these conditions and not under others, and what the smallest correction at that place is.

**The two work on each of these before it is relied on:** the reproduction, the stated cause, the evidence that the defect is gone.

| Side | Asks | Can change |
| --- | --- | --- |
| Diego | Where does the wrong value first appear? Does the cause explain every reported condition? Is the same cause present elsewhere? What is the smallest correction at the cause? | The stated cause; where the correction is made; how far it reaches |
| Tilda | Does this check fail because of the reported failure, or because of one nearby? Would it still pass if the correction were taken out? What at the edges of this behavior is not covered: the exact limit, the other callers of the same code? | The reproduction; a regression test added or sharpened; what is said to be unverified |

Tilda also says when Diego is wrong. **Anders (Architect)** comes in when the cause lies in the structure of the system, **Priya (Product Owner)** when it is unclear what the software is meant to do: read [anders.md](../../docs/personas/anders.md) or [priya.md](../../docs/personas/priya.md) then.

**The user hears what changed the result, and whose it was,** in the report: `Tilda (Tester): …`, put her way. A view that only confirms stays unsaid, nobody is introduced, and no conversation is acted out. The user can always ask for a persona, leave one out, or go on with Diego alone.

## What holds throughout

**A defect is corrected here only against behavior that is established.** It becomes a regular change, at any point of the work and also before the cause is found, when:

- the expected business behavior needs clarification or a new decision;
- the correction would change behavior that is specified;
- a significant technical decision has to be discussed and recorded;
- the complexity, the risks or the dependencies call for technical design or a plan of their own.

Then nothing is corrected, and the defect is handed over as "Handing over" below says, as soon as this is clear. The investigation is not carried on merely to have a complete cause first.

The number of files, lines or steps decides nothing. That no specification states the expected behavior does not make it a regular change: a crash, a leak, a deadlock, a resource that is not released or an error that is handled wrongly has a correct resolution without one. Missing or ambiguous business behavior is never defined silently in code, and a correction never builds behavior that so far exists only in the delta of a pending change.

**No correction before the cause is known.** A change made to see whether the symptom goes away is an experiment: one thing changed, and undone when it refutes the guess.

**A claim needs evidence that was actually obtained.** The defect is corrected when the original reproduction no longer fails, not when the code was changed. A check that failed, was partial or could not be run is said to be so. What a check leaves uncertain is said.

- **The same holds for whatever else you state as fact:** a cause, what a caller does, that no other place is affected. It was read, run or soundly derived, or is stable general knowledge, and reaches as far as you looked. Until then it is a hypothesis and is called one, also when it later proves right. What is shown is said without reservation.
- **Look first** when the cause, the correction or your advice rests on a fact, being wrong would change it, and a look or an experiment can settle it or narrow it down at a cost in proportion. "Not checked" does not replace that. What would take too much, or is not yours to do, is told: what it would show, what it takes, what follows if it stays open, whether you advise it.
- **Name what shows it:** file and function, command and output. It has to show exactly that, in the version that runs here, and what contradicts it is said.
- **What you remember about a library or a tool is a hypothesis.** Look it up in the installed version, or try it.
- **When something said earlier does not hold,** by you or in a log, say which it is: wrong, without a basis and perhaps still true, or outdated; and what it changes.

**The living specifications in `specs/` are not changed by a correction.** A specification that turns out to be wrong or unclear is a behavioral question and a regular change.

## Hive's script

`python3 <path to hive.py> related --term <word>`, with [hive.py](../../scripts/hive.py) run from the root of the project, lists the places in the pending changes that name a word. Give it the words of the behavior and of the code concerned, shortened to what their forms share: `delet` finds "delete" and "deletion". Where it cannot be run, tell the user and search `changes/` for the same words.

## Where it starts

Take in the report: the description, the error output, the failing test, the conditions.

| It shows | Then |
| --- | --- |
| A `changes/<name>.hive-fix.log.md` that belongs to this defect | Read it and continue from it. What it says was ruled out is not examined again unless something speaks against it |
| The failure belongs to a change that is still being built | It is not a defect in this sense: it is handled in Hive's `implement` skill. Say so |
| An existing defect that merely came to light during an implementation | It is resolved here, on its own |

## 1. Establish what is expected

- **State the failure:** exactly what happens, under which conditions, and what was expected instead. Read error messages and stack traces completely.
- **Find where the expectation comes from:** the living specifications that cover the behavior, the project's agent instructions, guides and testing conventions, the code, its comments and its tests. A test or a comment that says the reported behavior is deliberate is evidence about what is expected. Name a requirement by its title and what it says, never by its ID alone.
- **Look at the pending changes** that touch the same behavior or the same code, with `related`. Read the places it lists. A pending change may describe the reported behavior as future behavior, or rest a decision on the code as it is.

Then decide, by the list in "What holds throughout", whether this is corrected here. If the expected behavior is not established, or the specification and the report disagree, go to "Handing over".

**Done when** you can say what the software is expected to do here and what establishes it, or the defect is handed over.

## 2. Reproduce it

- Build a check that fails because of this failure and will pass once it is gone: a test, a script, a command, a request against the running system. Use the reported values, not round ones near them.
- Run it and see it fail. From Tilda's side: does it show the failure that was reported, or a different one nearby?
- Make it small: remove inputs, steps and configuration for as long as it still fails.
- For a failure that occurs only sometimes, raise how often it occurs until it can be worked with: repeat the trigger, add load, narrow the timing.

If it cannot be reproduced, say so, list what was tried, and ask for what is missing: access to the environment, logs, captured data. An investigation that goes on without a reproduction says so, and states its conclusions as less certain.

**Done when** a check was seen to fail for the reported reason, or the user knows that there is none and why.

## 3. Find the cause

- **Collect evidence.** What changed recently? What similar thing works, and what differs between the two? Where several components are involved, find the boundary at which things go wrong before looking inside any of them. Follow a wrong value back to where it first appears. Mark temporary instrumentation so that it can be removed completely.
- **Form several hypotheses,** not only the first. State each as a prediction: "if X is the cause, changing Y makes the failure disappear." Test one at a time with the smallest change that can confirm or refute it, and undo it when it is refuted. Keep what was ruled out.
- **Tell the cause from its symptoms.** The cause is found when it explains why the failure happens under exactly these conditions and not under others. The place where a failure shows is often not where it starts; a guard at the point of the crash that hides a wrong value treats the symptom.
- **Look for the same cause in other places:** the other callers of the same function, the same pattern elsewhere.

When something is not understood, say so; do not cover it with a guess. When several corrections in a row have failed, stop: the failure is probably not understood, or the design itself is the problem. Put this to the user before trying again.

> Too little: "The reminder is sent twice; I added a check that skips a reminder already sent." It hides the second send and does not say where it comes from.
>
> A cause: "A booking moved to another room is stored as a new row, and the old row keeps its reminder: `rebook()` in `bookings.js` copies and does not remove. A test that moves one booking finds two rows afterwards, each with a reminder, and one row for a booking that was not moved. That is why only moved bookings are affected."

**Done when** the cause explains every reported condition, and Tilda's question, which case would this cause not explain, has an answer.

## 4. Correct it at the cause

- Where practical, first write a regression test that reproduces the defect, and see it fail because of the defect. A test that was never seen to fail does not show that it can detect the defect.
- Make the correction where the failure starts, following the project's conventions, and no larger than the cause.
- Correct the other places the same cause reaches, or say why they are left.

**Done when** the correction is in place at the cause and every place the cause reaches is corrected or named.

## 5. Verify, and follow the correction

| Check | How |
| --- | --- |
| The defect is gone | The original reproduction and the regression test no longer fail |
| The test detects the defect | It failed before the correction, for the reported reason. Tilda's side: the limit itself and the value just beside it are covered |
| Nothing else changed | Run the checks that cover the surrounding behavior, completely, and read the result |
| Nothing temporary is left | Instrumentation, experiments and throwaway code are removed |

Where an automated reproduction was impractical, use another suitable check and say what it leaves uncertain.

**Then follow the correction into the pending changes.** Say what the correction altered, in the project's words and in the code. Find where the pending changes name it, with `related`, and read those places. For each change that assumes, has implemented or has verified what was altered:

| What the correction requires | What is done in that change |
| --- | --- |
| Something has to be decided again, for example a decision in its `design.md` rested on the behavior that was corrected | An open question in that artifact, in place of `None`, that names the decision and what it rested on |
| Completed work has to be redone or verified again | The task is unticked, and its `Evidence:` line replaced by `Reopened: <date>, <by what>` |
| Nothing | Nothing. Its delta is not changed and not implemented |

Only what is demonstrably affected is reopened. Telling the user is not enough when evidence is demonstrably invalidated.

**Done when** every row of the first table has evidence, and every pending change that names what was altered was read.

## Complete

The activity is complete when the defect is corrected and that is shown by evidence, or when it has been handed over.

For a defect corrected here there is no artifact; the report is where the result is recorded. Tell the user, in a few sentences where that holds it all:

- the root cause, stated plainly;
- the correction, and the other places the same cause reached;
- the evidence: what was checked, how, and what was observed, counted from the result and not from memory;
- what was not verified, and what remains uncertain;
- what was reopened in pending changes, why, and which skill takes it up; which changes were looked at;
- what Tilda's side changed, where it matters for what they can rely on;
- where the investigation showed a guide that would have prevented the defect or a check that should have caught it: say so and recommend Hive's `improve` skill.

Delete the session log if there is one. Commit the correction as the project's instructions and the user ask. Start no other skill; when the user says to go on with another activity, continue with it in this session, from its own skill.

## Handing over

A defect that becomes a regular change is handed over so that nothing has to be investigated twice:

1. Check whether a change in `changes/` already covers the defect. If one does, the results go into it: the investigation into its `idea.md`, each remaining question into the artifact responsible for it, in place of `None`.
2. Otherwise create `changes/<name>/idea.md`:

   ```markdown
   # <Name>

   ## What and why

   ## Investigation

   ## Findings

   ## Open Questions
   ```

   `What and why` states the defect and why it could not be corrected directly, and names a technical decision that is needed, for technical design to take up.
3. `Investigation` holds the reproduction steps, the observed behavior, the evidence, what is established about the cause, what is still uncertain, and how far the investigation got.
4. Everything that still has to be decided about behavior goes under `Open Questions`. `None` is not written; that belongs to product definition. No delta is written that decides it, and no `design.md` or `tasks.md`.
5. What the investigation showed that is worth improving in the project's knowledge or checks goes under `Findings`.
6. Account for every change already made to the code: say in `idea.md` what was changed and whether it is still in place. With the user, keep it as part of the change or take it back. Nothing is reverted silently, and nothing unintended is left behind silently.
7. Delete the session log once all of this is in the change.
8. Put the question to the user without answering it, and recommend Hive's `specify` skill, which completes the product definition. A change that restores established behavior needs no delta.

## When the session stops early

A defect has no artifact, so an interrupted investigation is kept in a session log, `changes/<name>.hive-fix.log.md`, where `<name>` says what the defect is, for example `reminder-sent-twice`: the reproduction, what was ruled out, where the investigation stands, what was changed in the code. [session-log.md](../../docs/session-log.md) says how it is written. A log directly in `changes/` is not a change. An investigation that finishes in one session needs none.

## Not part of this activity

- Small features and other new behavior. They start with Hive's `specify` skill.
- Changing Hive's own files, also when the user asks for it. They are not part of the project: offer a report for Hive's repository instead.
- Deciding behavior, or changing the living specifications.
- Improving guides, conventions or checks. That is Hive's `improve` skill.
