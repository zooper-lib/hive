# Artifacts

The files Hive works with: where they live, what each one holds, what counts as established, decided or assumed, how open questions are handled, how changes relate to each other, and how an artifact is developed.

Not covered here: how specifications are written ([specification-format.md](specification-format.md)) and the temporary log of an activity ([session-log.md](session-log.md)).

## Where things live

Three directories at the root of the project, one per stage of certainty.

| Directory | Holds | Lifetime |
| --- | --- | --- |
| `ideas/` | Ideas being explored: the idea itself and its discovery material | Until taken up or discarded |
| `changes/` | Ideas that were taken up and are being specified, designed and built | Temporary; deleted after consolidation |
| `specs/` | Living specifications: behavior that is true now | Permanent |

```text
ideas/
  club-archiving/
    idea.md
specs/
  clubs/lifecycle.md
changes/
  add-club-archiving/
    idea.md
    specs/clubs/lifecycle.md
    design.md
    tasks.md
```

- An idea becomes a change by moving its folder from `ideas/<name>/` to `changes/<name>/`. Nothing is copied.
- When only part of an idea is taken up, the change takes the part it realizes and the idea in `ideas/` shrinks to what is not yet planned. Content moves; it is never copied and never silently dropped.
- A change can start without an idea, for example a bug fix.
- A finished change is deleted after its deltas have been consolidated into `specs/`. Git is the history; there is no archive.
- `ideas/` holds no priorities, statuses or scheduling.
- Hive's own files, its skills, shared documents and persona definitions, are not part of the project. No activity modifies them, wherever they are installed and whatever the coding agent would permit, also not when the user asks for it: the next update replaces an installed copy, and nobody else on the project gets the change. Say so, and offer a report for Hive's source repository instead, the only place where Hive is changed.

## Progress is read from the artifacts

The state of an idea or change is never stored. It is read from what exists:

- the directory the folder sits in;
- the contents of its files;
- the `Open Questions` sections;
- the task checkboxes, with their `Evidence:` and `Reopened:` lines;
- the `Verification` section of `idea.md`;
- the `Depends on` sections.

The `status` command of Hive's script reports these facts for one change or for all of them, and whether each delta fits; "Tooling" in [specification-format.md](specification-format.md) says how it is run. It reads what the files say and judges nothing: whether a change is ready for an activity is decided by the rules of this document.

Rules:

- No status field, no status in frontmatter, no status file. Such a field can contradict the contents.
- The existence of a file does not prove that its activity is complete.
- A missing `design.md` or `tasks.md` can mean "not yet" or "not needed".
- Hive recommends the next activity; the user decides.

## The files of a change

| File | Owner | Holds | When |
| --- | --- | --- | --- |
| `idea.md` | Product | What and why, scope, exclusions, dependencies, open behavioral questions | Always |
| `specs/…` | Product | Delta specifications; their place and format are defined in [specification-format.md](specification-format.md) | When behavior changes |
| `design.md` | Technical | How this change is built: the technical decisions with their rationale | When the change warrants it |
| `tasks.md` | Technical | The implementation tasks, each with how it is verified, and the findings for the closing review | When implementation is more than a trivial step |

- Discovery material that came with the idea stays in the folder beside these files.
- There are no review, approval or findings files. A review finding is corrected in the artifact it concerns, becomes an open question there, or becomes a task.
- `idea.md` and the delta specifications are one product definition with one point of completion.

The sections below are the minimum structure of each file. Every skill finds them by these exact headings. Each skeleton shows all sections of its file; the table under it says when a section is required.

### `idea.md`

<!-- same: idea-template -->
```markdown
# <Name>

## What and why

## Scope

## Exclusions

## Depends on

## Findings

## Verification

## Open Questions
```
<!-- /same: idea-template -->

| Section | Holds | Required |
| --- | --- | --- |
| `What and why` | What is wanted and the reason for it | Always |
| `Scope` | What this change covers | Once product definition is complete |
| `Exclusions` | What is deliberately not part of it; says so when nothing is excluded | Once product definition is complete |
| `Depends on` | Other changes this one needs (see [Relationships between changes](#relationships-between-changes)) | Only when there is a dependency |
| `Findings` | Findings from exploration and product definition, and from a later activity that has no artifact of its own in this change (see [Findings](#findings)) | Optional |
| `Verification` | Verification evidence of a change that has no `tasks.md` (see [Verification evidence](#verification-evidence)) | Only when the change has no `tasks.md` and there is evidence to record |
| `Open Questions` | Unresolved questions about scope and behavior (see [Open questions](#open-questions)) | Always |

- An idea in `ideas/` needs only `What and why` and `Open Questions`. The other sections are established during product definition.
- `None` under `Open Questions` in `idea.md` is written by product definition. Exploration never writes it: an idea with no question known so far has the heading and nothing under it.
- A change that restores or preserves behavior already defined in a living specification names that specification instead of adding a delta.

### Agreed behavior is in the specifications

What the software does is stated in the specifications. The other artifacts have responsibilities of their own: `idea.md` says what a change is for and where its boundaries are, `design.md` holds the technical decisions, `tasks.md` the implementation and verification work, a session log temporary working context. None of them is a second source of behavior.

Business behavior that a change agrees on has to be represented in the specifications, in whichever activity it came up and wherever it was written down: a requirement, a constraint, a permission, a validation rule, a failure condition that matters. The specifications meant here are those that apply to the change: the living specifications as they will stand with the deltas of the change carried out, and with the deltas of its declared prerequisites while those are not yet consolidated.

- Behavior that only another artifact states is lost when the change is closed, and whoever builds from the specifications does not build it. While the specifications do not hold behavior the change agrees on, or contradict it, the product definition is incomplete, whatever its `Open Questions` say.
- The comparison is one of meaning, not of wording. A rule is not repeated for its own sake, and it needs no scenario of its own where a requirement statement or another scenario already says it.
- Not everything in these artifacts is behavior. The motivation, the technical scope of a change that leaves behavior as it is, organizational constraints, context, technical decisions, constraints on the implementation and verification procedures need no specification. A change that restores or preserves established behavior still has no delta.
- What decides is what the statement says, not where it stands. When something is refused, under which condition, who may do it and who may learn of it is behavior, also when it was settled in the course of a technical decision. How the software brings that about is technical.
- An activity that finds such a gap or contradiction, at whatever point, records it as an open question in `idea.md`, as [Reopening](#reopening) describes. The question names the behavior and the capability or requirement concerned, and it blocks what depends on it like any other.
- The behavior may already be agreed. Then nothing is decided again: the question says that the specifications have to be completed, and Hive's `specify` skill corrects the deltas and performs the final review again.
- No later activity makes up for the gap. Implementation does not build behavior that the specifications do not hold, and consolidation does not carry out a delta that leaves agreed behavior behind. Each activity looks for itself: an independent review is optional, and nothing here relies on one. Such a gap is not a finding for knowledge consolidation, and it is not set aside by deciding not to look into the findings of a change.

### `design.md`

```markdown
# <Name>: design

## Decisions

### <Decision>

## Findings

## Open Questions
```

| Section | Holds | Required |
| --- | --- | --- |
| `Decisions` | One `###` heading per technical decision: what is decided and why | Always |
| `Findings` | Findings from technical design (see [Findings](#findings)) | Optional |
| `Open Questions` | Unresolved technical questions | Always |

- A rejected alternative stays in `design.md` only when it has lasting value for understanding the decision and its rationale.
- Approaches that were tried and dropped, and the course of the discussion, belong in the session log. `design.md` is not a record of how the decisions were reached.

### Significant technical decisions

Three questions about a technical decision are kept apart. None of them answers another.

**Is it significant?** It is when its consequences are material: choosing differently, or choosing without noticing it, would make a real difference to the software or to the work that follows. Such consequences lie, for example, in

- the structure of the software, or one of its important boundaries;
- viable approaches that differ in what they cost, risk or make possible;
- the data the software keeps: what is recorded and in which form, its integrity, its security;
- compatibility, or a contract with something outside;
- what it would take to reverse the decision later, or to migrate what was built on it;
- constraints on later development that last;
- what other parts of the system have to do to fit in with it.

These are considerations, not a checklist. The weight of the consequences decides, not that one of them can be named. That other developers will have to know or understand a choice does not make it significant.

**Does it still have to be made?** Not where a guide, a convention, an earlier decision or an established constraint settles it, or where it follows necessarily from what is established. Such a decision is as significant as before: it is followed, and its significance is no reason to open it again. Code that does something similar elsewhere suggests an approach; by itself it does not show that the decision was made for this case.

**Who may make it?** That is defined in [questioning.md](questioning.md), and neither the significance of a decision nor the artifact it belongs in changes it.

A change needs technical design when a significant technical decision still has to be made, not because technical choices exist. The decision is worked out in technical design and recorded in `design.md`, also when it is made under a delegation. How the work is divided and ordered is planning. An ordinary implementation detail, whose alternatives come to much the same or which is easily changed, is settled where it comes up.

### `tasks.md`

```markdown
# <Name>: tasks

## Tasks

- [ ] 1. <What is to be done>
  - Verify: <how this task is shown to be done>

## Findings

## Open Questions
```

| Section | Holds | Required |
| --- | --- | --- |
| `Tasks` | The implementation and verification work as a checklist, in the order it is carried out | Always |
| `Findings` | Findings from planning and implementation, including departures from the specifications, the design or the tasks (see [Findings](#findings)) | Always; empty while there are none |
| `Open Questions` | Unresolved planning questions, such as task order or prerequisites | Always |

- **A task** is a checkbox line that says what is to be done, followed by a `Verify:` line that says how it is shown to be done. A task is understandable without the conversation that produced it and points to the specification, design or guide it carries out instead of repeating it.
- **Ticking a task.** The box is ticked only when the task is done and its verification was carried out and succeeded. An `Evidence:` line is added under the task (see [Verification evidence](#verification-evidence)).

  ```markdown
  - [x] 2. Refuse deletion of an active club
    - Verify: integration test "deleting an active club is refused"
    - Evidence: integration tests run on 2026-12-09, 14 passed, 0 failed
  - [x] 3. Hide archived clubs from search
    - Verify: search for an archived club in the running application
    - Evidence: archived the club "Chess" in the test environment on 2026-12-09 and searched for it; no result
  ```

- **A task that cannot be completed as written** stays unticked. What is in the way becomes a finding or an open question.
- **A ticked task that no longer holds.** When the work of a ticked task has to be redone, or its evidence is invalidated, by a later decision, a later change or a review finding, the box is unticked. The `Evidence:` line is replaced by a `Reopened:` line that says when and by what the task was invalidated. Once the task is done and verified again, the `Reopened:` line gives way to the new `Evidence:` line.

  ```markdown
  - [ ] 2. Refuse deletion of an active club
    - Verify: integration test "deleting an active club is refused"
    - Reopened: 2026-12-11, deletion is now also refused while a club has unpaid invoices (requirement `Club deletion`)
  ```

### Findings

A finding is something the closing review of the change should look at: a departure from the specifications, the design or the tasks, a correction by the user, a problem with the project's knowledge, a lesson from the work.

- A finding is one bullet: what was done or found, why, and what it affects.
- It is recorded in the artifact of the activity in which it was made: `idea.md` for exploration and product definition, `design.md` for technical design, `tasks.md` for planning and implementation. When the activity has no artifact of its own in the change, because the change needs no `design.md` or is built without a `tasks.md`, its findings go into `idea.md`. No file is created merely to hold a finding.
- It is recorded once. A finding is never repeated in another artifact.
- An unresolved decision about behavior, design or planning is an open question, not a finding. A departure that changes agreed behavior or a technical decision is raised as an open question in the responsible artifact when it is discovered.
- Whoever needs the findings of a change, to close it or to learn from it, reads the `Findings` sections of all its artifacts.
- A finding stays for as long as something still needs what it says. It is removed when its information has been written into the artifact that is authoritative for it, for example an open question, a reopened task or the project's own knowledge, or when it has been fully dealt with and no later activity needs it.
- That knowledge consolidation has looked at a finding does not by itself remove it. A recorded departure from the specifications, the design or the tasks stays until the change is closed, whatever was decided about improving the project's knowledge. So does anything that is still needed to identify outstanding work, to recognize evidence that does not hold, or to resolve a contradiction, until it is recorded where it belongs.
- A finding of which only part is still needed is rewritten to say that part. It gets no status and no marker, and no list of handled findings is kept.
- A defect that comes to light by chance and has nothing to do with the activity at hand is not a finding of the change. It is not corrected, the scope does not grow to take it in, and nothing is written down for it: no finding, no open question, no task, no file. The report to the user when the activity completes says what is wrong, where, how it shows, and which activity fits, usually Hive's `fix` skill. The user decides whether it is taken up. A defect that affects the change after all, what it assumes, its evidence or its correctness, is not of this kind: the rules for findings, open questions, evidence and reopening apply to it.

### Verification evidence

Evidence says what was verified, how, what was observed, and when. The method can be a test run, a command, a manual check, an inspection, a reproduction of the behavior, or whatever else suits what is verified. What counts as evidence is defined in [verification.md](verification.md).

| Situation | Where the evidence is recorded |
| --- | --- |
| A task in `tasks.md` | The `Evidence:` line under the task |
| A change that has no `tasks.md`, for example a trivial change or specifications written for existing software | The `Verification` section of `idea.md` |
| An activity that works on no change, for example a standalone defect correction or a migration | The report given to the user when the activity completes. Evidence that belongs to a pending change goes into that change's artifacts |

- Verification that an interrupted activity has already carried out may be kept in its session log until it reaches its place.
- The `Verification` section is created only when there is something to record in it.
- An entry under `Verification` that no longer holds is replaced by a `Reopened:` line, as for a ticked task under [`tasks.md`](#tasksmd). The line also says what has to be corrected or verified again.
- A `Reopened:` line is also how outstanding work is recorded on a change that has no `tasks.md`, for example a trivial correction that a review found necessary. It is added under `Verification`, and the section is created for it if the change has none yet. It states the outstanding work and claims no earlier evidence. No `tasks.md` and no open question is created for it.

  ```markdown
  ## Verification

  - Reopened: 2026-12-11, review: the refusal message still names the old limit of 10 members; correct it and check the message again
  ```
- No `tasks.md` or other file is created only to hold evidence. Obsolete evidence is not kept, and there is no history or registry of verifications.
- When a change later grows and gets a `tasks.md`, the evidence and findings from implementation that are still relevant move there from `idea.md`. Nothing is recorded twice, and evidence that is still valid is not lost.

### When a change is built and verified

Whether a change is built and verified is read from its artifacts, like everything else about its progress. It is stored nowhere. A change is built and verified when all of this holds:

- its product definition is complete: `Open Questions` in `idea.md` says `None`, and the specifications hold the behavior the change agrees on (see [Agreed behavior is in the specifications](#agreed-behavior-is-in-the-specifications));
- nothing is open in its `design.md` and `tasks.md`, where it has them: their `Open Questions` say `None`;
- where it has no `design.md` or no `tasks.md`, it needs none: no significant technical decision is left unmade, and its implementation needs no plan;
- its implementation is done and the evidence for it still holds:
  - with a `tasks.md`, every task is ticked;
  - without one, the evidence is under `Verification` in `idea.md`, and no `Reopened:` line stands there;
- a change that needs no implementation, for example one that only writes down existing behavior, meets the last point through the evidence under `Verification` alone.

Whether recorded evidence still holds is judged as [verification.md](verification.md) describes. A change is not built merely because every box is ticked, and consolidation is not what makes it built: a prerequisite can be built long before it is consolidated.

### Further sections

- A file may hold further sections when they add value, for example research findings in `idea.md`.
- A further section never replaces one of the sections above, never repeats information that has its place elsewhere, and never introduces a convention that other skills cannot interpret.

## Where established knowledge is recorded

What counts as an established constraint or an accepted hypothesis is defined in [questioning.md](questioning.md) under "Established, still to be decided, assumed". What lasting knowledge is and how it reaches the project is defined in [knowledge-discovery.md](knowledge-discovery.md) under "Lasting knowledge". An activity that meets one of them reads that document; this section only says where each is recorded.

A constraint is recorded by what it says and how far it reaches, not by the activity in which it came up:

| The constraint | Belongs in |
| --- | --- |
| Is a requirement on the software: its behavior, or a binding property such as privacy or where data is kept, whether or not a user could observe it | The specifications that apply |
| Bears on this change only | `idea.md`, in the section it concerns, usually `Scope` |
| Holds beyond this change: a project-wide technical constraint or other lasting knowledge | The project's own authoritative resource for it: its agent instructions, a guide, a convention, an architecture record |

- What an authoritative resource of the project already says is referred to, not repeated.
- An accepted hypothesis is recorded with the decision that rests on it, and the record says that it is not validated: a product hypothesis in the section of `idea.md` it concerns, a technical one with the decision and its reason in `design.md`, one about planning with the tasks it affects in `tasks.md`. Where validating it matters, the same place says how that is meant to happen. It gets no section, no list and no finding of its own.
- Lasting knowledge stands where it belongs in the change until it is written into the project's resource: in `idea.md`, or with its decision in `design.md`, with the remark that it holds beyond the change.
- No artifact gets a section of its own for constraints or assumptions.

## Open questions

### Where a question belongs

A question is recorded in the artifact that is responsible for it, under `## Open Questions`.

| The question is about | It belongs in |
| --- | --- |
| Scope, or how the software behaves | `idea.md` |
| How the change is built | `design.md` |
| Task order, dependencies between tasks, or prerequisites for carrying them out | `tasks.md` |

- A behavioral question found while writing or reviewing a delta specification goes into `idea.md`, not into the specification. It names the capability, requirement or scenario it concerns.
- `idea.md` and the specifications hold no unresolved implementation decisions. An established technical constraint is not one; see [Where established knowledge is recorded](#where-established-knowledge-is-recorded).
- A technical artifact never makes up for an unresolved behavioral question. The question goes back to `idea.md`.
- An ordinary implementation detail that changes neither agreed behavior nor a technical decision is not an open question. It is settled where it comes up.

### Recording and resolving

- A question is one bullet, written so that it can be understood without the conversation it came from.
- An assumption that materially affects the outcome, and that is neither confirmed nor accepted as a hypothesis ([questioning.md](questioning.md)), is recorded as an open question at once.
- A question is resolved by authoritative project knowledge, as a necessary consequence of established behavior, by an explicit decision of the user, or by a decision the user has delegated. Nothing else resolves it. One that another answer has made pointless is removed.
- When a question is resolved, its answer is written into the section where it belongs, for behavior into the delta specifications, and the question is removed from the list.

### What the section says

| `Open Questions`… | Means |
| --- | --- |
| is absent | The artifact is incomplete |
| lists questions | The artifact is incomplete, and the list says what is missing |
| says `None` | The [final review](#the-final-review) was performed, and it concluded that no question within the responsibility of this activity is known to be open |

`None` is a recorded conclusion. An artifact without it is incomplete, but an artifact with it is not thereby shown to be complete. Three things are kept apart: what the section records, what the conclusion rests on, and whether the work is in fact correct and complete. `None` alone does not show that

- the final review was carried out correctly or found every question;
- the specifications hold all the behavior that was agreed;
- the other conditions for completing the activity are met;
- a later activity can begin.

An activity that builds on an artifact therefore checks what its own work needs. `None` replaces none of these checks.

### What an open question blocks

| Open question in | Blocks |
| --- | --- |
| `idea.md` | Technical design, implementation planning, implementation, consolidation |
| `design.md` | Implementation planning, implementation, consolidation |
| `tasks.md` | Implementation, consolidation |

- Exploration and product definition are not blocked by questions in `idea.md`; they are the activities that resolve them. An idea may leave exploration with questions still open.
- A blocked activity does not work around the question. It waits, or the question is resolved first.
- The block holds for as long as the question is open: when the activity is started, when it is continued in a later session, and from the moment a question is raised while it is under way. That an activity was already started lifts nothing.
- What is blocked is the work that depends on the answer. Work of the blocked activity that demonstrably does not depend on it may still be done, for example a task for a requirement the question does not touch. Where that cannot be established reliably, the work waits. In an artifact that was never completed, nothing counts as settled.
- A blocked activity is not complete while the question is open.
- These rules say which work may go on. They do not loosen what the activity responsible for the question needs in order to be complete: it is not complete while a decision within its responsibility is unresolved, as its skill defines completion. Exploration alone may finish with questions open, because they belong to product definition.

### Reopening

- An activity that discovers an unresolved question belonging to an earlier artifact adds it to that artifact, replacing `None`.
- This reopens the earlier activity. Everything that depends on the artifact is blocked again until the question is resolved.
- The discovering activity does not decide the question on the earlier artifact's behalf.
- Evidence that contradicts an accepted hypothesis reopens the decision that rests on it: an open question in the artifact that holds the decision. What was built on it is treated as [When an artifact changes after work was built on it](#when-an-artifact-changes-after-work-was-built-on-it) describes, and evidence obtained under the hypothesis is judged as [verification.md](verification.md) describes.

### When an artifact changes after work was built on it

A decision can change an artifact that later work already rests on: behavior changes after the design was settled, a technical decision changes after tasks were ticked. The activity that makes the change follows its consequences through the change before it completes.

1. Identify what rests on the changed content: decisions in `design.md`, tasks in `tasks.md`, work already implemented, recorded verification evidence, and the changes that depend on this one.
2. Deal with each according to what the change requires of it:

| What the change requires | What is done |
| --- | --- |
| Something has to be decided, or decided again, in an artifact another activity is responsible for; or that artifact no longer covers what it has to cover, for example a plan without a task for new behavior | An open question in that artifact says what is missing, replacing `None`. It blocks what depends on the artifact, as any open question does |
| Completed work has to be redone, or its verification repeated | The task is unticked, as described under [`tasks.md`](#tasksmd). An entry under `Verification` in `idea.md` is reopened, as described under [Verification evidence](#verification-evidence) |
| Nothing | Nothing. Decisions, tasks and evidence the change does not affect stay exactly as they are |

- No open question is recorded where nothing has to be decided and the consequence is only rework or renewed verification.
- The activity does not do the work of the activities it affects. It does not redesign, replan or reimplement on their behalf.
- The user is told what is affected and what stays valid.

The same holds across changes. Work done outside a pending change can alter what that change assumes, has implemented or has verified: a standalone defect correction, the consolidation or discarding of another change. The activity that does this work looks at the pending changes it touches and applies the table above to each of them.

- A pending change can be affected without a delta for the same capability: it may assume the altered behavior, rest a technical decision on it, or hold work or evidence that was obtained against it. A delta that still validates does not show that what it assumes still holds.
- The look is proportional. It reads the places where a pending change names what was altered, not every pending change in full:
  1. **Say what was altered,** in the words the project uses for it: the requirements whose behavior changed, the states, rules and terms involved, and the code that changed where code did.
  2. **Find where the pending changes name it.** The `related` command of Hive's script lists those places in every other pending change, together with declared dependencies and deltas for the same capability: `related <change> --term <word>`, or only `--term` for work that belongs to no change. It searches for the names in the change's deltas by itself. A change for another capability rarely uses those names, so give it the words of the behavior as well, shortened to what their forms have in common: `delet` finds "delete", "deleted" and "deletion". "Tooling" in [specification-format.md](specification-format.md) says how it is run; where it cannot be run, search `changes/` for the same words.
  3. **Read those places,** and what is needed around them to understand them, and decide for each change whether it is affected.
  4. **A change that names none of it is not examined.** The user is told which changes were looked at, and which were not because nothing in them names what was altered.
- Only what is demonstrably affected is reopened; a possible effect that cannot be confirmed is reported to the user and reopens nothing.

## Relationships between changes

Several changes can be pending at the same time. Only dependency is written down; the other relationships are worked out when an activity needs them.

| Relationship | How it is known | Written down as |
| --- | --- | --- |
| Overlap | Two changes have a delta for the same capability file | Nothing |
| Conflict | Reading the overlapping deltas shows incompatible behavior | An open question in the `idea.md` of both changes, until it is resolved |
| Dependency | Declared | An entry under `## Depends on` in the dependent change's `idea.md` |
| Stale assumption | The living specification changed after the delta was written, and the delta still fits | Nothing; the Git history of the two files shows it |

### Dependencies

```markdown
## Depends on

- add-club-archiving: restoring needs the `Archived` state it introduces
```

Before a dependency is declared, it is clear what it rests on:

- **It follows from what is agreed.** What has been agreed for this change cannot hold without the other change's behavior, as in the example: without the `Archived` state there is nothing to restore. The activity records the dependency without asking for confirmation, and tells the user the reason and what it means for implementation and consolidation.
- **It would be a new decision.** The change could also be specified against the living specifications, and building on the other change makes a material difference to its behavior, its scope, or when it can be built and consolidated. This is decided by the user or within a valid delegation, as [questioning.md](questioning.md) describes. Until then it is an open question in `idea.md`, and neither `idea.md` nor a delta takes over behavior of the other change.
- **It is not clear which of the two it is.** Find out first: can what is agreed be specified, and does it hold, on the living specifications alone?

No dependency follows from the fact that both changes touch the same capability or requirement, that the other change is complete or already built, or that building on it is convenient. Declaring a dependency settles nothing else either: a conflict, an open question and an unfinished prerequisite stay what they are.

- Each entry names the other change by its folder name and gives one line of reason: the behavior this change builds on.
- A dependent change may be specified and designed before its prerequisite is built. Its delta may build on what the prerequisite's delta adds, changes or renames. Until the prerequisite is consolidated, such a delta is validated against the living specification as it will stand with the declared prerequisites carried out; [specification-format.md](specification-format.md) defines this.
- Only a declared dependency has this effect. Other pending changes are never treated as established behavior.
- Implementation of the dependent change waits until the prerequisite is [built and verified](#when-a-change-is-built-and-verified). Its consolidation waits until the prerequisite is consolidated.
- A cycle is found by following the `Depends on` sections from change to change. It has to be resolved, because no change in it could be built first.
- When a change is consolidated or discarded, the same activity updates the changes that depend on it:
  - Consolidated: the dependency is fulfilled and its entry is removed.
  - Discarded: the entry is never removed as if the dependency had been fulfilled. The gaps this leaves in behavior, design or planning are first recorded in the responsible artifacts of the dependent change; only then is the entry removed.

### Overlap, conflict and staleness

- An overlap is not a conflict. Whether two overlapping changes conflict is decided by reading their delta operations and the requirements they touch.
- A conflict is never resolved by letting one change silently overwrite the other.
- A delta is validated every time an activity builds on it, as "Tooling" in [specification-format.md](specification-format.md) describes: against the projected state while declared prerequisites are not yet consolidated, against the living specifications at consolidation. Nothing has to suggest first that the specification moved.
- Validation shows that a delta still fits. It does not show that what the delta assumes still holds: a living specification, or the delta of a prerequisite, can change around a requirement without touching it. Where the Git history shows such a change since the delta was written, read what changed before building on the delta. This needs committed work, and it covers only the capabilities the change has a delta for, not ones it merely relies on.

## Developing an artifact

An artifact grows during the discussion. It is not written at the end of the session.

1. Analyze the existing specifications, project knowledge, documentation and other artifacts that bear on it.
2. Write a first draft from what is available.
3. Identify missing information, unresolved decisions, contradictions and open questions.
4. Record these questions in the artifact.
5. Refine the artifact with the user and resolve the questions. After each answer, look for what it changes in the artifact and which questions it raises or removes, as "The discussion follows the answers" in [questioning.md](questioning.md) describes.
6. Keep the artifact current as decisions are made and further questions appear.
7. Perform the final review.

### The final review

The final review establishes that the artifact does what it is there for, is complete and is consistent. An artifact is not complete merely because its required sections are present and nothing in it contradicts anything else.

It checks that:

- the artifact fulfills its responsibility and covers the agreed scope:
  - a product definition covers the relevant business behavior, requirements, scenarios, constraints and edge cases;
  - a technical design addresses the significant technical decisions needed to realize the agreed behavior;
  - an implementation plan covers the necessary implementation and verification work;
- its required sections are present;
- every decision reached in the discussion is in the artifact, and none lives only in the conversation or the session log;
- what is established and bears on the artifact is respected and recorded where it belongs, as [Where established knowledge is recorded](#where-established-knowledge-is-recorded) describes;
- no assumption that matters remains that is neither confirmed, nor recorded as an open question, nor recorded as an accepted hypothesis;
- the artifact does not contradict itself, the other artifacts of the change, the living specifications, or the pending changes it overlaps with or depends on.

The skill that develops the artifact states what this means for its activity. The review is proportional to the scope and risks of the work; it does not demand theoretical completeness.

For product definition the review covers `idea.md` together with all its delta specifications.

Only when this review finds nothing open is `None` written under `Open Questions`. Finding no questions while drafting, or having answered all that were recorded, does not make an artifact complete. The review looks at the work itself, not at the list of questions. What it finds is corrected where the answer is already established. Where it needs a decision, it is recorded as an open question in the responsible artifact, the discussion goes on, and the review is performed again.
