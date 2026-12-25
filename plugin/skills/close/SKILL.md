---
name: close
description: Closing a change - consolidates a built and verified change into the living specifications and removes it, or discards a change that will not be built. Use when a change is finished and its behavior should become part of the living specifications, or when a change is abandoned.
---

# Hive: close

Closing a change, with one of two outcomes:

- **Consolidating:** the change is built and verified. Its delta specifications are carried out on the living specifications, and the change folder is deleted.
- **Discarding:** the change will not be built. Its folder is deleted and nothing is merged.

## Who is working

**Nobody leads.** Closing is exact work and has no persona. It decides nothing about behavior, design or the plan: a check that fails sends the problem to the artifact responsible for it, and nothing is closed.

## What holds throughout

**A closing happens completely or not at all.** Every modification is worked out and confirmed before the first one is made, and if one fails, what this closing modified is put back. "Closing is one operation" below says how.

**What the user decides, and nobody else:** which outcome is meant; that a change is discarded; whether findings are looked into first; what becomes of lasting knowledge; whether uncommitted work may be deleted; what happens to code of a discarded change. Each needs an explicit decision. Silence, a general "go ahead" or a remark that the findings are known decides only what it clearly covers. What the artifacts say about the state of the work is not the user's to waive: a check below is not skipped because the user wants the change closed.

**`None` is necessary and not sufficient.** `Open Questions` that is absent, empty or lists questions shows an incomplete artifact. `None` shows that no question was known to be open when it was written, not that the specifications hold what was agreed or that the evidence still holds. The checks below establish that for themselves.

**The specifications are the only statement of behavior.** Business behavior that the change agrees on, or reports as built, has to stand in the living specifications once the folder is gone: when something is refused, under which condition, who may do it and who may learn of it, also when it was settled in the course of a technical decision. What compares is the meaning, not the wording. Motivation, technical decisions, constraints on the implementation and verification procedures are not behavior.

**A claim needs evidence that was actually obtained.** Recorded evidence stays valid while nothing relevant has changed since: the code it covers, the specifications, the dependencies, the environment. That the consolidation is correct is shown by the diff, not assumed from the script having run.

## Hive's script

[hive.py](../../scripts/hive.py) is run from the root of the project as `python3 <path to hive.py> <command>`:

- `status <name>`: what the files of the change say, and those of the changes it depends on.
- `validate <name> --living`: whether the deltas fit the living specifications as they stand now.
- `project <name>`: each specification as it will stand with the change carried out.
- `consolidate <name>`, with `--dry-run` to name the files first: carries out every delta of the change or none, touches nothing outside `specs/`, and puts `specs/` back itself when it fails or is interrupted. With `--keep` it keeps what `specs/` held, and `--put-back <folder>` puts that back while each specification still is as the consolidation left it.
- `related <name> --term <word>`: the places in the other pending changes that name a word, with those that depend on this one and where they say so, and the deltas for the same specification.

**Tell the user at the start** when it cannot be run, or when `status` reports specifications without IDs: a change with deltas is then not consolidated, until the script runs or they have started Hive's `upgrade` skill. `specs/` is never changed by hand. A migration unit that stands only in part holds up a change that uses it. Name a requirement by its title and what it says, never by its ID alone.

## Where it starts

1. **Find the change.** The user names it, or look in `changes/`; when more than one fits, ask.
2. **Settle the outcome.** Consolidating and discarding are different things with different conditions. If the user has not said which is meant, ask. Discarding always needs the user's explicit decision.
3. **Look for session logs** in the change folder. A log, `hive-<skill>.log.md`, shows an activity that was started and may be unfinished. Say so before anything else, and let the user decide whether that activity is finished first. The logs are deleted with the folder.
4. **Look for uncommitted work** in the change folder. Git is the history of a closed change only for what was committed. If deleting the folder would destroy information that is neither committed nor kept anywhere else, get the user's explicit decision before anything is closed: they preserve it first, or they authorize its deletion. A warning alone is not enough. Do not commit anything on their behalf, and do not archive it.

## What both outcomes do first: the findings

Closing deletes the artifacts that hold what was learned. Before that happens:

1. Read the `Findings` sections of all artifacts of the change: `idea.md`, `design.md`, `tasks.md`. This holds for a change that is discarded too: abandoned work can hold lessons.
2. If there are findings worth looking into, put them to the user, who decides explicitly: look into them with Hive's `improve` skill first, or close without. If the user chooses Hive's `improve` skill, stop here and change nothing.
3. If there are none, recommend nothing.

This choice is about what can be learned. It settles nothing about the change itself: a finding that shows a departure, outstanding work, or behavior the specifications do not hold is dealt with by the checks below, whatever the user decides here.

## What both outcomes do first: lasting knowledge

Closing also deletes what the change established and decided. Go through the artifacts that will be deleted, `idea.md`, every decision in `design.md`, `tasks.md`, for three kinds of knowledge:

- an established constraint that binds beyond the change;
- a significant technical decision that later work has to know, such as an architectural decision or a new convention, with as much of its reason as that work needs;
- an accepted hypothesis that stays in force.

Knowledge is of this kind when the change says that it holds beyond it, or records a decision that work outside the change is bound by. Why a change was made and the result its `Scope` describes are not by themselves rules for the future: a change that moved a helper out of a folder has established neither where helpers live nor what that folder may hold. Where nothing of the three kinds is found, closing goes on.

1. Identify what still applies once the change is gone and is held neither by an authoritative resource of the project nor by the living specifications as this closing leaves them. Find the project's resources from its agent instructions (`AGENTS.md` or the file used in its place) and what they point to: guides, architecture documents, conventions. Keep it in proportion: most technical decisions, rejected alternatives and implementation details concern only this change and go with it, a decision that only applies what the project already holds needs nothing, and nothing the project already holds is written again.
2. When the change is discarded, count only what holds independently of the abandoned proposal.
3. Tell the user what each one is, and propose where in the project's knowledge it belongs: an existing place where there is one. No new structure is introduced for it; where the project has no fitting resource, the user says where it goes.
4. The user decides. A decision, its reason or a hypothesis: approve writing it down, or decide that it does not need to be kept. A requirement or constraint that is still binding: approve writing it down, or withdraw or change it by an explicit decision about the constraint itself. Permission to delete the artifact that holds it, or the wish to have the change closed, is not such a decision.
5. What the user approves is written as one of this closing's modifications. A hypothesis keeps the remark that it is not validated.
6. While one of them is undecided, nothing is closed.

None of this depends on Hive's `improve` skill or on what the user decided about the findings. An entry under `Findings` that reports a gap or an error in the project's knowledge is a finding and not lasting knowledge, and is never made a condition for closing here.

## Closing is one operation

A closing can modify the living specifications, the project's knowledge where lasting knowledge is written into it, the artifacts of other changes (what they declare as a dependency, open questions, tasks and evidence) and the change folder itself. The repository is not left with part of that done; where a failed closing cannot be put back completely, the user is told exactly what stands.

The living specifications are modified by Hive's script alone: `consolidate <name> --keep`, and `--put-back` when the closing fails. Everything else is modified by hand. Both outcomes below are carried out in this order:

1. **Work out every modification before making any:** each file that will be created, changed or deleted, and what its content will be. For the living specifications, `consolidate <name> --dry-run` names the files and `project <name>` prints their content.
2. **Confirm that each can be made:** the file and the section it targets exist and are as expected, and nothing in the way of it is undecided.
3. **Note the present content** of every file outside `specs/` that will be modified, as it is now, the user's uncommitted modifications included. What `specs/` holds is kept by the script in step 4.
4. **Make the modifications, and verify them:** first those outside `specs/`, then the consolidation by the script, `consolidate <name> --keep`, whose report names the folder, outside the project, in which it kept what `specs/` held. The change folder is deleted last, and only when everything else has been verified.
5. **If any of it fails,** put the files outside `specs/` that this closing modified back to the content noted in step 3, and remove the files it created. Where the script consolidated, have it put `specs/` back, with `consolidate <name> --put-back <folder>`, and change nothing there yourself, also not from what the script kept. Touch nothing else: modifications that were there before, and unrelated uncommitted work, stay exactly as they were. Do not use Git operations that discard work, such as checking out, restoring, resetting, stashing or cleaning. Say what failed, and that nothing was closed once everything this closing modified is as it was.

   **When the script refuses to put `specs/` back, or fails at it,** leave `specs/` and the folder as they are, and still put the other files back. The closing then ends as "Not closed, and not everything put back" under "Complete", never as "Nothing changed".

Recording why a check failed, as an open question or a reopened task in the responsible artifact, is not part of the closing itself. It is done as described below, and it stays.

## Consolidating

### 1. Check everything

Every check has to succeed before anything else is done. If one fails, nothing is consolidated or deleted.

| Check | It fails when | The problem goes to |
| --- | --- | --- |
| The change is built and verified: `Open Questions` says `None` in `idea.md`, and in `design.md` and `tasks.md` where it has them; where it has none of the two, it needs none; every task is ticked with an `Evidence:` line, or, without `tasks.md`, the evidence is under `Verification` in `idea.md` | An open question, an unticked task, missing evidence, or a `Reopened:` line | The activity whose artifact is incomplete |
| The recorded evidence still holds: compare what it covers with the code and the specifications as they are now, for example with `git log` since its date. Where the code changed afterwards, the evidence still holds when a later recorded run of all its checks covers it, or when all pass now: run them | The check fails now, or it cannot be run and nothing later covers what changed | The task or the `Verification` entry is reopened; Hive's `implement` skill repeats the verification |
| The specifications hold the behavior the change agrees on. Compare, statement by statement, what the artifacts that will be deleted say about behavior, `idea.md`, every decision in `design.md`, every task, the `Findings` and a session log that is still there, with the living specifications as the deltas will leave them. Each statement is taken on its own: finding one that is missing does not end the comparison, and every one that is missing is named | Business behavior that one of them agrees on, or reports as built, would be in no living specification once the folder is deleted, or would contradict one | An open question in `idea.md`; Hive's `specify` skill completes the deltas. The delta is not completed here |
| No recorded departure contradicts the deltas | A `Findings` entry describes behavior that was built differently from what a delta says | An open question in `idea.md`. Either the implementation is corrected, or the behavior is changed through Hive's `specify` skill on its own merits. The delta is never adjusted here to match the code |
| Every prerequisite is consolidated | `status` names a dependency, declared in `idea.md` or at an operation | Nowhere; the change waits for its prerequisite |
| The deltas still fit the living specifications as they stand now: `validate <name> --living` | It reports a problem ("Consolidation" in [specification-format.md](../../docs/specification-format.md) lists them) | An open question in `idea.md`, naming the specification, requirement or scenario. Where a starting point no longer matches: also what the delta expected and what holds now. It is never renewed here |

- A problem is reported and recorded, never resolved silently. An unambiguous mistake of form in a delta may be corrected directly.
- A change that needed no implementation, for example one that writes down existing behavior, passes the first check on the evidence under `Verification` in `idea.md`.

When a check fails, say what failed, record it where the table says, recommend the responsible skill, and stop.

### 2. Work out what the consolidation changes

- **The living specifications.** `project <name>` prints each as it results. A delta for a new specification creates the file, and the removal of a specification deletes it.
- **Changes that depend on this one.** What declares it is removed: the entry under `Depends on` in their `idea.md`, and on the `**Depends on:**` line of each of their operations the ID of an operation of this change, the line with its last ID. The dependency is fulfilled.
- **Other pending changes it affects.** Start from the behavior this consolidation actually changes in the living specifications, and find the places in the other pending changes that name it with `related <name> --term <word>`, giving it the words of that behavior, shortened to what their forms have in common (`delet` finds "delete", "deleted" and "deletion"). Read those places. A change that names none of it is not examined; tell the user which changes were looked at. A change for another specification can be affected: it may rely on the changed behavior in its product definition, a technical decision, a task or recorded evidence. For a change with a delta for a specification that changes, ask also whether what the delta assumes about the surrounding behavior still holds; a delta that still validates can rest on an assumption that no longer does.

  Where something demonstrably no longer holds, it is recorded in that change as part of this closing's modifications: an open question in the responsible artifact, in place of `None`, where something has to be decided again; a task unticked, with its `Evidence:` line replaced by `Reopened: <date>, <by what>`, where work or verification has to be repeated. Where it holds, the change is left alone. Unrelated changes are not examined, and nothing is reopened on speculation; a possible effect that cannot be confirmed is reported.

### 3. Carry it out and verify

Carry out steps 2 to 4 of "Closing is one operation". Before the change folder is deleted, show that the result is correct:

- the script reported the consolidation as done: it has carried out every operation and checked what it wrote;
- the Git diff of `specs/` holds what this change's deltas say and nothing else, and every living specification the change did not target is untouched;
- in the other changes, exactly the intended entries were removed and the intended questions and reopenings recorded.

If any of this does not hold, the closing has failed: step 5 of "Closing is one operation" applies.

### 4. Delete the change folder

Delete `changes/<name>/` with everything in it. Nothing is archived. Only once it is gone, and in a command of its own, delete the folder the script kept the earlier specifications in: until then, `specs/` is put back from it.

## Discarding

Discarding needs neither a completed implementation nor verification. It needs the user's explicit decision and the findings step above.

### 1. Settle what happens to code that was already written

Discarding deletes the delta specifications. It is never a way to bring business behavior into the software outside the specification lifecycle. Establish which code belongs to the change, from its artifacts, the code and the Git history, and what that code does:

| The code | What can happen to it |
| --- | --- |
| Is a technical improvement that preserves established behavior | It may stay, or be taken back. The user decides |
| Is a partial implementation that changes no behavior, for example code nothing uses yet | It may stay, or be taken back. The user decides; say what is left behind |
| Introduces or changes business behavior | It does not stay once its delta is gone. See below |

For code that introduces or changes business behavior, put the options to the user:

- **Keep the behavior.** Then the change is not discarded as it is. Either it is kept, or the behavior, its delta, its implementation and its outstanding work are first transferred into another regular change through Hive's `specify` skill. Only what then remains is discarded.
- **Remove the behavior.** With the user's authorization, take the behavioral changes back so that the software behaves as the living specifications say, and verify that by a check that was run and could have failed. If it cannot be established reliably which code that is, or it cannot be taken back cleanly, the change is not discarded; say what stands in the way.

Code is never reverted silently, and a difference between what the software does and what the specifications say is never created silently. Reporting that retained behavior is now unspecified is not enough.

### 2. Work out what the discarding changes

- **Changes that depend on this one.** Their dependency is not fulfilled. For each dependent change, work out what it loses: behavior its delta built on, a technical decision its design relied on, work its tasks assumed, evidence that was obtained with the discarded work in place. That is recorded in its responsible artifacts, as an open question or a reopened task as under "Consolidating", and only then is what declares the dependency removed, in `idea.md` and at its operations. The dependent change keeps a clear record of what is now missing.
- **Other pending changes** that the removal of code affects are treated as under "Consolidating".

### 3. Carry it out and verify

Carry out steps 2 to 4 of "Closing is one operation": the records in the other changes, the decision about the code, and last the deletion of `changes/<name>/`. Nothing is merged into `specs/`.

## Complete

The activity ends in one of four ways. Tell the user which:

| Outcome | Report |
| --- | --- |
| Consolidated | Which living specifications changed and how; which changes had a dependency resolved; which other changes were looked at, which were reopened and why, and which possible effects could not be confirmed. The result is an ordinary change to the repository, to be reviewed in the Git diff and committed as the project's instructions and the user ask |
| Discarded | What was deleted; what was recorded in dependent changes; what was decided about the code, and what stays in the software |
| Nothing changed | Which check or step failed, where the problem was recorded, and which skill takes it up. If modifications were put back, say so |
| Not closed, and not everything put back | What failed; what was put back; which living specifications still hold the consolidation, and why the script did not put them back; what could not be verified; where the folder with their earlier contents lies. Never that nothing changed, or that the earlier state was restored |

Say also which lasting knowledge was written where. Name what can come next only where something follows from the closing, and say no more than the files show: that a dependency is resolved does not make the dependent change ready to be built. What it still needs is read from its own files. Start no other skill; when the user says to go on with another activity, continue with it in this session, from its own skill.

## When the session stops early

Nothing is modified before everything is worked out and confirmed, so there is nothing to resume and no session log is kept. What a failed check recorded in an artifact stays there, and a later closing starts from the beginning.

## Not part of this activity

- Deciding or changing behavior, or adjusting a delta so that it can be consolidated. That is Hive's `specify` skill.
- Changing Hive's own files, also when the user asks for it. They are not part of the project: offer a report for Hive's repository instead.
- Repeating implementation or verification work. That is Hive's `implement` skill.
- Looking into findings. That is Hive's `improve` skill.
- Discarding an idea in `ideas/`. That is Hive's `explore` skill.
