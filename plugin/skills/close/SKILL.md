---
name: close
description: Closing a change - consolidates a built and verified change into the living specifications and removes it, or discards a change that will not be built. Use when a change is finished and its behavior should become part of the living specifications, or when a change is abandoned.
---

# Hive: close

Closing a change, with one of two outcomes:

- **Consolidating:** the change is built and verified. Its delta specifications are carried out on the living specifications, and the change folder is deleted.
- **Discarding:** the change will not be built. Its folder is deleted and nothing is merged.

Either way the change is gone afterwards, and Git is its history. This skill is exact work and has no lead persona. It decides nothing about behavior: a check that fails sends the problem to the artifact responsible for it, and nothing is closed.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): the files of a change, when a change is built and verified, relationships between changes, findings, what happens across changes.
- [specification-format.md](../../docs/specification-format.md): delta operations, validation, and how a delta is consolidated.
- [verification.md](../../docs/verification.md): what it takes to back a claim with evidence, and when earlier evidence still holds.
- [knowledge-discovery.md](../../docs/knowledge-discovery.md): what lasting knowledge is, what the user can decide about it, and how the project's knowledge is found. Every closing needs it.

Read when it becomes relevant:

- [questioning.md](../../docs/questioning.md), when a decision has to be put to the user, or when an artifact holds an established constraint or an accepted hypothesis.
- [session-log.md](../../docs/session-log.md), when the change folder holds a session log.

Having read a document is not the same as applying it. The steps below say where each procedure is carried out.

## Starting

1. **Find the change.** The user names it, or look in `changes/`; when more than one fits, ask.
2. **Settle the outcome.** Consolidating and discarding are different things with different conditions. If the user has not said which is meant, ask. Discarding always needs the user's explicit decision.
3. **Look for session logs** in the change folder. A log shows an activity that may be unfinished, as [session-log.md](../../docs/session-log.md) describes. Say so before anything else, and let the user decide whether that activity is finished first. The logs are deleted with the folder.
4. **Look for uncommitted work** in the change folder. Git is the history of a closed change only for what was committed. If deleting the folder would destroy information that is neither committed nor kept anywhere else, get the user's explicit decision before anything is closed: they preserve it first, or they authorize its deletion. A warning alone is not enough. Do not commit anything on their behalf, and do not archive it.

## What both outcomes do first: the findings

Closing deletes the artifacts that hold what was learned. Before that happens:

1. Read the `Findings` sections of all artifacts of the change, as [artifacts.md](../../docs/artifacts.md) describes. This holds for a change that is discarded too: abandoned work can hold lessons.
2. If there are findings worth looking into, put them to the user, who decides explicitly: look into them with Hive's `improve` skill first, or close without. If the user chooses Hive's `improve` skill, stop here and change nothing.
3. If there are none, recommend nothing.

Findings are never dropped silently, and looking into them is never forced.

This choice is about what can be learned. It settles nothing about the change itself: a finding that shows a departure, outstanding work, or behavior the specifications do not hold is dealt with by the checks below, whatever the user decides here.

## What both outcomes do first: lasting knowledge

Closing also deletes what the change established and decided. Apply "Lasting knowledge" in [knowledge-discovery.md](../../docs/knowledge-discovery.md) to the artifacts that will be deleted: `idea.md`, every decision in `design.md`, `tasks.md`.

1. Identify what still applies once the change is gone and is held neither by an authoritative resource of the project nor by the living specifications as this closing leaves them. Look for the project's resources as that document describes. Keep the proportion that section describes: what concerns only this change goes with it, and nothing the project already holds is written again.
2. When the change is discarded, count only what holds independently of the abandoned proposal.
3. Tell the user what each one is, and propose where in the project's knowledge it belongs: an existing place where there is one. No new structure is introduced for it.
4. The user decides, within what that section allows for each kind. A constraint that is still binding is not let go because the user wants the change closed.
5. What the user approves is written as one of this closing's modifications. A hypothesis keeps the remark that it is not validated.
6. While one of them is undecided, nothing is closed.

This is not a finding, and it does not depend on Hive's `improve` skill or on what the user decided about the findings. The reverse holds too: an entry under `Findings` that reports a gap or an error in the project's knowledge is a finding and not lasting knowledge. It is never made a condition for closing here.

## Closing is one operation

A closing happens completely or not at all. It can modify the living specifications, the project's knowledge where lasting knowledge is written into it, the artifacts of other changes (their `Depends on` entries, open questions, tasks and evidence) and the change folder itself. The repository is never left with part of that done.

The living specifications are modified by Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project: `python3 <path to hive.py> consolidate <name>`. It carries out every delta of the change or none, touches nothing outside `specs/`, and puts `specs/` back itself when it fails. Where it cannot be run, "Tooling" in [specification-format.md](../../docs/specification-format.md) says what is done instead. Everything else is modified by hand. Both outcomes below are carried out in this order:

1. **Work out every modification before making any:** each file that will be created, changed or deleted, and what its content will be. For the living specifications, `consolidate <name> --dry-run` names the files and `project <name>` prints their content.
2. **Confirm that each can be made:** the file and the section it targets exist and are as expected, and nothing in the way of it is undecided.
3. **Note the present content** of every file outside `specs/` that will be modified, as it is now, the user's uncommitted modifications included.
4. **Make the modifications, and verify them:** first those outside `specs/`, then the consolidation by the script. The change folder is deleted last, and only when everything else has been verified.
5. **If any of it fails,** put the files this closing modified back to the content noted in step 3, and remove the files it created. Touch nothing else: modifications that were there before, and unrelated uncommitted work, stay exactly as they were. Do not use Git operations that discard work, such as checking out, restoring, resetting, stashing or cleaning. Say what failed and that nothing was closed.

Recording why a check failed, as an open question or a reopened task in the responsible artifact, is not part of the closing itself. It is done as described below, and it stays.

## Consolidating

### 1. Check everything

Every check below has to succeed before anything else is done. If one fails, nothing is consolidated and nothing is deleted.

| Check | It fails when | The problem goes to |
| --- | --- | --- |
| The change is built and verified, as "When a change is built and verified" in [artifacts.md](../../docs/artifacts.md) defines | An open question, an unticked task, missing evidence, or a `Reopened:` line | The activity whose artifact is incomplete |
| The recorded evidence still holds, as "Evidence obtained earlier" in [verification.md](../../docs/verification.md) describes | Something relevant changed since it was recorded, or that cannot be ruled out | The task or the `Verification` entry is reopened; Hive's `implement` skill repeats the verification |
| The specifications hold the behavior the change agrees on, as "Agreed behavior is in the specifications" in [artifacts.md](../../docs/artifacts.md) defines. Compare what the artifacts that will be deleted say about behavior, `idea.md`, every decision in `design.md`, every task, the `Findings` and a session log that is still there, with the living specifications as the deltas will leave them | Business behavior that one of them agrees on, or reports as built, would be in no living specification once the folder is deleted, or would contradict one | An open question in `idea.md`; Hive's `specify` skill completes the deltas. The delta is not completed here |
| No recorded departure contradicts the deltas | A `Findings` entry describes behavior that was built differently from what a delta says | An open question in `idea.md`. Either the implementation is corrected, or the behavior is changed through Hive's `specify` skill on its own merits. The delta is never adjusted here to match the code |
| Every prerequisite is consolidated | An entry is left under `Depends on` | Nowhere; the change waits for its prerequisite |
| The deltas still fit the living specifications as they stand now: `python3 <path to hive.py> validate <name> --living` | It reports a problem; "Consolidation" in [specification-format.md](../../docs/specification-format.md) lists them, the conditions for removing a capability included | An open question in `idea.md`, naming the capability, requirement or scenario |

- At consolidation a delta is validated against the living specifications only. The projected state is not used here.
- A problem is reported and recorded, never resolved silently. An unambiguous mistake of form in a delta may be corrected directly.
- A change that needed no implementation, for example one that writes down existing behavior, passes the first check on the evidence under `Verification` in `idea.md`.

When a check fails, say what failed, record it where the table says, recommend the responsible skill, and stop.

### 2. Work out what the consolidation changes

- **The living specifications.** For each delta, the living specification that results when every operation is carried out: `project <name>` prints it. A delta for a new capability creates the file. A capability removal deletes it.
- **Changes that depend on this one.** Their `Depends on` entry for it is removed. The dependency is fulfilled.
- **Other pending changes it affects.** Follow the method under "When an artifact changes after work was built on it" in [artifacts.md](../../docs/artifacts.md): start from the behavior this consolidation actually changes in the living specifications, and find the places that name it with `python3 <path to hive.py> related <name> --term <word>`, giving it the words of that behavior. A change for another capability can be affected: it may rely on the changed behavior in its product definition, a technical decision, a task or recorded evidence. For a change with a delta for a capability that changes, ask also whether what the delta assumes about the surrounding behavior still holds; a delta that still validates can rest on an assumption that no longer does.

  Where something demonstrably no longer holds, the question, the reopened task or the reopened evidence is part of this closing's modifications. Where it holds, the change is left alone. Unrelated changes are not examined, and nothing is reopened on speculation; a possible effect that cannot be confirmed is reported.

### 3. Carry it out and verify

Carry out steps 2 to 4 of "Closing is one operation". Before the change folder is deleted, show that the result is correct, as [verification.md](../../docs/verification.md) describes:

- the script reported the consolidation as done: it has carried out every operation and checked what it wrote;
- the Git diff of `specs/` holds what this change's deltas say and nothing else, and every living specification the change did not target is untouched;
- in the other changes, exactly the intended entries were removed and the intended questions and reopenings recorded.

If any of this does not hold, the closing has failed: step 5 of "Closing is one operation" applies.

### 4. Delete the change folder

Delete `changes/<name>/` with everything in it. Nothing is archived.

## Discarding

Discarding needs neither a completed implementation nor verification. It needs the user's explicit decision and the findings step above, and it is carried out as "Closing is one operation" describes.

### 1. Settle what happens to code that was already written

Discarding deletes the delta specifications. It is never a way to bring business behavior into the software outside the specification lifecycle. Establish which code belongs to the change, from its artifacts, the code and the Git history, and what that code does:

| The code | What can happen to it |
| --- | --- |
| Is a technical improvement that preserves established behavior | It may stay, or be taken back. The user decides |
| Is a partial implementation that changes no behavior, for example code nothing uses yet | It may stay, or be taken back. The user decides; say what is left behind |
| Introduces or changes business behavior | It does not stay once its delta is gone. See below |

For code that introduces or changes business behavior, put the options to the user:

- **Keep the behavior.** Then the change is not discarded as it is. Either it is kept, or the behavior, its delta, its implementation and its outstanding work are first transferred into another regular change through Hive's `specify` skill. Only what then remains is discarded.
- **Remove the behavior.** With the user's authorization, take the behavioral changes back so that the software behaves as the living specifications say, and verify that as [verification.md](../../docs/verification.md) describes. If it cannot be established reliably which code that is, or it cannot be taken back cleanly, the change is not discarded; say what stands in the way.

Code is never reverted silently, and a difference between what the software does and what the specifications say is never created silently. Reporting that retained behavior is now unspecified is not enough.

### 2. Work out what the discarding changes

- **Changes that depend on this one.** Their dependency is not fulfilled. For each dependent change, work out what it loses: behavior its delta built on, a technical decision its design relied on, work its tasks assumed, evidence that was obtained with the discarded work in place. That is recorded in its responsible artifacts as [artifacts.md](../../docs/artifacts.md) describes, and only then is the `Depends on` entry removed. The dependent change keeps a clear record of what is now missing.
- **Other pending changes** that the removal of code affects are treated as under "Consolidating".

### 3. Carry it out and verify

Carry out steps 2 to 4 of "Closing is one operation": the records in the other changes, the decision about the code, and last the deletion of `changes/<name>/`. Nothing is merged into `specs/`.

## Finishing

The activity ends in one of three ways. Tell the user which, as "Completing an activity" in [communication.md](../../docs/communication.md) describes:

| Outcome | Report |
| --- | --- |
| Consolidated | Which living specifications changed and how; which changes had a dependency resolved; which other changes were looked at, which were reopened and why, and which possible effects could not be confirmed. The result is an ordinary change to the repository, to be reviewed in the Git diff and committed as the project's instructions and the user ask |
| Discarded | What was deleted; what was recorded in dependent changes; what was decided about the code, and what stays in the software |
| Nothing changed | Which check or step failed, where the problem was recorded, and which skill takes it up. If modifications were put back, say so |

Say also which lasting knowledge was written where. Name what can come next only where something follows from the closing, for example a dependent change that can now be implemented or consolidated. Do not start another skill.

## Not part of this activity

- Deciding or changing behavior, or adjusting a delta so that it can be consolidated. That is Hive's `specify` skill.
- Repeating implementation or verification work. That is Hive's `implement` skill.
- Looking into findings. That is Hive's `improve` skill.
- Discarding an idea in `ideas/`. That is Hive's `explore` skill.
- Keeping a session log. Everything is worked out and checked before the first modification, so there is nothing to resume.
