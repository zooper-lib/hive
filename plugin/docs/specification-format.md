# Specification format

How Hive's specifications are written and organized. There are two kinds:

- A **living specification** describes behavior that is true now. It is permanent.
- A **delta specification** describes what one change does to that behavior. It belongs to the change and disappears with it once the change has been consolidated into the living specification.

Both describe what the product does for the people who use it, and which business constraints and qualities hold. They do not describe classes, storage, frameworks or algorithms, unless such a constraint is itself a requirement. They carry no discussion history, no reasons for the implementation and no references to engineering guides.

Neither kind has an `Open Questions` section. An unresolved question about behavior belongs under `Open Questions` in the `idea.md` of the change.

## What a specification is

A specification is a cohesive unit of product intent: organized around one meaningful subject and containing the requirements that define it. Each is one Markdown file under `specs/`.

- **Subject.** A capability is one such subject. A business concept, a process, a lifecycle, rules that several areas share, and a cross-cutting or quality requirement such as accessibility or data retention are others. Behavior is not put under a capability merely to have a place.
- **Quality.** A quality that the people using the software or the business rely on can be a requirement. How it is achieved is not part of it.
- **Size.** There is no limit on the size of a specification, the number of its requirements and scenarios, or the depth of directories, and none of them is by itself a reason to divide behavior differently. Cohesion, a common purpose, a clear responsibility, being found and staying easy to maintain decide.

## Organization

The collection in `specs/` starts with single files and grows with the product. It needs no setup, no configuration and no decision about an organization when a project starts.

- **Where behavior belongs.** In the existing specification whose subject covers it, and in a new one where no existing subject does. The subjects are those of the product. They follow neither the modules and services of the software nor its folders.
- **Directories** only organize. Where specifications belong together and are found more easily as a group, a new one can be placed in a directory for them, at any depth. A directory has no definition file and no meaning of its own.
- **Growing.** When the subject of a specification turns out to have neighbors, they are created beside it: `specs/orders/fulfillment.md` beside `specs/orders.md`. The existing file stays where it is, with its content. No activity moves, splits or merges existing specifications to make room.
- **Names of files and directories** are lowercase kebab-case and do not repeat what the path already says: `orders/lifecycle.md`, not `orders/order-lifecycle.md`.
- **Titles.** A specification has a meaningful title in natural language, a requirement a short descriptive one. The title of a scenario names the concrete situation.
- **Language.** New specifications are written in the language of the existing ones.

```text
specs/
  orders.md
  orders/
    fulfillment.md
  payments/
    refunds.md
  accessibility.md
```

These are defaults. What a project does differently comes first, in this order:

1. A convention for organizing specifications that is stated in the project's agent instructions, or in a document they refer to, applies in place of the default it overrides.
2. Where none is stated and the existing specifications follow a coherent structure, new ones fit into it.
3. An inconsistent structure is not a convention. New specifications follow the defaults, and the existing ones stay as they are.

Conventions concern organization only. What this format or the integrity of the specifications requires, such as a scenario for every requirement, holds in every project.

### One definition per rule

A product rule is defined once, in the specification whose subject it is. Where other behavior rests on it, the requirement says in plain words how the rule applies and names its definition by title and path. It does not repeat the rule:

```markdown
### Requirement: Account deletion
The system SHALL delete the personal data of a closed account within the period that `Deleted personal data` in `specs/privacy/data-retention.md` sets.
```

A new rule that applies to several subjects is defined in the specification whose subject it is, and the others refer to it. Where an existing rule is found defined in more than one place, the user can be told; the definitions are not cleaned up on the way.

## Living specifications

```markdown
# <Title>

## Purpose
<One or two sentences on what the subject is and what the specification is for.>

## Requirements

### Requirement: <name>
The system SHALL <normative statement>.

**Rationale:** <the lasting reason, only where one is established>

#### Scenario: <name>
- **GIVEN** <precondition, when needed>
- **WHEN** <trigger>
- **THEN** <outcome>
```

- **Requirement.** The heading `### Requirement: <name>` is followed by a normative statement. The statement uses SHALL or MUST, or their negations, in capitals, with the meaning defined in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).
- **Scenario.** Every requirement has at least one scenario, under the heading `#### Scenario: <name>`. The steps are Markdown bullets that start with a keyword from the [Gherkin](https://cucumber.io/docs/gherkin/reference/) vocabulary in bold: `**GIVEN**` for a precondition, only when one is needed; `**WHEN**` for the trigger; `**THEN**` for the outcome; `**AND**` to continue the step before it.
- **Rationale.** Optional, between the statement and the first scenario; see below.
- **Names are the identity.** A requirement is identified by its specification and its name, a scenario by its requirement and its name. There are no IDs. A requirement name is unique within its specification, a scenario name within its requirement.
- No other section is mandatory.

Example, `specs/clubs/lifecycle.md`:

```markdown
# Club lifecycle

## Purpose
How a club is archived and deleted, and who may do it.

## Requirements

### Requirement: Club archiving
The system SHALL allow an owner of a club to archive it.

#### Scenario: Owner archives an active club
- **WHEN** an owner of the club archives an `Active` club
- **THEN** the club transitions to `Archived`

### Requirement: Club deletion
The system SHALL allow an owner of a club to delete it at any time.

#### Scenario: Owner deletes a club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed
```

### Rationale

A rationale says why a requirement exists, for whoever changes it later: it shows what a change would give up. It explains and never binds.

```markdown
### Requirement: Order cancellation
The system SHALL allow a customer to cancel an order within 30 minutes of placing it.

**Rationale:** Customers need an opportunity to correct an accidental purchase before the order is processed.
```

- **Only an established reason of lasting value.** The user or the project's knowledge states it, and it helps a later change to keep the intent. Where no reason is established, or it would only repeat the requirement, there is no rationale, and nobody is asked for one merely to fill it in.
- **None is inferred from the implementation** when existing behavior is written down from what the code does. A reason that the source of a migration establishes is preserved.
- **Nothing binding.** Where a reason implies something the software has to do beyond the requirement, that is written as a requirement if it is already agreed, and is otherwise an open question for the user.
- **Not the reason for a change.** Why something is changed or removed now stays with the change, under `**Reason**` or in `idea.md`. A rationale is no history.
- **A change that goes against a rationale** is raised with the user before it is written. Once they have decided with that in view, the rationale does not stand in its way.

## Delta specifications

A delta sits inside the change, at the path of the living specification it changes: `changes/restrict-club-deletion/specs/clubs/lifecycle.md` changes `specs/clubs/lifecycle.md`.

A delta states only what changes. Every intended change to the living specification is written as an operation; anything no operation targets stays as it is.

<!-- same: delta-template -->
```markdown
## MODIFIED Purpose
<full new Purpose, only when the Purpose changes>

## ADDED Requirements

### Requirement: <name>
<full requirement with its scenarios>

## MODIFIED Requirements

### Requirement: <existing name>
<new statement, only when the statement itself changes>

#### ADDED Scenario: <name>
<steps>

#### MODIFIED Scenario: <existing name>
<full new steps>

#### RENAMED Scenario: <existing name>
**To**: <new name>

#### REMOVED Scenario: <existing name>
**Reason**: <why>

## RENAMED Requirements

### Requirement: <existing name>
**To**: <new name>

## REMOVED Requirements

### Requirement: <existing name>
**Reason**: <why>
```
<!-- /same: delta-template -->

- **Existing names.** Every operation on an existing requirement or scenario names it exactly as it stands in the living specification before this delta is consolidated. This holds for `MODIFIED`, `RENAMED` and `REMOVED` at both levels, also when the same item is renamed in this delta. The order in which operations are written or carried out therefore does not matter. When the change depends on another change, the living specification meant here is the one that results once that prerequisite is consolidated: the delta may name a requirement or scenario the prerequisite adds, and uses the new name of one the prerequisite renames.
- **Added requirement.** Written in full, like in a living specification, with its scenarios under plain `#### Scenario:` headings. Its name is not yet used in the specification.
- **Modified requirement.** Holds only what changes:
  - the new statement in full, only when the statement changes. The rationale belongs to the statement and is replaced with it: a rationale that still applies is repeated after the new statement, and one that no longer does is replaced by the established new reason or left out. A lost rationale is not reported when the delta is validated. Without a new statement the rationale stays as it is;
  - `#### ADDED Scenario:` with the steps of a new scenario;
  - `#### MODIFIED Scenario:` with the full new steps, which replace all steps of the existing scenario;
  - `#### RENAMED Scenario:` with the new name;
  - `#### REMOVED Scenario:` with the reason.

  Every scenario heading inside a modified requirement carries one of these operations. Scenarios that are not listed stay as they are.
- **Renamed requirement or scenario.** The heading gives the existing name, the `**To**:` line the new one. A rename changes the name only. An item that is renamed and also changed is listed under both operations, with its existing name both times.
- **Removed requirement.** Removed together with all its scenarios. The reason says why the behavior goes away.
- **Modified Purpose.** `## MODIFIED Purpose` holds the full new Purpose of an existing specification and replaces the old one completely. Without it the Purpose stays as it is. A plain `## Purpose` is not allowed in a delta for an existing specification.
- **Title.** A delta does not change the title of an existing specification.
- **New specification.** The delta starts with the title `# <Title>` and a plain `## Purpose`, followed by `## ADDED Requirements`. The title is always written out; it is never derived from the file name or the folder.
- A section without entries is left out.

Example, a delta for the living specification above:

```markdown
## ADDED Requirements

### Requirement: Club restoration
The system SHALL allow an owner of a club to restore it from the archive.

#### Scenario: Owner restores an archived club
- **WHEN** an owner of the club restores an `Archived` club
- **THEN** the club transitions to `Active`

## MODIFIED Requirements

### Requirement: Club deletion
The system SHALL allow an owner of a club to delete it only while it is archived.

#### MODIFIED Scenario: Owner deletes a club
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed

#### ADDED Scenario: Owner tries to delete an active club
- **WHEN** an owner of the club tries to delete an `Active` club
- **THEN** the deletion is refused
- **AND** the club stays `Active`
```

`Club archiving` is not mentioned, so it stays as it is.

### Removing a specification

A whole specification is removed only by an explicit operation. Its keyword is `## REMOVED Capability`, whatever the subject of the specification is. Removing the last requirement without that operation is not allowed.

```markdown
## REMOVED Capability
**Reason**: <why>

## REMOVED Requirements

### Requirement: <existing name>
**Reason**: <why>
```

- The delta has exactly one `## REMOVED Capability` section with its reason.
- `## REMOVED Requirements` lists every requirement of the living specification, each with its reason.
- The delta holds no other operations.

## Consolidation

When the change is consolidated, each operation is carried out on the living specification: added requirements and scenarios are appended, modified statements, steps and Purposes are replaced, renamed requirements and scenarios get their new name, removed requirements and scenarios are deleted. The living specification holds the resulting behavior only: no operation keywords and no reasons.

- An added requirement is appended after the last requirement, an added scenario after the last scenario of its requirement, each in the order the delta lists them.
- Everything no operation targets stays exactly as it is, down to its spacing: the other requirements and scenarios, and any further section of the file.

A delta that does not fit the living specification is reported, never silently resolved, both when it is validated and when it is consolidated. This covers:

- a named requirement or scenario that does not exist;
- operations that contradict each other, such as removing and modifying the same requirement;
- a reference that could mean more than one item;
- two items that would end up with the same name;
- a plain `## Purpose` in a delta for an existing specification;
- a delta that removes the last requirement of a specification without `## REMOVED Capability`.

The removal of a specification deletes its file, and only after every validation and conflict check has passed. It is not carried out, and the file stays unchanged, when:

- a requirement of the living specification is not listed, or a listed one is unknown or listed twice;
- the delta holds other operations;
- the file holds content the delta does not account for.

### A delta that depends on another change

A change can declare that it depends on other changes: under `Depends on` in its `idea.md`, one bullet per prerequisite, `- <folder name of the other change>: <the behavior this change builds on>`. Until those prerequisites are consolidated, its delta is validated against the projected state: the living specification with the deltas of the declared prerequisites carried out, each prerequisite's own prerequisites first.

- Only declared prerequisites contribute to the projected state. Other pending changes are never treated as established behavior.
- The projected state exists only for validation. It is not written down anywhere and changes no living specification.
- When the dependencies form a cycle, or the deltas of the prerequisites conflict with each other, there is no projected state. This is reported.
- At consolidation the prerequisites must already be consolidated. The delta is then validated again, against the living specification as it stands.

## Tooling

Validation, the projected state and consolidation are carried out by a script that comes with Hive, `scripts/hive.py` beside this `docs/` folder. It needs Python 3.8 or later and nothing else. Run it from the root of the project:

| Command | Does |
| --- | --- |
| `python3 <hive>/scripts/hive.py validate <change>` | Says for each delta of the change whether it fits the projected state, and lists every problem named under [Consolidation](#consolidation). With `--living` it validates against the living specifications only, as consolidation does |
| `python3 <hive>/scripts/hive.py project <change>` | Prints each specification the change targets as it will stand with the declared prerequisites and the change carried out. With `--base`: as it stands before the change. Writes nothing |
| `python3 <hive>/scripts/hive.py consolidate <change>` | Carries every delta of the change out on `specs/`: all of them, or none. Refuses while an entry stands under `Depends on` or a delta does not fit the living specifications. With `--dry-run` it names the files it would create, change or delete. It touches nothing outside `specs/` |
| `python3 <hive>/scripts/hive.py related [<change>] [--term <text>]` | Lists the places in the other pending changes that name what the change's deltas alter, or a text given with `--term`, which can be repeated. They are places to read, not effects: the skill that runs it reads them and decides for each change whether it is affected |
| `python3 <hive>/scripts/hive.py status [<change>]` | Reports what the artifacts say about each change: its files, open questions, tasks, evidence and dependencies. Hive keeps no status of its own; progress is read from the artifacts |

`<hive>` is the folder that holds this document's `docs/` folder. The script ends with status 0 when the operation was done or everything fits, 1 when it found and reported a problem, and 2 when it could not run the command, for example because the change does not exist.

The script carries out and reports. It decides nothing about behavior, and what it reports is settled as the skill that ran it describes.

### Where the script cannot be run

Where Python 3 is missing or the script fails to start, the operation is carried out by hand from this document, and the user is told that it was done by hand.

- **Validation:** build the state the delta is validated against, then check the delta for each problem listed under [Consolidation](#consolidation).
- **Consolidation:** work out the full resulting text of every living specification before writing any of them, and note what each file holds now. Write them. Then compare each with its delta: every operation was carried out, nothing else in the file changed, no operation keyword and no reason is left, and every specification the change does not target is untouched. If one of these does not hold, put every file back to what was noted and report it.
