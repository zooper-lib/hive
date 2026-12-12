---
name: implement
description: Implementation of a change - builds the code and tests from the change's tasks, specifications and design, and verifies each task with evidence. Use when a change is ready to be built, or to continue building one.
---

# Hive: implement

Implementation of one change: the code and the tests, built from its tasks, its specifications and its design, with every task verified the way it states. Testing, debugging and verifying are part of this activity, not activities of their own.

Behavior, technical decisions and the plan are given. A gap in any of them goes back to the artifact responsible for it; it is not closed silently in code.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): the files of a change, how tasks are ticked and evidence is recorded, open questions and what they block, relationships between changes, findings.
- [verification.md](../../docs/verification.md): what it takes to back a claim with evidence.
- [knowledge-discovery.md](../../docs/knowledge-discovery.md): how the project's knowledge is found and used.
- [session-log.md](../../docs/session-log.md): the log of this activity, `hive-implement.log.md` in the change folder.
- [personas.md](../../docs/personas.md), with the definition of the lead below.

Read when it becomes relevant:

- [specification-format.md](../../docs/specification-format.md), when the change has delta specifications: a delta states only what changes, and has to be read together with the living specification it targets.
- [debugging.md](../../docs/debugging.md), when something fails unexpectedly and the cause is not evident.
- [questioning.md](../../docs/questioning.md), when a question has to be put to the user, or when the work meets an established constraint, or an accepted hypothesis that the evidence contradicts.

Having read a document is not the same as applying it. The steps below say where each procedure is carried out. Where a step names a document, its rules apply at that step; it does not have to be read again.

## Who takes part

- **Lead: Diego (Developer)**, [definition](../../docs/personas/diego.md).
- No default participants. Bring in Tilda (Tester, [definition](../../docs/personas/tilda.md)) for a difficult verification or regression problem, and Anders (Architect, [definition](../../docs/personas/anders.md)) when an unexpected architectural difficulty comes up, and read the definition then. Their help does not replace sending an unresolved decision back to its artifact.

## Starting

1. **Find the change.** The user names it, or look in `changes/` for the ones that can be built; when more than one fits, ask.
2. **Check what is blocked,** as "What an open question blocks" in [artifacts.md](../../docs/artifacts.md) defines, for `idea.md`, and for `design.md` and `tasks.md` where the change has them. Make this check at every start, also when an implementation that was begun earlier is continued: having started lifts nothing. Work that depends on an open question is not done. Say which questions are open and recommend the responsible skill.
3. **Check the prerequisites.** Every change under `Depends on` must be built and verified, as "When a change is built and verified" in [artifacts.md](../../docs/artifacts.md) defines. That covers a prerequisite without a `tasks.md` and one that needed no implementation; whether it is consolidated yet does not matter here. If a prerequisite is not built, implementation waits; say so.
4. **Check that the deltas still fit.** Validate them with Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project: `python3 <path to hive.py> validate <name>`. Do this at every start. A delta that no longer fits is a behavioral question: it goes into `Open Questions` in `idea.md`. A delta can still fit and rest on behavior that moved: where the Git history shows that a living specification it targets, or the delta of a prerequisite, changed since the delta was written, read what changed, as "Overlap, conflict and staleness" in [artifacts.md](../../docs/artifacts.md) describes. `python3 <path to hive.py> project <name>` prints the specifications as they stand with the change carried out, which is the behavior to build. Where it cannot be run, "Tooling" in [specification-format.md](../../docs/specification-format.md) says what is done instead.
5. **When `design.md` or `tasks.md` is missing,** find out which of the two reasons applies: not needed, or not yet.
   - No `design.md`: if building the change needs a significant technical decision that nothing records, that decision is not made here. Handle it as "A technical decision that is missing, or one that does not hold" below. If it needs none, build without a design.
   - No `tasks.md`: a trivial change is built directly from `idea.md` and its deltas. Work that is more than a trivial step needs a plan first: recommend Hive's `plan` skill.
6. **Resume, never restart.** Implementation often takes several sessions. Establish where it stands from the artifacts, the ticked tasks, the recorded findings, the code as it is now including uncommitted work, and `hive-implement.log.md` as [session-log.md](../../docs/session-log.md) describes. Outstanding work is every unticked task, and, on a change without `tasks.md`, every `Reopened:` line under `Verification` in `idea.md`. Tell the user where the work stands as "Opening an activity" in [communication.md](../../docs/communication.md) describes. Completed work is not repeated. Recorded evidence is treated as "Evidence obtained earlier" in [verification.md](../../docs/verification.md) describes: it stays valid unless something relevant has changed.

## Building

1. **Discover what the project knows.** Before writing code, carry out the procedure of [knowledge-discovery.md](../../docs/knowledge-discovery.md) for the work at hand: the project's agent instructions; the guides and conventions for the code being touched; how the project builds, tests and runs; the existing code and its patterns. Repeat it when a task reaches a part of the system not yet looked at.
2. **Take the tasks in order.** For each task:
   1. Read what it refers to: the requirement and scenarios, the design decision, the guide. The behavior to build is what the specifications state. Where another artifact, be it `idea.md`, `design.md` or the task itself, states business behavior that they do not hold, or that they contradict, the product definition is incomplete, as "Agreed behavior is in the specifications" in [artifacts.md](../../docs/artifacts.md) defines: see "A gap or contradiction in the behavior" below.
   2. Build it, following the project's conventions and the decisions in `design.md`.
   3. Carry out the check its `Verify:` line names, completely, and read the result, as [verification.md](../../docs/verification.md) describes.
   4. Only when the check succeeded, tick the box and add the `Evidence:` line as [artifacts.md](../../docs/artifacts.md) describes. A task is never ticked on the strength of an assertion, a partial run or a check of something else.
3. **Tests.** When tests are written, before or after the code they cover, follows the project's conventions. Where the project has none, write the test for a behavior before the code that provides it where that is practical. A test written afterwards is valid evidence too, as long as it shows what [verification.md](../../docs/verification.md) requires. Do not break working code or stage a failure only to watch a test fail.
4. **A trivial change without `tasks.md`** is built the same way from `idea.md` and its deltas. Its evidence goes under `Verification` in `idea.md` and its findings under `Findings` there, as [artifacts.md](../../docs/artifacts.md) describes. A `Reopened:` line there is replaced by the new evidence once its work is done and verified.

Working context that a later session needs and no artifact holds, such as what was tried and where the work stopped, goes into the session log as the work goes.

### Delegating tasks

Whether a task is built directly or handed to a subagent is a matter of execution, decided here. Delegation suits tasks that are independent of each other, where the coding agent can start a subagent.

- Give the subagent the task, the specification, design decision and guides it refers to, and the project's conventions. It does not get the conversation. Tell it to read each document in full, to read on where an output is cut off, and to report a document it cannot read instead of working from what it assumes it says.
- Its report is not evidence. Inspect the result and carry out the task's check yourself before ticking it.
- A question the subagent raises about behavior, design or planning is handled as below, not answered on the spot.

### What comes up on the way

- **A check fails, or something behaves unexpectedly.** When the cause is not evident, read [debugging.md](../../docs/debugging.md) and follow it. No correction before the cause is known.
- **An ordinary implementation detail** that changes neither agreed behavior nor a technical decision is settled where it comes up.
- **A departure.** Something is built differently from the specifications, the design or the tasks, for example an existing abstraction is reused instead of a planned new one. If it changes neither agreed behavior nor a technical decision, record it under `Findings` when it happens: what was done, why, and what it affects. If it does, it is not a finding but a question for the responsible artifact, see the next two points.
- **A gap or contradiction in the behavior.** The question goes into `Open Questions` in `idea.md` as "Reopening" in [artifacts.md](../../docs/artifacts.md) describes. It is not decided in code. Tell the user and recommend Hive's `specify` skill. This holds also for behavior that another artifact already agrees on and no specification holds: it is not built from there, because the specifications have to be completed first.
- **A technical decision that is missing, or one that does not hold.** The question goes into `Open Questions` in `design.md` the same way; if the change has no `design.md`, one is created that holds this question. Tell the user and recommend Hive's `design` skill.
- **Work the plan does not contain.** A necessary step that needs no new decision is added to `tasks.md` as a task with its `Verify:` line, and noted under `Findings` as a departure from the plan. If it raises a question of order or prerequisites, that question goes into `Open Questions` in `tasks.md`.
- **A task that cannot be completed as written,** or whose check cannot show what it should, stays unticked. What is in the way becomes a finding or an open question, as above.
- **Earlier work is invalidated.** When a correction or a later task makes the evidence of a ticked task doubtful, untick it as [artifacts.md](../../docs/artifacts.md) describes and verify it again.
- **An existing defect that has nothing to do with this change.** It is not corrected as part of the change, and the scope of the change does not grow to take it in. Tell the user and recommend Hive's `fix` skill. If it stands in the way of a task, that task stays unticked and says why.
- **A correction by the user, or a problem with the project's knowledge,** is recorded under `Findings` when it occurs. Do not rewrite guides on the side.

From the moment an artifact is reopened, its question blocks as "What an open question blocks" in [artifacts.md](../../docs/artifacts.md) defines, in this session and in every later one. Implementation is not complete while such a question is open.

## Finishing

Implementation is complete when every box in `tasks.md` is ticked, the verification tasks included, each backed by evidence that was actually obtained and still holds, and no question that blocks implementation is open. For a change without `tasks.md`, it is complete when the change is built, the evidence for its behavior is under `Verification` in `idea.md`, and no `Reopened:` line stands there.

Before saying so:

1. Make sure nothing temporary is left in the code: instrumentation, experiments, disabled checks.
2. Make sure every departure and finding is under `Findings`. They were recorded as they came up; this is a check.
3. End the session log as [session-log.md](../../docs/session-log.md) describes.
4. Report as "Reporting" in [verification.md](../../docs/verification.md) and "Completing an activity" in [communication.md](../../docs/communication.md) describe: what was built, what was verified and how, what was not verified, and which evidence comes from this session and which was recorded earlier.
5. Recommend what comes next: Hive's `close` skill when the change is built and verified, saying when a prerequisite still has to be consolidated first; an independent review of the implementation with Hive's `review` skill is always an option, never a requirement. The user decides; do not start another skill.

If the session stops earlier, the ticked boxes say what is done, and the last log entry says where to resume. Commit the work as the project's instructions and the user ask; Hive prescribes nothing about it.

## Not part of this activity

- Deciding behavior or changing the specifications. That is Hive's `specify` skill.
- Making significant technical decisions. That is Hive's `design` skill.
- Changing the living specifications in `specs/`, or deleting the change. That is Hive's `close` skill.
- Reviewing its own result independently. That is Hive's `review` skill.
- Improving the project's guides and conventions. That is Hive's `improve` skill.
