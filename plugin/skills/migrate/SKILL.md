---
name: migrate
description: Migration of specifications - converts authoritative specifications and their pending changes from another format or framework into Hive's format without changing what they mean. Use when a project that adopts Hive already works by established specifications, such as OpenSpec, Gherkin, business rules in prose or user stories with acceptance criteria, for all of them or for a selected part.
---

# Hive: migrate

Bringing specifications a team already works by into Hive. Established behavior keeps its meaning and gets a new representation: living specifications in `specs/`, and pending changes in `changes/` with their artifacts and their actual progress.

Migration restructures and may reformulate. It never reinterprets, and it never decides behavior. That is why its result goes directly into `specs/`: nothing about the behavior is new.

## Who is working

**Nobody leads.** Migration is exact work. When it takes knowledge of the domain to judge whether a conversion keeps the established meaning, bring in Priya (Product Owner) for that point and read her definition then, in full: [priya.md](../../docs/personas/priya.md). She judges whether the meaning is preserved. She does not reinterpret it. If the definition cannot be read, say so and do not write it from memory.

## What holds throughout

**Migration converts the representation and decides nothing about behavior.** Whatever cannot be converted without a new decision is not converted. An ambiguity of the source is put to the user and never resolved to satisfy the format; a question of consequence is put alone, with the source's wording and the readings it allows. Silence and an ambiguous reply decide nothing. Before asking, look whether the answer is already established in `specs/`, `changes/` or other authoritative knowledge of the project.

**`specs/` never holds a partial or unverified conversion,** also not when a session stops. Existing Hive specifications and changes are never overwritten or merged.

**A claim needs evidence that was actually obtained.** A conversion is verified by comparing every requirement, scenario and constraint of the source with the result, not by the result being well-formed. A ticked box or a completion marker of the source is a claim, not evidence. What could not be verified is said to be unverified.

**The source stays unchanged** unless the user explicitly decides otherwise, and only for what was migrated and verified.

**The format.** A living specification is one file under `specs/` for one subject: a capability, a concept, a process, or a rule or quality that holds across the product. File names are lowercase kebab-case and do not repeat their path. Conventions the project states, a coherent structure and the language of `specs/` come first.

```markdown
# <Title>

## Purpose
<one or two sentences on what it is for>

## Requirements

### Requirement: <name>
The system SHALL <normative statement>.

**Rationale:** <the reason, only where the source gives one>

#### Scenario: <name>
- **GIVEN** <precondition, when needed>
- **WHEN** <trigger>
- **THEN** <outcome>
```

A requirement has a statement with SHALL or MUST, or their negations, and at least one scenario. Names are the identity: a requirement name is unique within its specification, a scenario name within its requirement. Before a pending change with deltas is converted, read [specification-format.md](../../docs/specification-format.md) in full: it defines the delta operations and how they are validated.

**The files of a change.** `changes/<name>/` holds `idea.md` (`What and why`, `Scope`, `Exclusions`, `Depends on` when it has entries, `Findings`, `Verification`, `Open Questions`), the deltas under `specs/` at the path of the living specification they change, `design.md` (`Decisions` with one `###` heading each, `Findings`, `Open Questions`) and `tasks.md` (`Tasks`, `Findings`, `Open Questions`) where the source has them. `Open Questions` that says `None` states that the activity responsible for the artifact is complete; a list says what is missing.

## Where it starts

1. **Establish the source and the scope** with the user: which specifications, where they are, and which part is migrated now. Everything at once, selected specifications or areas, one part after another, and living specifications together with their pending changes are all possible. To continue an earlier migration, read its log, `changes/<name>.hive-migrate.log.md`, and continue from it. When a migration is run again without a log, source content that is not in Hive was not necessarily missed: it may have been left out on a decision nobody recorded. Say what is not in Hive and why it cannot be converted as it stands, ask only what is still needed to convert it, and do not raise the removal of the source again unless something new was migrated.
2. **Establish that the source is authoritative.** What decides is whether it represents established business behavior whose meaning can be preserved, not whether its structure resembles Hive's.

   | The source | Then |
   | --- | --- |
   | Is what the team works by: specifications, business rules, accepted stories with their criteria | It is migrated |
   | Only gives evidence of behavior that may be intended, or its authority cannot be established | It is not migrated. That behavior is established with Hive's `bootstrap` skill |

   Where this is not evident, the user says which it is.
3. **Take stock:**
   - the source specifications in scope, and what each covers;
   - the pending changes of the source and their artifacts;
   - what Hive already holds in `specs/` and `changes/`.

   Archived changes of the source are not converted. Their history stays in the source and in Git.
4. **Lay out the mapping:** which source specification becomes which file in `specs/`, and which pending change becomes which folder in `changes/`. Subjects may be cut differently from the source where the meaning stays the same. Put the mapping to the user where it is not evident.

A migration has no artifact of its own, and that a source file still exists says nothing about whether it was migrated: what is migrated is read from `specs/` and `changes/`.

## What a conversion may do

| It may | It never |
| --- | --- |
| Extract requirements that the source explicitly establishes from prose | Introduces a business rule |
| Derive scenarios from an existing behavioral rule | Invents behavior that is missing |
| Restructure requirements and specifications | Resolves an ambiguity of the source on its own |
| Normalize terminology and formatting where the meaning stays the same | Removes a requirement, a scenario or a constraint silently |
| Translate equivalent operations between specification formats | Changes the scope or the meaning of a specification |

- **Deriving is not inventing.** A derived scenario says exactly what the source says, with its conditions, exceptions and constraints, and no more.
  - "Only club owners may archive a club" makes ownership a necessary condition. A scenario in which someone who is not an owner is refused may be derived from it.
  - It does not establish that every owner may archive every club; further conditions may apply. A scenario in which an owner succeeds is derived only where the source establishes that too.
  - A necessary condition never becomes a sufficient one, and no guarantee is added that the source does not give. An error message, a status code or a further authorization condition that the source does not establish would be new behavior.
- A requirement without written scenarios can still be migrated faithfully: its scenarios are derived from what its statement establishes. Where a scenario the format requires cannot be derived without adding meaning, that is an ambiguity; see below.
- **A reason the source gives for a requirement is kept as its rationale,** not in the statement or a scenario. Where it gives none, there is none. What in a reason binds the software is converted as a requirement.
- A rule is defined once. Where other behavior rests on it, the requirement says how it applies and names the definition by title and path.
- The normative keywords SHALL and MUST express obligations, and only an obligation of the source is written with them.
- **A recommendation stays unmigrated.** What the source only recommends cannot be represented in a living specification. It is neither turned into an obligation nor dropped silently: it stays in the source, and the report names it.
  - Mandatory behavior that gives someone a choice is not a recommendation. "A member may bring a guest" obliges the system to allow it, and it is migrated.
  - If the user clarifies that the source meant an established obligation, it is migrated as one. Making a real recommendation binding now is a change of behavior, for Hive's `specify` skill.
  - What is migrated without the recommendation must still say what the source says. Where a related requirement would be misread without it, that is an ambiguity; see below.

### When the source is ambiguous or incomplete

A source that leaves something unsaid is not ambiguous for that. What it says is converted as it says it, with its own words for who and what, and what it leaves open is named in the account as a gap; nothing is asked and nothing waits. It is an ambiguity only where a requirement, or the scenario it needs, cannot be written at all without choosing a reading, as with a limit the source calls "shortly before" and never states.

Where a source statement cannot be converted without deciding something about behavior:

1. Name the problem and get clarification. Never pick an interpretation to satisfy the format.
2. If it cannot be clarified, the living specification concerned stays unmigrated. Unconfirmed behavior never enters `specs/`. Its conversion is not reported as verified, and it is not counted as done: see "Finishing".
3. If the answer would be a real change to established behavior, that is not migration. It goes through the regular lifecycle, with Hive's `specify` skill.

## Migrating living specifications

For each specification in the mapping:

1. **Check what Hive already holds.** The source stays in place by default, so a later or repeated migration can meet one that is already in `specs/`. Compare it with the source as in step 3:

   | The existing specification | Then |
   | --- | --- |
   | Can be verified to mean the same as the source | It is reported as already represented and is not modified |
   | Differs in meaning from the source | A collision |
   | Cannot reliably be shown to mean the same | A collision |

   A collision is reported. The user either leaves the source unmigrated, or resolves it through the regular activities; migration does not change existing Hive behavior.

   An ambiguity or a collision may have been settled in an earlier migration. Before asking, look whether the answer is established in `specs/`, `changes/` or other authoritative project knowledge. Where it is, use it, report it with where it comes from, and do not ask again; for a collision this means that the source stays unmigrated. Where it cannot be reconstructed, ask; an earlier decision is never presumed.
2. **Convert** the source into a living specification, within what "What a conversion may do" allows.
3. **Verify the conversion:**
   - compare every requirement, scenario and constraint of the source with the result: each is present with the same meaning, and the result holds nothing the source does not establish;
   - the result conforms to the format;
   - note anything that could not be represented faithfully.
4. **Write the file into `specs/`** only when the conversion is complete and verified. A specification that does not pass is corrected or stays out.

Specifications that keep their meaning and consistency only together, for example because one relies on terms or rules another defines, are one migration unit: they are converted, verified and written together. A partly converted group is never left in `specs/` when its consistency depends on the files still missing.

## Migrating pending changes

A pending change builds on a baseline: the living specifications its deltas target and, where it depends on another pending change, what that change's deltas introduce. A change is never presented as ready while part of its baseline is missing.

1. **Work out the mappings and the dependencies first,** for all pending changes in scope: which living specifications each builds on, and which other pending change. A source change can refer to behavior that only another pending change introduces, whether or not the source declares that.
2. **Migrate in that order:** the living specifications first, then prerequisites before the changes that depend on them. Dependencies are declared under `Depends on` in `idea.md`, one bullet per prerequisite, written `- <migrated folder name of the change>: <what is needed from it>`.
3. **Where a prerequisite is missing or not migrated, a dependency cannot be preserved, or its mapping cannot be established,** the change is either left unmigrated, with the reason reported, or migrated with the gap as an open question in its `idea.md`. It is never shown as ready.

Each change becomes `changes/<name>/` with the files and sections named in "What holds throughout". Where `changes/` already holds a change of that name, treat it as an existing living specification is treated: reported as already represented where its identity and equivalent content can be established reliably, a collision otherwise.

| The source holds | It becomes |
| --- | --- |
| The proposal: what, why, scope | `idea.md`: `What and why`, `Scope`, `Exclusions` |
| Changes to specifications | Delta specifications with Hive's operations, which name requirements and scenarios as the migrated living specifications name them, or as a declared prerequisite introduces them |
| Technical decisions | `design.md`, one decision each with its reason |
| Tasks and their state | `tasks.md`, see below |
| Dependencies on other changes | `Depends on`, by the migrated names |
| Recorded verification | `Evidence:` lines, or `Verification` in `idea.md` for a change without `tasks.md` |
| Unresolved questions | `Open Questions` of the artifact responsible for each |

### Removals

- A removal that the source explicitly establishes, such as a removal operation, is preserved.
- An omission whose meaning is uncertain is never read as a removal. When a source delta replaces a whole requirement and it is unclear whether a scenario was left out on purpose, that is an open question in the migrated change's `idea.md`.

### Preserving progress

Progress is preserved where it can be established reliably. An activity that was complete does not become unfinished merely because its artifacts were converted, and it does not count as complete merely because the source says so.

`None` is written under `Open Questions` of a migrated artifact only when all of this holds:

- the source activity was demonstrably complete; a completion marker of the source framework is evidence of that, not proof;
- the conversion kept all relevant information and its meaning;
- the migrated artifact does what it is there for: it covers its scope, every decision the source records is in it, no assumption that matters is unconfirmed and unrecorded, and it contradicts neither itself, nor the other artifacts of the change, nor the migrated specifications;
- no question is unresolved and no assumption has become invalid.

This checks the converted artifact. It does not repeat the activity that produced it, and it needs no new approval. A tension between the change and other knowledge of the project that the source did not raise was there before the migration and is not created by it: it is named in the account, for the user to take up, and does not make a completed artifact incomplete. It is the only case in which this skill writes `None`.

Otherwise `None` is not written, and what is missing or uncertain is a question under `Open Questions` of the responsible artifact, for its activity to take up. An activity that was complete in the source can still need clarification when its converted artifact does not meet Hive's requirements.

### Tasks

A ticked box in the source is not evidence. Every migrated task, done or still to do, needs a `Verify:` line that says how it is shown to be done, and a completed one needs an `Evidence:` line that says what was checked, how, what was observed and when.

- The `Verify:` line is taken from what the source establishes about how the task is checked. It is preserved where it exists.
- A task stays ticked when its completion is backed by evidence the source recorded, or by a check carried out during the migration. The `Evidence:` line says which of the two it is, and when.
- Where the completion of a task cannot be established reliably, the task is unticked, with a line `Reopened: <date>, <why>` in place of evidence.
- Where a way of verifying a task cannot be established from the source, the plan is incomplete: an open question in `tasks.md` says so, and Hive's `plan` skill takes it up.
- Neither a verification method nor evidence is invented to make a task look complete.

### Verifying a migrated change

As a living specification is verified, and in addition:

- every delta validates against the migrated living specifications, with the deltas of its declared prerequisites carried out: `python3 <path to hive.py> validate <name>`, with Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project, reports no problem. Where it cannot be run, "Tooling" in [specification-format.md](../../docs/specification-format.md) says what is done instead; tell the user.
- the operations have the same effect as the source's;
- dependencies and references point at what they pointed at before.

A mapping that is unresolved means the conversion of that change is not fully verified. It is not reported as verified.

## The source

- Source artifacts are removed only on the user's explicit decision. Ask once the migration of the part concerned is verified, not before.
- Cleanup covers only what was migrated and verified. Source content that is unmigrated, unresolved or excluded is not removed with it: permission to remove migrated artifacts is not permission to remove anything else. Where one source file holds both, say so and let the user decide about that file explicitly.
- No registry, draft directory or status of the migration is kept.

## Complete

The activity is complete when every source specification and pending change in scope is migrated and verified, or is left unmigrated by the user's explicit decision. An item with an unresolved ambiguity or mapping is not finished by itself: tell the user what would stay unmigrated and why, and let them decide whether the activity is concluded without it.

Then give the user the account of the migration. It is the record; no file is written for it:

- what was migrated, and where it is now;
- what was verified, and how;
- what could not be represented faithfully;
- what stays unmigrated, and why: the user's decision, an unresolved ambiguity, a collision, a source without authority;
- which migrated changes have open questions, and which skill takes each up.

Delete the session log if there is one. Say that the result is an ordinary change to the repository, to be reviewed in the Git diff and committed as the project does with any other; there is no separate approval. Recommend what comes next only where something follows: Hive's `next` skill for where the migrated changes stand, Hive's `bootstrap` skill for behavior the source did not establish. Start no other skill; when the user says to go on with another activity, continue with it in this session, from its own skill.

## When the session stops early

A large migration takes several sessions. What is in `specs/` and `changes/` is migrated and verified; nothing partial is left there. Keep a session log, `changes/<name>.hive-migrate.log.md`, where `<name>` says what is migrated, for example `changes/openspec.hive-migrate.log.md`, when a later session needs what the files do not hold: the mapping, what is still to convert, an ambiguity that waits for the user. [session-log.md](../../docs/session-log.md) says how it is written.

## Not part of this activity

- Deciding, completing or correcting behavior. That is Hive's `specify` skill.
- Establishing behavior from code or other evidence. That is Hive's `bootstrap` skill.
- Checking whether the software satisfies the migrated specifications, beyond what preserving the progress of a pending change needs. Migration converts the representation.
