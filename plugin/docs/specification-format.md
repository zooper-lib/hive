# Specification format

How Hive's specifications are written and organized. A specification is written in one of two forms:

- A **living specification** states what is established now. It is permanent.
- A **delta specification** states what one change does to that. It belongs to the change and disappears with it once the change has been consolidated into the living specification.

Every specification states intent of one kind. A **product specification** says what the product does for the people who use it, and which business constraints and qualities hold. It does not describe classes, storage, frameworks or algorithms, unless one of them is itself what the product provides or requires. A **technical specification** says which technical decisions and properties have to hold. [The two kinds of intent](#the-two-kinds-of-intent) tells them apart.

Specifications of both kinds, in both forms, carry no discussion history, no reasons for the implementation and no references to engineering guides, and have no `Open Questions` section. An unresolved question about behavior belongs under `Open Questions` in the `idea.md` of the change, one about a technical requirement in its `design.md`.

## The two kinds of intent

A requirement is classified by what it defines:

| Kind | The requirement says | Collection |
| --- | --- | --- |
| **Product intent** | What the product provides, does, guarantees or requires of its surroundings | `specs/product/` |
| **Technical intent** | How the product is technically realized, or which technical property must be preserved | `specs/technical/` |

Who imposed a requirement and who may change it do not matter for its kind, and nothing marks a requirement as imposed or as chosen.

| Case | Product intent | Technical intent |
| --- | --- | --- |
| A guarantee and how it is met | Customer data are stored only in the EU | Production runs in one named region. Each is a requirement of its own, in a specification of its kind |
| A technology that a customer, a contract or a regulation requires the software to be built with | None | The named framework or algorithm, as if the project had chosen it |
| A technology that is what the recipient is handed or works against | A container image for a customer's operators, a plugin for a coding agent, promised compatibility with a named database, the published interface of a library | How the team ships on its own infrastructure |
| What the software needs of where it runs | What its users have to provide, such as a runtime of a minimum version | That it uses no library beyond that runtime |

**Where the kind is not evident,** ask whether the requirement can be stated without saying how the software is made. A product requirement can. This helps and is no criterion. Where both kinds stay justified and the choice makes a material difference, it is discussed with the user.

### Several products or capabilities

A project can specify more than one product or capability, tooling that only the project itself uses included. A requirement is then classified with regard to the one it specifies: what that one provides, does, guarantees or requires of its surroundings is product intent, how it is technically realized is technical intent. Nothing marks which one a specification belongs to. Its subject and its Purpose say it.

- **Whether something is specified in its own right,** such as the tooling a product is built or verified with, is the project's decision. It follows neither from the wording of a requirement, nor from the code, nor from whether the project's users receive the thing. It helps to ask whether the project has an interest of its own in defining and preserving what the capability provides, beyond its role as a means for another product. This is no criterion either. Where it is not evident and the choice makes a material difference, it is discussed with the user.
- **A capability specified in its own right that another product is also realized with** keeps its own product intent. That the other product is realized with it is technical intent of that other product.
- **A means that is not specified in its own right,** such as a deployment pipeline, has no product intent. A requirement on it is technical intent of the product it serves, and only where the project established it as a lasting one. Everything else about it is a detail of the implementation, and no requirement is written for it.

### What makes a statement a requirement

A statement of either kind is written as a requirement only when both hold:

1. **The software can fail to meet it.** Closing a change could find it unmet, by a check or by reading. The software is everything of it that matters for the statement: code, tests, infrastructure, deployment and build configuration.
2. **The project decided that it holds beyond the change that introduces it.**

| Statement | Where it belongs |
| --- | --- |
| An ordinary rule on how people or agents work on the project: when to run the checks, when to commit, when to ask | The project's agent instructions |
| A description of how the system currently works, which binds nothing | The project's documentation |
| A preference the software cannot fail to meet | In no specification |
| Something the code happens to do, without anybody having decided that it stays so | In no specification from that alone. Code shows what is, not what was decided |

**Instructions can be an implementation.** Where a project specifies a capability in its own right and a skill, a guide or a standard carries it out, what the capability has to achieve can be a requirement, whether a person or an agent does it. What tells it from a rule about conduct is what is being specified: not who carries it out, and not whether a check can decide it.

### Intent and implementation

The living specifications of both kinds are the authoritative statement of what is intended. The implementation is what actually is, and may depart from it.

- A requirement stands when the software does not meet it. No specification is adjusted to what the software does without a decision to change the requirement.
- That a requirement stands in `specs/` says that it is established. It does not say that the software meets it.

## What a specification is

A specification is a cohesive unit of intent of one kind: organized around one meaningful subject and containing the requirements that define it. Each is one Markdown file in one of the two collections.

- **Subject of a product specification.** A capability is one such subject. A business concept, a process, a lifecycle, rules that several areas share, and a cross-cutting or quality requirement such as accessibility or data retention are others. Behavior is not put under a capability merely to have a place.
- **Subject of a technical specification.** Any cohesive technical subject, such as a concern that holds across the software, a single component of the system, or the technical realization of an area of the product. These are examples. No set of subjects is prescribed.
- **Quality.** A quality that the people using the software or the business rely on can be a product requirement. How it is achieved is not part of it.
- **Size.** There is no limit on the size of a specification, the number of its requirements and scenarios, or the depth of directories, and none of them is by itself a reason to divide behavior differently. Cohesion, a common purpose, a clear responsibility, being found and staying easy to maintain decide.

### Scope of a requirement

A requirement makes sufficiently clear what it applies to and where that ends. Where it holds for less than its subject, it says so: SQLite for the storage of offline notes, not for all local persistence.

- The scope is read from what the requirement says. It does not follow from where the file lies, and no metadata such as a pattern of file paths is needed for it.
- This holds for requirements written earlier as well. Nobody goes through the existing ones for it. Where work meets one whose scope is materially unclear for that work, the user is told and it is settled as an open point about that requirement. It is not silently read one way.

## Organization

The living specifications stand in two collections, `specs/product/` and `specs/technical/`. A change holds its deltas in the same two directories under its own `specs/`.

- **The first part of the path below `specs/` says the kind, and nothing else does:** not the title, not the ID and no marker in the file. The two directories are the only ones with a meaning. One named `product` or `technical` further down is an ordinary directory.
- **A collection that is not needed yet** need not exist. Its directory is created with its first specification.
- **A specification directly under `specs/` or in another directory there has no kind.** The user is told, and no activity moves it on the way.

Each collection starts with single files and grows with the product. It needs no setup, no configuration and no decision about an organization when a project starts. What follows holds within each of the two:

- **Where a requirement belongs.** In the collection of its kind, and there in the existing specification whose subject covers it, or in a new one where no existing subject does.
- **Subjects and the structure of the code.** The subjects of product specifications are those of the product. They follow neither the modules and services of the software nor its folders. A technical specification can follow an architectural boundary where that is its subject, such as a component of the system. It does not mirror the codebase for its own sake and does not describe how a module works.
- **Directories** only organize. Where specifications belong together and are found more easily as a group, a new one can be placed in a directory for them, at any depth. Such a directory has no definition file and no meaning of its own.
- **Growing.** When the subject of a specification turns out to have neighbors, they are created beside it: `specs/product/orders/fulfillment.md` beside `specs/product/orders.md`. The existing file stays where it is, with its content. No activity moves, splits or merges existing specifications to make room.
- **Names of files and directories** are lowercase kebab-case and do not repeat what the path already says: `orders/lifecycle.md`, not `orders/order-lifecycle.md`.
- **Titles.** A specification has a meaningful title in natural language, a requirement a short descriptive one. The title of a scenario names the concrete situation.
- **Language.** New specifications are written in the language of the existing ones.

```text
specs/
  product/
    orders.md
    orders/
      fulfillment.md
    payments/
      refunds.md
    accessibility.md
  technical/
    offline-storage.md
```

The two collections are part of the format. The rest are defaults. What a project does differently comes first, in this order:

1. A convention for organizing specifications that is stated in the project's agent instructions, or in a document they refer to, applies in place of the default it overrides.
2. Where none is stated and the existing specifications follow a coherent structure, new ones fit into it.
3. An inconsistent structure is not a convention. New specifications follow the defaults, and the existing ones stay as they are.

Conventions concern organization within each collection only. What this format or the integrity of the specifications requires, such as a normative statement with SHALL or MUST for every requirement, holds in every project. A convention that would rename or drop one of the two directories, or put a further one beside them, does not.

### One definition per rule

A rule is defined once, in the specification of its kind whose subject it is. Where another requirement rests on it, the requirement says in plain words how the rule applies and names its definition by its ID, as [References](#references) describes. It does not repeat the rule:

```markdown
### Requirement: Account deletion
The system SHALL delete the personal data of a closed account within the period that Deleted personal data [REQ-7H2M9X4C5V8B] sets.
```

A new rule that applies to several subjects is defined in the specification whose subject it is, and the others refer to it. Where an existing rule is found defined in more than one place, the user can be told; the definitions are not cleaned up on the way.

## Living specifications

```markdown
# <Title>

## Purpose
<One or two sentences on what the specification covers.>

## Requirements

### Requirement: <name>
The system SHALL <normative statement>.

**References:**
- <title> [REQ-…]

**Rationale:** <the lasting reason, only where one is established>

#### Scenario: <name>
- **GIVEN** <precondition, when needed>
- **WHEN** <trigger>
- **THEN** <outcome>
```

- **Title and Purpose** say what the specification covers and which work it bears on, so that a reader can tell from them whether their work is concerned. An activity finds the requirements that apply to its work from here.
  - The Purpose gives the scope and does not repeat the requirements. A goal alone is not enough.
  - Where requirements bind work beyond the subject, such as every screen, it says how far they reach, and which part of the specification does where not all of it does.
  - It stays accurate: where a requirement that is added or modified reaches further than the Purpose says, the Purpose is changed in the same change, or the requirement is placed where it belongs. That holds for a Purpose written earlier as well. The existing ones are not gone through for it.
- **Requirement.** The heading `### Requirement: <name>` is followed by a normative statement. The statement uses SHALL or MUST, or their negations, in capitals, with the meaning defined in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).
- **Scenario.** A requirement has any number of scenarios, also none. Each stands under the heading `#### Scenario: <name>`. The steps are Markdown bullets that start with a keyword from the [Gherkin](https://cucumber.io/docs/gherkin/reference/) vocabulary in bold: `**GIVEN**` for a precondition, only when one is needed; `**WHEN**` for the trigger; `**THEN**` for the outcome; `**AND**` to continue the step before it.
- **Order.** Statement, `**References:**` list, rationale, scenarios. The list, the rationale and the scenarios are each optional. The rationale reaches from its label to the first scenario or, where there is none, to the end of the requirement; everything before it is the statement.
- **Names** tell people the elements apart. The name of a requirement is unique within its specification, that of a scenario within its requirement.
- No other section is mandatory.

Example, `specs/product/clubs/lifecycle.md`:

<!-- example: living -->
```markdown
# Club lifecycle [SPEC-6T1W8K3NQ5ZD]

## Purpose
How a club is archived and deleted, and who may do it.

## Requirements

### Requirement: Club archiving [REQ-9C4H7R2MX6JB]
The system SHALL allow an owner of a club to archive it.

#### Scenario: Owner archives an active club [SCN-3V8PK5D1YT7G]
- **WHEN** an owner of the club archives an `Active` club
- **THEN** the club transitions to `Archived`

### Requirement: Club deletion [REQ-4F8N2R6D7W3K]
The system SHALL allow an owner of a club to delete it at any time.

**Rationale:** A club belongs to the people who run it.

#### Scenario: Owner deletes a club [SCN-0B5Z9M4QH2XE]
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed
```

### Identity

Every specification, requirement and scenario has an ID that never changes: not when it is renamed, moved or reworded, and not when the change that introduced it is consolidated. Every operation of a delta has one too.

- **Form.** `SPEC-`, `REQ-`, `SCN-` or `DELTA-` for an operation, and 12 random characters of uppercase [Crockford Base32](https://www.crockford.com/base32.html): the digits and the letters without I, L, O and U. An ID says nothing about name, place or state.
- **Place.** In square brackets at the end of the heading.
- **The script assigns them,** when the element is first written down, also in a delta. Nobody makes one up. A heading is written with its name only, and `assign` adds the ID.
- **A different element gets a different ID.** Where a requirement or a scenario is given up and another one takes its place, the old one is removed and the new one added.

The script tells three cases apart:

| The heading ends with | It is |
| --- | --- |
| An ID of the right kind in brackets, as in `[REQ-4F8N2R6D7W3K]` on a requirement | Identified |
| A word that begins with one of the four prefixes, in any case of the letters, and is not that: `[REQ-4F8N2R6D7W3]`, `[req-4f8n2r6d7w3k]`, `REQ-4F8N2R6D7W3K` without brackets, `[SCN-4F8N2R6D7W3K]` on a requirement | Damaged |
| Brackets that hold exactly 12 such characters in a row: `[4F8N2R6D7W3K]`, `[RQE-4F8N2R6D7W3K]`, and also `[PAYMENTSTATE]` | Possibly damaged. A name is written differently |
| Anything else: `[EU]`, `[2024]`, `[HTTP-503]`, a word without brackets | Without an ID. The ending is part of the name |

**A damaged ID is reported and left as it is,** because the original may be referred to elsewhere. It holds up nothing that does not use the element. **A missing ID in any living specification** holds up every change to specifications, because one format is in use at a time. Hive's `upgrade` skill adds the missing ones, only when the user starts it.

### References

An ID in square brackets in the text is a reference, with the title before it where that helps the reader: `Order cancellation [REQ-4F8N2R6D7W3K]`. It stays valid when what it leads to is moved or renamed.

- **The sentence says whether it binds.** In a statement or a scenario it brings the rule in: "as Order cancellation [REQ-4F8N2R6D7W3K] allows". What is only worth knowing stands in the `**References:**` list or in a sentence of the rationale, and nothing of it becomes part of the requirement.
- **The list has one place:** after the statement, before the rationale and the scenarios. A scenario and the Purpose have none, and can refer in their sentences. A list elsewhere is reported and never moved.
- **An ID in inline code or in a code block is text.** So is one in `idea.md`, `design.md` and `tasks.md`: it is found when it is searched for, and whether it exists is not checked.
- **Across the two kinds, a reference leads only from a technical specification to a product specification,** binding or not: a technical requirement can bring in a product requirement or name it as what it serves. A product specification refers to no element of a technical one. Where a product requirement cannot say what the product provides without such a rule, the rule is product intent and is defined as such. Only the `**Reason:**` of a removal is free to name elements of either kind.
- **No reference leads to nothing.** A change that removes an element settles what becomes of the references to it.
- References show where a rule is used by name. They are no complete list of what a change to it affects.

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
- **Not the reason for a change.** Why something is changed or removed now stays with the change, under `**Reason:**` or in `idea.md`. A rationale is no history.
- **A change that goes against a rationale** is raised with the user before it is written. Once they have decided with that in view, the rationale does not stand in its way.

## Delta specifications

A delta sits inside the change, at the path of the living specification it changes: `changes/restrict-club-deletion/specs/product/clubs/lifecycle.md` changes `specs/product/clubs/lifecycle.md`. Once it has its IDs, it finds the specification by them, also when that was moved since within its collection.

The ID says which specification it is, and the path says the kind. Where the two disagree, because the specification was moved to the other collection or stands outside both, the delta does not fit. The user is told and settles it: the delta does not take another kind on the way, and no ID is changed.

A delta states only what changes. Every intended change to the living specification is written as an operation; anything no operation targets stays as it is.

### A draft

This is what is written. The IDs, the targets and what the specification holds now are added by the script.

<!-- same: delta-template -->
```markdown
## MODIFIED Purpose
**After:**
<full new Purpose>

## ADDED Requirements

### Requirement: <name>
<full requirement with its scenarios>

## MODIFIED Requirements

### Requirement: <existing name>
**After:**
<full new statement; left out with its label when the statement stays>

#### MODIFIED Rationale
**After:** <new reason; ADDED where there was none>

#### ADDED Scenario: <name>
<steps>

#### MODIFIED Scenario: <existing name>
**After:**
<full new steps>

#### RENAMED Scenario: <existing name>
**After:** <new name>

#### REMOVED Scenario: <existing name>
**Reason:** <why>

## RENAMED Requirements

### Requirement: <existing name>
**After:** <new name>

## REMOVED Requirements

### Requirement: <existing name>
**Reason:** <why>
```
<!-- /same: delta-template -->

- **Existing names** are written exactly as they stand in the specification the change builds on, which is the living one with the prerequisites of the change carried out. This holds also for something the same delta renames.
- **New specification.** The delta starts with the title `# <Title>` and a plain `## Purpose`, followed by `## ADDED Requirements`. The title is always written out; it is never derived from the file name or the folder.
- A section without entries is left out.

`assign <change>` completes the draft: all deltas of the change or none. It guesses nothing. A name it does not find, or finds twice, is reported. A delta that is extended later is completed again, and what was complete stays as it is.

### A completed delta

The draft and the completed form are one format. Completed, an operation looks like this:

```markdown
### Requirement: Club deletion [DELTA-1D6X9W2KT5RN]
**Target:** REQ-4F8N2R6D7W3K
**Depends on:** DELTA-8J3S7C0VF4PM

**Before:** The system SHALL allow an owner of a club to delete it at any time.

**After:**
The system SHALL allow an owner of a club to delete it only while it is archived.
```

- **A heading with a `DELTA-` ID is an operation.** A heading with the ID of a living element only says where the operations below it belong.
- **Metadata** stands directly below the heading, one per line: `Creates` with the ID of what is introduced, or `Target` with that of what is changed; then `Depends on`, where there is one. IDs stand there without brackets.
- **`Before`** is a Markdown quotation (`> ` before each line), so that the headings in it are none of the delta. **`After`** is plain text up to the next heading. A text of one line can stand on the line of its label, and the script writes such a `Before` there.

| Change | Heading | Holds |
| --- | --- | --- |
| New specification | `# <Title>` with `DELTA-` | `Creates` a `SPEC-`; then `## Purpose` and `## ADDED Requirements` |
| Existing specification | `# <Title>` with `SPEC-` | Only says which one |
| Title | `## RENAMED Specification` | `Target`, `Before`, `After` |
| Purpose | `## MODIFIED Purpose` | `Target`, `Before`, `After` |
| Specification removed | `## REMOVED Specification` | `Target`, `Before` with the Purpose, `Reason`; and every requirement under `## REMOVED Requirements` |
| Requirement added | `### Requirement:` under `## ADDED Requirements` | `Creates` a `REQ-`; then the requirement as in a living specification, each scenario with its `SCN-` in the heading |
| Statement changed | `### Requirement:` under `## MODIFIED Requirements` | `Target`, `Before`, `After`. The `**References:**` list belongs to the statement |
| Requirement renamed | `### Requirement:` under `## RENAMED Requirements` | `Target`, `Before` and `After` with the names |
| Requirement removed | `### Requirement:` under `## REMOVED Requirements` | `Target`, `Before` with everything below its heading, scenarios included, `Reason` |
| Rationale | `#### ADDED`, `MODIFIED` or `REMOVED Rationale` below the requirement | `Target` the requirement; `Before` unless added; `After`, or `Reason` |
| Scenario | `#### ADDED`, `MODIFIED`, `RENAMED` or `REMOVED Scenario: <name>` below the requirement | `Creates` a `SCN-` and the steps; or `Target`, `Before`, and `After` or `Reason` |

- A rename changes the name only. What is renamed and also changed has two operations. No two operations alter the same content.
- **A rationale stays when only the statement changes.** Whether the reason still fits the new statement is checked by whoever writes the change.
- **A removal** says why the behavior goes away. Its reason can name by ID what is removed with it and what replaces it, in either kind.
- **Removing a specification** is always explicit. Taking away its last requirement without `## REMOVED Specification` is not allowed, and such a delta holds no other operations.

Example, a draft for the living specification above:

<!-- example: delta -->
```markdown
## ADDED Requirements

### Requirement: Club restoration
The system SHALL allow an owner of a club to restore it from the archive.

#### Scenario: Owner restores an archived club
- **WHEN** an owner of the club restores an `Archived` club
- **THEN** the club transitions to `Active`

## MODIFIED Requirements

### Requirement: Club deletion
**After:**
The system SHALL allow an owner of a club to delete it only while it is archived.

#### MODIFIED Rationale
**After:** A club belongs to the people who run it, and archiving first keeps one of them from deleting it by mistake.

#### MODIFIED Scenario: Owner deletes a club
**After:**
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it
- **THEN** the club and its data are removed

#### ADDED Scenario: Owner tries to delete an active club
- **WHEN** an owner of the club tries to delete an `Active` club
- **THEN** the deletion is refused
- **AND** the club stays `Active`
```

`Club archiving` is not mentioned, so it stays as it is.

### What a change starts from

`Before` holds what the specification said when the operation was written. When the specification says something else later, the delta no longer fits: somebody changed the rule since, and what is to hold now is settled with the user before the delta is revised.

- **It is compared exactly.** Spaces at the end of a line, indentation, blank lines inside the text and the places where lines break all count. Only the difference between LF and CRLF line endings does not, nor do blank lines at the beginning and the end.
- **An editor that removes spaces at the end of a line changes the starting point.** The script then reports a difference that cannot be seen in the text, with its kind and its place.
- **It is filled in once.** `assign <change> --renew <DELTA-…>` gives one operation the present text and shows both. It is used only after the user decided.
- **An ID inside it is no reference.** It belongs to the past text.
- **What a match shows:** that the two texts are equal now. It does not show that nothing was left out of `After` by mistake, that no neighboring rule has changed, or that `Before` itself was not altered.

### The earlier format

Specifications and deltas written before there were IDs are recognized and never converted on the way. A delta is in the earlier format when an operation without a `DELTA-` ID holds `**To**:` or `**Reason**:` with the colon outside the bold, stands under `## REMOVED Capability`, or has text below a heading under `MODIFIED` without `**After:**`. It does not say what its author started from, so no `Before` is made for it from what the specification says today, and nobody rewrites it to get past that. One such operation makes the whole file a delta of the earlier format. A delta that only adds has the form of a draft and is completed like one.

A reference was written with the title and the path in inline code, as in "the period that `Order archiving` in `specs/product/orders/archive.md` sets". It is one only where a requirement or scenario of that specification has exactly that title and no ID follows it. The checks of a change do not follow it; `validate` without a change reports each one.

Hive's `upgrade` skill, started by the user, converts specifications without IDs and such references. Nothing converts a delta of the earlier format: Hive's `specify` skill defines its change again from what the specifications hold now.

### Building on another change

What another pending change introduces is not established. A delta can build on it only when its change depends on the other one:

- **At the operation.** `**Depends on:** DELTA-…` names the operation it builds on. The one change then depends on the other as a whole, without an entry in `idea.md`.
- **In `idea.md`,** where no operation shows the reason: under `Depends on`, one bullet per prerequisite, `- <folder name of the other change>: <the behavior this change builds on>`.

Both count alike. The delta is then judged against the projected state: the living specifications with the prerequisites carried out, each after its own.

- No other pending change counts. A delta that targets or refers to something only such a change introduces is reported, with the operation that introduces it. The script never declares a dependency.
- When the dependencies form a cycle, or the delta of a prerequisite does not fit, there is no projected state. This is reported.
- An operation that is named and no longer exists does not count as fulfilled. The script says what the living specifications show; what follows from it is for the activity or the user.
- At consolidation every prerequisite is consolidated already, and what named it is removed.

## Consolidation

When the change is consolidated, each operation is carried out on the living specification. That then holds the resulting behavior with the permanent IDs only: no operation IDs, no `Before`, no reasons.

- An added requirement is appended after the last requirement, an added scenario after the last scenario of its requirement or, where it has none, after its statement, its list and its rationale, each in the order the delta lists them.
- Everything no operation targets stays exactly as it is, down to its spacing.
- Every delta of the change is carried out or none. When writing fails or is interrupted, everything is put back; a process that is killed or a machine that fails puts nothing back.

A delta that does not fit is reported, never silently resolved, both when it is validated and when it is consolidated: an element that is not there, an ID that is damaged, ambiguous or of the wrong kind, a `Before` that no longer matches, a delta or a specification outside both collections, a delta in another collection than its specification, a reference that leads to nothing or from a product specification to a technical one, operations that contradict each other or alter the same content, two elements with the same name, a place that is taken, a malformed operation, a draft, and the earlier format.

## Tooling

All of this is carried out by a script that comes with Hive, `scripts/hive.py` beside this `docs/` folder. It needs Python 3.8 or later and nothing else. Run it from the root of the project:

| Command | Does |
| --- | --- |
| `python3 <hive>/scripts/hive.py assign <change>` | Completes the deltas of the change: IDs, targets and `Before`. With `--renew <DELTA-…>` it gives that one operation the present text as `Before`. With `--living` in place of a change it adds the missing IDs to `specs/` and nothing else |
| `python3 <hive>/scripts/hive.py validate [<change>]` | Says for each delta of the change whether it fits the projected state, with every problem. With `--living`: the living specifications only, as at consolidation. Without a change it checks everything in `specs/` and all pending changes: missing, damaged and duplicate IDs, specifications outside both collections, references to nothing or from a product specification to a technical one, misplaced lists |
| `python3 <hive>/scripts/hive.py overview [<change>]` | Lists every specification with its kind, path, title and `Purpose`: as they stand in `specs/`, or with a change named, with the prerequisites and the change carried out. Where there is no projected state, it says why and marks what it shows without it. With `--kind product` or `--kind technical`: that collection only. With `--names <specification> …`, after the change: the names of the requirements of these specifications instead. Which of them are relevant is for the activity to judge |
| `python3 <hive>/scripts/hive.py project <change> [<specification>]` | Prints each specification the change targets as it will stand with the prerequisites and the change carried out, where every delta fits. Where one does not, it reports every problem, ends with status 1 and prints nothing as carried out. It then prints the product specifications the change targets for inspection only, and only where no problem can bear on them. That is no projected state. With `--base`: as they stand before the change, whether or not its deltas fit. With a specification: that one only, also where the change does not target it, then as the prerequisites leave it |
| `python3 <hive>/scripts/hive.py consolidate <change>` | Carries every delta of the change out on `specs/`: all of them, or none. Refuses while a dependency is declared or a delta does not fit. With `--dry-run` it only names the files. With `--keep` it keeps, in a folder outside the project that its report names, what the specifications held; `--put-back <folder>` then puts exactly that back, when every one of them still is as the consolidation left it, and removes the folder. This serves a closing that fails after the consolidation and nothing else: it is no history and takes back no other consolidation |
| `python3 <hive>/scripts/hive.py related [<change>] [--term <text>]` | Lists the places in the other pending changes that name what the deltas alter, or a text given with `--term`, which can be repeated. They are places to read, not effects |
| `python3 <hive>/scripts/hive.py related <ID>` | Names the element, everything that refers to it and everything it refers to |
| `python3 <hive>/scripts/hive.py status [<change>]` | Reports what the artifacts say about each change: its files, open questions, tasks, evidence, dependencies and whether its deltas fit. Hive keeps no status of its own |
| `python3 <hive>/scripts/hive.py withdraw <staged unit>` | Belongs to Hive's `migrate` skill alone: removes the part of an interrupted migration unit that stands in `specs/` exactly as it was staged. It takes back no change and no completed migration |

`<hive>` is the folder that holds this document's `docs/` folder. The script ends with status 0 when the operation was done or everything fits, 1 when it found and reported a problem, and 2 when it could not run the command, for example because the change does not exist.

The script carries out and reports. It decides nothing about behavior, and what it reports is settled as the skill that ran it describes.

**Without the script,** specifications can be read, discussed and drafted. IDs, `Before` and every change to `specs/` wait until it can be run: random IDs and exact copies are not made by hand.
