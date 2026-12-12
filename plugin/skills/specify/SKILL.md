---
name: specify
description: Product definition for a change - establishes its scope and how the software is expected to behave, as idea.md and delta specifications. Use when taking up an idea, starting a change from a description, or continuing or reopening the product definition of a change.
---

# Hive: specify

Product definition for one change: what it is for, what it covers and leaves out, and exactly how the software behaves once it is done. The result is the change's `idea.md` and, where behavior changes, its delta specifications: one product definition with one point of completion.

This activity decides behavior, not how it is built. Technical design and the task list are separate activities, possibly in other sessions and by other people.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): the files of a change and their sections, open questions, relationships between changes, findings, the final review.
- [specification-format.md](../../docs/specification-format.md): how living and delta specifications are written and validated.
- [knowledge-discovery.md](../../docs/knowledge-discovery.md): how the project's knowledge is found and used, and what happens to knowledge that holds beyond the change.
- [questioning.md](../../docs/questioning.md): how questions are worked through with the user, and what counts as established, still to be decided or assumed.
- [session-log.md](../../docs/session-log.md): the log of this activity, `hive-specify.log.md` in the change folder.
- [personas.md](../../docs/personas.md), with the definitions of the lead and the default participants below.

Having read a document is not the same as applying it. The steps below say where each procedure is carried out. Where a step names a document, its rules apply at that step; it does not have to be read again.

## Who takes part

- **Lead: Priya (Product Owner)**, [definition](../../docs/personas/priya.md).
- **Default participants:**
  - Cora (Customer), [definition](../../docs/personas/cora.md): what the people using the software expect, and whether the behavior works for them in practice.
  - Tilda (Tester), [definition](../../docs/personas/tilda.md): missing scenarios, edge cases and contradictions.
- When technical feasibility or cost would change what is worth specifying, bring in Anders (Architect, [definition](../../docs/personas/anders.md)) or Diego (Developer, [definition](../../docs/personas/diego.md)) for that point, and read the definition then. They inform the behavioral decision; they make no technical decisions here.

## Starting

Find out which entry point applies before writing anything.

| The user | Then |
| --- | --- |
| Names an idea in `ideas/` | Take it up, see below |
| Describes a change that has no folder yet | Check `ideas/` and `changes/` for an idea or change that already covers it. If there is none, create `changes/<name>/idea.md` |
| Names a change in `changes/` | Continue it: read its files and resume from `hive-specify.log.md` as [session-log.md](../../docs/session-log.md) describes |

- Open the conversation as "Opening an activity" in [communication.md](../../docs/communication.md) describes.
- Exploration is not a prerequisite. A change can start directly, for example from a defect that turned out to need a behavioral decision.
- Whatever the folder already holds is reused: findings, decisions, research, a handed-over defect investigation, questions left by a bootstrap or a migration. What is already answered is not asked again.
- A change whose `Open Questions` a later activity reopened is continued the same way: resolve what is open, then perform the final review again.
- `<name>` is short, lowercase and hyphenated, and says what the change does, for example `add-club-archiving`.

**Look before deciding.** Before any consequential decision about scope, about splitting an idea or about dependencies, carry out the procedure of [knowledge-discovery.md](../../docs/knowledge-discovery.md) far enough to make that decision on facts: the project's agent instructions, the living specifications of the behavior concerned, and the pending changes in the same area. Discovery does not end there; it goes on in more detail throughout the activity.

### Taking up an idea

Which part of an idea is built now is a product decision, made here with the user.

- **The whole idea:** move its folder from `ideas/<name>/` to `changes/<name>/`, renamed if the change needs a more precise name.
- **Part of the idea:** the change takes that part, as [artifacts.md](../../docs/artifacts.md) describes. In addition:
  - state clearly what belongs to this change and what stays outside it;
  - leave the remaining idea in `ideas/` with the information, decisions and research that concern it;
  - leave questions that concern only the remaining idea in the idea, where they do not block this change.
- **The change needs something that stays outside its scope.** Put the options to the user:
  - bring the required behavior into this change's scope;
  - take the prerequisite up as a change of its own, and declare the dependency;
  - leave it as an open question in `idea.md` until scope or dependency is settled.

  `Depends on` names changes only, never an idea. Until the user decides, it is an open question. The scope is never widened silently.
- Never drop part of an idea silently.

**Unfinished exploration.** If the idea folder holds a `hive-explore.log.md`, its exploration is unfinished. Say so and ask whether to finish exploring with Hive's `explore` skill first or to proceed with product definition. If the user proceeds, or has already said so explicitly, carry out the handover from unfinished exploration in [session-log.md](../../docs/session-log.md) before moving anything. Do not touch that log in any other case.

## Defining the behavior

Develop `idea.md` and the deltas together, following "Developing an artifact" in [artifacts.md](../../docs/artifacts.md). Decisions, open questions and findings are written into `idea.md` when they arise, not collected for the end. Working context that belongs in no artifact goes into the session log as the conversation goes.

1. **Discover what the project knows.** The discovery made at the start was enough to settle what the change is. Before defining or deciding any behavior, continue the procedure of [knowledge-discovery.md](../../docs/knowledge-discovery.md) in the detail the definition needs: the references in the project's instructions that bear on this change, the living specifications, the pending changes that touch the same capabilities, and the code and tests where existing behavior has to be understood. Repeat it whenever the discussion reaches behavior not yet looked at. A problem with the project's knowledge is recorded under `Findings` when it is found.
2. **What and why, scope, exclusions.** Establish what the change is for and where its boundaries are. That includes the constraints that are already established, technical ones too: each is treated as "Established constraints" in [questioning.md](../../docs/questioning.md) describes and recorded where [artifacts.md](../../docs/artifacts.md) places it, and none is left for technical design to find out again.
3. **Existing behavior.** From what step 1 found, identify the living specifications the change touches and other existing behavior it may affect that the user has not mentioned. Raise those effects as questions.
4. **Pending changes.** Read the deltas and `Depends on` sections of the other changes in `changes/` that touch the same capabilities, and the places where a change for another capability names the behavior concerned: Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project as `python3 <path to hive.py> related --term <word>` with the words of that behavior, lists them. Settle overlaps, conflicts, dependencies and cycles as [artifacts.md](../../docs/artifacts.md) describes. A dependency that follows from what is agreed is recorded; one that would be a new decision is recorded only once that decision is made. "Dependencies" there says how to tell them apart. Without a dependency, a pending change is never treated as established behavior. A conflict is recorded in the `idea.md` of both changes and is the user's to resolve.
5. **Delta specifications.** Write a delta for every capability whose behavior changes, in the format of [specification-format.md](../../docs/specification-format.md). Cover what matters in this scope: the normal case, alternative outcomes, edge cases, failure conditions, who is allowed to do what, and the business constraints that apply.
   - Behavior only: no technical decisions, implementation choices or references to engineering guides. An established requirement is behavior also when it sounds technical, such as working offline or data that stays on the device. How it is met is not.
   - When the change alters what a capability is for, its Purpose is updated with `MODIFIED Purpose`. The new Purpose reflects the agreed behavior and adds none.
   - A change that only restores or preserves established behavior, such as a defect correction, a refactoring or another purely technical change, gets no delta. `idea.md` names the living specifications that define the behavior, where there are any. If a defect reveals behavior that is missing or ambiguous, settle it and write the delta.
   - Bootstrapping is for existing behavior that has to be established before it can reliably be changed. When this change modifies existing behavior that no living specification describes, recommend Hive's `bootstrap` skill to write it down first, as a separate change this one depends on. A genuinely new capability needs no bootstrap, and neither does a change that leaves the unspecified behavior as it is: a purely technical change is not held up because a living specification is missing.
6. **Questions.** Work through every uncertainty as [questioning.md](../../docs/questioning.md) describes: investigate before asking, settle the underlying decision before its solutions, ask one question at a time by default, and after each answer examine what it changes, in `idea.md` and in every delta already written. Put each decision so that it can be understood without the earlier discussion, as "Putting a decision to the user" in [communication.md](../../docs/communication.md) describes. Where the participants judge it differently, "When judgments differ" in [personas.md](../../docs/personas.md) applies. Every unresolved behavioral question, including one found while writing a delta, is in `Open Questions` in `idea.md` from the moment it comes up, and its answer is written into `idea.md` and the deltas when it is given.
7. **Validation.** Validate the deltas with Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project: `python3 <path to hive.py> validate <name>`. It checks each delta against the living specification it targets, with the deltas of declared prerequisites that are not yet consolidated carried out, and lists everything that does not fit. Where it cannot be run, "Tooling" in [specification-format.md](../../docs/specification-format.md) says what is done instead.
   - An unambiguous mistake of form, such as a misspelled keyword or a heading at the wrong level, is corrected directly.
   - A problem whose correction depends on which behavior is meant, such as a name that could refer to two requirements or operations that contradict each other, is a behavioral question. It is reported and resolved as in step 6, never silently.

## When a decision changes what later work rests on

A change can come back to product definition after it was designed, planned or partly built. When a decision made here changes behavior that `design.md`, `tasks.md`, implemented work or recorded evidence rests on, follow "When an artifact changes after work was built on it" in [artifacts.md](../../docs/artifacts.md): identify what is affected, record a question only where something has to be decided, untick only what has to be redone or verified again, and leave everything else as it is. Do not redesign or replan here.

## Final review

Perform the final review of [artifacts.md](../../docs/artifacts.md) over `idea.md` together with all its deltas. For product definition it establishes in addition that:

- `Scope` and `Exclusions` are stated;
- the expected business behavior within the scope is covered by the applicable living specifications and the deltas together: requirements, scenarios, alternative outcomes, constraints and edge cases, examined from Tilda's angle;
- the deltas cover every behavioral change the change makes and introduce no behavior outside the agreed scope; a change without a behavioral change has no delta, and `idea.md` names the living specifications that define the behavior it restores or preserves, where such specifications exist;
- the affected living specifications and the overlapping or prerequisite changes were considered: dependencies are declared, conflicts are resolved or recorded, there is no cycle;
- every delta validates;
- neither `idea.md` nor a delta holds an implementation decision. An established technical constraint is not one, and it is recorded where it belongs.

Only when the review finds nothing open is `None` written under `Open Questions`.

## Finishing

The activity is complete when the final review has passed and `Open Questions` says `None`. Then:

1. Make sure every finding established during the activity is under `Findings` in `idea.md`. They were recorded as they came up; this is a check, not the moment to write them.
2. End the session log as [session-log.md](../../docs/session-log.md) describes.
3. Tell the user the outcome as "Completing an activity" in [communication.md](../../docs/communication.md) describes: how the software will behave, what was decided on the user's behalf, what is excluded. Recommend what comes next, from the work that actually remains and the prerequisites that apply:

   | Where the change stands | Recommend |
   | --- | --- |
   | A technical decision still has to be made, or `design.md` has open questions | Hive's `design` skill |
   | The technical side is settled and the work is more than a trivial step, but there is no plan, or `tasks.md` has open questions | Hive's `plan` skill |
   | A valid plan exists and has unticked tasks | Hive's `implement` skill |
   | What is left is a trivial step that needs no plan | Hive's `implement` skill |
   | Nothing is left to build or verify: every task is ticked with evidence that still holds, or the change only writes down verified existing behavior | Hive's `close` skill |

   Design decisions, plans, ticked tasks and evidence that are still valid are not redone: an existing valid plan is no reason to recommend planning again. Say when a prerequisite change still blocks implementation or consolidation. An independent review of the product definition with Hive's `review` skill is always an option, never a requirement. The user decides; do not start another skill.

If the session stops earlier, `Open Questions` in `idea.md` says what is still undecided and the last log entry says where to resume.

## Not part of this activity

- Changing the living specifications in `specs/`. That happens only when Hive's `close` skill consolidates the change.
- Technical design, implementation planning, or writing `design.md` or `tasks.md` beyond what "When a decision changes what later work rests on" requires.
- Deciding a question that belongs to another artifact.
- Discarding a change. That is Hive's `close` skill.
