# Shared operations on Hive artifacts

## What and why

Let Hive's tooling read and maintain the project files that several skills use. Each activity can then spend its effort on the decision it owns. The aim is to make repeated work reliable, reduce avoidable context and make a change to one artifact operation easier to carry through all activities.

Consider a completed task whose evidence has become invalid. A new requirement, a design correction and a review finding can each reveal this. Each activity has to establish which task is affected and why. Once that is known, the edit is the same. Untick the task, replace the evidence with the dated reason and preserve the checks, notes and other tasks. Today several skills teach this edit separately.

## Direction agreed on 2027-01-02

The owner agreed that Hive's tooling should take central responsibility for structured reads and controlled changes across Hive artifacts. This includes specifications and deltas, ideas and changes, design decisions, tasks, questions, findings, verification and reopenings. The skills retain judgment and the user retains their decisions. Project files remain the source of state. Use code where it removes real repetition or a source of errors.

This extends the direction of [D67](../../docs/design/decisions.md#d67-supporting-scripts-for-deterministic-operations-2026-12-12). It gives no new authority to decide that a change is ready, resolve an open question, accept evidence or change another activity's work. No file format, command, module layout, model, implementation sequence or change to installed behavior has been agreed.

## Where this could help

- **Find and read.** Give an activity the exact requirement it selected, with its scenarios, source and applicable version. Include the effects of prerequisites when the activity needs them. Preserve independent discovery of requirements, especially in review.
- **Take stock.** Show what changed, including removals, scenario-only changes and explicit dependencies. Return whole tasks and all their checks, questions and evidence with their locations. Make ambiguity and unreadable input visible.
- **Carry out a decision.** Apply a narrowly specified edit to the intended source state. Refuse to guess between targets. Preserve unrelated work and make the result inspectable.
- **Reuse a method.** For work that still needs judgment, separate the question and evidence needed from who performs it. A lead can do it directly. A fresh reviewer or another agent, possibly on a cheaper model, can be useful where independence or context isolation pays for the handoff. Hive must keep working without subagents.

## Why this came up during technical specifications

Step 6 of [Technical specifications](../technical-specifications/idea.md), `bootstrap-technical-intent`, was paused in design. A change can hold both product questions for `specify` and questions about prior technical intent for `bootstrap` in one `idea.md`. A confirmation that establishes technical intent has to stay identifiable even when evidence of conformance moves to tasks. A technical obligation introduced by `design` in the same change still needs its own design record.

The [audit](../../docs/research/18-work-across-skills/skills.md#what-prompted-the-investigation) records what is settled for step 6. A reliable way to look up an established fact could help several skills. Determining whether a departure from an existing technical approach is significant still needs architectural judgment. The investigation does not replace the decisions already made for that step.

## How this investigation continues

On 2027-01-02 the owner asked to record findings and decisions as they arise so the discussion can resume after context loss. [Investigation 18](../../docs/research/18-work-across-skills/README.md) holds evidence and its limits. This idea keeps the agreed direction, proposals and open questions separate.

## Options to consider

Keep one familiar command for skills and divide its Python implementation by the artifacts and operations it owns. This is the current recommendation. [The alternatives and existing single-file assumptions](../../docs/research/findings/work-across-skills.md) explain why the choice needs care. Splitting Python files alone would leave skill instructions and tool output unchanged.

The [source analysis](../../docs/research/18-work-across-skills/tool-boundaries.md#candidate-responsibilities) identifies a possible first boundary. A reader for ideas, design and tasks could supply both full entries and the local part of the status report. Looking up a task would not require computing the state of all specifications. Projection and migration already share logic in both directions and are harder to separate. The owner has not chosen a module layout or an order of work.

[Investigation 18](../../docs/research/18-work-across-skills/README.md) covers all thirteen skills, earlier Hive results and external examples. Related questions concern [carrying decisions between activities](../decisions-across-activities/idea.md), [keeping specifications in view](../specifications-throughout-the-work/idea.md), [generating instructions](../dynamic-skill-generation/idea.md) and [model preferences](../skill-model-preferences/idea.md). Sharing a file operation settles none of those questions.

## Open Questions

- Should the installed tool keep one public entry point with private Python modules, and which boundaries would make changes easier to maintain?
- Which operations justify their cost first? What can the existing files establish unambiguously, and when would a small format change pay for itself?
- How should each new operation behave when Python is unavailable, a target is ambiguous or the file changed after it was read?
- What can step 6 use directly, and is any part worth separating before that design resumes?
- Which recurring judgments benefit from an explicit reusable method or an independent context? How much work can a cheaper model reliably take over after deterministic preparation?
- What evidence would show that quality, total effort and cost improve, including repeated work, incorrect edits, missed obligations and unnecessary stops?
