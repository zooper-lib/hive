# Artifacts

The files Hive works with: where they live, what each one holds, how open questions are handled, how changes relate to each other, and how an artifact is developed.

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

## Progress is read from the artifacts

The state of an idea or change is never stored. It is read from what exists:

- the directory the folder sits in;
- the contents of its files;
- the `Open Questions` sections;
- the task checkboxes;
- the `Depends on` sections.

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

| Section | Holds | Required |
| --- | --- | --- |
| `What and why` | What is wanted and the reason for it | Always |
| `Scope` | What this change covers | Once product definition is complete |
| `Exclusions` | What is deliberately not part of it; says so when nothing is excluded | Once product definition is complete |
| `Depends on` | Other changes this one needs (see [Relationships between changes](#relationships-between-changes)) | Only when there is a dependency |
| `Findings` | Findings from exploration and product definition, and from implementation when the change has no `tasks.md` (see [Findings](#findings)) | Optional |
| `Verification` | Verification evidence of a change that has no `tasks.md` (see [Verification evidence](#verification-evidence)) | Only when the change has no `tasks.md` and there is evidence to record |
| `Open Questions` | Unresolved questions about scope and behavior (see [Open questions](#open-questions)) | Always |

- An idea in `ideas/` needs only `What and why` and `Open Questions`. The other sections are established during product definition.
- A change that restores or preserves behavior already defined in a living specification names that specification instead of adding a delta.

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
- **Evidence that no longer holds.** When the evidence of a ticked task is invalidated, by a later change or by a review finding, the box is unticked until the verification has been repeated.

### Findings

A finding is something the closing review of the change should look at: a departure from the specifications, the design or the tasks, a correction by the user, a problem with the project's knowledge, a lesson from the work.

- A finding is one bullet: what was done or found, why, and what it affects.
- It is recorded in the artifact of the activity in which it was made: `idea.md` for exploration and product definition, `design.md` for technical design, `tasks.md` for planning and implementation. When a change is implemented without a `tasks.md`, the findings from implementation go into `idea.md`. No `tasks.md` is created merely to hold a finding.
- It is recorded once. A finding is never repeated in another artifact.
- An unresolved decision about behavior, design or planning is an open question, not a finding. A departure that changes agreed behavior or a technical decision is raised as an open question in the responsible artifact when it is discovered.
- Whoever needs the findings of a change, to close it or to learn from it, reads the `Findings` sections of all its artifacts.

### Verification evidence

Evidence says what was verified, how, what was observed, and when. The method can be a test run, a command, a manual check, an inspection, a reproduction of the behavior, or whatever else suits what is verified. What counts as evidence is defined in [verification.md](verification.md).

| Situation | Where the evidence is recorded |
| --- | --- |
| A task in `tasks.md` | The `Evidence:` line under the task |
| A change that has no `tasks.md`, for example a trivial change or specifications written for existing software | The `Verification` section of `idea.md` |
| An activity that works on no change, for example a standalone defect correction or a migration | The report given to the user when the activity completes. Evidence that belongs to a pending change goes into that change's artifacts |

- Verification that an interrupted activity has already carried out may be kept in its session log until it reaches its place.
- The `Verification` section is created only when there is evidence to record.
- No `tasks.md` or other file is created only to hold evidence, and no history or registry of verifications is kept.
- When a change later grows and gets a `tasks.md`, the evidence and findings from implementation that are still relevant move there from `idea.md`. Nothing is recorded twice, and evidence that is still valid is not lost.

### Further sections

- A file may hold further sections when they add value, for example research findings in `idea.md`.
- A further section never replaces one of the sections above, never repeats information that has its place elsewhere, and never introduces a convention that other skills cannot interpret.

## Open questions

### Where a question belongs

A question is recorded in the artifact that is responsible for it, under `## Open Questions`.

| The question is about | It belongs in |
| --- | --- |
| Scope, or how the software behaves | `idea.md` |
| How the change is built | `design.md` |
| Task order, dependencies between tasks, or prerequisites for carrying them out | `tasks.md` |

- A behavioral question found while writing or reviewing a delta specification goes into `idea.md`, not into the specification. It names the capability, requirement or scenario it concerns.
- `idea.md` and the specifications hold no unresolved implementation decisions.
- A technical artifact never makes up for an unresolved behavioral question. The question goes back to `idea.md`.
- An ordinary implementation detail that changes neither agreed behavior nor a technical decision is not an open question. It is settled where it comes up.

### Recording and resolving

- A question is one bullet, written so that it can be understood without the conversation it came from.
- An assumption that has not been confirmed and that materially affects the outcome is recorded as an open question at once.
- A question is resolved by authoritative project knowledge, by an explicit decision of the user, or by a decision the user has delegated. Nothing else resolves it.
- When a question is resolved, its answer is written into the section where it belongs, for behavior into the delta specifications, and the question is removed from the list.

### What the section says

| `Open Questions`… | Means |
| --- | --- |
| is absent | The artifact is incomplete |
| lists questions | The artifact is incomplete, and the list says what is missing |
| says `None` | The final review was performed and found nothing open |

`None` is written only after the final review described under [Developing an artifact](#developing-an-artifact). Finding no questions while drafting does not make an artifact complete.

### What an open question blocks

| Open question in | Blocks |
| --- | --- |
| `idea.md` | Technical design, implementation planning, implementation, consolidation |
| `design.md` | Implementation planning, implementation, consolidation |
| `tasks.md` | Implementation, consolidation |

- Exploration and product definition are not blocked by questions in `idea.md`; they are the activities that resolve them. An idea may leave exploration with questions still open.
- A blocked activity does not work around the question. It waits, or the question is resolved first.

### Reopening

- An activity that discovers an unresolved question belonging to an earlier artifact adds it to that artifact, replacing `None`.
- This reopens the earlier activity. Everything that depends on the artifact is blocked again until the question is resolved.
- The discovering activity does not decide the question on the earlier artifact's behalf.

## Relationships between changes

Several changes can be pending at the same time. Only dependency is written down; the other relationships are worked out when an activity needs them.

| Relationship | How it is known | Written down as |
| --- | --- | --- |
| Overlap | Two changes have a delta for the same capability file | Nothing |
| Conflict | Reading the overlapping deltas shows incompatible behavior | An open question in the `idea.md` of both changes, until it is resolved |
| Dependency | Declared | An entry under `## Depends on` in the dependent change's `idea.md` |
| Stale assumption | The living specification changed after the delta was last edited | Nothing; the Git history of the two files shows it |

### Dependencies

```markdown
## Depends on

- add-club-archiving: restoring needs the `Archived` state it introduces
```

- Each entry names the other change by its folder name and gives one line of reason.
- A dependent change may be specified and designed before its prerequisite is built. Its delta may build on what the prerequisite's delta adds, changes or renames. Until the prerequisite is consolidated, such a delta is validated against the living specification as it will stand with the declared prerequisites carried out; [specification-format.md](specification-format.md) defines this.
- Only a declared dependency has this effect. Other pending changes are never treated as established behavior.
- Implementation of the dependent change waits until the prerequisite is built. Its consolidation waits until the prerequisite is consolidated.
- A cycle is found by following the `Depends on` sections from change to change. It has to be resolved, because no change in it could be built first.
- When a change is consolidated or discarded, the same activity updates the changes that depend on it:
  - Consolidated: the dependency is fulfilled and its entry is removed.
  - Discarded: the entry is never removed as if the dependency had been fulfilled. The gaps this leaves in behavior, design or planning are recorded in the responsible artifacts of the dependent change.

### Overlap, conflict and staleness

- An overlap is not a conflict. Whether two overlapping changes conflict is decided by reading their delta operations and the requirements they touch.
- A conflict is never resolved by letting one change silently overwrite the other.
- The stale check compares when the living specification last changed with when the delta was last edited. It needs committed work, and it covers only the capabilities a change has a delta for, not ones it merely relies on.

## Developing an artifact

An artifact grows during the discussion. It is not written at the end of the session.

1. Analyze the existing specifications, project knowledge, documentation and other artifacts that bear on it.
2. Write a first draft from what is available.
3. Identify missing information, unresolved decisions, contradictions and open questions.
4. Record these questions in the artifact.
5. Refine the artifact with the user and resolve the questions.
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
- no unconfirmed assumption remains that is not recorded as an open question;
- the artifact does not contradict itself, the other artifacts of the change, the living specifications, or the pending changes it overlaps with or depends on.

The skill that develops the artifact states what this means for its activity. The review is proportional to the scope and risks of the work; it does not demand theoretical completeness.

For product definition the review covers `idea.md` together with all its delta specifications.

Only when this review finds nothing open is `None` written under `Open Questions`. A problem the review finds is corrected, or recorded as an open question in the responsible artifact.
