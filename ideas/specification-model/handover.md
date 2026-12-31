# Hive — Specification Architecture, Identity, Delta Model and Lifecycle Redesign

## 1. Context and objective

I am developing Hive, an intent-driven and specification-driven development framework for AI coding agents, primarily Claude Code and Codex.

Hive already exists and has an implemented methodology, living specifications, activities, personas, tooling, tests, evaluations, documentation, and historical design decisions.

I want to substantially improve its specification architecture and lifecycle.

An extensive independent conceptual and architectural discussion has already taken place. The resulting decisions are provided in this document.

You have no access to that discussion. This document is the complete handover of the relevant information and decisions.

Your responsibility is to understand the existing Hive repository, critically evaluate the agreed direction against its actual implementation, and help me realize this initiative using Hive's own methodology and activities.

I intend to use Hive itself to create the necessary ideas, specifications, designs, implementation plans, and subsequent implementation changes.

This document describes the agreed intent and conceptual design. It is not a substitute for Hive's own authoritative artifacts.

## 2. How to work with me

I am a Senior Software Architect and Full-Stack Developer with extensive professional software development experience.

Treat me as an architectural decision-maker and discussion partner.

The following expectations apply:

- Investigate the actual repository before making claims about Hive's current behavior.
- Critically evaluate my assumptions and the decisions in this handover.
- Do not blindly implement a proposed solution merely because it is described here.
- Do not reopen settled conceptual decisions without a concrete reason.
- Raise actual contradictions, implementation blockers, methodological problems, or significant overlooked consequences.
- Explain the implications of alternatives rather than merely presenting choices.
- Prefer established standards and proven engineering practices.
- Avoid overengineering and unnecessary process.
- Do not make consequential product or methodological decisions without my authorization.
- Ordinary technical details may be resolved within valid delegation and the agreed design boundaries.
- Clearly distinguish verified repository facts, reported historical findings, assumptions, external practices, and your recommendations.
- Ask focused questions when decisions are genuinely required.
- Avoid large questionnaires and repeatedly reopening completed discussions.

Use Hive's existing activities to develop the authoritative artifacts for this initiative.

Do not bypass the methodology by immediately implementing this entire handover.

Do not interpret the order of the sections in this document as a mandatory activity pipeline or implementation sequence.

The appropriate change decomposition, delta specifications, technical designs, and implementation plans must emerge from working with the actual repository and applying Hive.

## 3. Existing Hive context

Hive is a methodology implemented through native capabilities of AI coding agents.

It is not:

- An independent agent runtime.
- An agent orchestration platform.
- A project management system.
- A backlog management system.
- A version-control system.
- A replacement for Git.
- A mandatory end-to-end development pipeline.

Its activities can be performed independently and proportionately to the work involved.

Existing activities include:

- explore
- specify
- design
- plan
- implement
- review
- fix
- close
- next
- improve
- bootstrap
- migrate

Existing personas include:

- Cora — Customer
- Priya — Product Owner
- Anders — Architect
- Diego — Developer
- Tilda — Tester

Personas represent perspectives, responsibilities, and expertise. They are not independent execution environments.

Hive uses native coding-agent capabilities, including skills and delegated investigations.

The runtime instructions are located under `plugin/`.

The principal project artifacts include:

- `ideas/`
- `changes/`
- `specs/`

A change can contain:

- `idea.md`
- Delta specifications
- `design.md`
- `tasks.md`
- Temporary session logs, where appropriate

Not every change requires every artifact.

Living specifications are the authoritative representation of established product intent.

Delta specifications describe agreed changes to that intent.

Implementation is not the authority for determining intended product behavior.

Hive already has decision-authority principles, verification requirements, proportionality rules, and tooling supporting specification operations.

Preserve these principles unless this initiative explicitly requires an adjustment.

## 4. Scope of this initiative

This initiative concerns:

- Specification architecture.
- Specification organization and naming.
- Specification identity.
- Specification format.
- Specification rationale.
- Specification references.
- Delta operation identity.
- Delta specification format and semantics.
- Delta and change dependencies.
- Incremental specification consolidation.
- Specification integrity.
- The lifecycle of pending and applied deltas.
- Responsibilities of affected Hive activities.
- Discarding changes.
- Session continuity during implementation.
- Migration of existing Hive projects.
- Supporting deterministic tooling.
- Tests and agent evaluations.
- User-facing documentation and relevant design decisions.

This is one coherent architectural initiative, but it does not necessarily need to become one large Hive change.

Determine an appropriate decomposition into cohesive changes using Hive's methodology.

### Explicitly excluded: Curate

A new `curate` activity has been discussed and conceptually approved as a separate future initiative.

It will assess and improve specification quality, organization, cohesion, consistency, discoverability, and maintainability.

It will eventually support authorized, meaning-preserving specification refactoring, including operations such as moving, renaming, splitting, and merging specifications.

Its preferred interaction model is:

- Interactive by default.
- Optional read-only assessment.
- Targeted assessment of individual elements or areas.
- Potential future use in pull requests or scheduled CI workflows.
- Direct, authorized, meaning-preserving specification changes.
- Discussion with the user when meaning preservation cannot be established.

Curate must not silently add, remove, reinterpret, or modify product intent.

These are contextual decisions only. Do not design or implement Curate in this initiative.

The improved specification identity and architecture should make future curation easier, but do not introduce speculative abstractions solely for that purpose.

### Explicitly excluded: Technical Specifications

Hive-managed technical specifications are also a separate initiative.

The future direction is to investigate a durable, normative representation of technical intent, architectural constraints, and technical decisions, rather than relying exclusively on ordinary project documentation.

Do not design or implement that system here.

Where reasonable, ensure that foundational mechanisms such as identity and references are not unnecessarily restricted to product specifications.

Do not anticipate hypothetical technical-specification requirements through unnecessary abstractions.

## 5. Fundamental architectural principles

### 5.1 Established standards and practices

Hive should be grounded in established requirements engineering, specification-driven development, change control, and software engineering practices.

Prefer established concepts over Hive-specific inventions.

Adapt or extend those concepts where Hive has a concrete methodological or practical need.

Relevant sources may include:

- ISO/IEC/IEEE 29148 and related requirements engineering standards.
- NASA Systems Engineering and Software Engineering guidance.
- Established requirements management and traceability practices.
- OpenSpec.
- StrictDoc.
- Doorstop.
- Other relevant specification and change-management systems.

These are sources of guidance, not frameworks that Hive must reproduce.

Previous discussions established that requirements engineering does not prescribe one universally optimal organization of requirements. The appropriate structure should support understanding, cohesion, and maintainability.

Do not claim that a particular standard mandates Hive's exact Markdown structure, ID syntax, or operational lifecycle unless the actual source supports that claim.

Distinguish formal standards from individual framework conventions.

### 5.2 Simplicity and proportionality

Avoid overengineering.

Do not introduce additional:

- Registries.
- Configuration systems.
- Status files.
- Historical archives.
- Metadata.
- Skills.
- Validation layers.
- Mandatory workflow stages.
- Abstractions.

Such additions require a concrete demonstrated need.

Prefer extending existing mechanisms where their responsibilities are appropriate.

### 5.3 Keep skills focused

Previous Hive reliability investigations demonstrated that continuously expanding skill instructions is not an effective general solution to agent reliability problems.

Avoid solving every observed failure by adding another rule, exception, warning, checklist, or evaluation.

Where possible:

- Simplify the underlying model.
- Clarify responsibilities.
- Remove contradictory instructions.
- Use deterministic tooling.
- Address the root cause rather than individual symptoms.

Existing skills should not become substantially larger merely because the specification model becomes more capable.

### 5.4 Version control

Two particularly important architectural principles have been explicitly agreed:

> Hive must not reimplement version control.

> Hive must not rely on version control to fulfill its core methodological responsibilities.

Hive may use Git history, diffs, commits, and other version-control information as supplementary context.

However:

- Hive must not implement its own version history.
- Hive must not maintain permanent copies of historical specifications.
- Hive must not introduce permanent change archives.
- Hive must not implement its own rollback mechanism.
- Hive must not implement its own merge engine.
- Hive must not manage branches.
- Hive must not impose a particular Git workflow.
- Core activities must not require Git history to understand their subject.

A review, for example, must be possible using the available specifications, change artifacts, implementation, and verification evidence.

Git can provide additional useful information but must not be the only place containing information essential to that review.

Normal feature-branch-based development must nevertheless be treated as a first-class development scenario.

Hive must account for the fact that different branches can represent different development states, and that independently created changes can become visible to one another only after branches are merged.

Hive is responsible for semantic specification integrity, not ordinary textual merge conflict resolution.

### 5.5 Decision authority

Preserve the established distinction between:

- User decisions.
- Necessary consequences of existing decisions.
- Valid delegation.
- Agent-generated suggestions.
- Implementation choices.

Neither implementation, verification, consolidation, nor refactoring may silently change agreed product intent.

An agent must not modify specifications merely to legitimize an implementation that deviates from the agreed behavior.

Ambiguity is not authorization.

An agent's subjective confidence is not proof that a change preserves intent.

## 6. Specification architecture

### 6.1 Definition of a specification

The following conceptual definition has been agreed:

> A specification is a cohesive unit of product intent, organized around a meaningful subject and containing the requirements that define it.

The existing restriction of one specification file per capability is too narrow and should be replaced.

A specification may represent:

- A capability.
- A business concept.
- A business process.
- Lifecycle behavior.
- Shared business rules.
- Cross-cutting requirements.
- Quality requirements.
- Other meaningful and cohesive aspects of product intent.

A capability remains a valid organizational unit, but it is not the only valid one.

For example, accessibility, data retention, authorization policies, and other cross-cutting product requirements may deserve dedicated specifications without being artificially described as capabilities.

### 6.2 Hive's default organization

Hive should establish its own well-defined, thoroughly documented default specification architecture.

This architecture should apply automatically to consuming projects.

Projects may override organizational conventions where appropriate.

However, do not introduce:

- An organization-strategy enum.
- Multiple predefined organizational modes.
- A configuration wizard.
- Mandatory organizational decisions when starting a project.
- A dedicated configuration artifact merely for specifying the organizational strategy.

An important observation is that developers generally do not know the ideal specification structure when starting a new project.

A suitable organization emerges as the product grows and becomes better understood.

Hive's default architecture must therefore support organic evolution.

A small project might start with:

```text
specs/
├── orders.md
├── customers.md
└── payments.md
```

A growing project might evolve into:

```text
specs/
├── orders/
│   ├── placement.md
│   ├── lifecycle.md
│   └── fulfillment.md
├── customers/
│   ├── registration.md
│   └── profile.md
├── payments/
│   ├── processing.md
│   └── refunds.md
└── accessibility.md
```

A larger project may introduce additional nesting:

```text
specs/
├── orders/
│   ├── placement.md
│   ├── lifecycle.md
│   └── fulfillment/
│       ├── shipping.md
│       ├── tracking.md
│       └── delivery.md
├── customers/
│   ├── registration.md
│   ├── profile.md
│   └── preferences.md
├── payments/
│   ├── processing.md
│   ├── refunds.md
│   └── subscriptions.md
├── privacy/
│   ├── consent.md
│   └── data-retention.md
└── accessibility.md
```

These are illustrative structures, not prescribed growth stages.

### 6.3 Directories

Directories serve organizational purposes.

They do not have independent semantic identities.

Do not introduce separate domain-definition artifacts or directory IDs.

Specifications may be grouped according to domains where appropriate, but Hive must not require directories to correspond to:

- Technical modules.
- Source-code directories.
- Microservices.
- Domain-driven design bounded contexts.
- Database entities.
- Other implementation structures.

Product specifications should remain independent of implementation architecture unless a genuine product constraint requires otherwise.

### 6.4 Naming conventions

The following default conventions have been agreed:

- Specification filenames use lowercase kebab-case.
- Directory names use lowercase kebab-case.
- Specification titles are meaningful natural-language titles.
- Requirement titles are concise and descriptive.
- Scenario titles describe the concrete situation.
- Filenames use the context provided by their directories.
- Avoid redundant path information in filenames.
- Maintain consistent language within the specification collection.

For example, prefer:

```text
specs/orders/lifecycle.md
specs/customers/lifecycle.md
```

over:

```text
specs/orders/order-lifecycle.md
specs/customers/customer-lifecycle.md
```

The filename does not need to be globally unique.

The surrounding path provides organizational context, the specification title provides human-readable meaning, and the stable ID provides identity.

### 6.5 Cohesion and granularity

Do not introduce arbitrary limits for:

- Specification size.
- Number of requirements.
- Number of scenarios.
- Directory depth.

Split or group specifications when doing so improves their actual quality.

Relevant considerations include:

- Semantic cohesion.
- Common purpose.
- Discoverability.
- Change cohesion.
- Clear responsibility.
- Consistency.
- Maintainability.
- Focused context.
- Avoidance of redundant normative definitions.

The same product rule should normally have one authoritative definition.

Other requirements can reference that definition rather than repeating it.

Do not force every related rule into the same file when references or meaningful separation provide a better structure.

Organizational conventions may be overridden by a consuming project, but fundamental integrity requirements such as valid identities and references must remain enforceable.

## 7. Stable specification identities

### 7.1 Identified elements

The following elements have independent identities:

| Element | Prefix |
|---|---|
| Specification | `SPEC-` |
| Requirement | `REQ-` |
| Scenario | `SCN-` |
| Delta operation | `DELTA-` |

All four identity types are approved.

### 7.2 ID format

An ID consists of its type prefix followed by 12 randomly generated uppercase Crockford Base32 characters.

Examples:

```text
SPEC-7K3M9X2P4T6R
REQ-4F8N2R6D7W3K
SCN-9T2W5B7K8M4X
DELTA-3W7K9R2M8T4X
```

The IDs must be:

- Automatically generated through deterministic tooling using an appropriate secure random source.
- Non-semantic.
- Independent of names.
- Independent of paths.
- Independent of organizational position.
- Stable throughout the lifetime of the identified element.
- Subject to deterministic uniqueness and collision checks.
- Generated without a persistent central registry.

The term deterministic tooling does not mean deterministic ID values. The identifiers themselves are random; generation, parsing, validation, and resolution are tooling responsibilities.

Do not use sequential identifiers that require central coordination.

Do not encode domain names, capability names, filenames, or implementation details into IDs.

The compact random format was selected because it is easier to read and communicate than a UUID while providing sufficient collision resistance for the expected use.

### 7.3 Living specification headings

Living element IDs belong directly in their Markdown headings.

They are not separate metadata fields.

For example:

```markdown
# Order lifecycle [SPEC-7K3M9X2P4T6R]

## Purpose

Define the lifecycle of an order and the conditions
under which its state may change.

## Requirements

### Requirement: Order cancellation [REQ-4F8N2R6D7W3K]

Customers SHALL be able to cancel orders within
30 minutes of placement.

#### Scenario: Successful cancellation [SCN-9T2W5B7K8M4X]

- **GIVEN** an order placed 15 minutes ago
- **WHEN** the customer cancels the order
- **THEN** the order is cancelled
```

Names remain human-readable descriptions, not identities.

Moving or renaming an element must not change its ID.

Changing the content of an existing requirement or scenario does not create a new identity merely because its content changed.

Whether an operation genuinely replaces one element with a different element remains a semantic decision.

### 7.4 When permanent element IDs are generated

This decision was extensively discussed and has been resolved.

Permanent SPEC, REQ, and SCN IDs are generated when the respective elements are first defined, including when they are introduced in a delta specification.

Do not postpone their creation until implementation or consolidation.

Earlier discussions favored late ID assignment because a requirement ID appeared to imply established behavior. That decision was revised after identifying a concrete cross-branch problem.

Consider:

1. Change A introduces a requirement.
2. Change B, on a separate branch, builds on that requirement.
3. Change A is implemented, consolidated, and closed.
4. Its temporary delta artifacts are deleted.
5. Both branches are merged.

If A only had a temporary Delta ID when B was created, B would reference an identity whose mapping disappears when A closes.

Resolving this would require Git history, a persistent mapping registry, or another historical mechanism.

All three are undesirable.

Early assignment solves the permanent element-identity problem because the same REQ ID exists before and after consolidation.

Unused IDs resulting from discarded changes are harmless.

### 7.5 Identity is not lifecycle state

The existence of a permanent element ID does not imply that the corresponding behavior has been established.

Distinguish:

- Identity of a specification element.
- Whether it is planned or established.
- Whether it has been implemented.
- Whether it has been verified.
- Whether it is available in the relevant projected state.

Living specifications describe established behavior.

An element defined only in a pending delta describes planned behavior.

A dependent change may reference planned elements only when they are available through its legitimate projected state.

A living specification must not depend on unresolved, pending-only behavior.

An ID is also not proof of implementation correctness. A defect may violate an established requirement without invalidating the requirement's identity.

### 7.6 Delta IDs remain necessary

Early element identity does not eliminate the need for Delta IDs.

A Requirement ID identifies a requirement.

A Delta ID identifies a concrete agreed change.

Several different changes can modify the same requirement.

For example:

- Change A increases a cancellation period.
- Change B introduces an additional confirmation step.
- Change C explicitly builds on the change introduced by A.

The Requirement ID alone cannot identify which planned modification C requires.

We considered using the combination of a change name and an element ID. Independent Delta IDs were preferred because they provide stable, direct operation identity without coupling it to organizational placement.

Keep independent Delta IDs.

Do not remove them merely because permanent element IDs are now generated earlier.

## 8. Specification format and rationale

### 8.1 Preserve the existing general structure

The existing human-readable Markdown specification structure remains the preferred foundation.

It includes:

- Specification title.
- Purpose.
- Requirements.
- Scenarios.

Do not redesign the entire format without a demonstrated need.

Requirements should continue to express binding behavior using the existing normative conventions, including SHALL and MUST as appropriate.

Preserve the existing Given/When/Then scenario concept.

Scenarios provide concrete behavioral situations and support clarification and verification of requirements.

Do not introduce a different scenario mechanism merely because stable IDs are being added.

### 8.2 Optional rationale

An optional rationale is approved.

Example:

```markdown
### Requirement: Order cancellation [REQ-4F8N2R6D7W3K]

Customers SHALL be able to cancel orders within
30 minutes of placement.

**Rationale:** Customers need an opportunity to
correct accidental purchases before order
processing progresses.

#### Scenario: Successful cancellation [SCN-9T2W5B7K8M4X]

- **GIVEN** an order placed 15 minutes ago
- **WHEN** the customer cancels the order
- **THEN** the order is cancelled
```

Rationale captures the enduring reason, purpose, or intent behind a requirement when that information provides lasting value.

It should help future developers and agents understand why the requirement exists and avoid accidentally violating its original intent during subsequent changes.

Rationale must not:

- Invent a motivation that was never established.
- Introduce hidden normative requirements.
- Be mandatory for every requirement.
- Repeat the requirement without adding useful information.
- Become a historical decision log.
- Store obsolete discussion history.
- Preserve every intermediate argument.

The user-facing README must explicitly explain rationale and its value in the context of intent-driven development.

This documentation requirement is important and must not be omitted.

### 8.3 Reason versus rationale

Distinguish the reason for a concrete change from the enduring rationale of established behavior.

For example:

- Rationale explains why a cancellation policy exists.
- Reason explains why a particular existing cancellation fee is being removed.

The former can belong in the living specification.

The latter normally belongs in the temporary delta operation.

Do not automatically transfer historical change reasons into living requirements.

## 9. Specification references

### 9.1 Normative and informative references

Both reference types have been approved.

They use the same ID-based reference syntax.

Their meaning is expressed through the surrounding natural language and context.

Do not introduce a separate syntax or extensive formal relationship-type system.

### 9.2 Normative references

A normative reference incorporates another established rule into a binding requirement.

Example:

```markdown
### Requirement: Account deletion [REQ-8M4K7X2P9R3T]

The system SHALL allow customers to delete
their accounts.

Personal data SHALL be removed in accordance with
the data retention requirements [REQ-2M7K4T9R8X3W].
```

The referenced rule must be understood and respected to implement and verify the requirement correctly.

The surrounding language should explain how the referenced rule applies.

Do not merely declare that another requirement is normative without expressing its actual relationship.

### 9.3 Informative references

Informative references provide relevant context without automatically incorporating another rule into the binding requirement.

Example:

```markdown
### Requirement: Order cancellation [REQ-4F8N2R6D7W3K]

Customers SHALL be able to cancel orders within
30 minutes of placement.

**References:**
- Payment refunds [SPEC-5M8K2R7T4W3X]
- Customer notifications [SPEC-6K3M8T2R5W9X]
```

These references may support discovery and impact analysis.

They do not automatically make every requirement in the referenced specifications part of the current requirement.

An optional References section is appropriate for informative relationships.

References in rationale are generally informative.

References within binding requirement statements or scenario steps may be normative when the surrounding language incorporates the referenced behavior.

The mere position of an inline reference does not automatically determine its semantics.

### 9.4 Reference syntax

Use bracketed IDs:

```text
[REQ-4F8N2R6D7W3K]
```

A descriptive title may accompany the ID:

```text
Order cancellation [REQ-4F8N2R6D7W3K]
```

The title is optional and supports readability.

The ID is the authoritative identity.

Do not require path-dependent Markdown links or introduce a dedicated reference markup language.

References must remain valid when elements move or are renamed.

Ordinary Markdown viewers may not automatically turn ID references into hyperlinks. This is acceptable.

### 9.5 Shared rules and non-redundancy

A significant benefit of references is that common product rules can have a single authoritative definition.

For example:

```markdown
# Data retention [SPEC-8T3K6M9R4W2X]

## Purpose

Define how long personal data may be retained.

## Requirements

### Requirement: Deleted personal data [REQ-2M7K4T9R8X3W]

Personal data marked for deletion SHALL be
permanently removed within 90 days.
```

Account deletion, order history, and support-ticket behavior can incorporate this rule where relevant.

Changing the retention period should not require finding and rewriting multiple duplicated definitions of the same policy.

However, affected requirements must still be investigated when the shared rule changes.

### 9.6 Reference integrity and tooling

The tooling should support:

- Resolution of Specification, Requirement, and Scenario IDs.
- Resolution of relevant Delta IDs.
- Incoming and outgoing reference discovery.
- Detection of unknown references.
- Detection of ambiguous or duplicate identities.
- Preservation of references during renaming and moving.
- Validation of references in living and projected specification states.
- Prevention of invalid dangling references after consolidation.

Do not introduce a permanent relationship graph, index, registry, or graph database.

Relationships can be derived from the artifacts.

Explicit references support impact analysis but do not establish its completeness. A semantically affected requirement may not contain an explicit reference.

### 9.7 Relationship types not required

Do not introduce formal relationship types such as:

- inherits
- extends
- refines
- supersedes
- conflicts-with

unless a concrete requirement later establishes that a deterministic operation depends on their semantics.

Ordinary normative and informative relationships are sufficient for the approved scope.

Do not reproduce object-oriented inheritance between specifications.

A conflict is normally a finding requiring investigation, not a permanent relationship that must be recorded between requirements.

Delta and Change Dependencies are separate concepts and are defined below.

## 10. Delta specification identity and structure

### 10.1 Independent operation identity

A Delta Specification describes agreed changes to product intent.

Each actual delta operation has an independent Delta ID.

The Delta ID belongs in the heading of the operation.

The permanent identity of the affected or newly created living element is expressed separately.

For example:

```markdown
## MODIFIED Requirements

### Requirement: Order cancellation [DELTA-3W7K9R2M8T4X]

**Target:** [REQ-4F8N2R6D7W3K]
```

This distinguishes the identity of the change from the identity of the affected requirement.

Do not place the Requirement ID in the operation heading instead of the Delta ID.

A heading that merely groups or supplies context for nested operations does not automatically need a Delta ID.

### 10.2 Creates and Target

Use `Creates` to identify a new permanent living element.

Use `Target` to identify an existing permanent living element affected by the operation.

Illustrative added requirement:

```markdown
## ADDED Requirements

### Requirement: Cancellation confirmation [DELTA-8M4K7X2P9R3T]

**Creates:** [REQ-5M8K2R7T4W3X]

The system SHALL notify customers after their
order has been successfully cancelled.
```

The permanent Requirement ID is already known during specification.

There is no need to generate a replacement ID during consolidation.

When the operation is consolidated, the living requirement receives the identity declared in Creates.

The exact grammar for new specifications containing several new requirements and scenarios must be worked out consistently.

### 10.3 Existing operation concepts

Retain explicit operation concepts where they communicate useful change semantics:

- ADDED
- MODIFIED
- REMOVED
- RENAMED

Stable element IDs simplify renaming but do not eliminate the semantic distinction between renaming and changing behavior.

An explicit RENAMED operation communicates that the element's identity and meaning should remain unchanged.

Do not introduce structural operation types merely in anticipation of Curate.

Determine the necessary operation types for the approved current scope.

## 11. Expected starting state and intended change

### 11.1 Why this is necessary

Existing Hive tooling was reported to permit two problematic situations.

First, a stale delta can overwrite behavior introduced by another change.

For example:

1. A requirement originally permits card payments.
2. Change B adds payment by invoice.
3. Older Change A is subsequently consolidated.
4. A's replacement text silently removes payment by invoice.

Second, an agent can accidentally omit part of an existing requirement.

For example:

```text
Customers may cancel within 30 minutes,
unless the order has already been shipped.
```

An intended extension to 60 minutes might accidentally become:

```text
Customers may cancel within 60 minutes.
```

The shipping restriction disappears even though its removal was never authorized.

Stable IDs do not prevent either problem.

Retaining an ordinary delta also does not solve the problem if it only contains the replacement text.

### 11.2 Approved Before/After approach

Use temporary Before/After semantics for operations that modify established content.

The expected starting state is part of the concrete change definition, not a separate specification version.

Example:

```markdown
## MODIFIED Requirements

### Requirement: Order cancellation [DELTA-3W7K9R2M8T4X]

**Target:** [REQ-4F8N2R6D7W3K]

**Before:**

Customers SHALL be able to cancel orders within
30 minutes of placement, unless the order
has already been shipped.

**After:**

Customers SHALL be able to cancel orders within
60 minutes of placement, unless the order
has already been shipped.
```

The tooling should obtain Before from the actual applicable living or projected state.

The agent and user establish the intended After through Hive's existing decision-authority mechanisms.

The comparison supports:

- Detection of stale assumptions.
- Prevention of silent overwrites.
- Review of intended modifications.
- Investigation of unintentionally removed constraints.
- Verification without requiring Git history.

Do not allow the tooling or agent to silently replace Before with the latest available state merely to make an incompatible delta valid again.

A divergence requires deliberate examination and, where necessary, an authorized revision of the change.

### 11.3 Scope of retained content

Retain the relevant previous content of the affected element or property, not the entire specification collection.

Do not create full historical snapshots by default.

A change to one scenario should not require preserving the complete historical version of every requirement in the specification.

The exact representation of Before and After must account for the granularity of each operation, including nested scenarios and metadata.

This information is temporary and remains part of the active change.

It is removed when the change is closed.

This is change-control information needed to establish the intended transformation, not a general version history.

### 11.4 Removed elements

For a removal, retain the affected identity, the relevant previous content, and the applicable reason.

Illustrative example:

```markdown
## REMOVED Requirements

### Requirement: Cancellation fee [DELTA-6K3M8T2R5W9X]

**Target:** [REQ-2M7K4T9R8X3W]

**Before:**

Customers SHALL pay a cancellation fee of 5 EUR.

**Reason:** Customers should not be charged for
cancellations within the permitted period.
```

A reviewer must be able to establish what behavior was intentionally removed, even after the living requirement no longer exists.

An ID referring to an intentionally removed element within operation metadata must not automatically be treated as an ordinary broken living reference.

Define the appropriate operation-aware validation semantics.

### 11.5 Renamed elements

Illustrative example:

```markdown
## RENAMED Requirements

### Requirement: Order cancellation [DELTA-9T2W5B7K8M4X]

**Target:** [REQ-4F8N2R6D7W3K]

**Before:** Order cancellation

**After:** Customer-initiated cancellation
```

The permanent identity and underlying behavior remain unchanged.

### 11.6 No additional versioning mechanism

Content hashes, permanent revision identifiers, requirement version numbers, and historical registries were considered and are not part of the approved design.

The Before/After approach provides the necessary human-readable change context and deterministic comparison without a separate versioning system.

Do not reintroduce these mechanisms without discovering a concrete problem that the approved model cannot reasonably address.

### 11.7 Limits of deterministic protection

Before/After validation can establish whether an expected starting state matches the actual state.

It cannot by itself establish whether every semantic difference between Before and After was intentional.

Agent judgment and user authority remain necessary for semantic correctness.

Do not claim that structural validation proves the absence of unintended product changes.

## 12. Delta dependencies and change dependencies

### 12.1 Delta-level dependencies

Support explicit dependencies between individual delta operations.

Example:

```markdown
## MODIFIED Requirements

### Requirement: Order cancellation [DELTA-9T2W5B7K8M4X]

**Target:** [REQ-4F8N2R6D7W3K]
**Depends on:** [DELTA-3W7K9R2M8T4X]

**Before:**

Customers SHALL be able to cancel orders within
60 minutes of placement.

**After:**

Customers SHALL be able to cancel orders within
60 minutes of placement after explicitly
confirming the cancellation.
```

The dependent delta builds on the behavior introduced by another concrete operation.

Its expected starting state may therefore originate from a valid projected state rather than directly from the current living specification.

### 12.2 Derived change dependencies

When an operation in Change B depends on an operation in Change A, the tooling should derive the corresponding change-level dependency.

For example:

```text
Change A
  Delta A1
  Delta A2

Change B
  Delta B1 depends on Delta A1
  Delta B2

Derived dependency:
  Change B depends on Change A
```

The dependency need not also be explicitly repeated in `idea.md`.

It is acceptable for `idea.md` to mention or explain the dependency.

Avoid making the agent manually maintain redundant formal declarations.

### 12.3 Explicit change dependencies

Preserve explicit change-level dependencies.

Not every dependency arises from a particular product delta.

For example, a change may require a technical refactoring introduced by another change.

The effective dependency model combines:

- Explicit change dependencies.
- Change dependencies derived from delta dependencies.

Validate the combined relationships consistently.

### 12.4 Dependency semantics

A genuine dependency is not an inconvenience to be avoided merely to increase parallelism.

If Change B requires the result of Change A, the ordering is a correctness requirement.

Dependent changes may be specified and planned before their prerequisites are realized.

However, a dependent change must not be implemented until its required prerequisite changes have been fully realized, appropriately verified, and consolidated.

A partially implemented prerequisite is insufficient.

The administrative closing and removal of a prerequisite's temporary change artifacts is not itself a mandatory implementation prerequisite when the underlying prerequisite change is already fully realized, verified, and consolidated.

Do not weaken whole-change dependency semantics merely because an individual prerequisite delta has already been applied.

### 12.5 Circular dependencies

The combined change dependency graph must be acyclic.

Circular dependencies represent an invalid development state.

Detect them deterministically.

Do not support a workflow that resolves a cycle by partially implementing one change, partially implementing another, and repeatedly returning to each.

A cycle requires restructuring the changes, revising their dependencies, combining them, or establishing a separate common prerequisite where appropriate.

Such decisions require the applicable authority.

Consider operation ordering within a single change separately from dependencies between whole changes.

### 12.6 Distinguish different problems

Preserve the distinction between:

- Dependency: one change requires the result of another.
- Overlap: changes affect the same element or related specification area.
- Conflict: changes express incompatible behavior.
- Staleness: a change's expected starting state is no longer valid.

An overlap does not automatically create a dependency.

Two changes may independently modify different aspects of the same requirement and still need examination.

Do not automatically impose an ordering merely because two operations target the same ID.

### 12.7 Missing dependencies and branch merges

A known limitation remains.

If Change A closes on another branch and its temporary Delta IDs disappear, a dependent Change B may still reference them after merging.

Early permanent element IDs solve element identity, but they do not necessarily solve the lifecycle of a Delta Dependency.

The missing Delta ID must not automatically be interpreted as a fulfilled prerequisite.

The prerequisite may have been:

- Successfully realized and closed.
- Discarded.
- Restructured.
- Replaced.
- Modified before completion.

Use the available current artifacts, established specifications, expected states, and evidence to determine whether the required behavior is established.

Where the answer cannot be established, report the unresolved dependency and obtain an appropriate decision.

Do not invent a persistent registry of completed changes.

Do not require Git history to resolve ordinary dependency semantics.

The exact deterministic representation and handling of dependency fulfillment, removal, and cross-branch ambiguity must be completed as part of the technical design.

## 13. Living specifications and development state

### 13.1 Meaning of living specifications

Living specifications represent established product behavior in the current development state.

The previous Hive wording, "behavior that is true now", is acceptable when understood in context.

A more explicit formulation is:

> Living specifications define the established product behavior of the current development state.

In Git-based development, the current development state is branch-relative.

A feature branch can legitimately contain established behavior that differs from the main branch.

Updating a living specification in a feature branch does not change the main branch's established behavior until the development changes are merged.

Do not conflate branch-local development state with deployed or released product state.

### 13.2 Authority

Living specifications remain authoritative for established product intent.

Delta specifications remain authoritative for the agreed changes under development.

The implementation is evidence of realization, not the authority that defines the requirement.

The new lifecycle must not encourage agents to derive or rewrite specifications from their own implementation decisions.

## 14. Incremental consolidation

### 14.1 Approved lifecycle change

The existing Hive model consolidates the deltas of an entire change during `close`.

This is being deliberately changed.

Consolidation must occur incrementally during `implement`, after the corresponding agreed behavior has been successfully realized and appropriately verified.

Do not postpone all specification updates until the entire change is closed.

The motivation is to keep living specifications, implementation, and tests closely aligned throughout development.

The current approach allows implementation to contain new behavior for a potentially extended period while living specifications still describe the previous behavior.

That is undesirable when working on ordinary feature branches.

### 14.2 Normal development flow

A typical development flow may be:

1. Define and authorize delta operations.
2. Determine the necessary technical solution and implementation work.
3. Implement one or more coherent delta operations.
4. Verify the corresponding behavior.
5. Consolidate the verified operations into living specifications.
6. Continue with remaining implementation work.
7. Review the overall change where appropriate.
8. Close the completed change and remove temporary artifacts.

This is an illustration, not a mandatory activity pipeline.

Hive's independent activities and proportionality principles remain applicable.

### 14.3 Consolidation granularity

Do not make consolidation depend on an artificial one-to-one relationship between a task and a requirement.

A single requirement may require multiple implementation tasks.

A single implementation task may affect several requirements or scenarios.

The preferred consolidation unit is an individual delta operation or a coherent group of operations.

Examples:

- Adding one scenario may be independently consolidatable.
- Modifying a requirement statement may require related scenario modifications.
- Adding an entire requirement may require its necessary scenarios.
- Removing a requirement may also remove subordinate scenarios.
- Several related operations may need to be applied together to establish a consistent result.

The criterion is whether the resulting specification state is coherent and whether the corresponding behavior is sufficiently established and verified.

Do not require consolidation of an entire change merely because some of its operations are related.

Equally, do not force independent consolidation when the intermediate result would be invalid or misleading.

### 14.4 Deterministic consolidation

The tooling should perform the actual structural transformation of specifications.

Do not rely on the agent to manually rewrite living specifications from its interpretation of a delta.

The agent is responsible for appropriate implementation and verification judgments.

The tooling is responsible for deterministic application and structural integrity.

Consider:

- Operation selection.
- Coherent groups of operations.
- Expected starting-state validation.
- Identity preservation.
- Reference integrity.
- Dependency constraints.
- Preservation of unaffected content.
- Updating operation metadata.
- Atomicity and failure recovery.

A failed consolidation must not leave an inconsistent partially updated specification collection or contradictory operation metadata.

Do not automatically modify agreed intent to make a consolidation succeed.

### 14.5 Activities allowed to consolidate

The approved direction is:

- `implement` consolidates successfully realized and verified operations.
- `bootstrap` can consolidate verified, already-established behavior without requiring implementation.
- `migrate` can create or convert living specifications through verified, meaning-preserving migration.
- `close` verifies that all required consolidation has been completed.

The previous general rule that only `close` may change living specifications must be revised.

Do not require bootstrap to perform a meaningless implementation activity merely to make its specifications established.

Other activities retain their existing responsibility boundaries unless a concrete requirement establishes a necessary adjustment.

Future Curate will be another deliberately authorized mechanism for meaning-preserving direct specification maintenance, but it is not part of this implementation.

## 15. Retaining applied deltas

### 15.1 Agreed decision

Successfully consolidated delta operations must remain in the active change until `close`.

We initially considered deleting each delta immediately after consolidation and updating its references.

That approach was rejected after investigating its effects on review and traceability.

Deleting applied deltas would lose information such as:

- The complete agreed change.
- Which elements were added, modified, renamed, or removed.
- The reason for removing behavior.
- Which specific modification was referenced by another delta.
- The original intended result used for implementation verification.
- Relevant Before information.

Do not compensate for these losses by copying the delta contents into `idea.md`, `tasks.md`, or a separate change record.

Retain the actual delta operations.

This preserves their original responsibility and avoids unnecessary artifact transformations.

### 15.2 Applied metadata

Record successful consolidation using tooling-managed Applied metadata.

Example:

```markdown
## ADDED Requirements

### Requirement: Cancellation confirmation [DELTA-8M4K7X2P9R3T]

**Creates:** [REQ-5M8K2R7T4W3X]
**Applied:** Yes

The system SHALL notify customers after their
order has been successfully cancelled.
```

For a modified requirement:

```markdown
## MODIFIED Requirements

### Requirement: Order cancellation [DELTA-3W7K9R2M8T4X]

**Target:** [REQ-4F8N2R6D7W3K]
**Applied:** Yes

**Before:**

Customers SHALL be able to cancel orders within
30 minutes of placement.

**After:**

Customers SHALL be able to cancel orders within
60 minutes of placement.
```

Because permanent element IDs are now generated during definition, the earlier proposal for a separate Result field to record a newly generated identity during consolidation is generally unnecessary.

Creates already declares the permanent resulting identity.

Do not retain Result merely because it appeared in an earlier design proposal.

The exact grammar and representation of Applied metadata must be made consistent with the final parser design.

### 15.3 Recorded operation versus derived state

Hive previously established a design principle that state should be derived rather than redundantly stored. This was recorded in D8.

We have agreed to refine that principle.

Applied records that a particular consolidation operation was performed.

It does not independently establish:

- Current specification consistency.
- Current implementation correctness.
- Continued validity of verification evidence.
- Change readiness.
- Completion of the entire change.

Those properties must be derived or established from appropriate evidence.

A living specification matching After does not necessarily prove that the corresponding delta was applied. An independent change may have produced the same result.

Conversely, a recorded applied operation does not prove that later authorized changes have not altered the resulting element.

Distinguish the occurrence of consolidation from the current validity of its result.

Do not introduce additional stored state values without a demonstrated need.

### 15.4 Projection

Pending and applied operations have different projection semantics.

Pending operations contribute to the projected future specification state.

Applied operations already have their effects in the living specification state.

Do not apply them again when generating a projection.

Applied operations remain available for:

- Review.
- Traceability.
- Understanding the complete change.
- Dependency resolution.
- Investigation of subsequent inconsistencies.

Their retention must not create duplicate requirements or scenarios in projected states.

### 15.5 Subsequent changes and findings

If a review finds that implementation does not match the agreed applied delta, correct the implementation.

If the living specification does not match the agreed applied delta because of a consolidation defect, correct the consolidation defect.

If the agreed product intent itself must change, establish an authorized subsequent delta operation.

Do not silently modify an applied delta merely to legitimize different implementation behavior.

Do not reset Applied simply because a test later fails.

The technical design must handle legitimate subsequent operations against an already modified element, including ordered operations within the same active change.

Avoid silently losing the original agreed intent or introducing ambiguous application order.

## 16. Artifact responsibilities

Preserve the following separation of responsibilities.

| Artifact | Responsibility |
|---|---|
| `idea.md` | Motivation, objective, original intent, and scope |
| Delta specifications | Agreed changes to product intent |
| `design.md` | Technical solution and decisions |
| `tasks.md` | Implementation work and progress |
| Living specifications | Established product behavior |
| Session logs | Context continuity between sessions |
| Version control | Historical repository states and changes |

Do not turn `idea.md` into a change journal.

Do not move applied delta contents into it.

Do not require `tasks.md` to serve as the sole source of requirement traceability, particularly because it is optional.

Tasks may reference multiple requirements, scenarios, or delta operations where useful.

Do not assume a one-to-one mapping.

Applied deltas remain the primary description of the agreed change until closing.

## 17. Session continuity during implementation

Extend the existing Hive session-log concept to `implement`.

The purpose is exclusively context continuity.

For example, an implementation may be interrupted and resumed in a new coding-agent session.

The temporary log may help preserve:

- The current working context.
- Relevant investigation findings.
- Approaches already considered.
- Unresolved implementation problems.
- Knowledge not yet transferred into appropriate artifacts.
- Where the work should resume.

Reuse the existing session-log concept and lifecycle.

Do not invent a separate implementation-log system.

Session logs must not become:

- A progress registry.
- A consolidation registry.
- A dependency registry.
- A specification history.
- A permanent audit record.
- A mandatory source for reviewing or closing a change.

Nothing essential to durable project integrity should depend exclusively on a temporary session log.

Inspect the actual session-log design to determine the minimum necessary adjustments for implementation sessions.

## 18. Review and specification integrity

Review must remain possible without consulting Git history.

It should have access to the relevant:

- `idea.md`
- Delta specifications, including pending and applied operations
- Living specifications
- Technical design
- Tasks, where available
- Implementation
- Tests
- Verification evidence

The retained delta operations and their Before/After information provide an independent description of the intended transformation.

Review should be able to investigate:

- Whether the agreed change was realized.
- Whether intentionally removed behavior is absent.
- Whether unchanged behavior was preserved.
- Whether established specifications match applied operations.
- Whether the implementation matches established and planned intent.
- Whether verification evidence remains valid.
- Whether a finding represents an implementation defect, specification defect, consolidation defect, or newly requested product change.

Do not assume that passing structural validation establishes semantic correctness.

Do not assume that a passing test proves complete implementation of every associated requirement.

The completeness of the agreed intent must remain independently reviewable.

The review design should remain consistent with Hive's existing use of personas, delegated reviewers, and decision authority.

Avoid expanding review into an unnecessarily broad mandatory process.

## 19. Close

The purpose of `close` changes because consolidation no longer happens exclusively at the end of an entire change.

Close should become the activity responsible for completing and cleaning up a successfully realized change.

Its responsibilities include ensuring that:

- Agreed work is complete.
- Applicable verification has succeeded.
- Existing evidence remains valid.
- The complete agreed intent has been realized.
- All required delta operations have been consolidated.
- Remaining dependencies and effects on other changes are addressed.
- Relevant lasting knowledge has been transferred to its appropriate authoritative location.
- The user has authorized closing.
- Temporary change artifacts can safely be removed.

Close should not be the first point at which the entire established product intent is written into living specifications.

After successful closing, applied and pending delta artifacts belonging to the completed change must not remain as a permanent archive.

Preserve Hive's principle of removing completed change folders instead of maintaining a second history alongside version control.

## 20. Separate Discard activity

Introduce a separate, focused `discard` activity.

This decision was approved after discussing whether discard should remain an alternative outcome of close.

The intentions differ:

- Close completes a successfully realized change.
- Discard abandons planned work that should no longer be pursued.

Separating them should improve responsibility clarity and avoid overloading close.

### 20.1 Discard responsibilities

Discard should:

- Determine which change is being abandoned.
- Examine pending operations and incomplete work.
- Identify affected dependencies and references.
- Determine the consequences of removing the planned change.
- Discuss decisions with the user where necessary.
- Perform authorized adjustments.
- Remove appropriate temporary artifacts.
- Verify the resulting structural and specification integrity.

Do not merely delete a missing prerequisite from a dependent change and assume the dependent change is still valid.

A dependent change may require revision, another prerequisite, or discarding.

### 20.2 Partially realized changes

Incremental consolidation means an active change may contain both established and still-planned behavior.

Discarding the remaining planned work must not automatically reverse already established behavior.

Already consolidated requirements and corresponding implementation generally remain established unless the user explicitly intends to reverse them.

Investigate incomplete implementation work so that discarding a change does not silently leave unauthorized, behavior-changing code without an appropriate specification.

The user must be informed where the result requires a decision about what is retained or removed.

### 20.3 Discarding versus reverting

Do not introduce a Hive-specific revert activity or rollback engine.

Reverting established behavior is a different intention from abandoning planned work.

An isolated feature branch can be discarded using ordinary version-control mechanisms.

A targeted reversal may require normal software development, specification changes, or an ordinary Git revert.

An agent may inspect Git history if available and useful for a user-requested reversal.

Hive must not automatically reconstruct every historical modification made during a change.

Do not maintain historical specification versions merely to support hypothetical rollbacks.

Core integrity checks for discarding pending work must nevertheless be possible without Git history.

## 21. Parallel development

### 21.1 Changes created in the same visible development state

When an existing pending change is visible in the current project state, a newly defined change should account for it where relevant.

An agent failing to discover an already visible relevant delta may represent a discovery or reliability problem.

Stable IDs and deterministic overlap detection should improve this.

Do not respond by indiscriminately adding large numbers of new skill instructions.

### 21.2 Independently developed branches

Consider two developers who independently create changes on separate branches.

Neither agent can necessarily know about the other's pending change.

If both branches are merged, Hive may subsequently encounter overlapping or incompatible changes.

This is not necessarily a failure of either original agent.

Hive should reliably identify relevant inconsistencies once they become part of the same development state.

It should not implement a distributed coordination or locking system to prevent their creation.

### 21.3 Git conflicts versus semantic conflicts

Git may detect conflicting textual changes to the same lines.

Hive must not duplicate Git's merge machinery.

However, separate delta files can modify the same requirement without causing a textual conflict.

Different requirements or scenarios can also become semantically contradictory while Git merges their changes successfully.

Examples include:

- One change permits cancellation within 60 minutes.
- Another introduces a scenario rejecting cancellation after 31 minutes.
- Git successfully merges both.

Stable identities, Before/After checks, reference resolution, and semantic assessment address different aspects of this problem.

Do not claim that the approved mechanisms can deterministically identify every semantic conflict.

## 22. Delta file organization

Continue mirroring the organization of living specification files within change delta directories where appropriate.

This is useful for human readability and discoverability.

For example:

```text
specs/
└── orders/
    └── lifecycle.md

changes/
└── extend-cancellation-period/
    └── specs/
        └── orders/
            └── lifecycle.md
```

However, the file path must no longer be the authoritative identity of the target specification.

Use stable element identities for resolution.

A move or rename of a living specification must not invalidate a delta merely because the original path differs.

The exact behavior of mirrored paths after a structural relocation requires technical design.

Do not unnecessarily couple identity resolution to organizational conventions.

Do not introduce extensive specification restructuring mechanisms solely for the future Curate activity.

## 23. Complete delta format

The examples throughout this document establish the approved conceptual direction.

The complete grammar still needs to be designed against the actual repository.

In particular, determine coherent representations for:

- Adding a new specification.
- Modifying a specification title.
- Removing a specification.
- Modifying Purpose.
- Adding requirements.
- Modifying requirement statements.
- Renaming requirements.
- Removing requirements.
- Adding scenarios.
- Modifying scenarios.
- Renaming scenarios.
- Removing scenarios.
- Adding, modifying, and removing rationale.
- Nested operations.
- Structural grouping headings.
- Creates and Target metadata.
- Before and After information.
- Depends on metadata.
- Applied metadata.

The approved semantic vocabulary is based on:

| Concept | Meaning |
|---|---|
| Creates | Permanent identity of a new element |
| Target | Permanent identity of an existing element |
| Before | Expected starting state |
| After | Intended resulting state |
| Depends on | Required preceding delta operation |
| Applied | Recorded successful consolidation |
| Reason | Reason for the concrete change |
| Rationale | Enduring reason behind established behavior |

Do not interpret these illustrative Markdown examples as a fully specified parser grammar.

For example, the correct nesting of Before and After blocks containing scenario headings requires careful technical design.

The grammar should be:

- Human-readable.
- Predictable.
- Consistent.
- Unambiguous.
- Suitable for deterministic parsing.
- Convenient for coding agents.
- Proportionate to the actual needs of Hive.

Do not introduce an unnecessarily general-purpose patch language.

Before/After should preserve the relevant expected content without requiring unrelated unchanged content to be copied into every operation.

Determine precisely how independent requirement and scenario operations interact.

## 24. Responsibilities of existing activities

The following is the approved general direction, not a complete specification of every skill.

### explore

No fundamental responsibility change is expected.

### specify

Account for the new specification architecture, identities, normative and informative references, delta operation semantics, expected starting states, and relevant dependencies.

Preserve the existing decision-authority and questioning principles.

### design

Use the appropriate living and projected specification states.

Account for relevant references and established product intent.

Do not silently introduce product decisions while making technical decisions.

### plan

Relate implementation work to the agreed intent where useful.

Preserve flexible many-to-many relationships between tasks and specification elements.

Do not turn tasks into a duplicate specification collection.

### implement

Before implementing, establish that the relevant deltas and prerequisites remain valid.

Use deterministic tooling where possible.

Implement the agreed behavior, verify it, and incrementally consolidate successfully realized operations or coherent operation groups.

Support context continuity through the existing session-log concept.

### review

Review the complete relevant change, including retained applied operations.

Use Before/After semantics and available evidence to assess integrity.

Do not require Git history.

### fix

Preserve established and agreed intent while addressing defects and inconsistencies.

Do not legitimize implementation defects by silently modifying the intended behavior.

### next

Use deterministically derived information about operations, dependencies, consistency, and progress when determining appropriate next steps.

Do not infer readiness merely from a stored Applied marker or the absence of open questions.

### close

Verify successful completion, integrity, and appropriate cleanup.

Do not defer all consolidation to closing.

### discard

Introduce the focused activity described earlier.

### bootstrap

Support establishing verified specifications for behavior that already exists without an artificial implementation phase.

### migrate

Support the new format and stable identities while preserving established meaning.

### improve

No fundamental responsibility change is expected.

Do not use improve as a substitute for the future Curate activity.

For all affected skills, determine the minimum necessary instruction changes.

Do not reproduce the specification format and tooling algorithms separately inside every skill.

## 25. Deterministic tooling

Hive already has tooling supporting operations such as:

- validate
- project
- consolidate
- related
- status

Extend or revise existing mechanisms where appropriate.

Do not introduce a separate command for every newly identified responsibility.

The exact tooling interface is a technical design decision.

The tooling should support the necessary deterministic operations, including:

- ID generation.
- Parsing.
- Identity uniqueness checks.
- Reference resolution.
- Reference integrity.
- Discovery of incoming and outgoing references.
- Operation target resolution.
- Projection of pending changes.
- Recognition of applied operations.
- Expected starting-state validation.
- Incremental consolidation.
- Coherent operation groups.
- Preservation of unaffected content.
- Dependency resolution.
- Derived change dependencies.
- Cycle detection.
- Structural overlap detection.
- Operation-aware validation of additions, modifications, renames, and removals.
- Atomic specification and operation-metadata updates.
- Migration where appropriate.

The tooling reports facts and performs structural operations.

It does not become the authority for deciding:

- Whether product intent should change.
- Whether two requirements are semantically equivalent.
- Whether an implementation is correct.
- Whether verification evidence is adequate.
- Whether a meaningful product conflict should be resolved in a particular way.

These remain responsibilities of the applicable activities and authorized decisions.

## 26. Migration

Existing Hive specifications currently use identities derived from paths and element names rather than stable IDs.

The new format requires an appropriate migration strategy.

Investigate the existing migration mechanisms before designing a new one.

Consider:

- Living specifications without IDs.
- Existing requirement and scenario names.
- Existing delta specifications.
- Active changes.
- Existing dependencies.
- Existing reference conventions.
- Partially implemented changes.
- Historical organizational conventions.
- Existing test fixtures and Hive's own specifications.
- Preservation of established product intent.

Assign stable identities deterministically through tooling-supported migration.

Existing element names and paths may provide sufficient mapping information in many cases.

Ambiguous mappings must not be silently guessed.

Migration must not become an opportunity to reinterpret or reorganize unrelated product intent.

Hive has not yet been publicly released according to previous repository investigations. Verify the relevant compatibility assumptions.

Do not introduce indefinite support for two specification formats without a concrete need.

Where a direct migration is appropriate, prefer it over maintaining parallel implementations.

## 27. Tests and agent evaluations

Hive already has deterministic tooling tests and an agent evaluation infrastructure.

Reuse and extend these.

### 27.1 Deterministic tests

Use ordinary tooling and integration tests for behavior that does not require model judgment.

Relevant areas include:

- ID format and generation.
- ID uniqueness.
- Reference parsing and resolution.
- Unknown and ambiguous references.
- Added, modified, renamed, and removed elements.
- Before/After validation.
- Detection of stale starting states.
- Preservation of untouched content.
- Nested requirement and scenario operations.
- Projection of pending operations.
- Exclusion of applied operations from repeated projection.
- Incremental consolidation.
- Atomic consolidation of coherent operation groups.
- Failed consolidation and recovery.
- Consistent application metadata.
- Explicit and derived dependencies.
- Dependency cycles.
- Missing prerequisites.
- Reference integrity after removals.
- Migration.
- Relevant parallel branch and merge scenarios.

Temporary Git repositories can be useful test fixtures for branch-related situations.

This does not imply that Git history becomes a mandatory runtime dependency of Hive activities.

### 27.2 Agent evaluations

Use existing evals to establish whether agents understand and correctly apply the new concepts.

Relevant behavior includes:

- Choosing cohesive specification subjects.
- Discovering existing relevant requirements.
- Reusing common rules instead of duplicating them.
- Correctly expressing normative and informative references.
- Understanding the difference between planned and established behavior.
- Distinguishing dependencies, overlaps, conflicts, and staleness.
- Preserving unchanged product intent.
- Responding appropriately to invalid expected starting states.
- Performing appropriate verification before consolidation.
- Reviewing applied and pending operations together.
- Handling findings after partial consolidation.
- Respecting decision authority.
- Handling discard without silently changing established behavior.
- Resuming interrupted implementation using appropriate temporary context.

Do not create an excessive number of narrowly targeted evals.

Prefer representative scenarios demonstrating that the underlying methodological concept works.

Previous reliability investigations showed that adding an evaluation and another instruction for every observed failure does not necessarily improve overall reliability.

Do not claim agent behavior has been verified merely because deterministic tooling tests pass.

## 28. Documentation

Update all affected authoritative specifications, instructions, templates, and documentation coherently.

Relevant documentation should explain:

- Hive's own specification architecture.
- How specifications can be organized.
- How organization grows naturally with the project.
- Default naming conventions.
- Stable identities.
- Specification rationale.
- Intent-driven development.
- Normative and informative references.
- Reuse of shared product rules.
- Delta operation identities.
- Expected starting states.
- Dependencies.
- Incremental consolidation.
- Applied operations.
- Close and Discard.
- The relationship between Hive and ordinary version-control practices.

The user-facing README must specifically explain the value of rationale and its relationship to intent-driven development.

Do not restrict the documentation update to technical format documentation.

Users should understand the methodological purpose of the architecture, not only its syntax.

Historical design decisions that conflict with this initiative must be deliberately superseded, revised, or otherwise reconciled according to Hive's established design-document conventions.

Avoid leaving contradictory statements in skills, living specifications, README files, framework descriptions, or tooling documentation.

## 29. Reported findings from previous repository investigations

Previous Claude sessions inspected a repository state at commit:

```text
0ac653e02d6879826d9d963b96f9d49314118b42
```

They reported running 51 successful tooling tests and additional experiments using temporary projects and Git repositories.

Agent evals were not rerun as part of those particular investigations.

The findings below are historical reported evidence. Verify their relevance against the actual current repository before relying on them.

### 29.1 Existing format and identity

Reported findings:

- Living specifications are identified by their relative file paths.
- Requirements are identified by names within specifications.
- Scenarios are identified by names within requirements.
- The current format explicitly rejects stable IDs.
- Delta files mirror the living specification paths.
- Existing references are largely natural-language or path-based.
- The tooling does not currently resolve the proposed stable ID references.
- Renaming and moving specifications can affect delta addressability.

Relevant historical decisions include D2, D3, D13, and D14.

### 29.2 Existing organization

Reported findings:

- The current default is one Markdown file per capability.
- Domain directories are optional.
- No general cohesive-unit definition exists beyond capability organization.
- The tooling does not validate the living specification collection as a complete interconnected set.
- The specify activity lacks sufficiently developed criteria for choosing an existing specification versus creating a new one.
- The current discovery and relationship mechanisms rely substantially on paths, names, and semantic searches.

The new architecture deliberately broadens the definition beyond capabilities.

### 29.3 Current consolidation

Reported findings:

- Only close ordinarily consolidates deltas into living specifications.
- Consolidation applies a complete change at once.
- The tooling applies all relevant changes or none.
- The tool checks dependencies and whether deltas structurally fit.
- Additional verification and completion requirements are enforced through skill instructions.
- A temporary experiment successfully consolidated a change containing an open question and an incomplete task because those checks are currently the skill's responsibility.
- Migrate can write verified conversions directly into living specifications.
- Bootstrap currently depends on close to establish specifications without implementation.
- No historical record was found showing that incremental consolidation had previously been seriously considered and rejected.

Relevant locations reported:

```text
plugin/skills/close/SKILL.md
plugin/skills/implement/SKILL.md
plugin/skills/bootstrap/SKILL.md
plugin/skills/migrate/SKILL.md
plugin/scripts/hive.py
specs/product/tooling/specification-tooling.md
specs/product/skills/activities.md
```

Historical decisions D14, D23, D27, and D67 are particularly relevant.

### 29.4 Existing stale-delta problem

Reported experiments demonstrated:

- Two different changes can modify the same requirement.
- After one change is consolidated, another older delta can remain structurally valid.
- Consolidating the older delta can silently overwrite newer behavior.
- A MODIFIED operation can omit an existing restriction without the tooling reporting a structural error.
- Existing checks do not comprehensively protect against those conditions.

The proposed Before/After semantics address these specific limitations.

Do not assume that introducing stable IDs alone solves them.

### 29.5 Existing branch assumptions

Reported findings:

- Status and related cannot see changes that exist exclusively on another branch.
- Two branches modifying the same textual content may produce ordinary Git merge conflicts.
- Semantically contradictory changes to different elements may merge without textual conflicts.
- A pending delta can remain valid after another branch introduces changes to its target requirement.
- A dependent change may retain a reference to a prerequisite change that was closed on another branch.
- Existing skills do not comprehensively address that missing-prerequisite case.
- Existing agent evals reportedly use single-branch repositories.
- Hive's own previous changes were typically consolidated on feature branches before being merged to main.
- The documented GitHub workflow for Hive itself is not a mandatory workflow for consuming projects.

Relevant historical decisions include D4, D23, D46, D67, and D68.

### 29.6 Existing review limitations

A previous investigation established why immediately deleting applied deltas was insufficient.

Review currently uses delta specifications as:

- The subject of product-definition review.
- The agreed yardstick for design.
- The agreed yardstick for planning.
- The agreed yardstick for implementation.

Existing `idea.md`, `design.md`, and `tasks.md` do not reliably preserve the complete original delta definition.

Reported measurements of explicit name references in tasks:

| Sample | Requirements named | Scenarios named |
|---|---:|---:|
| Five built evaluation fixtures | 12 of 13 | 16 of 41 |
| Eleven previously closed Hive changes with tasks | 13 of 113 | 22 of 372 |

These counts did not include indirect references that may have existed.

Nevertheless, they demonstrate that existing tasks cannot be assumed to preserve the complete change scope.

Tasks are also optional.

Removing applied deltas would particularly lose information about removed elements, rename operations, and the reason for specific changes.

Retaining deltas resolves much of this problem.

Before/After information addresses the additional gap that the old content was not previously retained in ordinary modification deltas.

### 29.7 Existing Applied behavior

An earlier experiment established that retaining an already consolidated delta without changing projection and validation semantics causes failures.

For example, reprojecting an ADDED requirement after it has been consolidated can produce duplicate requirement errors.

Applied operations must therefore be explicitly distinguished from pending operations in tooling behavior.

### 29.8 Existing discard behavior

Discarding currently exists as an alternative outcome of close.

Reported current responsibilities include:

- Explicit user authorization.
- Handling findings and lasting knowledge.
- Investigating partially implemented work.
- Removing or transferring behavior-changing code where necessary.
- Treating dependent changes.
- Removing the change folder.
- Leaving living specifications unchanged.

That behavior was designed under the assumption that no deltas had been consolidated before close.

Incremental consolidation changes that assumption.

The new separate Discard activity must distinguish abandoning pending work from reverting already established behavior.

Do not simply copy the old discard logic into a new skill without reconsidering those responsibilities.

### 29.9 Existing inconsistencies

Previous investigations reported possible contradictions involving:

- The general rule that only close changes living specifications, despite migrate being an exception.
- Verification versus explicit acceptance before consolidation.
- Stale-delta detection in historical design decisions versus current skill instructions.
- D67's description of the stale-check mechanism.
- Documentation describing parallel development without sufficiently clarifying visibility limitations.
- Outdated descriptions of consolidation as model judgment.
- References to permanent archiving despite the decision to remove closed changes.
- Inconsistent descriptions of what close and discard may modify.
- Existing use of Git history as a stale-assumption check.
- Review limitations after a change folder has been removed.

Investigate and reconcile relevant inconsistencies as part of this initiative.

Do not automatically treat every historical design decision as correct.

The purpose of this initiative is to improve existing design where necessary.

## 30. Decisions that are conceptually settled

The following decisions are approved and should be treated as the starting constraints for further design.

| Area | Approved direction |
|---|---|
| Specification definition | Cohesive unit of product intent |
| Capability restriction | Removed |
| Organization | Hive-defined default with project-level overrides |
| Initial organization setup | Not mandatory |
| Growth | Organization evolves naturally |
| Directories | Organizational only |
| Naming | Lowercase kebab-case paths and meaningful titles |
| Granularity | Based on cohesion, not arbitrary size limits |
| Permanent identities | SPEC, REQ, and SCN |
| Operation identities | Independent DELTA IDs |
| ID format | Prefix plus 12 uppercase Crockford Base32 characters |
| ID generation | At definition, including in deltas |
| Living headings | Permanent element IDs |
| Delta headings | Delta IDs |
| Element association | Creates and Target |
| Rationale | Optional enduring explanation |
| Scenarios | Preserve Given/When/Then |
| References | Normative and informative |
| Reference syntax | Shared bracketed ID syntax |
| Relationship registry | None |
| Automatic inheritance | None |
| Expected starting state | Temporary Before/After semantics |
| Content hashes | Not part of the design |
| Permanent version history | None |
| Delta dependencies | Explicitly supported |
| Change dependencies | Explicit and derived |
| Circular dependencies | Invalid |
| Partial prerequisite implementation | Insufficient |
| Administrative closing as prerequisite | Not required when fully realized, verified, and consolidated |
| Missing prerequisites | Must not silently count as fulfilled |
| Consolidation | Incremental |
| Consolidation granularity | Individual operations or coherent groups |
| Consolidation prerequisite | Appropriate realization and verification |
| Applied deltas | Retained until close |
| Applied metadata | Tooling-managed record of consolidation |
| Readiness and consistency | Derived independently |
| Delta path mirroring | Retained for readability |
| Actual target resolution | Stable identities |
| Close | Completion, integrity, and cleanup |
| Discard | Separate focused activity |
| Hive-specific revert | None |
| Implementation session logs | Context continuity only |
| Git history | Optional supplementary context |
| Git workflow | Project responsibility |
| Migration | Reuse existing mechanisms where appropriate |
| Tests and evals | Extend existing infrastructure proportionately |
| Curate | Separate initiative |
| Technical Specifications | Separate initiative |

Do not treat earlier contradictory proposals as additional requirements.

In particular, the following earlier proposals were superseded:

- Generating permanent element IDs only during implementation.
- Deleting applied deltas immediately.
- Copying applied delta information into idea.md.
- Using session logs as a consolidation or progress registry.
- Requiring Git history to reconstruct the scope of an active change.
- Requiring administrative closing of every prerequisite before any dependent implementation.
- Keeping discard as merely an alternative outcome of close.

## 31. Remaining technical design work

The conceptual direction is established, but this handover deliberately does not prescribe all implementation details.

Use Hive's methodology to resolve the remaining work.

Important technical questions include:

### Format and grammar

- How are all specification-level, requirement-level, and scenario-level operations represented consistently?
- How are grouping headings distinguished from operations?
- How are nested Before/After blocks represented without parser ambiguity?
- How are rationale and purpose changes represented?
- What is the exact format of multiple dependencies?
- How are metadata references distinguished from ordinary specification references?
- How is uniqueness evaluated when an element appears both in a living specification and in an applied delta?

### Consolidation

- How does the tooling select individual operations or coherent operation groups?
- How is the expected starting state obtained and checked?
- How are unaffected properties and subordinate scenarios preserved?
- How are operation effects and Applied metadata updated atomically?
- How are subsequent authorized operations against the same element handled?
- How does an interrupted consolidation recover safely?
- How is legitimate supersession distinguished from an inconsistent applied result?

### Dependency lifecycle

- How are dependencies resolved against living, pending, applied, and projected states?
- How is whole-change fulfillment derived?
- How are fulfilled dependencies treated without a permanent historical registry?
- How are missing dependencies handled after independent branch merges?
- How are operations against newly introduced elements resolved?
- How is unresolved prerequisite behavior distinguished from an intentionally discarded prerequisite?
- What happens when a prerequisite's agreed content changes?

### Review and integrity

- How is the complete agreed transformation verified after partial consolidation?
- How are intended removals and unchanged content evaluated?
- How are subsequent review findings addressed without changing the original authorized intent?
- Which checks belong to tooling and which require semantic judgment?
- How can the existing review methodology remain focused?

### Activity changes

- Which existing instructions actually need modification?
- Which existing rules become obsolete or contradictory?
- Which new responsibilities can be expressed through tooling rather than skill expansion?
- How should the new Discard activity interact with partially realized changes?
- How do bootstrap and migrate establish specifications under the new lifecycle?
- How is the existing session-log mechanism reused during implementation?

### Migration and verification

- How are existing specifications and active changes migrated?
- How are historical names and paths mapped to stable identities?
- How are existing fixtures and evals adapted?
- How is semantic preservation verified during migration?
- Which representative tests and evaluations provide sufficient confidence?

These are not requests for more conceptual invention.

Resolve them within the approved direction and normal technical design authority wherever possible.

Bring consequential methodological decisions, ambiguities, and genuine architectural blockers to me.

## 32. How to proceed using Hive

Start by understanding the actual current repository and its authoritative artifacts.

Do not assume that the historical commit or reported findings represent the current branch exactly.

Identify which parts of this handover are already supported, which contradict current behavior, and which require new capabilities.

Use Hive's own activities to establish the appropriate change artifacts.

I intend to use the current Hive methodology to produce the specifications, technical designs, plans, and implementation work for its successor specification model.

Do not create all artifacts automatically from this document without applying the corresponding activities and their decision-authority requirements.

Do not force all work into a single change.

Determine a sensible decomposition based on actual cohesion, implementation dependencies, migration constraints, and verification needs.

Consider how Hive's own instructions and specifications can be migrated safely while Hive is being used to develop the changes.

Keep temporary incompatibilities and sequencing concerns visible.

When appropriate, discuss a small number of meaningful alternatives with their concrete implications.

If an agreed decision creates a significant contradiction or prevents a coherent implementation, explain the evidence and recommend how to address it.

Otherwise, proceed using the agreed direction rather than reopening the same conceptual discussions.

The desired result is a coherent, maintainable, standards-informed evolution of Hive's specification system that improves reliability while preserving its methodological simplicity.

The result should not be a larger collection of instructions compensating for an unnecessarily complicated underlying model.

Use Hive to carry this initiative forward.
