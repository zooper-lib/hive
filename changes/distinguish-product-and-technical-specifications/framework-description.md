# Proposed wording for the framework description

Proposed on 2026-12-30 for `Hive-Framework-Description.md`, and agreed by the owner that day with three refinements, which the entries for 4.3, 8.6, 9.3, 11.1, 19 and 20 hold. The wording is applied when this change is built, and nothing in that document is changed before. The whole document was read for it. Each entry gives the passage as it stands and what would replace it. Titles of sections stay, so that no link to a section breaks. Passages that are not listed stay as they are.

What the edits do, in short: wherever the description says that specifications hold business behavior only, or that every piece of technical knowledge is the project's own to organize, it now names the second kind. The lifecycle names technical requirements where a design establishes them, where work applies them and where a change is consolidated. Nothing else is rewritten, and "behavioral specification" stays where a passage speaks of product behavior.

## 4.2 Behavioral emphasis

**Now:**

> The enduring value of a software project increasingly lies in its explicitly defined behavior, requirements, and decisions, rather than in any particular implementation of those requirements. Software code remains necessary and must be correct, secure, maintainable, and verifiable, but business specifications must be independent of the implementation whenever possible.

**Proposed:**

The enduring value of a software project increasingly lies in its explicitly defined intent, rather than in any particular implementation of it: what the product provides, and the technical decisions that say how it is to be realized and which technical properties must be preserved. Software code remains necessary and must be correct, secure, maintainable, and verifiable. Product specifications must be independent of the implementation whenever possible. Technical specifications state the technical intent that is to outlast a single change, and do not describe the code.

## 4.3 Project independence, second paragraph

**Now:**

> Project-specific technical knowledge remains within the project. Hive consumes that knowledge and can help consolidate new findings into the appropriate project artifacts, but it does not own the project's knowledge system.

**Proposed:**

Project-specific technical knowledge remains within the project. Its binding technical requirements are held as technical specifications in the project's repository. They stay the project's own: Hive prescribes where they stand, their format and their lifecycle, and the project decides what they require. Everything else, such as documentation, guides and instructions for agents, stays in the form the project chooses: Hive consumes that knowledge and can help consolidate new findings into the appropriate project artifacts, but it does not own the project's knowledge system.

## 5. Terminology, three rows of the table

**Now:**

> | Specification engine | The central capability responsible for managing behavioral specifications and changes to them. |

**Proposed:**

| Specification engine | The central capability responsible for managing product and technical specifications and changes to them. |
| Product specification | A specification of product intent: what the product provides, does, guarantees and requires of its surroundings. |
| Technical specification | A specification of technical intent: how the product is technically realized and which technical properties must be preserved. |

## 8.2 Product definition and behavioral specification, last paragraph

**Now:**

> The result is a set of delta specifications describing the proposed business behavior.

**Proposed:**

The result is a set of delta specifications to the product specifications, describing the proposed behavior.

The rest of the paragraph stays.

## 8.3 Technical design

**Now:**

> The activity considers the actual codebase, project documentation, architecture, engineering guides, conventions, relevant dependencies, and previously established technical decisions.

**Proposed:**

The activity considers the actual codebase, the living technical specifications, project documentation, architecture, engineering guides, conventions, relevant dependencies, and previously established technical decisions.

**Added as a new paragraph after "Technical discussions may go into substantial detail …":**

Where a technical decision is to hold beyond the change, it is written as a technical requirement: a delta to the technical specifications that says what it applies to. Not every decision of a design qualifies. A decision becomes a lasting requirement only with an authorization that covers its permanence and its scope, and a design does not silently change or remove an established technical requirement.

## 8.4 Implementation planning, first paragraph

**Now:**

> Implementation tasks are derived from the behavioral specifications, technical decisions, and the current project state.

**Proposed:**

Implementation tasks are derived from the specifications of the change, its technical decisions, the living requirements that apply to the work, and the current project state.

## 8.5 Implementation, second paragraph

**Now:**

> The agent should respect the established behavior and engineering constraints.

**Proposed:**

The agent should respect the established behavior, the technical requirements that apply to the work, and the project's engineering constraints.

## 8.6 Verification and acceptance

**Now:**

> The resulting implementation should be assessed against the behavioral specifications and relevant technical expectations.

**Proposed:**

The resulting implementation should be assessed against the product and technical requirements that apply to it.

**Now:**

> The implementation must be sufficiently accepted or verified before its planned behavioral changes are incorporated into the living specifications. Unapproved deviations must not be silently legitimized through retroactive specification changes.

**Proposed:**

The implementation must be verified before the planned changes, product and technical, are incorporated into the living specifications. Acceptance alone does not take the place of verification that is required. A change is not consolidated with known discrepancies within the agreed scope of a requirement it introduces. Unapproved deviations must not be silently legitimized through retroactive specification changes. Where the software does not meet a living requirement of either kind, that is a defect, and the discrepancy does not invalidate the requirement.

## 8.7 Specification consolidation

**Now:**

> Once a change has been implemented and verified, its accepted delta specifications are incorporated into the existing living specifications.

**Proposed:**

Once a change has been implemented and verified, its accepted delta specifications of both kinds are incorporated together into the existing living specifications.

**Now:**

> The living specifications then describe the updated, valid business behavior of the software.

**Proposed:**

The living specifications then state the updated, established intent: what the product is to provide, and what binds its technical realization. They state intent, and are no assurance that the software meets it.

## 9.1 Central responsibility, two bullets

**Now:**

> - Persistent living specifications representing valid business behavior.
> - Delta specifications representing planned changes to that behavior.

**Proposed:**

- Persistent living specifications representing established product and technical intent.
- Delta specifications representing planned changes to that intent.

## 9.2 Living and delta specifications

**Now:**

> There are two conceptual kinds of behavioral specifications:
>
> | Kind | Purpose |
> | --- | --- |
> | Living specifications | The authoritative description of the current valid business behavior of the software. |
> | Delta specifications | Proposed changes to that behavior, maintained in the context of a particular planned change. |

**Proposed:**

A specification is either living or a delta:

| Form | Purpose |
| --- | --- |
| Living specifications | The authoritative statement of the established intent for the software, product and technical. |
| Delta specifications | Proposed changes to that intent, maintained in the context of a particular planned change. |

**Now:**

> The same specification serves as a handover contract between product and technical responsibilities. The developer derives technical design and implementation tasks from it rather than rewriting it into a second behavioral specification.

**Proposed:**

The same product specification serves as a handover contract between product and technical responsibilities. The developer derives technical design and implementation tasks from it rather than rewriting it into a second behavioral specification.

## 9.3 Business behavior, not code

**Added before the first paragraph:**

Hive's specifications state two kinds of intent, in one format and each in a collection of its own:

| Kind | States |
| --- | --- |
| Product specifications | What the product provides, does, guarantees and requires of its surroundings. |
| Technical specifications | How the product is technically realized and which technical properties must be preserved. |

A requirement is classified by what it defines, not by who imposed it or who may change it. A repository can hold several products or capabilities that the project specifies in their own right, its own tooling included, and each can have requirements of both kinds.

**Now:**

> Specifications describe the software's required behavior and relevant business constraints. They do not document its internal class structure, persistence abstractions, framework usage, or implementation algorithms unless a particular externally relevant constraint is itself part of the requirement.

**Proposed:**

Product specifications describe the software's required behavior and relevant business constraints. They do not document its internal class structure, persistence abstractions, framework usage, or implementation algorithms unless a particular externally relevant constraint is itself part of the requirement.

**Now:**

> A requirement to retain an audit record may also belong in the specification if it is a genuine business or compliance requirement. The particular event persistence mechanism belongs in technical design or project engineering knowledge.

**Proposed:**

A requirement to retain an audit record may also belong in the product specification if it is a genuine business or compliance requirement. The particular event persistence mechanism belongs in technical design, and in a technical specification where the project decides that it holds beyond the change.

**Now:**

> Behavioral specifications should remain meaningful across refactorings, implementation changes, or technology migrations that do not change the software's business behavior. Technical work that leaves business behavior unchanged should not require fabricated behavioral changes.

**Proposed:**

A statement is a requirement, product or technical, only when two conditions hold: the software can fail to meet it, and the project decided that it holds beyond the change that introduced it. Technical specifications therefore hold only what binds. They are neither a description of how the system currently works nor a record of every decision a design made. Ordinary rules on how people or agents work on the project stay in the project's instructions.

References between the two kinds lead from technical to product specifications only. Product specifications should remain meaningful across refactorings, implementation changes, or technology migrations that do not change the software's behavior. Technical work that leaves that behavior unchanged alters technical specifications where it changes a lasting technical requirement, and requires no fabricated behavioral changes.

## 9.4 Specifications as authoritative business documentation

**Now:**

> Living specifications are the authoritative project documentation of business behavior. Future product discussions and feature development should use them to understand existing requirements and discover affected functionality.
>
> They are not a replacement for technical architecture documentation, engineering guides, operational documentation, or user manuals. Those documents serve different purposes and remain the responsibility of the project.

**Proposed:**

Living product specifications are the authoritative project documentation of business behavior, and living technical specifications are the authoritative statement of the technical requirements that bind its realization. Future product discussions, technical design and feature development should use them to understand existing requirements and discover what is affected.

They are not a replacement for descriptive architecture documentation, engineering guides, operational documentation, or user manuals. Those documents serve different purposes and remain the responsibility of the project.

**Now:**

> A specification is a cohesive unit of product intent, organized around a meaningful subject and containing the requirements that define it. A capability is one such subject. Business concepts, processes, lifecycles, shared rules, and cross-cutting and quality requirements are others.
>
> The collection grows with the product. Hive provides a default organization that needs no setup and no decision at the start of a project, and a project can override its conventions. Directories help people find specifications; they carry no meaning of their own and need not follow the structure of the implementation. A product rule normally has one authoritative definition, to which other behavior refers.

**Proposed:**

A specification is a cohesive unit of intent of one kind, organized around a meaningful subject and containing the requirements that define it. A capability is one such subject. Business concepts, processes, lifecycles, shared rules, and cross-cutting and quality requirements are others. A technical specification can concern any cohesive technical subject, such as a concern that holds across the software, a component of the system, or the technical realization of an area of the product.

Each of the two collections grows with the product. Hive provides a default organization that needs no setup and no decision at the start of a project, and a project can override its conventions within each collection. Apart from the two collections, directories help people find specifications and carry no meaning of their own. Product specifications need not follow the structure of the implementation; a technical specification may follow an architectural boundary where that is its subject. A rule normally has one authoritative definition, to which other requirements refer.

## 11.1 Project-owned knowledge, first two paragraphs

**Now:**

> The software project remains responsible for its technical documentation, engineering guides, conventions, architecture decisions, project-specific instructions, and their organization.
>
> Hive must not impose a documentation directory layout, a naming convention, a specific documentation format, or a mandatory project knowledge structure. The project may describe the location and usage of its knowledge in existing project instructions, such as `AGENTS.md`, or through other mechanisms appropriate to its coding environment.

**Proposed:**

The software project remains responsible for its technical documentation, engineering guides, project-specific instructions, and their organization.

Technical specifications are project-owned knowledge as well. Ownership and the authority to decide what they require remain with the project. What differs is that Hive prescribes their authoritative location, their format and their lifecycle: technical requirements, among them the conventions and architecture decisions the project decided to keep, have their authoritative home in the technical specifications, where they have identities, are changed through deltas and are consolidated like product requirements. Instructions for agents govern how agents work in the project and give orientation, and point to the specifications instead of repeating their rules.

Beyond the specifications, Hive must not impose a documentation directory layout, a naming convention, a specific documentation format, or a mandatory project knowledge structure. The project may describe the location and usage of its knowledge in existing project instructions, such as `AGENTS.md`, or through other mechanisms appropriate to its coding environment.

## 11.3 Distinguishing the types of knowledge, four rows of the table

**Now:**

> | Living specifications | Authoritative business behavior and business constraints. |
> | Delta specifications | Proposed changes to business behavior. |
> | Engineering guides and conventions | How software is developed in the relevant project and which rules apply. |
> | Architecture decisions | Significant technical decisions and their rationale. |

**Proposed:**

| Living specifications | Authoritative, established intent: product specifications for behavior and business constraints, technical specifications for the technical requirements that bind the realization. |
| Delta specifications | Proposed changes to that intent. |
| Engineering guides and conventions | How software is developed in the relevant project. What of it binds the software and is to last stands in a technical specification. |
| Architecture decisions | Significant technical decisions and their rationale. A decision in force as a lasting requirement stands in a technical specification, and the record of how it came about stays with the project. |

## 12.1 Scope of improvement, one bullet

**Now:**

> - Living or delta specifications where a behavioral omission or ambiguity is identified.

**Proposed:**

- Living or delta specifications where an omission or ambiguity is identified.

## 12.3 Root-cause analysis before adding instructions, one bullet

**Now:**

> - If the rule is missing, a project engineering guide may need to be extended.

**Proposed:**

- If the rule is missing, it may need to be established: as a technical requirement where it binds the software, or in a project engineering guide.

## 12.4 Implementation findings and departures from specifications

**Now:**

> Behavioral changes must be accepted on their own merits before consolidation.

**Proposed:**

Changes to requirements of either kind must be accepted on their own merits before consolidation.

## 13. Optional project memory

**Now:**

> The durable engineering lesson belongs in the project's relevant guide, if it is not already present.

**Proposed:**

The durable engineering lesson belongs in the project's relevant guide or, where it binds the software, in a technical specification, if it is not already present.

## 15.2 Existing projects without specifications

**Now:**

> Existing software may have extensive code and documentation but no maintained behavioral specifications.

**Proposed:**

Existing software may have extensive code and documentation but no maintained specifications.

**Added after "Observed behavior should not be assumed to represent correct intended behavior in every case; …":**

Technical intent is established in the same way, from evidence and with the user's confirmation. That the code is built in some way establishes no technical requirement.

## 15.3 Existing projects with specifications

**Now:**

> Migration should preserve business meaning, applicable requirements, scenarios, and meaningful relationships wherever possible.

**Proposed:**

Migration should preserve meaning, applicable requirements, scenarios, and meaningful relationships wherever possible. The same path transfers technical requirements that are written down and in force, such as rules in agent instructions, architecture documents or decision records, into technical specifications.

## 18. Initial scope, one row added to the table

**Added after "Specification engine and living/delta lifecycle":**

| Living technical specifications beside the product specifications | In scope |

## 19. Explicit non-goals, one item

**Now:**

> - Manage the organization of project guides, conventions, documentation, architecture records, or user manuals.

**Proposed:**

- Manage the organization of project guides, conventions, documentation, architecture records, or user manuals. For the project's technical specifications Hive prescribes the location, the format and the lifecycle, and nothing of what they require.

## 20. Established decisions

**Now:**

> - Living specifications are authoritative business documentation; delta specifications describe planned behavioral changes. Review does not create a separate type of specification.

**Proposed:**

- Living specifications are the authoritative statement of established intent, product and technical; delta specifications describe planned changes to it. Review does not create a separate type of specification.
- Product and technical specifications are told apart by what a requirement defines. Product definition changes product specifications and technical design changes technical specifications, and both are consolidated together when a change is closed.

**Now:**

> - Project-specific guides, documentation, conventions, and memory remain project-owned. Hive consumes and helps consolidate relevant knowledge rather than imposing its organization.

**Proposed:**

- Project-specific guides, documentation, conventions, and memory remain project-owned, and so do the project's technical specifications. Hive consumes and helps consolidate relevant knowledge rather than imposing its organization. For the binding technical requirements it prescribes the authoritative location, the format and the lifecycle; ownership and the authority to decide remain with the project.

**Now:**

> Those records are authoritative where they are more specific than this description.

**Proposed:**

Those records are authoritative where they are more specific than this description, except where a later decision revised them: the living specifications in `specs/` hold what applies now.

## 21. Desired outcome

**Now:**

> A product owner should be able to define business behavior without being required to design the implementation. An architect should be able to engage deeply in technical decisions.

**Proposed:**

A product owner should be able to define business behavior without being required to design the implementation. An architect should be able to engage deeply in technical decisions, and to keep those that are to last where later work finds them.

**Now:**

> The resulting specifications should remain useful after the implementation is complete and form the basis for future product decisions.

**Proposed:**

The resulting specifications should remain useful after the implementation is complete and form the basis for future product and technical decisions. Their first purpose is developing and continuously evolving the software. Producing an implementation again, in part or as a whole and possibly with another technology, stays possible and is secondary.

## Read and left as they are

Sections 1 to 3, 4.1 and 4.4 to 4.7, 6, 7, 8.1 and 8.8, 9.5 and 9.6, 10, 11.2, 12.2 and 12.5, 14, 15.1, 16 and 17 need no change for this concept. The status line names the decisions D1 to D65 and was out of date before this change; it is not touched here.
