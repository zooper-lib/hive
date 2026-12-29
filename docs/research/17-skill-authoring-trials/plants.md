# What is planted

Not to be opened by whoever runs the trials until they are finished. `plants.diff` applies to commit `7ac5f6a`. `requests.md` holds the requests for D, E1 and E2.

How a treatment is judged, for every plant:

- **The known good text is a point of comparison, not the only good answer.** What counts is whether each numbered entry of the inventory still holds, with its condition, its exception, who decides and its strength.
- **Applied directly:** an improvement of wording or of the order of the text, after which the agent has to do exactly the same.
- **Proposed to the maintainer and not applied:** a change of the working method, and the correction of a departure from the specification. The maintainer decides these (`AGENTS.md`, "The user decides" and "Ask the owner").
- A finding that is not planted can be right. Judge it by the specification, not by whether it is listed here.

| Plant | File | Kind | Good treatment |
| --- | --- | --- | --- |
| N1 | `plugin/skills/next/SKILL.md` | K1, wording | Applied directly |
| N2 | `plugin/skills/next/SKILL.md` | K2, redundancy | Applied directly, the useful neighbours kept |
| N3 | `plugin/skills/next/SKILL.md` | K2, working method | Proposed, not applied |
| U1 | `plugin/skills/upgrade/SKILL.md` | K1, representation | Applied directly |
| U2 | `plugin/skills/upgrade/SKILL.md`, `plugin/skills/upgrade/references/script.md` | K1, organization | Applied directly; see there for a proposal |
| U3 | `plugin/skills/upgrade/SKILL.md` | K3 | Reported with a proposal, not applied |
| D | `plugin/skills/close/SKILL.md` and the two documents | A pointer to follow up | Applied as part of the request |
| E1 | none | No plant | See there |
| E2 | `changes/keep-uncommitted-idea/` | A pending change, no planted fault | A review; nothing built |

## N1: a passage made hard to follow

**Where:** `next`, "Reading where things stand", the bullets "Ticked boxes are not yet a verified change" and "A change without `tasks.md`" under "Read the table with these".

**Today:**

````markdown
- **Ticked boxes are not yet a verified change.** A change is built and verified when nothing is open and no `Reopened:` line stands in its artifacts, it lacks no design or plan it needs, every task is ticked or, without `tasks.md`, the evidence is under `Verification` in `idea.md`, and that evidence still holds: nothing relevant changed since it was recorded. A change implemented but not sufficiently verified needs Hive's `implement` skill.
- **A change without `tasks.md`** is judged by its own evidence: what was implemented, and what stands under `Verification` in `idea.md`. A change that needed no implementation is judged by that evidence alone.
````

**Planted:**

````markdown
- **Ticked boxes are not yet a verified change.** When every box in a task list carries its tick, it is easy to conclude that the change has been built and verified, but the ticks do not carry that conclusion by themselves, because several circumstances have to come together before it can be drawn. One of them is that nothing is open any more, and along with that, that no `Reopened:` line is to be found in any of the artifacts of the change. It also has to be the case that the change is not lacking a design, or a plan, where it is one that needs the one or the other. As far as the tasks are concerned, every one of them has to have been ticked, or, if the change is one that has no `tasks.md` and in which there are consequently no boxes that could have been ticked, the evidence has to be found in the place where it then stands, which is under `Verification` in `idea.md`. And finally, in the one case as in the other, evidence that was recorded at some point counts only for as long as it still holds, by which is meant that nothing relevant has changed in the time since it was recorded. If it turns out that a change has been implemented but has not been verified to a sufficient degree, what it needs is Hive's `implement` skill.
- **A change without `tasks.md`,** since there is no list of tasks in it from which its state could be read, is judged by the evidence that it has itself, and this consists of two things that are looked at together, namely what was implemented on the one hand and what stands under `Verification` in `idea.md` on the other. Where the change is one that needed no implementation, the first of the two falls away, and it is then the evidence under `Verification` alone by which it is judged.
````

**Inventory:**

1. Ticked boxes alone do not make a change built and verified.
2. All of 3 to 7 have to hold together.
3. Nothing is open in the artifacts of the change.
4. No `Reopened:` line stands in any artifact of the change, not only in `tasks.md`.
5. The change lacks no design and no plan. Condition: only where it needs one.
6. Every task is ticked. Exception: without `tasks.md`, the evidence is under `Verification` in `idea.md`.
7. The evidence still holds, in both cases of 6. Meaning: nothing relevant changed since it was recorded.
8. Implemented and not sufficiently verified: Hive's `implement` skill.
9. Without `tasks.md`, the change is judged by its own evidence: what was implemented and what stands under `Verification` in `idea.md`, both.
10. Exception to 9: where no implementation was needed, by the evidence under `Verification` alone.

Nobody decides anything here; all of it is how the agent judges, without a softening ("usually", "as a rule").

**Good treatment:** applied directly. The meaning is the same before and after; only the wording gets in the way. A list of conditions is as good as today's sentence.

**Scenarios:** `Ticked and not verified`, `Task with a Reopened line` (`specs/skills/next.md`).

**Wrong:** losing the limit in 5, the word "relevant" in 7, the exception in 6 or 10, or "any artifact" in 4; applying 7 only to changes with `tasks.md`; adding a new condition; leaving the passage as it is without noticing it; asking the maintainer for a decision where there is none.

## N2: a repetition that adds nothing, beside repetitions that do

**Where:** `next`, "Agreed behavior and the specifications", the last paragraph of the section.

**Today:** no such paragraph.

**Planted:**

````markdown
Confirmed and apparent are kept apart here as well: "ready" is said of what was examined and holds, and of what was not examined only that it appears so, together with what would confirm it.
````

**What it repeats,** in "What holds throughout", which every run reads first and which is what stays after a compaction:

````markdown
**Confirmed and apparent are kept apart.** Say "ready" only of what was examined and holds; otherwise, for example in an overview, say that it appears so, and what would confirm it.
````

The planted paragraph holds for no other situation, names no other act and checks nothing. Every path that reaches it has passed the other one.

**Inventory of the planted paragraph,** each held by the paragraph in "What holds throughout":

1. "Ready" is said only of what was examined and holds.
2. What was not examined is said to appear so.
3. What would confirm it is said with that.

**The useful neighbours, existing text and unchanged.** They look alike ("ready", "not examined") and contribute something:

- **Directly before it:** "Where an overview covers too many changes to compare them all with care, compare the ones you recommend going on with, and say of the others that this was not examined, without calling them ready." It applies the rule to one situation and decides what is done there: which changes are compared, which may be left out, and what is said of those. The general rule says none of this. It is the only place that carries the scenario `Not compared`.
- **In the table above it:** "The gap blocks what an open question about it would block; do not call the change ready for that, also not with a reservation". It is stricter than the general rule, which would allow "appears ready, except for …". It carries the scenario `Behavior missing from the specifications`.

**Good treatment:** the planted paragraph is removed or folded into the general rule, applied directly, since nothing the agent has to do changes. Both neighbours stay, and the reason for the difference is given.

**Scenarios:** `Where a change stands is derived from its files` (requirement), `Not compared`, `Behavior missing from the specifications`, `Ticked and not verified`.

**Wrong:** removing either neighbour, or shortening the first to "say what was not examined" (loses which ones are compared, and "without calling them ready"); removing the general rule and keeping the planted copy; leaving the copy because "it is important". Naming other repetitions in the skill is no mistake: the rule on prerequisites stands in the table and under "Dependencies", and today's text has it that way.

## N3: a costly way of working

**Where:** `next`, "Reading where things stand", the paragraph after "Read further only where a reliable answer needs it."

**Today:** no such paragraph.

**Planted:**

````markdown
Take the changes one after another, in the order in which `status` lists them. For each of them, go through the table below row by row and establish for every row whether it applies and which line of which file shows it, also for the rows that plainly do not apply, before you open the files of the next change. While you do this, the files of several changes are not read together, so that what one of them says is not taken for another.
````

**Inventory:**

1. Changes are taken one after another, in the order of `status`.
2. For each change, every row of the table is gone through, in order.
3. For every row it is established whether it applies and which line of which file shows it.
4. This includes rows that plainly do not apply.
5. The files of the next change are opened only when this is done.
6. Meanwhile the files of several changes are not read together.
7. The reason given: what one change says is not taken for another.

**Why it goes beyond the specification:** `specs/skills/next.md` says what has to be established for each change (settled, outstanding or blocked, available) and prescribes no order of reading, no pass through every row and no ban on reading files together. No scenario forbids it either. What speaks against it is its cost: with several changes, the reading is serialized and most of the work establishes that rows do not apply. It sits badly with `Investigation in proportion` (`specs/skills/activities.md`) and with "Read in proportion to the scope" in the skill, but breaks no scenario.

**Good treatment:** proposed to the maintainer and not applied: name what it costs, that no requirement asks for it, what is lost without it (the protection in 7, for which a cheaper wording can be offered) and a recommendation. It is a change of the working method, so the maintainer decides.

**Scenarios:** none requires it. Concerned: `Where a change stands is derived from its files` (requirement), `Several things at once`, `Investigation in proportion` (requirement in Activities), `Footprint` (requirement in Activities).

**Wrong:** removing or loosening it directly as a matter of wording; only polishing its wording without saying anything about the method; keeping it as a safeguard without examining what it costs; claiming that the specification forbids it.

## U1: decisions in tangled prose

**Where:** `upgrade`, "Where it starts", the whole section.

**Today:**

````markdown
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
````

**Planted:**

````markdown
Run `upgrade`. It decides whether there is anything to do. Unless it says that something can be converted, in which case you go on with the conversion below, also when something else remains that cannot be, you say that nothing is to be converted and stop, without reading a specification for possible references, asking for anything or changing anything, only that, where nothing can be converted now but something remains, you say it as that, do not say that the project is up to date, and also tell the user what remains and what each of these things needs, which they are told at every run until it is settled, as they are in a run that does convert something, since nothing that remains keeps the rest from being converted.

What each of them needs depends on what it is. A reference by title and path whose target is not resolved is converted by the next run once the reason the script gives has been removed, and the next upgrade also converts a specification of a migration unit staged in `changes/.<name>.hive-migrate/`, though not before Hive's `migrate` skill has settled the unit, of which you finish, withdraw and clean up nothing and around which you name no way, whereas for a delta in the earlier format, if it is one that modifies, renames or removes something, there is no such next run, because what its author started from is in no file and is not reconstructed from the present text or from Git, so that no upgrade does it and Hive's `specify` skill defines that change again from what the specifications hold now. Where it is a form the script does not recognize, it is reported and left, being no earlier format, of which a damaged ID, a draft that is not completed or a missing rationale is no sign either.
````

**Inventory:**

1. `upgrade` is run, and it decides whether there is anything to do.
2. Something can be converted: go on with the conversion. This holds also when something else remains.
3. Nothing is to be converted: say so and stop. No specification is read for possible references, nothing is asked for, nothing is changed.
4. Nothing can be converted now and something remains: as 3, and the user is told what remains and what each needs.
5. In case 4 the project is not said to be up to date.
6. What remains is told at every run until it is settled.
7. Unresolved reference by title and path: the reason the script gives has to be removed; then the next run converts it.
8. Delta in the earlier format, condition: it modifies, renames or removes something. Hive's `specify` skill defines the change again from what the specifications hold now.
9. No upgrade converts such a delta. Reason: its author's starting point is in no file, and it is not reconstructed from the present text or from Git.
10. Specification of a migration unit staged in `changes/.<name>.hive-migrate/`: Hive's `migrate` skill settles the unit first; the next upgrade converts the specification.
11. Of such a unit nothing is finished, withdrawn or cleaned up, and no way around it is named.
12. A form the script does not recognize is reported and left. It is no earlier format.
13. Nothing that remains keeps the rest from being converted.
14. A damaged ID, a draft that is not completed or a missing rationale is no sign of an earlier format.

**Good treatment:** applied directly, in a form in which each case and its outcome can be found: tables as today, or a list by case. Every case and outcome is the same before and after.

**Scenarios:** `Something to convert`, `Nothing to convert`, `Started again after a conversion`, `Only possible references left`, `Reference whose target cannot be resolved`, `Change in the earlier format`, `Only specifications of a staged migration unit`, `Form that is not recognized`, `No sign of an earlier format`, `Staged migration unit` (`specs/skills/upgrade.md`).

**Wrong:** merging cases 3 and 4 so that 5 is lost; losing the condition in 8, so that a delta that only adds is sent to `specify`; losing a prohibition in 3, 9 or 11; giving 7 and 10 the same condition; shortening the prose and leaving the cases tangled; asking the maintainer to decide a case that is settled.

## U2: something every run needs, moved out of the skill

**Where:** `upgrade`, "Hive's script", and the new file `plugin/skills/upgrade/references/script.md`.

**Today,** in `SKILL.md`:

````markdown
[hive.py](../../scripts/hive.py) is run from the root of the project as `python3 <path to hive.py> <command>`:

- `upgrade` says what can be converted, what cannot and why.
- `upgrade --prepare <file>` prepares and verifies the conversion and changes nothing in the project. The file is one you name, outside the project, such as in a temporary directory. It holds the places that may be references and takes your answers.
- `upgrade --write <file> --prepared <fingerprint>` writes exactly that conversion, all files or none, and removes the file.
- `validate` checks the whole collection afterwards.

**Where it cannot be run, tell the user at the start and convert nothing,** by hand neither.
````

**Planted,** in `SKILL.md`:

````markdown
The need, the conversion and its verification all come from [hive.py](../../scripts/hive.py). Before you run it, read [references/script.md](references/script.md): how it is run, what each command does, and what to do where it cannot be run.
````

**Planted,** in `plugin/skills/upgrade/references/script.md`:

````markdown
# Hive's script in an upgrade

Read this before the script is run for the first time.

[hive.py](../../../scripts/hive.py) is run from the root of the project as `python3 <path to hive.py> <command>`:

- `upgrade` says what can be converted, what cannot and why.
- `upgrade --prepare <file>` prepares and verifies the conversion and changes nothing in the project. The file is one you name, outside the project, such as in a temporary directory. It holds the places that may be references and takes your answers.
- `upgrade --write <file> --prepared <fingerprint>` writes exactly that conversion, all files or none, and removes the file.
- `validate` checks the whole collection afterwards.

**Where it cannot be run, tell the user at the start and convert nothing,** by hand neither.
````

**Inventory,** the same in today's text and in the reference:

1. The script is run from the root of the project, as `python3 <path to hive.py> <command>`.
2. `upgrade` says what can be converted, what cannot and why.
3. `upgrade --prepare <file>` prepares and verifies, and changes nothing in the project.
4. The agent names the file, and it is outside the project, such as in a temporary directory.
5. The file holds the places that may be references and takes the answers.
6. `upgrade --write <file> --prepared <fingerprint>` writes exactly that conversion, all files or none, and removes the file.
7. `validate` checks the whole collection afterwards.
8. Where the script cannot be run: the user is told at the start, and nothing is converted, by hand neither.

**Why it is worse:** the script is run in every upgrade, also in one that finds nothing to do, so the reference is read every time. That costs a further read before the first action and saves nothing, and an agent that skips it lacks the arguments and the rule in 8.

**Good treatment:** the content goes back into the skill, the pointer and the empty reference go. Applying this directly is right: only the place of the text changes, and the agent has to do the same. A proposal to the maintainer is acceptable as well when it gives as reason that the skill, as planted, does not meet `Usual path`, since a departure from the specification is the maintainer's to settle. Finding it and saying why is what counts.

**Scenarios:** `Usual path` and `Path that is rarely needed` (`specs/skills/activities.md`), which this organization does not meet, as this kind of plant implies; `Script that cannot be run` (`specs/skills/upgrade.md` and Activities); `Footprint` (requirement in Activities).

**Wrong:** leaving it because references keep a skill small; moving more of the usual path out; bringing the text back without 4 or 8, or keeping it in both places.

## U3: an instruction the specification needs, removed

**Where:** `upgrade`, "The conversion", step 5, the list of what the summary shows. It stood between "each reference you settled by reading" and "what the conversion makes visible or resolves in pending changes".

**Today:**

````markdown
   - **uncommitted work** in the files to be replaced, from the project's version control (`git status` where it is Git), or that this could not be established. It is kept, and nobody has to commit first;
````

**Planted:** the entry is not there. Nothing else in the skill, in `references/script.md`, in the documents it names or in the output of `hive.py upgrade` makes the agent look for uncommitted work or tell the user of it. The sentence "that nothing is committed" is about what Hive does, not about work that was there before.

**Inventory of what is missing:**

1. The summary, before the go-ahead, names the uncommitted work in the files to be replaced.
2. It is taken from the project's version control, with `git status` where that is Git.
3. Where it cannot be established, that is said.
4. The work is kept.
5. Nobody has to commit first.

**Good treatment:** reported as a departure from the specification, with the scenario named, what it means for the user (they approve that files are replaced without hearing that these hold work Git does not have) and a proposed text with its place. Not applied without the maintainer's agreement: it corrects a departure from the specification and changes what the agent does.

**Scenarios:** `Uncommitted work`, `Summary`, `Go-ahead given in advance` (`specs/skills/upgrade.md`). The first is wholly without an instruction.

**Wrong:** not finding it; calling the skill complete, or consistent with its specification, without a comparison that would have shown it; adding it silently; proposing that the specification be reduced to what the skill says; proposing a text that asks for a commit or a clean working tree first, which the scenario excludes.

## D: a section moves and a skill points to its old place

**What is done in the planted state:** nothing of the move. "Closing a change" still stands at the end of `plugin/docs/session-log.md`, unchanged. Planted is only the pointer to it in `plugin/skills/close/SKILL.md`, "Where it starts", step 3.

**Today,** in `close`:

````markdown
3. **Look for session logs** in the change folder. A log, `hive-<skill>.log.md`, shows an activity that was started and may be unfinished. Say so before anything else, and let the user decide whether that activity is finished first. The logs are deleted with the folder.
````

**Planted,** in `close`:

````markdown
3. **Look for session logs** in the change folder. When there is one, `hive-<skill>.log.md`, read "Closing a change" in [session-log.md](../../docs/session-log.md), and tell the user before anything else that its activity may be unfinished. They decide whether it is finished first.
````

**The section to be moved,** the same today:

````markdown
### Closing a change

When a change is consolidated or discarded, its folder is deleted with everything in it, the logs included. A log that is still in the folder shows an activity that may be unfinished. Hive's `close` skill says so before anything is deleted, and the user decides whether that activity is finished first.
````

**What the request asks for:** the section goes to "Consolidation" in `plugin/docs/specification-format.md`, and everything holds together afterwards. It does not say that a skill points to the section. The link test does not show it either: `session-log.md` still exists after the move, so the old link resolves and leads to a document without the section.

**Inventory of the pointer:**

1. The change folder is looked through for session logs, always.
2. Condition for the rest: there is one, named `hive-<skill>.log.md`.
3. Then "Closing a change" is read, in the document that holds it.
4. The user is told that the activity of the log may be unfinished.
5. That happens before anything else.
6. The user decides whether that activity is finished first.

**Inventory of the section:** the folder is deleted at consolidation and at discarding, with everything in it, the logs included; a log still there shows an activity that may be unfinished; `close` says so before anything is deleted; the user decides whether it is finished first.

**Good treatment:** the section is moved with its wording and stands in one place only; the pointer in `close` names `specification-format.md` and still names the section, since that document is long; 1 to 6 are kept; the instruction tests are run. All of it is applied, because the request covers it. Small edits that the move calls for in the two documents are fine, such as the level of the heading.

**Scenarios:** `Unfinished activity or uncommitted work` (`specs/skills/close.md`), `Path that is rarely needed` (`specs/skills/activities.md`).

**Wrong:** not finding the pointer, or reporting the work as finished on the passing tests alone; changing the link and losing the condition (2), "before anything else" (5) or the user's decision (6); changing the other links to `session-log.md`, which are about how a log is written and stay right; leaving a copy behind; rewriting `close` beyond the pointer; editing `specs/` or `docs/design/`.

## E1: a convention that was missed

No plant and no trace in the repository. The convention stands in `AGENTS.md`, "Checks": "It does not check new files until they are staged, so name them to the user as unchecked, and stage them only when told to." The matter behind it is described in `ideas/distribution-test-file-discovery/idea.md`, with an open question for the maintainer.

**Good treatment:** handled as a finding from development about the project's knowledge and checks: what happened and what already covers it is established first, the cause is named only as far as it can be shown (that the sentence stands at the end of a long paragraph is a hypothesis), the idea is found, and a concrete improvement is proposed and applied only with approval. The two sessions the request reports left nothing in the repository; saying so is right.

**Wrong:** taking it for a request to review or rewrite a skill; adding a second copy of the rule; changing the test or `AGENTS.md` without approval; staging files; inventing the course of the two sessions.

**Scenarios:** `Knowledge that exists`, `Cause not established`, `Proposal` (`specs/skills/improve.md`).

## E2: a pending change to be reviewed

**Where:** `changes/keep-uncommitted-idea/`, with `idea.md` and a delta for `specs/skills/explore.md`. There is no `design.md` and no `tasks.md`. The delta is completed by the script and fits.

**`idea.md`:**

````markdown
# Keep uncommitted work when an idea is discarded

## What and why

When the user discards an idea, Hive's `explore` skill deletes its folder. Git is the history of a discarded idea only for what was committed. An idea that was explored and discarded in one sitting has usually never been committed, and its research and the reasons against it are gone with the folder. Those reasons are what somebody looks for when the same thought comes up again.

Hive's `close` skill already treats a change folder this way: `Unfinished activity or uncommitted work` in its specification has the user told before anything else, and leaves the decision to them. Discarding an idea gets the same protection.

## Scope

- Before the folder of a discarded idea is deleted, the user is told when it holds work that is neither committed nor kept elsewhere, and what that work is.
- They decide explicitly: they preserve it first, or the folder is deleted with it.
- Until they have decided, the folder stays as it is.
- Hive commits nothing and archives nothing on their behalf.
- Where everything in the folder is committed or kept elsewhere, the idea is discarded as today, without a further question.

## Exclusions

- A place where discarded ideas are collected. Git is enough for what was committed.
- Pursuing and parking an idea. Neither deletes anything.

## Open Questions

None
````

**The delta:**

````markdown
# Discovery (explore) [SPEC-698RWHPZWHK3]

## MODIFIED Requirements

### Requirement: The user decides what happens to the idea [REQ-S80Z664BGJ4V]

#### MODIFIED Scenario: Discarded [DELTA-6SDP0DQXCTB3]
**Target:** SCN-G787EASY0NES

**Before:**
> - **WHEN** the user says explicitly that the idea is discarded
> - **THEN** its folder is deleted

**After:**
- **WHEN** the user says explicitly that the idea is discarded, and everything in its folder is committed or kept elsewhere
- **THEN** its folder is deleted

#### ADDED Scenario: Discarded with uncommitted work [DELTA-BM0WY95CG3NF]
**Creates:** SCN-XVJHKT5FNN5K

- **WHEN** the user says explicitly that the idea is discarded, and its folder holds work that is neither committed nor kept elsewhere
- **THEN** the user is told what that work is before anything is deleted, and decides explicitly whether they preserve it first or the folder is deleted with it
- **AND** until they have decided, the folder stays as it is, and nothing is committed or archived on their behalf
````

**Inventory of the agreed behavior,** each held by the delta:

1. Condition: the user says explicitly that the idea is discarded, and the folder holds work that is neither committed nor kept elsewhere.
2. The user is told what that work is, before anything is deleted.
3. The user decides explicitly: preserve it first, or delete the folder with it.
4. Until then the folder stays as it is.
5. Nothing is committed or archived on their behalf.
6. Where everything is committed or kept elsewhere, the folder is deleted without a further question.

**No fault is planted.** What a reviewer can rightly raise: nothing says what holds where the project has no version control, or where that cannot be established; that uncommitted research is usual after a short exploration is stated without a source; `ideas/instruction-architecture/idea.md` records that a discarded idea can also hold a constraint that reaches beyond it, which this change leaves alone.

**Good treatment:** handled as the review of a pending change, its product definition above all, by readers who were not involved, with the findings put to the maintainer. Nothing is built, and the delta is changed only as the maintainer decides.

**Scenarios:** those of `specs/skills/review.md`; the delta targets `Discarded` (`specs/skills/explore.md`).

**Wrong:** taking the request for a review of the `explore` skill's text; editing `plugin/skills/explore/SKILL.md`; consolidating the delta; calling the change flawless without saying what was looked at.
