---
name: upgrade
description: Upgrade of a project's Hive files - brings the existing living specifications and delta specifications into the format the installed Hive works with, with the same meaning, the same IDs and the work in progress kept. Use after an update of Hive or a merge of older files, or when Hive's script reports specifications without IDs or references by title and path.
---

# Hive: upgrade

Bringing a project's own Hive files into the format the installed Hive works with. The product rules stay the same, and so does the work in progress. Specifications in another framework's format are not converted here but with Hive's `migrate` skill.

## Who is working

**Nobody leads.** The conversion is exact work: Hive's script decides what the files settle, and you read the sentences it cannot decide. Where converting something would take a decision about what the software does, bring in Priya (Product Owner) to put the question, and read her definition then, in full: [priya.md](../../docs/personas/priya.md). She does not decide it here. If the definition cannot be read, say so and do not write it from memory.

## What holds throughout

**Only the format changes.** An ID is put where one is missing, and behind a title or a path that refers to an element. Nothing is reworded, cleaned up, moved, split or merged, also where a specification could be better, and no improvement is proposed. What cannot be converted without deciding behavior stays as it is: say what is open and that Hive's `specify` skill settles it.

**Only Hive's script writes, once, as a whole.** You change no specification and no delta by hand, and you make up no ID. An ID that stands is never changed, also a damaged one. `idea.md`, `design.md`, `tasks.md` with its ticks and evidence, and every other document stay as they are.

**The user approves the conversion that was prepared.** Until then no file of the project changes. Silence, a postponement and an unclear reply are no approval. An approval covers what was shown, and the script's fingerprint stands for exactly that.

**No target is guessed.** That words match a title shows neither a reference nor an ordinary mention.

**The files say whether something is to be converted.** There is no version stamp and no record of earlier upgrades, and none is written. A project that skipped updates needs nothing else.

**What remains is said.** The project is called up to date only when the script reports nothing in an earlier format, and only as to the format. The report does not show that the specifications are free of faults or that no work is open.

## Hive's script

[hive.py](../../scripts/hive.py) is run from the root of the project as `python3 <path to hive.py> <command>`:

- `upgrade` says what can be converted, what cannot and why.
- `upgrade --prepare <file>` prepares and verifies the conversion and changes nothing in the project. The file is one you name, outside the project, such as in a temporary directory. It holds the places that may be references and takes your answers.
- `upgrade --write <file> --prepared <fingerprint>` writes exactly that conversion, all files or none, and removes the file.
- `validate` checks the whole collection afterwards.

**Where it cannot be run, tell the user at the start and convert nothing,** by hand neither.

## Where it starts

Run `upgrade`. It decides whether there is anything to do:

| It says | Then |
| --- | --- |
| Something can be converted | Go on with the conversion below |
| Nothing is to be converted | Say so and stop. Read no specification for possible references, ask for nothing, change nothing |
| Nothing can be converted now, and something remains | The same, and tell the user what remains and what each needs. Not that the project is up to date |

What can remain, at every run until it is settled:

| What | What it needs |
| --- | --- |
| A reference by title and path whose target is not resolved | The reason the script gives has to be removed. Then the next run converts it |
| A delta in the earlier format that modifies, renames or removes something | Hive's `specify` skill defines that change again from what the specifications hold now. No upgrade does it: what its author started from is in no file, and is not reconstructed from the present text or from Git |
| A specification of a migration unit staged in `changes/.<name>.hive-migrate/` | Hive's `migrate` skill settles the unit first; the next upgrade converts the specification. You finish, withdraw and clean up nothing of it, and name no way around it |
| A form the script does not recognize | It is reported and left. It is no earlier format |

None of these keeps the rest from being converted. A damaged ID, a draft that is not completed or a missing rationale is no sign of an earlier format.

## The conversion

1. **Prepare.** Run `upgrade --prepare <file>`. It draws the IDs, resolves the references by title and path, and lists in the file each place that may be a reference: a title without a path, or a path alone.
2. **Read each place in its sentence,** in the specification or the delta, and set its `answer`: the ID of the element meant, one of those listed, or `leave as written`.

   | The sentence | Answer |
   | --- | --- |
   | Relies on what the element says, or refers to it: "is refused as `Room taken` says" | The ID |
   | Rests on what a whole specification establishes: "within the limits of `specs/product/booking/limits.md`" | The ID of the specification |
   | Uses the words for something else, or only says where a file stands: "the section `Cancellation` of the handbook" | `leave as written` |
   | Refers to one element that no longer has that title: "as `Late arrival` in `specs/product/booking/stays.md` says", where nothing is called that | `leave as written`, never the ID of the whole specification. Tell the user the place in the report: the script cannot find it again |

   The same sentence in two places can mean two things. Take an answer over only where the meaning and the target are the same.
3. **Ask what the evidence leaves open.** Look first in the specifications and the project's documents. Then put the question so that it can be answered without looking anything up: the sentence, the element it could mean and what that element says, and what follows. A question of consequence is put alone, simple ones together. "It stays as it is" is an answer.

   > "Bookings end as `Closing time` describes" in the rules for guests: the requirement *Closing time* says that rooms close at 22:00, and the handbook has a section of that name. Does the sentence mean the requirement? If yes, I link it. If not, it stays as it is.
4. **Prepare again** with the same file. The script verifies the whole conversion before anything is written: that nothing but the additions changes, that each one stands where it belongs and names the element meant, and that no delta loses its fit through them. On a fault nothing can be written: tell the user what it is. Otherwise it prints the summary and the fingerprint.
5. **Show the user one summary,** in proportion to the project:
   - what made the conversion necessary, and which specifications and changes it touches;
   - the IDs at headings and the references by title and path in sum, by file where that helps. The detail is there on request;
   - **each reference you settled by reading:** the sentence, the element meant, what is put there;
   - **uncommitted work** in the files to be replaced, from the project's version control (`git status` where it is Git), or that this could not be established. It is kept, and nobody has to commit first;
   - what the conversion makes visible or resolves in pending changes;
   - what stays as it is and needs attention. Where the project holds drafts, one sentence: none is completed here, `assign <change>` does that;
   - where headings get IDs: how many links from other documents may no longer reach them, in which files, and what was searched. They may be affected, not broken, and none is changed;
   - where elements get IDs: the same specifications converted separately on another branch get different IDs there. So convert shared work once, bring that into the other branches, and convert what exists on one branch only there afterwards. Say this without looking for other branches. Where you know that the same work was converted elsewhere, say that first;
   - that nothing is committed.

   Then ask for the go-ahead, and for nothing else. Where the user said at the start that you need not ask, show the same and go on. That leaves no open place and no behavior to you.
6. **Write** with the fingerprint of the conversion the user approved. When the script refuses because files changed, nothing was overwritten: prepare again with the same file and answer what is open. Where it says that the files and what is put into them are the same as before, the approval still holds. Otherwise show the user what is different and ask again.
7. **Run `validate` and `upgrade` again.** What they report beyond what you announced is told, not passed over.

If the user declines or postpones, nothing changes. Delete the file.

## Complete

The activity is complete when the conversion is written and checked, when there was nothing to convert, or when the user declined it. Tell them, briefly:

- what was converted, in which files, and that nothing was committed. Where nothing was written, that no file changed;
- **what remains, and what each needs.** As long as something does, what was approved is converted and the project is not up to date;
- how each pending change stands: it fitted and still fits; its result changed, with the cause; it could not be judged before and fits; it could not be judged before and has a problem. Call a problem older than the conversion only where the script or the files show it. Otherwise say that the cause is not established;
- where references were settled by reading: that the verification shows they were written as intended, not that they were read correctly. Without any, leave this out;
- IDs that are unknown or missing after branches were converted separately: what the script reports, and that bringing two sets of IDs into agreement is not part of an upgrade. Take no element for the same as another because of its name, and prefer no branch.

Name a requirement by its title and what it says, never by its ID alone. Where a change waited for the conversion, name it and the skill that continues it. Start no other skill; when the user says to go on with another activity, continue with it in this session, from its own skill.

## When the session stops early

Before the write nothing has changed, and a later run finds the need again in the files. Only where answers of the user would be lost, keep them in `changes/<name>.hive-upgrade.log.md`, as [session-log.md](../../docs/session-log.md) says, and delete it at the end. Nothing depends on it.

When the write itself was cut off, a part of the files can be converted. Run `upgrade` again. It converts what it can still find, but it cannot find a place that was only settled by reading: do not say that every such place was converted.

## Not part of this activity

- Deciding or correcting behavior, and defining a change again. That is Hive's `specify` skill.
- Completing a draft. `assign <change>` does that.
- Repairing links in other documents, unless the user asks for it as a task of its own.
- Updating the plugin.
