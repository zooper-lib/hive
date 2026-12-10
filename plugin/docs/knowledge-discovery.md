# Knowledge discovery

How an activity finds and uses what the project already knows: its instructions, guides, conventions, architecture, documentation, specifications and code. And how what a change establishes for good gets into that knowledge.

The project owns this knowledge and decides where it is kept. Hive adds no index, manifest, configuration file or documentation structure of its own, and an activity does not create one.

## Finding what is relevant

1. **Start with the project's agent instructions:** `AGENTS.md`, or the file the coding agent uses in its place. They say how to work in the project and where its knowledge is.
2. **Follow the references** that bear on the current activity. A guide on event sourcing matters when the change touches event sourcing, and not otherwise.
3. **Read the specifications** for the behavior concerned: the living specifications in `specs/`, and the delta specifications of pending changes in `changes/` that touch the same capabilities.
4. **Look further where needed:** other documentation, architecture records, and the source code and tests themselves.

Load only what the activity needs. Reading everything that exists is not discovery.

## Weighing what is found

- Specifications, guides, conventions and recorded decisions are authoritative for what they cover.
- Consistent patterns in the existing code are useful evidence of a convention. They do not override a specification, a guide or an established decision.
- Existing behavior is evidence of what the software does, not proof of what it is meant to do.
- Knowledge about another project, or a general habit, is not knowledge about this project. A convention is never invented and then treated as the project's own.

## When knowledge is missing

A missing guide or convention does not block the work. Projects are not expected to have complete documentation, least of all early on.

1. Establish whether the answer can be derived from what exists: related guides, decisions, consistent patterns in the code.
2. If it can, proceed on that basis and say what it rests on.
3. If it cannot and the matter is material, a decision is needed. It is recorded as an open question in the responsible artifact.

## Referring to sources

- An artifact refers to an authoritative source where that helps the reader, instead of repeating its contents. A technical design points to the engineering guide it follows.
- Not every decision needs a reference, and references are not tracked.
- A reference does not prove that the source was applied correctly, and a missing reference does not prove that a source was ignored.

## Lasting knowledge

The artifacts of a change are deleted when it is closed. What the project still has to know afterwards is written into the project's own authoritative resources first. One rule covers all of it, in whichever activity it came up:

- an established constraint that binds beyond the change ([questioning.md](questioning.md));
- a significant technical decision that later work has to know, such as an architectural decision or a new convention, with as much of its reason as that work needs;
- an accepted hypothesis that stays in force.

What decides is what kind of knowledge it is, whether it still applies once the change is gone, which resource of the project should hold it, and whether that resource or the living specifications already hold it.

- It is kept in proportion to its future relevance. Most technical decisions, rejected alternatives and implementation details concern only the change and go with it. A decision that only applies what the project's knowledge already holds needs nothing.
- While the change runs, it stands in the change with the remark that it holds beyond it, as "Where established knowledge is recorded" in [artifacts.md](artifacts.md) defines.
- It is not a finding, and it needs no root cause. A finding is the other way round: a gap or an error in what the project's knowledge already says. That is recorded under `Findings`, as described below, and whether it is looked into stays the user's choice.
- It is written into the project's resource with the user's approval: right away when the user wants that, at the latest when the change is closed. Hive's `close` skill makes sure of it before it deletes anything, as one of the closing's modifications. This does not depend on Hive's `improve` skill.
- Hive prescribes no place, format or structure for it. Where the project has no fitting resource, the user says where it goes.
- What the user can decide depends on what it is:

  | It is | The user can |
  | --- | --- |
  | A requirement or constraint that is still binding | Approve writing it down, or withdraw or change it by an explicit decision about the constraint itself. Permission to delete the artifact that holds it is not such a decision |
  | A decision, its reason, an explanation or a hypothesis | Approve writing it down, or decide that it does not need to be kept |

- When a change is discarded, only what holds independently of the abandoned proposal is lasting. A decision made for that proposal does not become project knowledge.

## Problems with the knowledge itself

Knowledge that was missing, outdated, contradictory, hard to find or overlooked is worth improving, but not in passing.

- Tell the user about the problem when it is found. When the activity works on an artifact of a change, record it there under `Findings`.
- Improving the project's knowledge is the job of Hive's `improve` skill. The current activity does not rewrite guides or instructions on the side.
- Writing down knowledge that was newly established is not such an improvement; see [Lasting knowledge](#lasting-knowledge).
