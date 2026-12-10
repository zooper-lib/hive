---
name: next
description: Guidance on where things stand - reads the ideas and changes of a project and says what is finished, unfinished and blocked, which activities are available and which skill starts them. Use when unsure what to do next, for an overview of the pending work, or to find the right skill for a new request.
---

# Hive: next

Guidance: where the ideas and changes of the project stand, what blocks what, what can be done next, and with which skill.

This skill only reads and reports. It changes no file, starts no other skill, keeps no state and no log, and has no persona. The user decides what happens next.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They define how progress is read, and this skill does not repeat them.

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

Read in proportion to the scope. An overview does not need every delta read; a question about one change may need its deltas, its code and the Git history.

## Reading where things stand

Start with what progress is derived from, as "Progress is read from the artifacts" in [artifacts.md](../../docs/artifacts.md) defines: the folders in `ideas/` and `changes/`, the `Open Questions` sections, the task boxes with their `Evidence:` and `Reopened:` lines, the `Verification` sections, the `Depends on` sections, and the session logs. Read further only where a reliable answer needs it.

A change is not sorted into one state. For each idea or change, establish three things: what is settled, what is outstanding or blocked, and which activities are therefore available. Several rows of this table can apply to the same change at once:

| What is found | What it shows | Activity it calls for |
| --- | --- | --- |
| A folder in `ideas/` | An idea being explored, or parked | Hive's `explore` skill to go on; Hive's `specify` skill to take it up |
| `Open Questions` in `idea.md` is absent, empty or lists questions | Behavior is not settled | Hive's `specify` skill |
| `design.md` exists, and its `Open Questions` is absent, empty or lists questions | The design is not settled | Hive's `design` skill |
| `tasks.md` exists, and its `Open Questions` is absent, empty or lists questions | The plan is not settled | Hive's `plan` skill |
| Behavior is settled and there is no `design.md` | Technical design is still to come, or not needed | Hive's `design` skill if significant technical decisions are open |
| Behavior and design are settled or not needed, and there is no `tasks.md` | A plan is still to come, or not needed | Hive's `plan` skill; Hive's `implement` skill for a trivial step |
| Unticked tasks, with or without a `Reopened:` line | Work or verification is outstanding | Hive's `implement` skill |
| No `tasks.md`, and a `Reopened:` line under `Verification` in `idea.md`, or no evidence there for work that was done | Work or verification is outstanding | Hive's `implement` skill |
| An entry under `Depends on` | The change waits for its prerequisite: implementation until it is built and verified, consolidation until it is consolidated | Whatever the prerequisite needs |
| Entries in the `Findings` sections | Something for the closing review to look at | Hive's `improve` skill, if the user wants them looked into |
| Nothing outstanding, nothing open, no entry under `Depends on` | Ready to be closed | Hive's `close` skill |

Read the table with the shared rules, which stay the authority:

- **Complete means `None`.** Only `None` under `Open Questions` shows that an artifact is complete. A section that is absent, or present with nothing under it, shows an incomplete artifact.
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

## Reading how changes relate

As "Relationships between changes" in [artifacts.md](../../docs/artifacts.md) defines:

- **Dependencies.** Follow the `Depends on` sections. Say which change waits for which, and for what: implementation waits until the prerequisite is built and verified, consolidation until it is consolidated. Report a cycle.
- **Overlap.** Two changes with a delta for the same capability file overlap. That is a potential problem, not yet a conflict.
- **Conflict.** Whether overlapping changes conflict is decided by reading their delta operations and the requirements they touch. Do this where the scope calls for it; otherwise report the overlap and say that it has not been examined.
- **Stale assumptions.** Where the scope calls for it, carry out the stale check for a change's deltas.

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
- a recommended next step, with the name of its skill, where the artifacts justify one. Where they do not, say what the choice depends on.

Do not rank changes by business priority, do not prescribe an order the artifacts do not require, and do not make a decision that is the user's. This activity is finished when the user knows what can be done next and with which skill.

## Not part of this activity

- Changing any artifact, including correcting something that looks wrong. Report it.
- Starting or carrying out another activity.
- Keeping a status, a registry, a backlog or a log.
