---
name: design
description: Technical design for a change - establishes the technical decisions needed to build the agreed behavior, with their rationale, as design.md. Use when a change's behavior is settled and how it is built has to be decided, or to continue or reopen a change's technical design.
---

# Hive: design

Technical design for one change: the technical decisions that have to be made before it can be built, each with its reason. The result is `design.md`, or the conclusion that the change needs none.

The behavior is given. This activity decides how it is built; it does not change what is built, and it does not break the work into tasks.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): the files of a change and their sections, open questions and what they block, relationships between changes, findings, the final review.
- [knowledge-discovery.md](../../docs/knowledge-discovery.md): how the project's knowledge is found and used, and what happens to knowledge that holds beyond the change.
- [questioning.md](../../docs/questioning.md): how questions are worked through with the user, and what counts as established, still to be decided or assumed.
- [session-log.md](../../docs/session-log.md): the log of this activity, `hive-design.log.md` in the change folder.
- [personas.md](../../docs/personas.md), with the definitions of the lead and the default participants below.

Read when it becomes relevant:

- [specification-format.md](../../docs/specification-format.md), when the change has delta specifications: a delta states only what changes, and has to be read together with the living specification it targets.

Having read a document is not the same as applying it. The steps below say where each procedure is carried out. Where a step names a document, its rules apply at that step; it does not have to be read again.

## Who takes part

- **Lead: Anders (Architect)**, [definition](../../docs/personas/anders.md).
- **Default participants:**
  - Diego (Developer), [definition](../../docs/personas/diego.md): whether it can be built simply, within the project's conventions.
  - Tilda (Tester), [definition](../../docs/personas/tilda.md): how it will be verified, and how it fails.
- When a technical finding raises the question of what the software should do, bring in Priya (Product Owner, [definition](../../docs/personas/priya.md)) to put the question precisely, and read the definition then. The question still goes back to product definition.

## Starting

1. **Find the change.** The user names it, or look in `changes/` for the ones whose behavior is settled; when more than one fits, ask.
2. **Check what is blocked,** as "What an open question blocks" in [artifacts.md](../../docs/artifacts.md) defines. Technical design needs settled behavior: while `Open Questions` in `idea.md` is absent or lists questions, design work that depends on them is not done. Make this check at every start, also when a design that was begun earlier is continued. Say which questions are open and recommend Hive's `specify` skill. Do not work around them.
3. **Continue what exists.** Open as "Opening an activity" in [communication.md](../../docs/communication.md) describes. If there is a `design.md` or a `hive-design.log.md`, read them and resume as [session-log.md](../../docs/session-log.md) describes. A design whose `Open Questions` a later activity reopened is continued the same way: resolve what is open, then perform the final review again.

A change that depends on another change can be designed before its prerequisite is built. Read the prerequisite's deltas and its `design.md`, and build on its decisions.

## Designing

Develop `design.md` following "Developing an artifact" in [artifacts.md](../../docs/artifacts.md). Decisions, open questions and findings are written into it when they arise, not collected for the end. Working context that belongs in no artifact, such as approaches that were tried and dropped, goes into the session log as the conversation goes.

1. **Discover what the project knows.** Before proposing anything, carry out the procedure of [knowledge-discovery.md](../../docs/knowledge-discovery.md) for what the change touches: the project's agent instructions; the guides, conventions, architecture documentation and recorded decisions that bear on it; the code and tests it will change or rely on; the living specifications it affects; the designs of the changes it depends on. Repeat it when the discussion reaches a part of the system not yet looked at.
2. **Understand what has to be built.** Read `idea.md` and every delta, each together with the living specification it changes. `python3 <path to hive.py> project <name>`, with Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project, prints each targeted specification as it stands with the change carried out; where it cannot be run, read the two side by side. For a change without a delta, read the living specifications `idea.md` names, where there are any.
3. **Identify the decisions.** Go through the behavior and ask what has to be decided before it can be built. Consider what applies, and only that: boundaries and responsibilities, the direction of dependencies, data structures and persistence, contracts and interfaces, naming, error handling, consistency and concurrency, security, performance, migration of existing data, and how the result can be verified. Sort what comes up:

   | It is | Then |
   | --- | --- |
   | Governed by a project guide, convention or earlier decision | Follow it and refer to it. It is not decided again |
   | Given by an established constraint, in the specifications, in `idea.md` or in the project's knowledge, as "Established constraints" in [questioning.md](../../docs/questioning.md) defines | Design within it. Only how it is met is decided here |
   | A significant decision that still has to be made, as "Significant technical decisions" in [artifacts.md](../../docs/artifacts.md) defines | It belongs in `design.md` |
   | An ordinary implementation detail | Leave it to planning and implementation |

4. **Decide whether the change needs a design.** When step 3 leaves no significant decision, say so and write no `design.md`. An artifact is never produced only to complete a sequence.
5. **Work the decisions through** with the user as [questioning.md](../../docs/questioning.md) describes. For a significant decision, lay out the alternatives that are really available, what each costs and gains, and what you recommend and why. Where a requirement on the design is unsettled that decides between them, such as the expected load, settle that first. After each answer, examine what it changes in the decisions already made. Put a decision so that it can be understood without the earlier discussion, as "Putting a decision to the user" in [communication.md](../../docs/communication.md) describes. Go as deep as the user wants: architecture, boundaries, naming and data structures may be discussed in detail, and a user may equally delegate ordinary technical decisions. Use Diego's and Tilda's angles on each decision before it is settled; where they judge it differently, "When judgments differ" in [personas.md](../../docs/personas.md) applies.
6. **Write each decision** under its own `###` heading in `design.md`, as [artifacts.md](../../docs/artifacts.md) describes: what is decided and why. Refer to the guide a decision follows instead of repeating it.

### What comes up on the way

- **A gap in the behavior.** When the design shows that the specifications do not say what the software should do, or contradict each other, the question is added to `Open Questions` in `idea.md` as "Reopening" in [artifacts.md](../../docs/artifacts.md) describes. It is not decided here, in either direction. That includes behavior that a technical decision would settle along the way, such as a further case in which something is refused, or who may learn of something: what the user agrees to here still has to come into the specifications, as "Agreed behavior is in the specifications" there defines. Tell the user and recommend Hive's `specify` skill. From then on the question blocks as "What an open question blocks" in [artifacts.md](../../docs/artifacts.md) defines, and the design is not complete while it is open.
  - A wording of the specifications that can be read in more than one way is such a gap when the readings differ in what the software does, for example which day counts. So is an operation the design adds and no specification names, as soon as the design says who may use it, what it shows or when it is refused.
  - Putting the question to the user here and writing the answer into `design.md` does not close the gap, and a delegation of technical decisions does not cover it. Neither does a rule that follows from what is established only in part: that owners may do something does not establish that nobody else may.
  - The design may discuss the question and recommend an answer. Where the answer is decided and recorded is product definition.
- **A decision that reaches beyond this change.** Most decisions concern only this change and need nothing further. `design.md` is deleted with the change, though, so a decision that later work will have to know, such as a new convention or an architectural decision, is lasting knowledge: say so with the decision, and where in the project's knowledge it would belong. "Lasting knowledge" in [knowledge-discovery.md](../../docs/knowledge-discovery.md) says how it gets there. It is not a finding. Write it into the project's knowledge only when the user approves that; otherwise it is taken up when the change is closed.
- **A problem with the project's knowledge.** A guide that is missing, outdated or contradictory is recorded under `Findings` when it is found, as [knowledge-discovery.md](../../docs/knowledge-discovery.md) describes.
- **An experiment.** Reading code and trying something out to answer a design question is part of this activity. What was tried is removed again; building the change is not.
- **A decision that changes what later work rests on.** When the change already has a `tasks.md`, implemented work or recorded evidence, and a decision made here changes what they rest on, follow "When an artifact changes after work was built on it" in [artifacts.md](../../docs/artifacts.md). Do not replan here.

## Final review

Perform the final review of [artifacts.md](../../docs/artifacts.md) on `design.md`. For technical design it establishes in addition that:

- every requirement and scenario of the change can be built with the decisions made and the project's existing conventions, without a further significant decision; go through them one by one;
- each decision agrees with the project's guides, architecture and earlier decisions, or departs from them openly and says why;
- the design agrees with the designs of the changes this one depends on;
- it is clear how the behavior will be verified and how each decision fails, from Tilda's angle, and that it can be built simply, from Diego's;
- `design.md` states no behavior that the specifications do not hold; go through its decisions one by one for refusals, conditions, permissions, outcomes and what a term of the specifications is taken to mean, and compare each with the specifications. It contains no task list.

Only when the review finds nothing open is `None` written under `Open Questions`.

## Finishing

The activity is complete when the final review has passed and `Open Questions` in `design.md` says `None`, or when it has concluded that the change needs no `design.md`. Then:

1. Make sure every finding established during the activity is under `Findings`: in `design.md`, or in `idea.md` when no `design.md` was written. They were recorded as they came up; this is a check.
2. End the session log as [session-log.md](../../docs/session-log.md) describes.
3. Tell the user the outcome as "Completing an activity" in [communication.md](../../docs/communication.md) describes: the decisions that matter with their reasons, and those made on the user's behalf. Recommend what comes next, from the work that actually remains:

   | Where the change stands | Recommend |
   | --- | --- |
   | An open behavioral question in `idea.md` | Hive's `specify` skill |
   | The work is more than a trivial step, and there is no plan, or `tasks.md` has open questions | Hive's `plan` skill |
   | A valid plan exists and has unticked tasks | Hive's `implement` skill |
   | What is left is a trivial step that needs no plan | Hive's `implement` skill |
   | Nothing is left to build or verify: every task is ticked with evidence that still holds | Hive's `close` skill |

   A plan, ticked tasks and evidence that are still valid are not redone: an existing valid plan is no reason to recommend planning again. Say when a prerequisite change still blocks implementation or consolidation. An independent review of the design with Hive's `review` skill is always an option, never a requirement. The user decides; do not start another skill.

If the session stops earlier, `Open Questions` in `design.md` says what is still undecided and the last log entry says where to resume.

## Not part of this activity

- Deciding or changing behavior. That is Hive's `specify` skill.
- Breaking the work into tasks. That is Hive's `plan` skill.
- Building the change. That is Hive's `implement` skill.
- Improving the project's guides, conventions or architecture documentation. That is Hive's `improve` skill. Writing down lasting knowledge this change established is something else; see above.
