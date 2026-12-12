---
name: migrate
description: Migration of specifications - converts authoritative specifications and their pending changes from another format or framework into Hive's format without changing what they mean. Use when a project that adopts Hive already works by established specifications, such as OpenSpec, Gherkin, business rules in prose or user stories with acceptance criteria, for all of them or for a selected part.
---

# Hive: migrate

Bringing specifications a team already works by into Hive. Established behavior keeps its meaning and gets a new representation: living specifications in `specs/`, and pending changes in `changes/` with their artifacts and their actual progress.

Migration restructures and may reformulate. It never reinterprets, and it never decides behavior. That is why its result goes directly into `specs/`: nothing about the behavior is new. Whatever cannot be converted without a new decision is not converted.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): where things live, the files of a change and their sections, open questions, relationships between changes.
- [specification-format.md](../../docs/specification-format.md): how living and delta specifications are written and validated.
- [verification.md](../../docs/verification.md): what it takes to show that a conversion preserved the meaning.
- [questioning.md](../../docs/questioning.md): how ambiguities are worked through with the user.
- [session-log.md](../../docs/session-log.md): the log of this activity, `changes/<name>.hive-migrate.log.md`, where `<name>` says what is migrated, for example `changes/openspec.hive-migrate.log.md`.

Read when it becomes relevant:

- [knowledge-discovery.md](../../docs/knowledge-discovery.md), when the source has to be found, or the project's knowledge is needed to understand what a source statement establishes.
- [personas.md](../../docs/personas.md) and the definition of a persona, when one is brought in.

Having read a document is not the same as applying it. The steps below say where each procedure is carried out.

## Who takes part

There is no lead. When it takes knowledge of the domain to judge whether a conversion keeps the established meaning, bring in Priya (Product Owner, [definition](../../docs/personas/priya.md)) for that point, and read the definition then. She judges whether the meaning is preserved. She does not reinterpret it.

## Starting

1. **Establish the source and the scope** with the user: which specifications, where they are, and which part is migrated now. Everything at once, selected capabilities or areas, one part after another, and living specifications together with their pending changes are all possible. To continue an earlier migration, resume from its log as [session-log.md](../../docs/session-log.md) describes.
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
4. **Lay out the mapping:** which source specification becomes which capability file in `specs/`, and which pending change becomes which folder in `changes/`. Capabilities may be cut differently from the source where the meaning stays the same. Put the mapping to the user where it is not evident.

Keep the mapping and the progress in the session log as the work goes. A migration has no artifact of its own, and that a source file still exists says nothing about whether it was migrated.

## What a conversion may do

| It may | It never |
| --- | --- |
| Extract requirements that the source explicitly establishes from prose | Introduces a business rule |
| Derive scenarios from an existing behavioral rule | Invents behavior that is missing |
| Restructure requirements and capabilities | Resolves an ambiguity of the source on its own |
| Normalize terminology and formatting where the meaning stays the same | Removes a requirement, a scenario or a constraint silently |
| Translate equivalent operations between specification formats | Changes the scope or the meaning of a specification |

- **Deriving is not inventing.** A derived scenario says exactly what the source says, with its conditions, exceptions and constraints, and no more.
  - "Only club owners may archive a club" makes ownership a necessary condition. A scenario in which someone who is not an owner is refused may be derived from it.
  - It does not establish that every owner may archive every club; further conditions may apply. A scenario in which an owner succeeds is derived only where the source establishes that too.
  - A necessary condition never becomes a sufficient one, and no guarantee is added that the source does not give. An error message, a status code or a further authorization condition that the source does not establish would be new behavior.
- A requirement without written scenarios can still be migrated faithfully: its scenarios are derived from what its statement establishes. Where a scenario the format requires cannot be derived without adding meaning, that is an ambiguity; see below.
- The normative keywords of [specification-format.md](../../docs/specification-format.md) express obligations, and only an obligation of the source is written with them.
- **A recommendation stays unmigrated.** What the source only recommends cannot be represented in a living specification. It is neither turned into an obligation nor dropped silently: it stays in the source, and the report names it.
  - Mandatory behavior that gives someone a choice is not a recommendation. "A member may bring a guest" obliges the system to allow it, and it is migrated.
  - If the user clarifies that the source meant an established obligation, it is migrated as one. Making a real recommendation binding now is a change of behavior, for Hive's `specify` skill.
  - What is migrated without the recommendation must still say what the source says. Where a related requirement would be misread without it, that is an ambiguity; see below.

### When the source is ambiguous or incomplete

Where a source statement cannot be converted without deciding something about behavior:

1. Name the problem and get clarification, as [questioning.md](../../docs/questioning.md) describes. Never pick an interpretation to satisfy the format.
2. If it cannot be clarified, the living specification concerned stays unmigrated. Unconfirmed behavior never enters `specs/`. Its conversion is not reported as verified, and it is not counted as done: see "Finishing".
3. If the answer would be a real change to established behavior, that is not migration. It goes through the regular lifecycle, with Hive's `specify` skill.

## Migrating living specifications

For each capability in the mapping:

1. **Check what Hive already holds.** The source stays in place by default, so a later or repeated migration can meet a capability that is already in `specs/`. Compare it with the source as in step 3:

   | The existing specification | Then |
   | --- | --- |
   | Can be verified to mean the same as the source | It is reported as already represented and is not modified |
   | Differs in meaning from the source | A collision |
   | Cannot reliably be shown to mean the same | A collision |

   A collision is reported. The existing specification is never overwritten and never merged automatically. The user either leaves the source unmigrated, or resolves it through the regular activities; migration does not change existing Hive behavior.

   An ambiguity or a collision may have been settled in an earlier migration. Before asking, look whether the answer is established in `specs/`, `changes/` or other authoritative project knowledge. Where it is, use it, report it with where it comes from, and do not ask again; for a collision this means that the source stays unmigrated. Where it cannot be reconstructed, ask; an earlier decision is never presumed.
2. **Convert** the source into a living specification in the format of [specification-format.md](../../docs/specification-format.md), within what "What a conversion may do" allows.
3. **Verify the conversion** as [verification.md](../../docs/verification.md) describes:
   - compare every requirement, scenario and constraint of the source with the result: each is present with the same meaning, and the result holds nothing the source does not establish;
   - the result conforms to the format;
   - note anything that could not be represented faithfully.
4. **Write the file into `specs/`** only when the conversion is complete and verified. A specification that does not pass is corrected or stays out. `specs/` never holds a partial or unverified conversion when a session stops.

Specifications that keep their meaning and consistency only together, for example because one relies on terms or rules another defines, are one migration unit: they are converted, verified and written together. A partly converted group is never left in `specs/` when its consistency depends on the files still missing.

## Migrating pending changes

A pending change builds on a baseline: the living specifications its deltas target and, where it depends on another pending change, what that change's deltas introduce. A change is never presented as ready while part of its baseline is missing.

1. **Work out the mappings and the dependencies first,** for all pending changes in scope: which living specifications each builds on, and which other pending change. A source change can refer to behavior that only another pending change introduces, whether or not the source declares that.
2. **Migrate in that order:** the living specifications first, then prerequisites before the changes that depend on them. Dependencies are declared under `Depends on` as [artifacts.md](../../docs/artifacts.md) describes, by the migrated names.
3. **Where a prerequisite is missing or not migrated, a dependency cannot be preserved, or its mapping cannot be established,** the change is either left unmigrated, with the reason reported, or migrated with the gap as an open question in its `idea.md`. It is never shown as ready.

Each change becomes `changes/<name>/` with the files and sections [artifacts.md](../../docs/artifacts.md) defines. Where `changes/` already holds a change of that name, treat it as an existing living specification is treated: reported as already represented where its identity and equivalent content can be established reliably, a collision otherwise.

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
- the migrated artifact meets what "The final review" in [artifacts.md](../../docs/artifacts.md) requires of it;
- no question is unresolved and no assumption has become invalid.

This checks the converted artifact. It does not repeat the activity that produced it, and it needs no new approval. It is the only case in which this skill writes `None`.

Otherwise `None` is not written, and what is missing or uncertain is a question under `Open Questions` of the responsible artifact, for its activity to take up. An activity that was complete in the source can still need clarification when its converted artifact does not meet Hive's requirements.

### Tasks

A ticked box in the source is not evidence. Every migrated task, done or still to do, needs a way of verifying it, and a completed one needs valid evidence, as [artifacts.md](../../docs/artifacts.md) and [verification.md](../../docs/verification.md) define.

- The `Verify:` line is taken from what the source establishes about how the task is checked. It is preserved where it exists.
- A task stays ticked when its completion is backed by evidence the source recorded, or by a check carried out during the migration. The `Evidence:` line says which of the two it is, and when.
- Where the completion of a task cannot be established reliably, the task is unticked with a `Reopened:` line that says so.
- Where a way of verifying a task cannot be established from the source, the plan is incomplete: an open question in `tasks.md` says so, and Hive's `plan` skill takes it up.
- Neither a verification method nor evidence is invented to make a task look complete.

### Verifying a migrated change

As a living specification is verified, and in addition:

- every delta validates against the migrated living specifications, with the deltas of its declared prerequisites carried out: `python3 <path to hive.py> validate <name>`, with Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project, reports no problem. Where it cannot be run, "Tooling" in [specification-format.md](../../docs/specification-format.md) says what is done instead.
- the operations have the same effect as the source's;
- dependencies and references point at what they pointed at before.

A mapping that is unresolved means the conversion of that change is not fully verified. It is not reported as verified.

## The source

- The source stays unchanged. Migrating and cleaning up are separate matters.
- Source artifacts are removed only on the user's explicit decision. Ask once the migration of the part concerned is verified, not before.
- Cleanup covers only what was migrated and verified. Source content that is unmigrated, unresolved or excluded is not removed with it: permission to remove migrated artifacts is not permission to remove anything else. Where one source file holds both, say so and let the user decide about that file explicitly.
- No registry, draft directory or status of the migration is kept. The session log holds the working context and is temporary.

## Finishing

The activity is complete when every source specification and pending change in scope is migrated and verified, or is left unmigrated by the user's explicit decision. An item with an unresolved ambiguity or mapping is not finished by itself: tell the user what would stay unmigrated and why, and let them decide whether the activity is concluded without it. A large migration takes several sessions; when a session stops, the last log entry says where to resume.

When it is complete:

1. Give the user the account of the migration, as "Reporting" in [verification.md](../../docs/verification.md) and "Completing an activity" in [communication.md](../../docs/communication.md) describe. It is the record; no file is written for it:
   - what was migrated, and where it is now;
   - what was verified, and how;
   - what could not be represented faithfully;
   - what stays unmigrated, and why: the user's decision, an unresolved ambiguity, a collision, a source without authority;
   - which migrated changes have open questions, and which skill takes each up.
2. End the session log as [session-log.md](../../docs/session-log.md) describes.
3. Say that the result is an ordinary change to the repository, to be reviewed in the Git diff and committed as the project does with any other. There is no separate approval.
4. Recommend what comes next only where something follows: Hive's `next` skill for where the migrated changes stand, Hive's `bootstrap` skill for behavior the source did not establish. Do not start another skill.

## Not part of this activity

- Deciding, completing or correcting behavior. That is Hive's `specify` skill.
- Establishing behavior from code or other evidence. That is Hive's `bootstrap` skill.
- Changing or merging specifications Hive already holds.
- Converting archived changes of the source.
- Checking whether the software satisfies the migrated specifications, beyond what preserving the progress of a pending change needs. Migration converts the representation.
