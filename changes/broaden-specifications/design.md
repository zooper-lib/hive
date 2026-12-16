# Broaden specifications: design

## Given

- A skill is complete for its usual path: nothing but the persona definitions is read before the first step, and the formats are in the skill (`specs/skills/activities.md`, "Carried out from the skill"; `specs/skills/specify.md`, "Formats in the skill").
- Shared documents are read on demand, and each has one responsibility (D73). A rule is worded by the skill that applies it; only the delta template is identical in two places.
- The size budgets in `tests/instructions/test_plugin.py` are not simply raised (owner, 2026-12-16).
- The script does not change. A rationale is part of the statement for it.
- `specs/specifications.md` states what Hive reliably does and is never read at runtime in a project. The runtime instructions are in `plugin/`.

## What was tried

The skills were rewritten in a copy outside the repository, with the instruction tests run on it. Replacing old wording and removing sentences the same skill says elsewhere is enough: all twelve skills stay within their present budgets. Bytes read before the first action, before and after: `specify` 30,127 and 30,179 (budget 30,200), `bootstrap` 26,833 and 26,867 (26,900), `migrate` 20,612 and 20,763 (20,800), `close` 20,944 and 20,959 (21,000).

Replaced or removed in the trial: the rules that tie a file to a capability; in `specify` and `migrate` sentences repeated from the same skill or from `session-log.md`; in `specify` and `bootstrap` the long form of the rule about the coding agent's question tool.

Not shown by the trial: whether an agent behaves the same with the shortened text. Removed sentences have cost checks before (D72), so the existing cases that pass through the edited places have to be run before and after.

## Decisions

### Runtime instructions are divided between the three skills and the format document

Approved by the owner on 2026-12-16. `specify`, `bootstrap` and `migrate` and `plugin/docs/specification-format.md` have different responsibilities. They do not hold a short and a long version of the same rules.

- `specification-format.md` holds the complete common definitions and conventions: what a specification is, organization, names, project conventions, one definition per rule, rationale.
- Each skill holds the concise guidance its own ordinary path needs, worded for its activity. Limited overlap is accepted where it makes the skill self-contained and reliable.
- No skill gets a new mandatory read where it already has enough context. The document is read for what the skill does not cover.
- Clarity and meaningful safeguards are not given up for a byte budget, and a budget is not raised to make room for unnecessary instructions.

Why the format document: it already defines what a specification is, and `review` already hands it to every reviewer of specifications. Reading it whenever behavior is placed would add more than 13 KB to almost every product definition and contradict "Carried out from the skill". A new shared document would have no responsibility of its own.

What it gives up: one single wording. The skills and the document can drift apart, so a later change to one is checked against the other.

This decision holds beyond the change. It is recorded in `docs/design/decisions.md` as part of the work.

## Findings

## Open Questions

None
