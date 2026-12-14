# Specification format

How Hive's behavioral specifications are written. There are two kinds:

- A **living specification** describes behavior that is true now. It is permanent.
- A **delta specification** describes what one change does to that behavior. It belongs to the change and disappears with it once the change has been consolidated into the living specification.

Both describe business behavior: what the system does and which business constraints apply. They do not describe classes, storage, frameworks or algorithms, unless such a constraint is itself a requirement. They carry no discussion history, no implementation rationale and no references to engineering guides.

Neither kind has an `Open Questions` section. An unresolved question about behavior belongs under `Open Questions` in the `idea.md` of the change.

## Living specifications

One Markdown file per capability under `specs/`, for example `specs/clubs/lifecycle.md`. Domain folders are optional.

```markdown
# <Capability>

## Purpose
<One or two sentences on what the capability is for.>

## Requirements

### Requirement: <name>
The system SHALL <normative statement>.

#### Scenario: <name>
- **GIVEN** <precondition, when needed>
- **WHEN** <trigger>
- **THEN** <outcome>
```

- **Requirement.** The heading `### Requirement: <name>` is followed by a normative statement. The statement uses SHALL or MUST, or their negations, in capitals, with the meaning defined in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).
- **Scenario.** Every requirement has at least one scenario, under the heading `#### Scenario: <name>`. The steps are Markdown bullets that start with a keyword from the [Gherkin](https://cucumber.io/docs/gherkin/reference/) vocabulary in bold: `**GIVEN**` for a precondition, only when one is needed; `**WHEN**` for the trigger; `**THEN**` for the outcome; `**AND**` to continue the step before it.
- **Names are the identity.** A requirement is identified by its capability and its name, a scenario by its requirement and its name. There are no IDs. A requirement name is unique within its capability, a scenario name within its requirement.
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
- **Added requirement.** Written in full, like in a living specification, with its scenarios under plain `#### Scenario:` headings. Its name is not yet used in the capability.
- **Modified requirement.** Holds only what changes:
  - the new statement in full, only when the statement changes;
  - `#### ADDED Scenario:` with the steps of a new scenario;
  - `#### MODIFIED Scenario:` with the full new steps, which replace all steps of the existing scenario;
  - `#### RENAMED Scenario:` with the new name;
  - `#### REMOVED Scenario:` with the reason.

  Every scenario heading inside a modified requirement carries one of these operations. Scenarios that are not listed stay as they are.
- **Renamed requirement or scenario.** The heading gives the existing name, the `**To**:` line the new one. A rename changes the name only. An item that is renamed and also changed is listed under both operations, with its existing name both times.
- **Removed requirement.** Removed together with all its scenarios. The reason says why the behavior goes away.
- **Modified Purpose.** `## MODIFIED Purpose` holds the full new Purpose of an existing capability and replaces the old one completely. Without it the Purpose stays as it is. A plain `## Purpose` is not allowed in a delta for an existing capability.
- **Title.** A delta does not change the title of an existing capability.
- **New capability.** The delta starts with the title `# <Capability>` and a plain `## Purpose`, followed by `## ADDED Requirements`. The title is always written out; it is never derived from the file name or the folder.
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

### Removing a capability

A whole capability is removed only by an explicit operation. Removing its last requirement without that operation is not allowed.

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
- a plain `## Purpose` in a delta for an existing capability;
- a delta that removes the last requirement of a capability without `## REMOVED Capability`.

A capability removal deletes the living specification file, and only after every validation and conflict check has passed. It is not carried out, and the file stays unchanged, when:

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
