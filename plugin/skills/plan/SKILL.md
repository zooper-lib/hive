---
name: plan
description: Implementation planning for a change - turns the agreed behavior and technical decisions into ordered, verifiable tasks, as tasks.md. Use when a change is ready to be broken down into implementation and verification work, or to continue or reopen a change's plan.
---

# Hive: plan

Implementation planning for one change: the concrete work needed to build and verify it, in the order it is carried out. The result is `tasks.md`, or the conclusion that the change is small enough to be built without one.

Behavior and technical decisions are given. This activity turns them into tasks; it decides neither, and it carries out none of the tasks.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): the files of a change and their sections, how a task and its verification are written, open questions and what they block, findings, the final review.
- [verification.md](../../docs/verification.md): what it takes for a check to show what it is meant to show.
- [knowledge-discovery.md](../../docs/knowledge-discovery.md): how the project's knowledge is found and used.
- [session-log.md](../../docs/session-log.md): the log of this activity, `hive-plan.log.md` in the change folder.
- [personas.md](../../docs/personas.md), with the definitions of the lead and the default participant below.

Read when it becomes relevant:

- [specification-format.md](../../docs/specification-format.md), when the change has delta specifications: a delta states only what changes, and has to be read together with the living specification it targets.
- [questioning.md](../../docs/questioning.md), when a question has to be put to the user, or when the plan rests on an established constraint or on an assumption that is not confirmed.

Having read a document is not the same as applying it. The steps below say where each procedure is carried out. Where a step names a document, its rules apply at that step; it does not have to be read again.

## Who takes part

- **Lead: Diego (Developer)**, [definition](../../docs/personas/diego.md).
- **Default participant:** Tilda (Tester), [definition](../../docs/personas/tilda.md): whether each task's verification proves anything.
- When planning runs into a question of structure, bring in Anders (Architect, [definition](../../docs/personas/anders.md)) to judge whether it is a decision for technical design, and read the definition then.

## Starting

1. **Find the change.** The user names it, or look in `changes/` for the ones that are ready to be planned; when more than one fits, ask.
2. **Check what is blocked,** as "What an open question blocks" in [artifacts.md](../../docs/artifacts.md) defines, for `idea.md`, and for `design.md` if the change has one. Make this check at every start, also when a plan that was begun earlier is continued. Planning that depends on an open question is not done. Say which questions are open and recommend the responsible skill, Hive's `specify` skill or Hive's `design` skill. Do not work around them.
3. **When there is no `design.md`,** find out, before writing the first task, whether building the change needs a technical decision nobody has made. Go through the behavior and ask how it will be built:
   - What a guide, a convention, an earlier decision, an established constraint or a decision within a delegation settles, and what follows necessarily from these, is given. Plan it.
   - Ordinary implementation details, and how the work is divided and ordered, are settled here or left to implementation.
   - What remains is a decision for technical design only if it is significant, as "Significant technical decisions" in [artifacts.md](../../docs/artifacts.md) defines. Planning does not make it, and no task states its answer: see "What comes up on the way". An open question about behavior does not take its place; both are recorded.

   Many changes leave nothing of the last kind. They are planned without a design, and no design is asked for as a precaution.
4. **Continue what exists.** Open as "Opening an activity" in [communication.md](../../docs/communication.md) describes. If there is a `tasks.md` or a `hive-plan.log.md`, read them and resume as [session-log.md](../../docs/session-log.md) describes. A plan whose `Open Questions` were reopened, or that no longer covers the change, is continued the same way. Ticked tasks and their evidence stay as they are unless "When an artifact changes after work was built on it" in [artifacts.md](../../docs/artifacts.md) requires otherwise.

A change that depends on another change can be planned before its prerequisite is built. Find out how far the prerequisite is, and plan on what it will provide.

## Planning

Develop `tasks.md` following "Developing an artifact" in [artifacts.md](../../docs/artifacts.md). Open questions and findings are written into it when they arise, not collected for the end.

1. **Discover what the project knows.** Before writing tasks, carry out the procedure of [knowledge-discovery.md](../../docs/knowledge-discovery.md) for what the work needs: how the project builds, tests and verifies; the guides and conventions the tasks have to follow; the code as it is now, which may differ from what the design assumed.
2. **Collect what has to be done.** The plan carries out three things, and all of each:
   - every requirement and scenario of the deltas, each read together with the living specification it changes: `python3 <path to hive.py> project <name>`, with Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project, prints them that way, and where it cannot be run the two are read side by side; for a change without a delta, what `idea.md` describes, together with the living specifications it names, where there are any;
   - every decision in `design.md`;
   - the verification the change needs: of each behavior, and of the whole, such as regression runs and the checks the project requires.
3. **Decide whether the change needs a plan.** When implementation and verification are a trivial step that can be done directly, say so and write no `tasks.md`.
4. **Write the tasks** in the form [artifacts.md](../../docs/artifacts.md) defines. A good plan can be carried out in a fresh session by someone who took no part in the discussion:
   - each task says what is to be done and points to the specification, decision or guide it carries out, instead of repeating it;
   - each task is small enough to be completed and verified on its own, and large enough to be worth a line; where the work allows it, a task leaves the software in a working state;
   - the tasks are in the order they are carried out, each after the ones it needs;
   - there is no one-to-one mapping: a task may serve several requirements, and a requirement may need several tasks;
   - verification of the whole change is planned as tasks of its own;
   - when tests are written, before or after the code they cover, follows the project's conventions.
5. **Give every task a check that proves it.** The `Verify:` line names a check that shows this task's result and not something near it, as [verification.md](../../docs/verification.md) describes. Use Tilda's angle: would this check fail if the task were not done, or done wrongly? Prefer a check that can be run over one that has to be judged.

### What comes up on the way

- **An ordinary implementation detail** that changes neither agreed behavior nor a technical decision is settled here, or left to implementation.
- **A question of planning itself,** such as the order of tasks or a prerequisite for carrying them out, goes into `Open Questions` in `tasks.md`. Put it to the user as [questioning.md](../../docs/questioning.md) describes.
- **A technical decision that has not been made.** It is added to `Open Questions` in `design.md` as "Reopening" in [artifacts.md](../../docs/artifacts.md) describes; if the change has no `design.md`, one is created that holds this question. It is not decided here. Tell the user and recommend Hive's `design` skill.
- **A gap in the behavior,** which includes behavior that `idea.md` or `design.md` states, or a task would need, and the specifications do not hold, as "Agreed behavior is in the specifications" in [artifacts.md](../../docs/artifacts.md) defines. The question goes into `Open Questions` in `idea.md` the same way; no task makes up for it. Tell the user and recommend Hive's `specify` skill.
- **A problem with the project's knowledge,** such as a missing or contradictory testing convention, is recorded under `Findings` when it is found.

From the moment an artifact is reopened, its question blocks as "What an open question blocks" in [artifacts.md](../../docs/artifacts.md) defines, and planning is not complete while it is open.

## Final review

Perform the final review of [artifacts.md](../../docs/artifacts.md) on `tasks.md`. For implementation planning it establishes in addition that:

- carrying out all tasks satisfies every requirement and scenario of the change, carries out every decision in `design.md`, and leaves each behavior verified; go through them one by one;
- each task can be understood and carried out without the conversation that produced it;
- the order respects what each task needs, including what a prerequisite change provides;
- each `Verify:` line names a check that would show the task's result, from Tilda's angle;
- the plan refers to specifications, design and guides and copies none of them;
- no task, and no decision in `design.md` that a task carries out, states behavior that the specifications do not hold, and no task makes a significant technical decision that `design.md` does not hold.

Only when the review finds nothing open is `None` written under `Open Questions`. That the plan is complete does not mean any task is done: the boxes stay as they are.

## Finishing

The activity is complete when the final review has passed and `Open Questions` in `tasks.md` says `None`, or when it has concluded that the change needs no `tasks.md`. Then:

1. Make sure every finding established during the activity is under `Findings`: in `tasks.md`, or in `idea.md` when no `tasks.md` was written. They were recorded as they came up; this is a check.
2. End the session log as [session-log.md](../../docs/session-log.md) describes.
3. Tell the user the outcome as "Completing an activity" in [communication.md](../../docs/communication.md) describes, and recommend what comes next, from the work that actually remains: Hive's `implement` skill when tasks are unticked or the change is a trivial step without a plan; Hive's `design` skill or Hive's `specify` skill when planning reopened their artifact; Hive's `close` skill when a reopened plan turns out to be complete and every task is ticked with evidence that still holds. Say when a prerequisite change still has to be built or consolidated first. An independent review of the plan with Hive's `review` skill is always an option, never a requirement. The user decides; do not start another skill.

If the session stops earlier, `Open Questions` in `tasks.md` says what is still undecided and the last log entry says where to resume.

## Not part of this activity

- Carrying out tasks, ticking boxes or recording evidence. That is Hive's `implement` skill.
- Making technical decisions. That is Hive's `design` skill.
- Deciding or changing behavior. That is Hive's `specify` skill.
