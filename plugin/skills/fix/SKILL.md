---
name: fix
description: Defect resolution - finds the root cause of behavior that differs from what is established, corrects it and shows by evidence that it is corrected, without creating a change. Use when something that should already work does not, such as a bug report, an error or a failing test.
---

# Hive: fix

Resolving a defect: the software behaves differently from its established expected behavior. The result is the root cause, the correction, and evidence that the defect is gone. No change folder is created for it.

A defect whose correction needs a new decision about behavior, or a significant technical decision, is not corrected here. It is handed over as a regular change, with everything the investigation found.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [debugging.md](../../docs/debugging.md): how a failure is investigated.
- [verification.md](../../docs/verification.md): what it takes to back a claim with evidence.
- [artifacts.md](../../docs/artifacts.md): where specifications and changes live, relationships between changes, where evidence is recorded, the files of a change in case of a handover.
- [knowledge-discovery.md](../../docs/knowledge-discovery.md): how the project's knowledge is found and used.
- [session-log.md](../../docs/session-log.md): the log of this activity, `changes/<name>.hive-fix.log.md`, and the handover to another activity.
- [personas.md](../../docs/personas.md), with the definitions of the lead and the default participant below.

Read when it becomes relevant:

- [specification-format.md](../../docs/specification-format.md), when a pending change has a delta for the behavior concerned.
- [questioning.md](../../docs/questioning.md), when a question has to be put to the user.

Having read a document is not the same as applying it. The steps below say where each procedure is carried out. Where a step names a document, its rules apply at that step; it does not have to be read again.

## Who takes part

- **Lead: Diego (Developer)**, [definition](../../docs/personas/diego.md).
- **Default participant:** Tilda (Tester), [definition](../../docs/personas/tilda.md): reproduction and regression.
- When the cause turns out to lie in the structure of the system, bring in Anders (Architect, [definition](../../docs/personas/anders.md)); when it is unclear what the software is meant to do, Priya (Product Owner, [definition](../../docs/personas/priya.md)). Read the definition then.

## Starting

- Take in the report: the description, the error output, the failing test, the conditions.
- Look for a `changes/<name>.hive-fix.log.md` that belongs to this defect, and resume from it as [session-log.md](../../docs/session-log.md) describes. `<name>` says what the defect is, for example `archive-hang`.
- A failure that belongs to a change still being built is not a defect in this sense. It is handled inside Hive's `implement` skill. An existing defect that merely came to light during an implementation, and has nothing to do with that change, is resolved here, on its own.

## Resolving

1. **Establish what is expected.** Carry out the procedure of [knowledge-discovery.md](../../docs/knowledge-discovery.md) for the behavior concerned: the living specifications that cover it, the project's guides and testing conventions, the code and its tests. The expected behavior does not have to be written in a specification. A crash, a leak, a deadlock, a resource that is not released or an error that is handled wrongly has a correct resolution without one. What matters is whether the expected behavior is sufficiently established.
2. **Look at the pending changes** in `changes/` that touch the same behavior or the same code. Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project, lists the places that name it: `python3 <path to hive.py> related --term <word>`, with the words of the behavior and the files concerned. A correction never implements behavior that so far exists only in a delta.
3. **Investigate** as [debugging.md](../../docs/debugging.md) describes, from stating the failure to telling the cause from its symptoms. Use Tilda's angle for the reproduction. Keep what was ruled out, and where the investigation stands, in the session log as it goes.
4. **Correct it at the cause.**
   - Where practical, first write a regression test that reproduces the defect, and see it fail because of the defect.
   - Make the correction where the failure starts, not where it shows, following the project's conventions.
   - Check whether the same cause is present elsewhere, as [debugging.md](../../docs/debugging.md) describes.
5. **Verify** as [verification.md](../../docs/verification.md) describes:
   - the original reproduction, and the regression test, no longer fail;
   - nothing else changed: run the checks that cover the surrounding behavior;
   - where an automated reproduction was impractical, use another suitable check and say what it leaves uncertain.

   The defect is never called corrected without sufficient evidence.
6. **Follow the correction into the pending changes.** When it alters something a pending change assumes, has implemented or has verified, apply "When an artifact changes after work was built on it" in [artifacts.md](../../docs/artifacts.md) to that change, finding the changes by the method described there, now with what the correction actually altered: reopen the tasks and evidence that demonstrably no longer hold, record a question where something now has to be decided, and leave everything else as it is. Telling the user is not enough when evidence is demonstrably invalidated.

The living specifications in `specs/` are not changed by a correction. If a specification itself turns out to be wrong or unclear, that is a behavioral question and a regular change.

### When it is not corrected here

At any point of the investigation, also before the cause is established, the defect becomes a regular change when:

- the expected business behavior needs clarification or a new decision;
- the correction would change behavior that is specified;
- a significant technical decision has to be discussed and recorded;
- the complexity, the risks or the dependencies call for technical design or implementation planning of their own.

The number of files, lines or steps decides nothing. That no specification states the expected behavior does not by itself make it a regular change. Missing or ambiguous business behavior is never defined silently in code.

Hand over as soon as this is clear. The investigation is not carried on merely to have a complete root cause first: what is established, what is still uncertain and how far the investigation got are handed over as they are. See "Handing over".

## Finishing

The activity is complete when the defect is corrected and that is shown by evidence, or when it has been handed over.

For a defect corrected here:

1. Report to the user, as "Reporting" in [verification.md](../../docs/verification.md) and "Completing an activity" in [communication.md](../../docs/communication.md) describe; a few sentences can hold it all. There is no artifact for this; the report is where the result is recorded:
   - the root cause, stated plainly;
   - the correction;
   - the evidence: what was checked, how, and what was observed;
   - what was not verified, and what remains uncertain;
   - what was reopened in pending changes, and why.
2. If the investigation showed something worth improving in the project's knowledge, conventions, instructions or checks, for example a guide that would have prevented the defect or a test that should have caught it, say so and recommend Hive's `improve` skill.
3. End the session log as [session-log.md](../../docs/session-log.md) describes.

Commit the correction as the project's instructions and the user ask. If the session stops earlier, the last log entry says where to resume.

### Handing over

A defect that becomes a regular change is handed over so that nothing has to be investigated twice, as "Ending" in [session-log.md](../../docs/session-log.md) describes:

1. Check whether a change in `changes/` already covers the defect. If one does, the results go into that change instead of a new one: the investigation into its `idea.md`, each remaining question into the artifact responsible for it, as "Reopening" in [artifacts.md](../../docs/artifacts.md) describes.
2. Otherwise create `changes/<name>/idea.md` with the sections [artifacts.md](../../docs/artifacts.md) defines. `What and why` states the defect and why it could not be corrected directly.
3. Write down the investigation in a section of its own: reproduction steps, observed behavior, the evidence, what is established about the cause, what is still uncertain, and how far the investigation got.
4. Everything that still has to be decided about behavior goes under `Open Questions` in `idea.md`. A technical decision that is needed is named in `What and why`, for technical design to take up. `None` is not written; that belongs to product definition.
5. Anything the investigation showed that is worth improving in the project's knowledge or checks goes under `Findings` in `idea.md`.
6. Account for every change already made to the code: say in `idea.md` what was changed and whether it is still in place. With the user, either keep it as part of the change or take it back. Nothing is reverted silently, and nothing unintended is left behind silently.
7. Delete the session log once all of this is in the change.
8. Recommend Hive's `specify` skill, which completes the product definition. A change that restores established behavior needs no delta specification. Do not start it.

## Not part of this activity

- Small features and other new behavior. They start with Hive's `specify` skill, with only the artifacts the change warrants.
- Deciding behavior, or changing the living specifications.
- Improving guides, conventions or checks. That is Hive's `improve` skill.
