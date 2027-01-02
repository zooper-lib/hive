---
name: migrate
description: Migration of specifications - converts what a team already works by into Hive's format without changing what it means, authoritative specifications with their pending changes as well as binding technical requirements written in the project's documents. Use when a project, whether it adopts Hive or already uses it, works by established specifications, such as OpenSpec, Gherkin, business rules in prose or user stories with acceptance criteria, or by technical rules in its agent instructions, guides, architecture documents or decision records, for all of them or for a selected part.
---

# Hive: migrate

Convert the requirements a team already works by into living specifications, product intent in `specs/product/` and technical intent in `specs/technical/`, and pending changes into `changes/` with their actual progress. This serves a project that adopts Hive and one that already uses it. Preserving what is established needs no change of its own.

## Who is working

**Nobody leads.** Read no persona at the start. When judging equivalent meaning requires domain knowledge, read [Priya (Product Owner)](../../docs/personas/priya.md) in full for that point. When judging a technical point requires it, such as what a technical rule means or how far it reaches, read [Anders (Architect)](../../docs/personas/anders.md) in full for that point. Both check meaning without reinterpreting it. If a definition is unavailable, say so. Never reconstruct it.

## What holds throughout

- **Preserve meaning and scope.** Never decide behavior or technical intent, or force an interpretation to fit the format. Leave anything requiring a new decision unconverted.
- **Ask only after checking** `specs/`, `changes/` and other authoritative project knowledge. Show the source wording and possible readings. Ask consequential questions singly. Silence and ambiguous replies settle nothing.
- **Base claims on evidence obtained.** Compare every requirement, scenario and constraint both ways. Valid form alone proves no equivalence. A tick or completion marker alone proves no progress. Report unverified claims as such.
- **Only Hive's script writes to `specs/`**, after complete verification. Never write or delete there yourself. Report partial writes. Never repair or discard them on your own. Never overwrite or merge existing Hive specifications or changes. Adding a requirement to the specification that covers its subject is no merging while everything that stands there stays as it is.
- **Protect the source.** Only an explicit user decision can authorize changes, limited to migrated and verified content. In a document with other content, a passage changes only as approved and only once its requirement stands in `specs/`.

## Start

From the project root run [hive.py](../../scripts/hive.py) as `python3 <path to hive.py> <command>`. Start with `status`.

- If the script cannot run or living specifications lack IDs, tell the user immediately. Take stock and map only. Stage and write nothing until the script runs and missing IDs are supplied through user-initiated `upgrade`.
- If `changes/.<name>.hive-migrate/` exists or `status` reports a partial unit, leave everything intact. Read [staged-unit.md](references/staged-unit.md) in full before proceeding. If unavailable, report it and pause recovery.

1. Agree source specifications, locations and current scope with the user. Read and resume from `changes/<name>.hive-migrate.log.md` when present.
2. Establish authority. Migrate what the team works by, e.g. specifications, business rules, accepted stories with criteria, or a document that states binding technical rules, such as agent instructions, a guide, an architecture document or a decision record in force. Structure alone proves nothing. Note for each source what shows that it counts, or why it doesn't. Ask the user if unclear. Leave behavior that is only evidenced or whose authority is not established to `bootstrap`. Transfer no technical property that only code, configuration, a check or a document nobody works by shows.
3. Inventory each specification and subject, pending changes and artifacts, and existing Hive `specs/` and `changes/`. Skip archived changes.
4. Map specifications to files and pending changes to folders. Present non-obvious mappings. Regroup subjects only where meaning survives.

**Which kind of source is it?**

| Source | Follow |
| --- | --- |
| It exists to state the requirements, e.g. a specification of another framework, a feature file or a page of business rules, also with explanations in it | This file |
| It serves another purpose and states requirements among other content, e.g. agent instructions, a guide, an architecture document or a decision record | [mixed-source.md](references/mixed-source.md) |
| Of the first kind, with a requirement that is to be added by itself to an existing Hive specification | This file, and for that requirement “Place each requirement” and “Stage what is added” in `mixed-source.md` |

Read `mixed-source.md` in full before sorting, staging or changing anything it is named for. A transfer from a source of the second kind needs the user's approval before it is written, and the source changes last. If the file is unavailable, report it and leave what it is named for untransferred and unchanged.

**Pending changes in scope?** Preserve established progress. Never present a change with missing prerequisites as ready.

- Before converting any pending change, read [pending-changes.md](references/pending-changes.md) in full. Follow it for dependencies, artifacts and verification. Convert pending changes after their living specifications, before source cleanup.
- For a change with deltas, also read [specification-format.md](../../docs/specification-format.md) in full before converting it.
- If a required file is unavailable, report it. Leave affected changes untouched and pause their conversion.

Judge coverage from `specs/` and `changes/` regardless of surviving sources. On repeat migrations without a log, never assume absent content was missed. Explain what's absent and why conversion is blocked. Ask only what conversion still needs. Revisit source removal only after migrating something new.

## Preserve meaning

You may extract explicit rules from prose, restructure or reword, normalize terms and formatting, translate equivalent operations and derive scenarios. Never add behavior or technical intent or silently lose requirements, scenarios or constraints.

- **Put each requirement in the collection of its kind,** also when one source holds both. Product intent says what the product provides, does, guarantees or requires of its surroundings. Technical intent says how it is technically realized or which technical property must be preserved, whoever imposed it.
- Use SHALL or MUST only for obligations. In derived scenarios keep all conditions, exceptions and constraints. A necessary condition alone never guarantees success.
- Define rules once. For dependent behavior state how the rule applies and cite its ID (`[REQ-…]`) once assigned. A technical requirement may cite a product one, never the reverse.
- Keep a source reason solely as rationale. Turn binding content within it into requirements. Invent no rationale.
- Where a requirement has no written scenarios, look for the situations it tells apart, such as who may and who may not, a state, a limit or an exception, and derive scenarios for these from what its statement establishes. A requirement that holds without a condition is converted without a scenario: none is derived merely to have one or to say the statement again. Where a derived scenario would add meaning, it is an ambiguity; see below.

> “Only club owners may archive a club” justifies refusing non-owners. It establishes a necessary condition. Derive owner success only if the source establishes it too. Never add guarantees, error messages, status codes or further authorization conditions without a source.

### Recommendations

- Keep recommendations unmigrated in the source and name them in the report. If omission would distort a related requirement, handle the ambiguity below.
- Migrate obligations to allow a choice. “A member may bring a guest” obliges the system to allow it.
- Migrate an established obligation clarified by the user. Making a recommendation binding now belongs to `specify`, for a technical one then to `design`.

### Gaps and ambiguities

| Can you write the requirement and needed scenarios without choosing a reading? | Action |
| --- | --- |
| Yes, even if the source leaves a neighboring point open | Convert using the source's own words for who and what. Report the gap without asking or waiting |
| No, e.g. a required limit says only “shortly before” | Identify the ambiguity. Seek clarification. Never pick a reading |

Until clarified, leave the affected specification, or the requirement where it is migrated by itself, unmigrated, unverified and unfinished. Route answers that would change established behavior to `specify`. One that would change established technical intent is a new decision for a regular change, `specify` and then `design`. Never put unconfirmed behavior or technical intent in `specs/`.

### Living requirements that apply

Requirements already in `specs/` bind what you convert, also under another subject. Establish which apply before converting anything they could govern, and before placing it.

1. Run `overview`. It lists every living specification, product and technical, with title and `Purpose` and judges nothing.
2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply. If title and `Purpose` don't settle it, go into the specification: the names of its requirements with `overview --names <specification> …`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once it's settled. If it stays materially unclear, tell the user.
3. Read what applies in `specs/`, including scenarios and rules it cites as binding.

If a source statement and such a requirement cannot both hold, treat it as a collision below. Neither outranks the other, and the user decides. For a pending change, name a tension the source didn't raise in your account, without making the artifact incomplete for it. Assess again when you resume or convert a further subject, as far as what's new can change the answer. Don't examine the software for departures. Name one you come across in the report, with Hive's `fix` skill.

### Existing Hive work

Before converting a whole source specification or a pending change, compare any existing specification for that subject or same-named change with its source. A requirement migrated by itself is placed as `mixed-source.md` says.

- Report “already represented” only for reliably equivalent content and, for a change, established identity. Modify nothing.
- Otherwise report a collision. The user leaves the source unmigrated or resolves it through regular activities.
- For prior ambiguities and collisions, use and cite answers established in project knowledge without asking again. For a settled collision, the source stays unmigrated. Ask if unresolved. Never presume an earlier decision.

## Living specifications

Group specifications that retain meaning only together as one **unit**, e.g. shared terms or rules and their dependents. Convert, verify and write the whole unit together. Stage no other unit until its directory is gone.

1. Check existing Hive work as above.
2. **Log before creating the directory.** In `changes/<name>.hive-migrate.log.md` name the directory `changes/.<name>.hive-migrate/`, unit and each path relative to `specs/`, e.g. `product/rooms/booking.md`. Keep the log at least until the directory is gone and no approved passage is outstanding.
3. Create the directory outside living `specs/`. In its `specs/` subfolder stage only draft deltas at the logged paths: a new specification or, for an existing one, a delta that only adds requirements and at most adjusts its `Purpose`. Never treat it as a pending change. Use the format below. Run `assign .<name>.hive-migrate` for every unit. Then add any references between drafts.
4. Compare with the source. Verify unchanged meaning for every requirement, scenario and constraint. Check for unsupported additions. Require a clean `validate .<name>.hive-migrate`. Never consolidate a unit while it says of a delta that what stands `cannot be said`. Note anything unrepresentable. Correct failures or leave the whole unit out.
5. Run `consolidate .<name>.hive-migrate`. Immediately after the script reports success, log the date, unit and files created.
6. Remove the directory without asking only when **all three** checks pass.
   - [ ] Directory matches the log.
   - [ ] Contents are exactly the listed deltas at the listed paths.
   - [ ] `validate .<name>.hive-migrate` now reports every specification, or what the unit adds to it, as `stands exactly as staged`. Matching IDs alone are insufficient.

If any cleanup check fails or writing was cut off, keep everything. Read [staged-unit.md](references/staged-unit.md) in full before recovery. If unavailable, report and pause recovery.

### Draft format

Use one file per subject in the collection of its kind: below `product/` a capability, concept, process, product-wide rule or quality, below `technical/` e.g. a concern across the software, a component or the technical realization of an area. Prefer stated project conventions, coherent structure and the language of `specs/`. Use lowercase kebab-case names without repeating the path.

```markdown
# <Title>

## Purpose
<one or two sentences on what it covers>

## ADDED Requirements

### Requirement: <name>
The system SHALL <normative statement>.

**Rationale:** <the reason, only where the source gives one>

#### Scenario: <name>
- **GIVEN** <precondition, when needed>
- **WHEN** <trigger>
- **THEN** <outcome>
```

Title and `Purpose` say what the specification covers and which work it bears on, so that a reader can tell from them whether their work is concerned. Take that from the source and its requirements. Give the scope, not the requirements. A goal alone, like “Make booking fair”, is not enough, also where the source states only that. If requirements bind work beyond the subject, such as every screen, say how far they reach, and which part of the specification does if not all of it.

A requirement has a statement with SHALL or MUST, or their negations, that says what it applies to where that is less than the subject, and scenarios where the source has them or its rule tells situations apart. A requirement name is unique within its specification, a scenario name within its requirement. The script assigns the IDs, never you.

## Source cleanup

Ask about removal only after verifying the part concerned. Remove only on explicit user decision. The passages of a document with other content are settled with its transfer, as `mixed-source.md` says. Don't ask about them again here.

Permission to remove source artifacts covers only what was migrated and verified, nothing unmigrated, unresolved or excluded.

A file that holds both needs a decision of its own: say what in it is not migrated, and ask. A request to remove the source is not that decision, even after a warning: the file stays until they decide about it.

## Complete

Finish only when these checks hold for every source and pending change in scope.

- [ ] Migrated and verified, or explicitly left unmigrated by the user.
- [ ] Every passage that states a rule transferred from a document with other content, or found already represented, is changed as approved or settled already.
- [ ] For each unresolved ambiguity, mapping or collision, explain what would remain unmigrated and why. The user decides whether to conclude without it.

Give the account in your reply. Keep no report file, registry or migration status.

- What migrated, where, what was verified and how.
- For each source, migrated or left out, what makes it count as what the team works by, or why it doesn't. For a decision record, what shows that it is in force.
- Each converted requirement without a scenario, by name, and why it tells no situations apart, those with the same reason together.
- From a document with other content: what became of the passages, each source that cannot be edited, and by group which statements stay and why, e.g. conduct, description, superseded records. Name each recommendation by itself. Grouping shortens only the account.
- Each existing `Purpose` changed without having been shown for approval, as it stood and as it stands.
- What couldn't be represented faithfully, what stays unmigrated and why (decision, ambiguity, collision, lack of authority).
- Each technical delta of a migrated change, with what in the source establishes that the rule binds later work and where it applies.
- Each design that was complete in the source and stays open, with what is missing and why it is required now.
- Open questions by migrated change and responsible skill.

Name requirements by title and meaning, never ID alone. Delete the session log once no staging directory remains and no passage is outstanding. Explain that this is an ordinary repository change for review in the Git diff. Beyond the approval of a transfer from a document with other content, it needs none.

Recommend `next` for migrated change status or `bootstrap` for unestablished behavior only where relevant. Start another activity only at the user's request, in this session under its own skill.

## When the session stops early

Use `specs/` and `changes/` for verified results. Keep the log while anything is staged or an approved passage is outstanding. Otherwise keep it only for essential context missing from files, e.g. mapping, remaining work or unanswered questions.

Name it for the migration, e.g. `changes/openspec.hive-migrate.log.md`. Follow [session-log.md](../../docs/session-log.md).

## Not part of this activity

- Deciding, completing or correcting behavior (`specify`).
- Establishing intent from code or other evidence (`bootstrap`).
- Checking software conformance beyond preserving pending progress.
