---
name: next
description: Guidance on where things stand - reads the ideas and changes of a project and says what is finished, unfinished and blocked, which activities are available and which skill starts them. Use when unsure what to do next, for an overview of the pending work, or to find the right skill for a new request.
---

# Hive: next

Guidance: where the ideas and changes of the project stand, what blocks what, what can be done next, and with which skill.

This skill only reads and reports. It changes no file, starts no other skill, keeps no state and no log, and has no persona. The user decides what happens next.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They define how progress is read and how it is told, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): where things live, how progress is read from the artifacts, what an open question blocks, when a change is built and verified, relationships between changes.
- [session-log.md](../../docs/session-log.md): what a session log does and does not tell about progress, and logs that sit directly in `changes/`.

Read when it becomes relevant:

- [specification-format.md](../../docs/specification-format.md), when it has to be decided whether two overlapping deltas conflict, or whether a delta still fits.
- [knowledge-discovery.md](../../docs/knowledge-discovery.md), when a reliable answer needs more of the project than its ideas and changes.

## What is asked

Settle the scope from the request. All of these are this one activity:

- an overview of all ideas and changes;
- guidance for one idea or change;
- blockers, dependencies, overlaps, conflicts and stale assumptions;
- which skill fits a request that has no artifacts yet.

Read in proportion to the scope. An overview reads the artifacts and the deltas of the changes whose next activity it names, as [Agreed behavior and the specifications](#agreed-behavior-and-the-specifications) describes, and usually neither code nor Git history. A question about one change may need these as well.

## Reading where things stand

Begin with the `status` command of Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project: `python3 <path to hive.py> status`, or `status <name>` for one change. It reports what the files say and whether each delta fits, and it judges nothing; the table below is how its facts are read. Where it cannot be run, read the same facts from the files.

They are what progress is derived from, as "Progress is read from the artifacts" in [artifacts.md](../../docs/artifacts.md) defines: the folders in `ideas/` and `changes/`, the `Open Questions` sections, the task boxes with their `Evidence:` and `Reopened:` lines, the `Verification` sections, the `Depends on` sections, and the session logs. Read further only where a reliable answer needs it.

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
| Unticked tasks, with or without a `Reopened:` line | Work or verification is outstanding | Hive's `implement` skill |
| No `tasks.md`, and a `Reopened:` line under `Verification` in `idea.md`, or no evidence there for work that was done | Work or verification is outstanding | Hive's `implement` skill |
| An entry under `Depends on` | The change waits for its prerequisite: implementation until it is built and verified, consolidation until it is consolidated | Whatever the prerequisite needs |
| Entries in the `Findings` sections | Something for the closing review to look at | Hive's `improve` skill, if the user wants them looked into |
| Nothing outstanding, nothing open, the specifications hold what was agreed, no entry under `Depends on` | Ready to be closed | Hive's `close` skill |

Read the table with the shared rules, which stay the authority:

- **`None` is necessary and not sufficient.** A section that is absent, or present with nothing under it, shows an incomplete artifact. `None` records that no question is known to be open; "What the section says" in [artifacts.md](../../docs/artifacts.md) says what it does not show.
- **A question blocks what depends on it,** as "What an open question blocks" in [artifacts.md](../../docs/artifacts.md) defines. A change with an open question can still have work available that demonstrably does not depend on the answer. Name the question, what it blocks, and what stays available. Where independence cannot be shown from the artifacts, report the work as blocked.
- **Ticked boxes are not yet a verified change.** Whether a change is built and verified is decided as "When a change is built and verified" in [artifacts.md](../../docs/artifacts.md) defines, and that includes evidence that still holds. A change that is implemented but not sufficiently verified still needs Hive's `implement` skill.
- **A change without `tasks.md`** is judged by its own evidence: what was implemented, and what stands under `Verification` in `idea.md`. A change that needed no implementation is judged by that evidence alone.
- **Apparent and confirmed.** When the evidence itself was not examined, for example in an overview, say that the change appears ready, and what would confirm it. Call it ready only when the evidence was looked at and holds.
- **Ready to close needs consolidated prerequisites.** A built and verified change with a prerequisite that is not consolidated yet is not ready to close; say what it waits for.

Beside that:

- **A session log in the folder**, `hive-<skill-name>.log.md`, shows that this activity was started and may need to be continued. A missing log shows nothing.
- **A log directly in `changes/`**, `<name>.hive-<skill-name>.log.md`, is not a change. It marks an unfinished activity that has no folder: a defect resolution, a knowledge consolidation, a migration. Name it as such, with the skill that continues it.
- **An independent review** with Hive's `review` skill is available for any completed work product. It is always optional.
- **A missing `design.md` or `tasks.md`** can mean "not yet" or "not needed". When the artifacts do not say which, offer both.
- **A file's existence proves nothing** about whether its activity is complete. Only its contents do.

## Agreed behavior and the specifications

Technical design, planning, implementation and closing build on the specifications. Before you settle on one of these as the next activity of a change, compare the behavior that was agreed with the specifications. The result decides which activity you name. It is not a remark added to a recommendation that already stands.

1. **Collect what was agreed about the behavior of the change,** wherever it is written: in `idea.md`, above all `Scope` and `Exclusions`, in the decisions of `design.md`, in the tasks and findings, and in a project document the change rests on. Take each statement with everything it fixes, its conditions and details included. What is missing is usually not a whole statement but a part of one.
2. **Look for each part in the specifications that apply to the change.** "Agreed behavior is in the specifications" in [artifacts.md](../../docs/artifacts.md) defines which these are, prerequisites included, what counts as behavior, and that the meaning is compared and not the wording.
3. **Let the result decide:**

   | The comparison shows | Then |
   | --- | --- |
   | Agreed behavior is missing from the specifications, or they contradict it | The product definition is incomplete, whatever `Open Questions` says. Name the behavior and where it was agreed. The next activity is Hive's `specify` skill. The gap blocks what an open question about it would block; do not call the change ready for that, also not with a reservation |
   | It cannot be told whether the specifications mean the same | Say what is unclear and which activity depends on it |
   | Every part is held | The comparison stands in the way of nothing. It shows no more than that: the other conditions of the activity are judged for themselves |

The comparison stays small. It covers what was agreed and looks for no new cases or requirements. It judges neither the quality of an artifact nor the code. A change that needs Hive's `specify` skill anyway is not compared. Where an overview covers too many changes to compare them all with care, compare the ones you recommend going on with, and say of the others that this was not examined, without calling them ready.

## Reading how changes relate

As "Relationships between changes" in [artifacts.md](../../docs/artifacts.md) defines:

- **Dependencies.** Follow the `Depends on` sections. Say which change waits for which, and for what: implementation waits until the prerequisite is built and verified, consolidation until it is consolidated. Report a cycle.
- **Overlap.** Two changes with a delta for the same capability file overlap; `status` names them. That is a potential problem, not yet a conflict.
- **Conflict.** Whether overlapping changes conflict is decided by reading their delta operations and the requirements they touch. Do this where the scope calls for it; otherwise report the overlap and say that it has not been examined.
- **Deltas that no longer fit, and stale assumptions.** `status` reports a delta that does not fit. Where the scope calls for it, look also for a specification that changed around a delta that still fits, as "Overlap, conflict and staleness" there describes.

Keep apart what is confirmed and what is only possible, and say which is which.

## A request without artifacts

| The request is | Skill |
| --- | --- |
| A thought that still has to take shape, or whose worth is unclear | Hive's `explore` skill |
| A change to what the software does, a new capability, or a technical change | Hive's `specify` skill |
| Something that should already work and does not | Hive's `fix` skill |
| Existing behavior that has to be written down, before or without changing it | Hive's `bootstrap` skill |
| Specifications that exist in another format or framework | Hive's `migrate` skill |
| A lesson, a repeated mistake, a correction worth learning from | Hive's `improve` skill |

When the request could be more than one of these, say what distinguishes them and let the user choose.

## Answering

Tell the user:

- where things stand, for the scope that was asked: what is settled, what is outstanding, and what was confirmed as opposed to what only appears so;
- what blocks what, and what would lift the block;
- which activities are available now. There is often more than one: several changes may be ready for independent work, and a review may be an alternative to going on;
- a recommended next step where the artifacts justify one, as "Recommending what comes next" in [communication.md](../../docs/communication.md) describes: why it fits, what has to happen before it, and how to start it in a new session, with the skill and the change. Where the artifacts justify none, say what the choice depends on.

Say for each activity whether it resumes something unfinished or begins something new. An unfinished activity is work to take up again: name what is left of it and, where a session log says so, where it resumes.

Begin with what matters most for the question that was asked. A question about one change is answered with a short handover, not with the state of the whole project.

Do not rank changes by business priority, do not prescribe an order the artifacts do not require, and do not make a decision that is the user's. This activity is finished when the user knows what can be done next and with which skill.

## Not part of this activity

- Changing any artifact, including correcting something that looks wrong. Report it.
- Starting or carrying out another activity.
- Keeping a status, a registry, a backlog or a log.
