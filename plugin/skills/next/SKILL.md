---
name: next
description: Guidance on where things stand - reads the ideas and changes of a project and says what is finished, unfinished and blocked, which activities are available and which skill starts them. Use when unsure what to do next, for an overview of the pending work, or to find the right skill for a new request.
---

# Hive: next

Guidance: where the ideas and changes of the project stand, what blocks what, what can be done next, and with which skill.

## Who is working

**Nobody leads, and no persona takes part.** This skill only reads and reports. It changes no file, starts no other skill, and keeps no state and no log. The user decides what happens next.

## What holds throughout

**Progress is read from the files, every time.** It is stored nowhere: the folders in `ideas/` and `changes/`, the `Open Questions` sections, the task boxes with their `Evidence:` and `Reopened:` lines, the `Verification` sections, the dependencies, the session logs. A file's existence proves nothing about whether its activity is complete. Only its contents do.

**`None` is necessary and not sufficient.** A section that is absent, or present with nothing under it, shows an incomplete artifact. `None` records that no question was known to be open. It does not show that the specifications hold all the behavior that was agreed, that the evidence holds, or that a later activity can begin.

**What an open question blocks:**

| Open question in | Blocks |
| --- | --- |
| `idea.md` | Technical design, implementation planning, implementation, consolidation |
| `design.md` | Implementation planning, implementation, consolidation |
| `tasks.md` | Implementation, consolidation |

What is blocked is the work that depends on the answer. Work that demonstrably does not depend on it stays available; where that cannot be shown from the artifacts, it is reported as blocked. Exploration and product definition are not blocked by questions in `idea.md`.

**The specifications are the only statement of behavior.** Behavior a change agrees on and its specifications do not hold makes the product definition incomplete, whatever `Open Questions` says. "Agreed behavior and the specifications" below is carried out before an activity that builds on the specifications is named.

**Confirmed and apparent are kept apart.** Say "ready" only of what was examined and holds; otherwise, for example in an overview, say that it appears so, and what would confirm it.

## What is asked

Settle the scope from the request. All of these are this one activity:

- an overview of all ideas and changes;
- guidance for one idea or change;
- blockers, dependencies, overlaps, conflicts and stale assumptions;
- which skill fits a request that has no artifacts yet.

Read in proportion to the scope. An overview reads the artifacts and the deltas of the changes whose next activity it names, as [Agreed behavior and the specifications](#agreed-behavior-and-the-specifications) describes, and usually neither code nor Git history. A question about one change may need these as well.

## Reading where things stand

Begin with the `status` command of Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project: `python3 <path to hive.py> status`, or `status <name>` for one change. It reports what the files say and whether each delta fits, and it judges nothing; the table below is how its facts are read. Where it cannot be run, tell the user and read the same facts from the files.

**Tell the user first** when it reports one of these:

- **Specifications without IDs.** Every change with deltas waits until they start Hive's `upgrade` skill. Exploring and drafting go on.
- **A migration unit that stands only in part.** A change that targets or refers to it waits; the others go on. Hive's `migrate` skill settles it.
- **A delta in the earlier format, or a starting point that no longer matches.** Hive's `specify` skill settles with them what is to hold.

Read further only where a reliable answer needs it.

A change is not sorted into one state. For each idea or change, establish three things: what is settled, what is outstanding or blocked, and which activities are therefore available. Several rows of this table can apply to the same change at once:

| What is found | What it shows | Activity it calls for |
| --- | --- | --- |
| A folder in `ideas/` | An idea being explored, or parked | Hive's `explore` skill to go on; Hive's `specify` skill to take it up |
| `Open Questions` in `idea.md` is absent, empty or lists questions | Behavior is not settled | Hive's `specify` skill |
| `Open Questions` in `idea.md` says `None`, but the specifications do not hold behavior the change agrees on, or contradict it | The product definition is incomplete | Hive's `specify` skill |
| `design.md` exists, and its `Open Questions` is absent, empty or lists questions | The design is not settled | Hive's `design` skill |
| `tasks.md` exists, and its `Open Questions` is absent, empty or lists questions | The plan is not settled | Hive's `plan` skill |
| Behavior is settled and there is no `design.md` | Technical design is still to come, or not needed | Hive's `design` skill if significant technical decisions are open |
| Behavior and design are settled or not needed, and there is no `tasks.md` | A plan is still to come, or not needed | Hive's `plan` skill; Hive's `implement` skill for a trivial step |
| An unticked task or one with a `Reopened:` line, even ticked with `Evidence:` | It is outstanding; name it | Hive's `implement` skill |
| No `tasks.md`, and a `Reopened:` line under `Verification` in `idea.md`, or no evidence there for work that was done | Work or verification is outstanding | Hive's `implement` skill |
| A dependency, declared in `idea.md` or at an operation of a delta; `status` names both | The change waits for its prerequisite: implementation until it is built and verified, consolidation until it is consolidated | Whatever the prerequisite needs |
| Entries in the `Findings` sections | Something for the closing review to look at | Hive's `improve` skill, if the user wants them looked into |
| Nothing outstanding, nothing open, the specifications hold what was agreed, no dependency | Ready to be closed | Hive's `close` skill |

Read the table with these:

- **A question blocks what depends on it.** Name the question, what it blocks, and what stays available.
- **Ticked boxes are not yet a verified change.** A change is built and verified when nothing is open and no `Reopened:` line stands in its artifacts, it lacks no design or plan it needs, every task is ticked or, without `tasks.md`, the evidence is under `Verification` in `idea.md`, and that evidence still holds: nothing relevant changed since it was recorded. A change implemented but not sufficiently verified needs Hive's `implement` skill.
- **A change without `tasks.md`** is judged by its own evidence: what was implemented, and what stands under `Verification` in `idea.md`. A change that needed no implementation is judged by that evidence alone.

Beside that:

- **A session log in the folder**, `hive-<skill-name>.log.md`, shows that this activity was started and may need to be continued. A missing log shows nothing.
- **A log directly in `changes/`**, `<name>.hive-<skill-name>.log.md`, is not a change. It marks an unfinished activity that has no folder: a defect resolution, a knowledge consolidation, a migration. Name it as such, with the skill that continues it.
- **An independent review** with Hive's `review` skill is available for any completed work product. It is always optional.
- **A missing `design.md` or `tasks.md`** can mean "not yet" or "not needed". When the artifacts do not say which, offer both.

## Agreed behavior and the specifications

Technical design, planning, implementation and closing build on the specifications. Before you settle on one of these as the next activity of a change, compare the behavior that was agreed with the specifications. The result decides which activity you name. It is not a remark added to a recommendation that already stands.

1. **Collect what was agreed about the behavior of the change,** wherever it is written: in `idea.md`, above all `Scope` and `Exclusions`, in the decisions of `design.md`, in the tasks and findings, and in a project document the change rests on. Take each statement with everything it fixes, its conditions and details included. What is missing is usually not a whole statement but a part of one.
2. **Look for each part in the specifications that apply to the change:** the living specifications as they will stand with the deltas of the change carried out, and with the deltas of its declared prerequisites while those are not consolidated (`python3 <path to hive.py> project <name>` prints them). Behavior is what the software does for its users: a requirement, a constraint, a permission, a validation rule, when something is refused, under which condition, who may do it and who may learn of it, also when it was settled in the course of a technical decision. Motivation, technical decisions and verification procedures are not. The meaning is compared, not the wording.
3. **Let the result decide:**

   | The comparison shows | Then |
   | --- | --- |
   | Agreed behavior is missing from the specifications, or they contradict it | The product definition is incomplete, whatever `Open Questions` says. Name the behavior and where it was agreed. The next activity is Hive's `specify` skill. The gap blocks what an open question about it would block; do not call the change ready for that, also not with a reservation |
   | It cannot be told whether the specifications mean the same | Say what is unclear and which activity depends on it |
   | Every part is held | The comparison stands in the way of nothing. It shows no more than that: the other conditions of the activity are judged for themselves |

The comparison stays small. It covers what was agreed and looks for no new cases or requirements. It judges neither the quality of an artifact nor the code. A change that needs Hive's `specify` skill anyway is not compared. Where an overview covers too many changes to compare them all with care, compare the ones you recommend going on with, and say of the others that this was not examined, without calling them ready.

## Reading how changes relate

- **Dependencies.** Follow the ones `status` names. Say which change waits for which, and for what: implementation waits until the prerequisite is built and verified, consolidation until it is consolidated. Report a cycle.
- **Overlap.** Two changes with a delta for the same specification overlap; `status` names them. That is a potential problem, not yet a conflict.
- **Conflict.** Whether overlapping changes conflict is decided by reading their delta operations and the requirements they touch. [specification-format.md](../../docs/specification-format.md) says how a delta is read; read it then. Name a requirement to the user by its title and what it says, never by its ID alone. Do this where the scope calls for it; otherwise report the overlap and say that it has not been examined.
- **Deltas that no longer fit, and stale assumptions.** `status` reports a delta that does not fit. Where the scope calls for it, look also for a specification that changed around a delta that still fits: the Git history shows whether a living specification the delta targets, or the delta of a prerequisite, changed since the delta was written.

## A request without artifacts

| The request is | Skill |
| --- | --- |
| A thought that still has to take shape, or whose worth is unclear | Hive's `explore` skill |
| A change to what the software does, new behavior, or a technical change | Hive's `specify` skill |
| Something that should already work and does not | Hive's `fix` skill |
| Existing behavior that has to be written down, before or without changing it | Hive's `bootstrap` skill |
| Specifications that exist in another format or framework | Hive's `migrate` skill |
| Hive's own files in an earlier format | Hive's `upgrade` skill |
| A lesson, a repeated mistake, a correction worth learning from | Hive's `improve` skill |

When the request could be more than one of these, say what distinguishes them and let the user choose.

## Answering

Tell the user:

- where things stand, for the scope that was asked: what is settled, what is outstanding, and what was confirmed as opposed to what only appears so;
- what blocks what, and what would lift the block;
- which activities are available now. There is often more than one: several changes may be ready for independent work, and a review may be an alternative to going on;
- a recommended next step where the artifacts justify one: why it fits, what has to happen before it, and how to start it in a new session, with the skill and the change. Where the artifacts justify none, say what the choice depends on.

Say for each activity whether it resumes something unfinished or begins something new. An unfinished activity is work to take up again: name what is left of it and, where a session log says so, where it resumes.

Begin with what matters most for the question that was asked. A question about one change is answered with a short handover, not with the state of the whole project.

Do not rank changes by business priority, do not prescribe an order the artifacts do not require, and do not make a decision that is the user's. Name the next step and stop there: do not put a second offer beside it so that a short answer could mean either. Silence and an ambiguous reply decide nothing.

## Complete

This activity is complete when the user knows what can be done next and with which skill. When the user then says to go on with an activity, continue with it in this session, from its own skill. Without that word, start nothing.

## When the session stops early

Nothing is kept. A later session reads the files again.

## Not part of this activity

- Changing any artifact, including correcting something that looks wrong. Report it.
- Starting or carrying out another activity.
- Keeping a status, a registry, a backlog or a log.
