# Technical specifications

## What and why

Should Hive maintain a living account of the technical properties a project has deliberately chosen to keep? A developer or coding agent starting a new change needs to know which choices still bind the work, where they apply and why.

The owner has seen agents overlook technical documentation written for people, miss its relevance or treat a binding decision as advice. The code alone cannot settle the question. Finding PostgreSQL in use tells a developer little about whether they may replace it, use another database for one module or rely on PostgreSQL-specific features.

A change can satisfy every product requirement and still erode the architecture. For example, a new screen might work perfectly while taking ownership of state that other screens need to reuse. Once the original design and its reasons are gone, reviewers may have no reliable basis for recognizing the mistake.

The aim is to preserve that intent across changes, people, agents and sessions. Whether Hive-managed technical specifications would do this more reliably than the project's existing resources remains untested.

## What was decided

The owner decided to explore technical specifications separately from the [specification model](../specification-model/idea.md) and [specification curation](../specification-curation/idea.md). The [specification model handover, section 4](../specification-model/handover.md#explicitly-excluded-technical-specifications) leaves room for shared identities and references without designing for hypothetical needs.

The decision covers the separation of the work. Whether to introduce a second specification type is still open. The preferences, examples and proposals below come from the owner's discussion and handover of 2026-12-15.

## What Hive does today

Checked at `4081b3e`.

- [Living specifications](../../specs/specifications.md) define product intent. They cover business rules, processes, constraints and qualities such as accessibility or data retention. A product requirement can apply even when a user cannot observe it directly.
- [Design](../../specs/skills/design.md) records significant technical decisions and their reasons for one change in `design.md`. If a design choice would settle product behavior, that part remains a product decision. Authority to make technical decisions does not extend to it.
- [Closing](../../specs/skills/close.md) accounts for lasting knowledge before deleting temporary artifacts. A binding constraint has to be preserved or explicitly withdrawn. The [current instructions](../../plugin/skills/close/SKILL.md#what-both-outcomes-do-first-lasting-knowledge) use the project's own guides, conventions and architecture records. Hive prescribes no common technical format. This is the part of [D64](../../docs/design/decisions.md#d64-what-is-established-what-is-still-to-be-decided-and-what-is-accepted-as-a-hypothesis-2026-12-11) the owner wants to reconsider.
- [Decision authority and evidence](../../specs/skills/activities.md) still apply. A decision needs the user's choice, established project knowledge, a necessary consequence of either or valid delegation. An existing implementation alone establishes no binding technical rule.

## What the owner wants to preserve

Two possible rebuilds explain the distinction.

1. With **product intent** alone, rebuild the same product with a different language, framework, packages or architecture wherever the product requirements leave that freedom.
2. With **product and technical intent** together, also preserve the technical properties the project chose to keep. Ordinary implementation details can still differ.

The reason for a requirement determines where it belongs. A product that promises PostgreSQL-compatible extensions has a product requirement. A team that commits to PostgreSQL for persistence has made a technical choice. An existing installation of PostgreSQL could also be incidental.

| Kind of knowledge | Example | Possible home |
| --- | --- | --- |
| Product intent | A customer may cancel an order until it ships. | Product specification |
| Technical intent | Changes to order state must be stored as immutable domain events. | Technical specification |
| Current implementation | Particular classes, handlers and storage libraries implement the event stream. | Code |
| Explanation | A diagram walks a developer through cancellation and event handling. | Documentation |
| Instructions for an agent | Run the project's checks before finishing a change. | Project instructions such as `AGENTS.md` or `CLAUDE.md` |

The owner expects less reliance on separately maintained prose as agents take on more development work. Documentation still has a purpose wherever people need explanations, diagrams, examples, onboarding material or user guides. It can explain any of the other kinds of knowledge. Some developer and user documentation might be generated from specifications.

## Three approaches discussed

| Approach | Attraction | Cost or risk |
| --- | --- | --- |
| A. Use one format for product and technical requirements | Share identities, references, deltas and consolidation directly | A reader has to distinguish what the product promises from choices about its realization. Structural constraints may fit behavioral scenarios poorly. |
| B. Give product and technical specifications distinct forms within Hive | Make each kind of intent easy to recognize and verify on its own terms | A second form needs maintenance and may need different rules for changes and consolidation. |
| C. Keep technical knowledge in project resources and improve how Hive finds, checks and updates it | Work with existing project practices and formats | Agents may still have to reconstruct which rules apply from several sources. |

The owner tentatively preferred **B** and liked the possibility of stable IDs for technical specifications themselves. A common technical format could make references portable across projects and let tooling consolidate technical changes deterministically. The strongest case made for **C** was the freedom to keep existing architecture records and engineering guides in their own formats. All three approaches remain open.

## Proposed boundary for technical intent

The discussion stopped at the question of whether lasting descriptive knowledge belongs alongside binding rules. The proposal was a binding core with optional explanation. A useful test would be **Would changing this property require a fresh technical decision?** If so, a later change should preserve it until someone with authority revises it.

- Possible candidates include a modular monolith, event sourcing or CQRS in a particular domain, allowed dependencies, public integration contracts, a persistence technology, containerized deployment, state ownership, error handling and binding engineering conventions such as restrictions on public setters in aggregates.
- A project may depend on a convention as much as on a broad architecture decision. Ignoring either could break a constraint, introduce inconsistencies or cause substantial rework.
- The current number of modules, private helper names, local variables, loop forms and trivial mappers usually describe implementation details. A particular algorithm might matter if the project deliberately requires it.
- “Orders communicates with Inventory through an event bus” is ambiguous. It could describe today's implementation or require every future implementation to keep that boundary. A reader needs to know which meaning applies.

## Formats and examples discussed

One option records a **decision** and the reasons for it. Another states a **requirement** that can be checked. The combined proposal states a binding decision and can add its rationale, consequences, references and a way to verify it. For example, adopting event sourcing could allow projections to be rebuilt while requiring attention to event schema compatibility and eventual consistency.

The sketches below are examples only. The paths, headings, ID prefixes, wording, technologies and choice of sections carry no decision for Hive or its users.

`technical-specs/frontend/state-management.md`

```markdown
# State management [TECH-7K3M9X2P4T6R]

## Purpose

Keep application state predictable and reusable across views.

## Decisions

### Decision: State ownership [DEC-4F8N2R6D7W3K]

The domain or application concern responsible for a state SHALL own it. An individual view SHALL NOT own that application state.

**Rationale:** State must remain reusable across views and independent of their lifecycle.

### Decision: Reactive state management [DEC-9T2W5B7K8M4X]

The application SHALL use Riverpod for reactive state management and expose state mutations through Notifiers.

### Decision: View composition [DEC-6R3M8K4T7X2P]

Views SHALL subscribe to the relevant providers and MAY combine independent sources of state. They SHALL NOT introduce dedicated ViewModels solely to aggregate existing state.

**Rationale:** An intermediate owner would duplicate responsibility for existing state.
```

`technical-specs/architecture/module-boundaries.md`

```markdown
# Module boundaries [TECH-8M4K7X2P9R3T]

## Purpose

Keep business modules independently maintainable and replaceable.

## Decisions

### Decision: Module communication [DEC-3W7K9R2M8T4X]

Modules SHALL communicate only through their public contracts. A module SHALL NOT access another module's internal implementation types.

**Rationale:** Depending on internal types makes replacing one module a change to its callers.

**Verification:** An architecture test can check dependencies between modules for access to internal types.
```

## Existing approaches to compare

These were starting points for investigation. No standard or framework was selected.

- **Architecture Decision Records (ADRs).** An ADR can record a binding decision, its context, status and consequences. The proposed distinction is how readers recover what holds now. They could follow records and their successors or read one consolidated rule and use version history for earlier states. The proposal would leave separate ADRs optional and avoid maintaining two authoritative copies.
- **arc42.** Its treatment of constraints, solution strategies, cross-cutting concepts, architecture decisions and quality requirements could help identify useful subjects. Adopting a full architecture documentation structure was never agreed.
- **Requirements engineering.** Compare the precision and verifiability of a required technical property with the context retained by a decision record.
- **Architecture tests and fitness functions.** A specification could identify the property to protect. Existing tools such as ArchUnit or a manual review could check it. A dependency rule may be clearer as a structural check than as a Given/When/Then scenario. The proposal needs no testing framework of Hive's own.

## How this could fit Hive

The owner wanted to build on the common specification mechanisms wherever they fit. [Stable identities and references](../../specs/specifications.md#requirement-permanent-identity-req-qd05e3zdk2wd) now exist for product specifications. A technical decision could refer to the specific product requirement it serves. Its own identity could survive renaming, moving and later reorganization.

Candidates for reuse include ID generation, reference resolution, naming and organization by subject, and future curation and refactoring. Deltas, conflict detection and consolidation might also be shared. Content and quality criteria could differ. Any missing capability in the common model would need to be identified before introducing a separate mechanism.

The following division of work was proposed. Each role remains open.

| Activity | Possible responsibility |
| --- | --- |
| `explore` | Recognize technical constraints and implications while understanding the idea. |
| `specify` | Define product intent with existing technical constraints in view. |
| `design` | Establish authorized technical intent and propose lasting changes to it. The Product Owner and Architect would keep their distinct decision responsibilities. |
| `plan`, `implement` | Account for both kinds of intent in the work and its checks. |
| `review`, `fix` | Check product behavior and technical conformance and use both to identify departures. |
| `close` | In the original sketch, consolidate product deltas from `specify` and technical deltas from `design`. |
| `bootstrap`, `migrate` | Establish intended properties from evidence or transfer authoritative knowledge from another format. |
| Future `curate` | Assess and reorganize both kinds without silently changing their meaning. |

The original sketch assumed consolidation at closing. The [specification model initiative](../specification-model/idea.md) also considers consolidation during implementation. The owner raised technical specifications in that discussion too. The timing for technical changes remains open, as does whether `design.md` would keep temporary design information or be replaced.

## What would show an improvement

Four problems can look like the same failure. An agent might never find a rule, find it but miss where it applies, read it as optional, or understand it and still violate it. Discovery, scope and references, authority, and verification address different parts of the problem.

The proposed benefit needs evidence from actual development tasks. The state ownership example could expose a change that passes functional tests but violates a technical decision. A useful comparison would also show whether agents leave incidental implementation details free to change. The cost of writing, finding and updating the extra material matters alongside any gain in reliability.

## Open Questions

- Should technical specifications contain only binding intent with optional explanation, or also lasting descriptive knowledge? This is where the discussion paused.
- Would a distinct Hive-managed type solve the problem better than a shared format or better use of existing project resources?
- Which technical properties warrant a lasting rule, and how can Hive avoid duplicating the implementation or freezing ordinary choices?
- How should Hive distinguish product requirements, technical constraints and change-specific decisions when one choice affects more than one of them?
- What belongs in explanatory documentation, agent instructions or ADRs, and how should existing authoritative records coexist with technical specifications?
- Should the basic unit be a decision, a requirement or a combination? How should a reader recognize what binds future work?
- What is the smallest useful format? Which parts of purpose, rationale, consequences, constraints, references, scenarios and verification criteria are required or optional?
- How should the type and its elements be named, identified, organized and linked to product requirements and to one another?
- Do technical changes need deltas? How are rules revised, superseded, checked for conflicts and consolidated, and when do they take effect?
- What role remains for `design.md`, and how do activities and personas share responsibility for proposing, authorizing and preserving technical intent?
- How would agents reliably find the relevant rules, recognize their scope and apply them during planning, implementation, review and repair?
- Which properties call for automated checks, which need human judgment, and what evidence establishes conformance?
- How would `bootstrap`, `migrate` and future `curate` distinguish established intent from observations and preserve meaning across formats and reorganizations?
- What comparison would show that agents respect technical intent more reliably and that the improvement justifies the additional work?
