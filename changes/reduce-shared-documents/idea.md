# Reduce the shared documents

## What and why

Every skill now carries what it applies (D72), so most of `plugin/docs/` is read by nothing, and `specs/skills/specify.md` repeats what `specs/skills/activities.md` requires of every activity. This change completes the transition: the documents no skill reads are removed, the ones that stay are made to stand on their own, and the `specify` specification keeps what is distinct to it.

No behavior is meant to change. Where a rule stood only in a document that goes and a skill needs it, the rule moves into that skill.

## Scope

- Removed from `plugin/docs/`: `communication.md`, `questioning.md`, `verification.md`, `personas.md`, `artifacts.md`. No skill links to the first four; `artifacts.md` was linked for one method by one reference of `specify`.
- `knowledge-discovery.md` becomes `delegated-investigation.md`: the briefing of subagents that only read, which `specify` and `design` name, together with what such a subagent goes by. Its other sections are stated in the skills.
- `session-log.md`, `specification-format.md` and `debugging.md` stay and no longer point at removed documents. `session-log.md` says what the skills say: a log is created when a later session needs it, and which skills read a log that is not theirs.
- The method for other pending changes moves into `plugin/skills/specify/references/reopened.md`; the partial take-up of an idea with an exploration log moves into `references/ideas.md`.
- Rules that stood only in a removed document and that a skill needs are stated in that skill; `design.md` lists them.
- `specs/skills/specify.md` loses the scenarios that `specs/skills/activities.md` states with the same meaning.
- The descriptions of two evaluation cases that named a removed document or disagreed with their fixture are corrected.
- The README and the design record name the documents that exist.

## Exclusions

- The persona definitions.
- Rules of the removed documents that the audit rated as detail an agent gets right anyway. They are listed in the concept and not added to any skill.
- `Reopened:` under `Verification`, the decision-authority finding and every other recorded failure: unchanged.

## Findings

## Open Questions

None
