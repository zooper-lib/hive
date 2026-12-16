# Broaden specifications

## What and why

Hive ties a living specification to a capability: one file per capability. That is too narrow. Business concepts, processes, shared rules and cross-cutting requirements such as accessibility or data retention have no proper place, and nothing says when to extend a specification and when to create one.

This change gives Hive a definition of a specification that covers them, a default organization that grows with the project, and an optional rationale that keeps the reason for a requirement where the next person changing it will see it.

First of three changes from the idea `specification-model` (`ideas/specification-model/`). The source for this one is its `handover.md`, sections 6, 8.1 to 8.3, 9.5 and 28.

## Scope

Decided by the owner (handover, confirmed on 2026-12-16):

- A specification is a cohesive unit of product intent, organized around a meaningful subject and containing the requirements that define it. A capability is one such subject; a business concept, a process, lifecycle behavior, shared rules, cross-cutting and quality requirements are others.
- Hive has a documented default organization that applies without any setup. A project can override the organizational conventions. No modes, no wizard, no configuration artifact, no decision required at the start of a project.
- Directories only organize. They have no identity or definition of their own and need not match modules, services or bounded contexts.
- Files and directories are named in lowercase kebab-case. A file name does not repeat its directory: `orders/lifecycle.md`, not `orders/order-lifecycle.md`. Titles of specifications are natural language, titles of requirements short and descriptive, titles of scenarios name the concrete situation. One language within the collection.
- No limits on size, number of requirements or scenarios, or depth. Splitting and grouping follow cohesion, common purpose, discoverability, clear responsibility and maintainability.
- A product rule normally has one authoritative definition, which others refer to.
- A requirement can have a rationale, `**Rationale:** …` after its statement: the lasting reason for it. It is optional, invents no motivation, holds no hidden requirement, does not repeat the requirement and is no history. The reason for a change stays in the delta.
- The README explains to users how specifications are organized and grow, and specifically what a rationale is worth in intent-driven development.
- Every instruction and document that defines a specification as one file per capability is brought in line, and the design decisions it rests on (D2, D3) are revised.

How the activities behave is in the deltas: the new `specs/specifications.md`, which holds for every activity that writes specifications, and adjusted wording in `bootstrap`, `design` and `specify`.

Constraints:

- Obsolete instructions in the skills are replaced, not added to. The size budgets in `tests/instructions/test_plugin.py` are not raised merely to make room.
- Until the second change replaces the delta format, a delta that modifies a statement repeats the rationale that still applies. The script treats the rationale as part of the statement and would otherwise drop it, and the delta would still validate.
- Until stable IDs exist, a rule is referred to by title and path in plain words. No intermediate reference syntax.

## Exclusions

- IDs, the syntax of references, the new delta format and the conversion of existing files: second change, `identify-specification-elements`. Until then the keyword `## REMOVED Capability`, the script, its messages and its specification `specs/tooling/specification-tooling.md` keep their wording.
- Moving, splitting and merging specifications, also when a specification has outgrown its place, and cleaning up rules that are defined twice: future `curate` activity.
- Reorganizing Hive's own specifications.
- Specifications of technical intent.

## Open Questions

None
