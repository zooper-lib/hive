# Knowledge discovery

How an activity finds and uses what the project already knows: its instructions, guides, conventions, architecture, documentation, specifications and code.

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

## Problems with the knowledge itself

Knowledge that was missing, outdated, contradictory, hard to find or overlooked is worth improving, but not in passing.

- Tell the user about the problem when it is found. When the activity works on an artifact of a change, record it there under `Findings`.
- Improving the project's knowledge is the job of Hive's `improve` skill. The current activity does not rewrite guides or instructions on the side.
