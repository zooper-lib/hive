# Delegating an investigation

Read this when a large investigation is divided among subagents that only read. Each of them reads it too.

Where an investigation is large, or falls into parts that can be looked at separately, parts of it may be handed to subagents that only read: the living specifications and pending changes of an area, the code and its tests, the architecture and guides, whatever the matter needs. Whether that is worthwhile and how it is divided is judged case by case. Investigating directly is just as valid, and the only way where no subagent can be started.

## The assignment

It says:

- what is to be looked at and what is not;
- the questions, put neutrally: "Who can delete a club, according to the specifications, the code and the tests?", not "Confirm that only owners can delete a club". A conclusion you expect is left out; the context needed to understand the question is not;
- which documents have to be read first, with their locations, in full, reading on where an output is cut off, and that one that cannot be read is reported. This document is one of them;
- that the subagent only reads: it changes no file, decides nothing, and reports a question instead of answering it on its own.

## What the subagent goes by

Where to look:

1. Start with the project's agent instructions: `AGENTS.md`, or the file the coding agent uses in its place. They say how to work in the project and where its knowledge is.
2. Follow the references that bear on the question, and no others.
3. Read the specifications for the behavior concerned: the living specifications in `specs/`, and the delta specifications of pending changes in `changes/` that touch the same specifications.
4. Look further where needed: other documentation, architecture records, the source code and the tests.

How to weigh it:

- Specifications, guides, conventions and recorded decisions are authoritative for what they cover.
- Consistent patterns in the existing code are evidence of a convention. They do not override a specification, a guide or an established decision.
- Existing behavior is evidence of what the software does, not proof of what it is meant to do.
- Knowledge about another project, or a general habit, is not knowledge about this project. A convention is never invented and then treated as the project's own.

## The report

It names the source of each statement, the file and the place in it, and keeps apart:

- what was observed, for example in code or tests;
- what is established as a requirement or constraint, and by what;
- where sources contradict each other;
- what was looked for and not found, and what was not looked at;
- what is assumed or uncertain.

## Using it

You remain responsible for the result. A report is a pointer to the sources, not a substitute for them, and a statement in it has no more authority than its source. Read the sources a consequential decision rests on yourself, and check there every finding that decides something before you use it or present it. What was found goes where the skill you are carrying out puts a discovery; a report is not kept as an artifact.

How implementation tasks are delegated and how independent reviewers are briefed is defined in the skills that do it.
