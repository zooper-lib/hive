# Hive — Unified Specification-Driven Software Development Framework

**Document purpose:** Consolidated product vision, conceptual requirements, established decisions, and scope.

**Status:** Conceptual foundation agreed. The design decisions are recorded in [docs/design/](docs/design/decisions.md) (D1 to D65); section 20 shows where each design question was settled.

---

## 1. Vision

Hive is a unified, extensible, project-independent framework for AI-assisted, specification-driven software development. It brings together the activities required to discover, define, design, implement, verify, and evolve software, from the initial idea through subsequent features, bug fixes, and technical improvements.

The fundamental motivation is the changing nature of software development. AI coding agents increasingly perform much of the actual coding. The human contribution increasingly lies in understanding the problem, defining intended behavior, discussing alternatives, making decisions, specifying requirements, and assessing the result. The quality of those activities directly influences the quality of the implemented software.

Hive should support this way of developing software without abandoning professional engineering discipline. The objective is not to replace structured development with conversational code generation or vibe coding. The objective is to make the entire development process coherent, repeatable, collaborative, and grounded in specifications.

Hive should enable humans and AI coding agents to work together as part of an integrated development system rather than requiring users to assemble unrelated skills, methodologies, and tools themselves.

The framework is intended to combine the strengths of multiple established frameworks and open-source implementations where appropriate. It has its own identity, terminology, commands, structure, personas, and development methodology. It is neither a rebranding of one upstream framework nor merely a bundle of independently installed frameworks.

## 2. Objectives and boundaries

Hive's core responsibilities are to provide:

- A coherent software development methodology covering the progression from initial ideas to verified implementations.
- A specification-driven development foundation with a central specification engine.
- Reusable, project-independent skills and consistent personas for specialized collaboration.
- Structured product discovery, refinement, technical discussion, specification, implementation, review, and knowledge consolidation.
- Consistent handovers between development activities, humans, personas, coding agents, and sessions.
- A controlled mechanism for continuously improving both project knowledge and the framework itself based on practical experience.
- Flexibility for different project sizes, technologies, team structures, task complexities, and levels of human involvement.

Hive is a software development framework, not a general project management platform, documentation management system, AI execution runtime, or no-code platform. It must not introduce additional infrastructure or process requirements simply because they exist in traditional software development methodologies or other AI frameworks.

## 3. Users, responsibilities, and collaboration

Hive is intended for individuals and teams. It must not assume that its users are exclusively software engineers, architects, product owners, or people without technical knowledge.

The framework distinguishes the responsibilities involved in software development from the people performing them. Responsibilities may be distributed across multiple humans, handled by one individual, or partly delegated to AI coding agents.

### 3.1 Individual development

An individual may assume all development responsibilities with AI assistance. A person with limited software development experience can collaborate with personas to explore ideas, define requirements, resolve functional questions, and delegate technical design and implementation where appropriate.

The same individual may also be an experienced engineer who wants to define every significant technical detail personally. Hive must support both without requiring different underlying development methodologies.

### 3.2 Professional development teams

In a team, product managers, product owners, customers, architects, developers, and quality assurance participants may work at different stages of the same development process.

A product owner can define and review expected behavior before a developer begins technical design or implementation planning. Developers can work from the resulting specifications without repeating the entire product discussion. Technical findings can be communicated back to the product owner when they reveal unanswered functional questions.

The framework should support asynchronous collaboration and handovers across people and sessions. It must not require a particular organizational structure, a specific assignment of job titles, or that every participant attends every discussion.

### 3.3 Technical depth and human involvement

Experienced software architects and developers must remain able to participate at whatever level of detail they choose, including decisions about:

- Architecture, boundaries, responsibilities, and dependency direction.
- Languages, libraries, frameworks, and persistence technologies.
- Domain models, contracts, interfaces, types, naming, and data structures.
- Security, performance, concurrency, consistency, and error handling.
- Testing, verification, design patterns, and implementation approaches.

These decisions may also be delegated to AI agents when appropriate. Delegating implementation does not imply delegating all architectural or technical decisions.

Hive does not need a separate beginner or expert mode. Human involvement should depend on the activity, project context, user preferences, and the distribution of responsibilities. The framework must neither hide technical complexity from users who want to engage with it nor require every participant to make decisions outside their expertise.

## 4. Core principles

### 4.1 Specification-driven development

Specifications are a fundamental part of Hive, not an optional planning artifact or a by-product of implementation. Development must be grounded in sufficiently understood requirements and expected behavior. Material uncertainties should be resolved rather than silently filled in during coding.

The amount of specification and design work should be proportional to the nature, complexity, uncertainty, and risk of the change. A small correction need not incur the same overhead as a new product.

### 4.2 Behavioral emphasis

The enduring value of a software project increasingly lies in its explicitly defined intent, rather than in any particular implementation of it: what the product provides, and the technical decisions that say how it is to be realized and which technical properties must be preserved. Software code remains necessary and must be correct, secure, maintainable, and verifiable. Product specifications must be independent of the implementation whenever possible. Technical specifications state the technical intent that is to outlast a single change, and do not describe the code.

### 4.3 Project independence

Hive must be usable across different programming languages, architectures, technology stacks, domains, and repositories. It must not encode a particular project's engineering conventions into its reusable methodology.

Project-specific technical knowledge remains within the project. Its binding technical requirements are held as technical specifications in the project's repository. They stay the project's own: Hive prescribes where they stand, their format and their lifecycle, and the project decides what they require. Everything else, such as documentation, guides and instructions for agents, stays in the form the project chooses: Hive consumes that knowledge and can help consolidate new findings into the appropriate project artifacts, but it does not own the project's knowledge system.

### 4.4 Coding-agent independence

Hive must not be inherently tied to one AI coding agent, provider, model, or proprietary execution environment. Portable definitions should be used wherever practical, with runtime-specific integration limited to actual differences in execution capabilities.

Runtime independence does not imply that all coding agents possess identical capabilities or produce identical outcomes. Native support for skills, subagents, agent teams, hooks, permissions, and context management may vary. Those differences may be accommodated without turning them into hidden dependencies of the core methodology.

### 4.5 Standards first

Established open standards, interoperable formats, and mature existing tools are preferred over proprietary alternatives. Existing capabilities should not be recreated simply to make them Hive-native.

Hive should retain its own coherent identity and structure while preserving compatibility with the standards and components on which it builds. Custom mechanisms should be introduced only when a concrete unmet requirement justifies them.

### 4.6 Coherence and reuse

Personas, skills, activities, specifications, templates, and shared instructions should work together consistently. Each reusable definition should have a clear authoritative source rather than being duplicated across multiple components.

Useful concepts may be adopted from several upstream projects. The resulting experience must still feel like one framework, not a succession of unrelated products.

### 4.7 Engineering quality and proportionality

Hive should encourage objective verification, appropriate testing, independent review when useful, and explicit handling of risks and unresolved findings.

AI-generated code is not guaranteed to be correct merely because it was generated from a specification. Confidence comes from the quality of the requirements, the implementation process, and the evidence obtained through verification.

The methodology must avoid unnecessary ceremony, repetitive discussions, excessive documentation, large amounts of irrelevant context, and redundant artifacts.

## 5. Terminology and conceptual building blocks

The term **Persona** is used for named, reusable professional identities. The term **AI Agent** or **Coding Agent** is reserved for the actual AI execution system or coding environment, such as Claude Code or Codex.

| Concept | Responsibility |
| --- | --- |
| Coding agent / AI agent | The execution environment that reads context and instructions, uses tools, interacts with humans, and performs development activities. |
| Persona | A reusable identity, professional perspective, expertise, priorities, and behavioral principles. |
| Subagent | A separately executing AI instance or delegated execution context, where supported by the coding agent. |
| Skill | Reusable instructions for performing a recurring activity. |
| Development activity | A focused unit of work, such as brainstorming, specification review, or technical design. |
| Workflow | A coordinated sequence or composition of development activities, where useful. |
| Artifact | A durable or temporary work product used as input, output, or handover context. |
| Specification engine | The central capability responsible for managing product and technical specifications and changes to them. |
| Product specification | A specification of product intent: what the product provides, does, guarantees and requires of its surroundings. |
| Technical specification | A specification of technical intent: how the product is technically realized and which technical properties must be preserved. |
| Guide | Project-defined engineering knowledge describing how something should be developed in the relevant context. |
| Convention | A rule or expectation applicable to the project or framework, depending on its scope. |
| Documentation | Descriptive knowledge about a system or process. |
| Template | A reusable structure for an artifact, where consistent formatting is beneficial. |
| Evaluation | A mechanism for assessing whether instructions, knowledge, or development behavior produce the desired result. |
| Session log | Temporary persisted working context for an unfinished development activity. |
| Project memory | An optional, externally chosen mechanism for retaining contextual information; distinct from authoritative specifications and documentation. |

These distinctions are conceptual. They do not require each concept to have a separate file type, registry, folder, or custom implementation.

## 6. Personas and collaboration

### 6.1 Stable identities

Hive should provide reusable personas with stable identities across projects, skills, and development activities.

A persona may define a name, role, areas of expertise, responsibilities, personality, priorities, analytical principles, communication behavior, collaboration behavior, and limitations. These definitions should not be recreated independently by each skill.

Personas should offer meaningfully different perspectives. For example, a creative product persona may explore the potential of an idea, a commercially oriented persona may question its business value, an architecture persona may examine long-term technical consequences, and a quality persona may identify missing cases or inconsistencies.

These are illustrative roles, not a mandated persona roster. The personas Hive has are defined in [plugin/docs/personas/](plugin/docs/personas/) (D29 to D34, D51).

A persona's identity should remain consistent when it participates in different development activities. Its project knowledge comes from the active project and the relevant artifacts, not from automatically carrying confidential or unrelated knowledge across projects.

### 6.2 Personality is a perspective, not a predetermined result

Personality traits should influence how questions are approached, not force a particular answer. An optimistic persona should recognize poor ideas; a critical persona should acknowledge strong solutions. Personas must revise conclusions when presented with evidence and respect established project constraints.

Different personas should contribute distinct insights instead of merely agreeing with one another or repeating the same arguments.

### 6.3 Collaboration modes

Hive should support the following conceptual modes where appropriate:

| Mode | Purpose |
| --- | --- |
| Single-persona activity | One relevant persona facilitates or performs a focused activity. |
| Collaborative discussion | Several personas contribute complementary perspectives to a discussion with the human. |
| Independent review | A different perspective or fresh execution context reviews an existing work product. |
| Delegated execution | Specialized work is delegated to subagents or equivalent runtime facilities where available. |

The skill or activity should determine which collaboration approach is useful. Not every task requires multi-persona discussion or independent subagents.

The actual representation of personas and the way in which they are executed remain design decisions. Runtime-specific capabilities should be used when beneficial, with limitations and differences understood rather than hidden.

## 7. Skills and framework conventions

Skills are reusable instructions for recurring activities. They describe what an activity is intended to achieve, what context it needs, how it should be performed, how it interacts with humans and other capabilities, and what constitutes a useful result.

Examples of relevant capabilities include brainstorming, research, idea refinement, critical questioning (grilling), product definition, behavioral specification, specification review, technical design, implementation planning, coding, testing, debugging, review, and consolidation.

The skills Hive has are listed in the [README](README.md#skills) (D17 to D28). A skill may be composed of other reusable instructions when that reduces duplication and improves consistency. A skill should not need to redefine a persona, shared template, or project convention that is already defined elsewhere.

Skills must be project-independent in their reusable form. They obtain applicable technical details from the project, rather than encoding technology-specific implementation knowledge into general development skills.

Hive should adopt established skill standards, particularly the open Agent Skills specification where applicable. It should expose its own consistent skill and command names, not expose upstream command names as the primary user experience.

## 8. The development methodology

Hive's conceptual development process distinguishes product responsibilities from technical implementation responsibilities. The following phases describe the lifecycle, not a mandatory sequence of individual commands or a single executable workflow. Activities may overlap, repeat, be skipped when already satisfied, or be handled by different people.

### 8.1 Product discovery and ideation

The customer, product manager, product owner, or individual project owner explores what should be developed and why, with the assistance of relevant personas.

Discovery may involve several separate activities, including brainstorming, research, idea exploration, alternative approaches, feasibility discussions, and identification of opportunities or constraints.

The outcome is a sufficiently formed product or feature concept. Discovery should not prematurely generate code, detailed implementation tasks, or permanent specifications for every speculative idea.

### 8.2 Product definition and behavioral specification

Once the basic idea is established, the person responsible for defining the product works with the AI agent to clarify the desired software behavior.

The activity includes identifying relevant requirements, dependencies, tensions, ambiguities, edge cases, alternative outcomes, exclusions, and interactions with existing functionality. Critical questioning should help uncover decisions that the requester may not have considered.

Existing living specifications and relevant pending specification changes provide the functional context. The agent should actively identify other behavior that may be affected by the proposed change and raise those questions during the product discussion.

**Behavioral specifications are created and reviewed at this stage, before implementation planning.** This is a core differentiator of the intended process: specifications are an expression of product decisions and a contract for the subsequent development activity, rather than merely an intermediate product of a coding agent's implementation proposal.

The person specifying behavior does not have to know the eventual programming language, code structure, or technical implementation. If technical feasibility or dependencies materially affect the desired behavior, relevant technical perspectives may be consulted.

The result is a set of delta specifications to the product specifications, describing the proposed behavior. These specifications can be refined and discussed in place. There is no requirement to create separate reviewed-specification files, approval folders, or a separate formal approval artifact.

### 8.3 Technical design

The architect, developer, or individual performing technical responsibilities uses the agreed behavioral specifications to determine how the change should be implemented.

The activity considers the actual codebase, the living technical specifications, project documentation, architecture, engineering guides, conventions, relevant dependencies, and previously established technical decisions.

Technical discussions may go into substantial detail when useful. Hive must support discussions about architecture, boundaries, naming, data structures, contracts, responsibilities, dependencies, and implementation approaches, rather than treating technical design as a short automatic intermediate step.

Where a technical decision is to hold beyond the change, it is written as a technical requirement: a delta to the technical specifications that says what it applies to. Not every decision of a design qualifies. A decision becomes a lasting requirement only with an authorization that covers its permanence and its scope, and a design does not silently change or remove an established technical requirement.

If this activity reveals a missing or conflicting behavioral requirement, the affected specification should be revisited with the appropriate participant. Technical design should not silently establish new business behavior that has not been agreed or delegated.

### 8.4 Implementation planning

Implementation tasks are derived from the specifications of the change, its technical decisions, the living requirements that apply to the work, and the current project state.

These tasks describe the concrete work required to complete the change. They are temporary implementation artifacts and are distinct from the behavioral specifications themselves.

The product owner or requester does not have to create technical implementation tasks. In a team, those responsibilities may be handled later by a developer. A single individual may perform both activities, potentially in separate sessions.

Tasks should take account of implementation dependencies, required tests, and verification needs. Their granularity should be proportional to the change.

### 8.5 Implementation

The coding agent and human developer implement the change based on its specifications, agreed technical design, relevant tasks, and applicable project instructions.

The agent should respect the established behavior, the technical requirements that apply to the work, and the project's engineering constraints. If implementation reveals a material problem, an unexpected constraint, or a necessary deviation, it should raise the issue rather than silently change the requirements or fundamental design.

Implementation may involve several sessions, delegated subagents, testing, debugging, and iterative corrections. The precise execution strategy depends on the task and the capabilities available in the coding environment.

### 8.6 Verification and acceptance

The resulting implementation should be assessed against the product and technical requirements that apply to it.

Depending on the change, verification may include functional and acceptance tests, regression tests, code review, architecture checks, security considerations, static analysis, and other relevant evidence.

The framework should make material findings, failed checks, unresolved risks, and limitations visible. Where practical, verification should rely on actual executable evidence rather than solely on an AI agent's assertion that the work is correct.

Independent review is useful where complexity or risk justifies it. Human code review must remain supported and is an important source of subsequent improvements, but the framework need not mandate an additional formal approval mechanism at every stage.

The implementation must be verified before the planned changes, product and technical, are incorporated into the living specifications. Acceptance alone does not take the place of verification that is required. A change is not consolidated with known discrepancies within the agreed scope of a requirement it introduces. Unapproved deviations must not be silently legitimized through retroactive specification changes. Where the software does not meet a living requirement of either kind, that is a defect, and the discrepancy does not invalidate the requirement.

### 8.7 Specification consolidation

Once a change has been implemented and verified, its accepted delta specifications of both kinds are incorporated together into the existing living specifications. The completed change is closed or archived through the specification engine's supported lifecycle.

The living specifications then state the updated, established intent: what the product is to provide, and what binds its technical realization. They state intent, and are no assurance that the software meets it. An implementation plan or completed task list does not become permanent behavioral documentation merely because it was used to develop the feature.

### 8.8 Closing review and knowledge consolidation

The closing review considers what was learned during development, including human corrections, implementation findings, specification deviations, gaps in project instructions, and weaknesses in framework behavior.

Relevant findings may be incorporated into the appropriate project or framework artifacts after review. The purpose is to improve future development, not to produce redundant documentation or store every detail of the development session.

Acceptance of the software change and continuous improvement of the knowledge and process are related but distinct concerns. Their exact coordination remains subject to the activity design.

## 9. Specification engine

### 9.1 Central responsibility

A specification-driven engine is a central architectural component of Hive. Its capabilities and integration are a priority for the concrete design phase.

The intended engine or established tooling should support, as appropriate:

- Persistent living specifications representing established product and technical intent.
- Delta specifications representing planned changes to that intent.
- Identification and management of changes and their affected specifications.
- Adding, modifying, and removing requirements or scenarios.
- Structural validation and appropriate consistency checks.
- Change lifecycle management and consolidation into living specifications.
- Archiving or closing completed changes.
- Relevant artifact dependencies and relationships.
- Recognition and handling of dependencies between planned changes.
- Access to specifications for product definition, technical planning, implementation, and verification.

The engine need not execute the entire Hive development methodology. Hive's product, engineering, and review activities should work with the engine's artifacts and lifecycle while remaining independent of a particular upstream default workflow.

### 9.2 Living and delta specifications

A specification is either living or a delta:

| Form | Purpose |
| --- | --- |
| Living specifications | The authoritative statement of the established intent for the software, product and technical. |
| Delta specifications | Proposed changes to that intent, maintained in the context of a particular planned change. |

A delta specification may be incomplete, under discussion, refined, or ready for implementation. These are different states of the same artifact, not different specification types.

Hive must not create separate directories or copies of a specification merely to distinguish proposed from reviewed behavior. Nor is a new mandatory status-management system required. Readiness can emerge from the collaboration of the involved people and agents and, when relevant, existing project or engine mechanisms.

The same product specification serves as a handover contract between product and technical responsibilities. The developer derives technical design and implementation tasks from it rather than rewriting it into a second behavioral specification.

### 9.3 Business behavior, not code

Hive's specifications state two kinds of intent, in one format and each in a collection of its own:

| Kind | States |
| --- | --- |
| Product specifications | What the product provides, does, guarantees and requires of its surroundings. |
| Technical specifications | How the product is technically realized and which technical properties must be preserved. |

A requirement is classified by what it defines, not by who imposed it or who may change it. A repository can hold several products or capabilities that the project specifies in their own right, its own tooling included, and each can have requirements of both kinds.

Product specifications describe the software's required behavior and relevant business constraints. They do not document its internal class structure, persistence abstractions, framework usage, or implementation algorithms unless a particular externally relevant constraint is itself part of the requirement.

For example, the following illustrates a behavioral specification in a familiar existing style:

```markdown
#### Scenario: Owner archives an active club
- **WHEN** an owner of the club archives an `Active` club
- **THEN** the club transitions to `Archived`
```

A requirement to retain an audit record may also belong in the product specification if it is a genuine business or compliance requirement. The particular event persistence mechanism belongs in technical design, and in a technical specification where the project decides that it holds beyond the change.

This example is illustrative; it does not prescribe Hive's final engine or specification format.

A statement is a requirement, product or technical, only when two conditions hold: the software can fail to meet it, and the project decided that it holds beyond the change that introduced it. Technical specifications therefore hold only what binds. They are neither a description of how the system currently works nor a record of every decision a design made. Ordinary rules on how people or agents work on the project stay in the project's instructions.

References between the two kinds lead from technical to product specifications only. Product specifications should remain meaningful across refactorings, implementation changes, or technology migrations that do not change the software's behavior. Technical work that leaves that behavior unchanged alters technical specifications where it changes a lasting technical requirement, and requires no fabricated behavioral changes.

### 9.4 Specifications as authoritative business documentation

Living product specifications are the authoritative project documentation of business behavior, and living technical specifications are the authoritative statement of the technical requirements that bind its realization. Future product discussions, technical design and feature development should use them to understand existing requirements and discover what is affected.

They are not a replacement for descriptive architecture documentation, engineering guides, operational documentation, or user manuals. Those documents serve different purposes and remain the responsibility of the project.

If a project wants to derive user-facing documentation from its living specifications, it may do so through its own processes and tools. Automatic user documentation generation is not a Hive responsibility.

A specification is a cohesive unit of intent of one kind, organized around a meaningful subject and containing the requirements that define it. A capability is one such subject. Business concepts, processes, lifecycles, shared rules, and cross-cutting and quality requirements are others. A technical specification can concern any cohesive technical subject, such as a concern that holds across the software, a component of the system, or the technical realization of an area of the product.

Each of the two collections grows with the product. Hive provides a default organization that needs no setup and no decision at the start of a project, and a project can override its conventions within each collection. Apart from the two collections, directories help people find specifications and carry no meaning of their own. Product specifications need not follow the structure of the implementation; a technical specification may follow an architectural boundary where that is its subject. A rule normally has one authoritative definition, to which other requirements refer.

A requirement can carry a rationale: the lasting reason for it. Implementation can be produced again from a specification, but the intent behind a requirement cannot be recovered from the requirement alone. A rationale keeps that intent where the next person or agent changing the requirement will see it. It is optional, explains without binding, and never states a motivation nobody established.

### 9.5 Features, changes, and dependencies

A feature or development change is temporary; the behavior it introduces or modifies may exist throughout the project's lifetime. A single change may affect several living specifications, and a living specification may be modified by many successive changes.

Several planned changes may exist at the same time. Their interactions must be considered during definition, review, implementation, and consolidation.

Distinguish the following relationships:

- **Dependency:** One change requires functionality introduced by another change. An implementation or consolidation order may be necessary.
- **Conflict:** Two proposed changes define incompatible behavior and require resolution.
- **Overlap:** Changes affect the same existing specification or subject without necessarily conflicting or requiring a particular order.

A dependent feature can still be discussed, specified, and potentially technically planned before its prerequisite is implemented. Implementation, verification, and consolidation must respect actual prerequisites and re-evaluate assumptions against the current living specifications.

Relevant pending changes should be considered when identifying conflicts and dependencies. Cyclic or otherwise inconsistent dependencies should be detectable through the chosen engine and supporting activities where applicable.

This is change and dependency management, not backlog management or sprint scheduling. The concrete representation of these relationships should use existing engine mechanisms wherever possible rather than introducing a separate proprietary dependency format.

### 9.6 Standards and engine selection

Hive's own skills author, validate and consolidate specifications; there is no external engine (D1). OpenSpec was examined closely, because its living specifications, delta specifications and change management fit the agreed methodology. Its concepts influenced Hive's format (D2, D13 to D15), and specifications in its format can be migrated.

There is an important distinction between an established tool's format and a formally standardized interoperable format. A tool-specific Markdown convention does not automatically constitute an open standard. Standards and established conventions should be adopted according to their actual applicability.

Existing specification engines and formats should be reused wherever suitable. Hive should not invent a proprietary specification language or recreate a working specification engine without a demonstrated requirement. Specification artifacts should remain independently accessible and, where practical, portable or migratable.

The default upstream directory structure, command names, and planning workflow are not automatically the Hive interface. Hive defines its own coherent organization. If a chosen engine imposes constraints, their configuration, compatibility, and integration implications must be understood before adopting it. The objective is not to break the engine merely to rename directories.

## 10. Workflows, independent activities, and context continuity

### 10.1 A development methodology is not a single AI session

Hive must distinguish the conceptual development process from executable workflow orchestration.

Large features and new projects often require multiple focused discussions and implementations. Attempting to execute the entire lifecycle in one continuously growing AI context can degrade quality, increase context consumption, and lead to lost or incorrectly reused information.

Hive should support focused, independently invocable development activities and allow users to start new sessions at appropriate points. Durable artifacts provide the context needed for subsequent work, rather than requiring the entire previous conversation to be reloaded.

For example, product discovery, product refinement, specification creation, technical design, implementation, and review may take place in different sessions. A new session should receive the relevant decisions and artifacts, not automatically the full historical dialogue.

### 10.2 Compact workflows

For small changes, bug fixes, and other sufficiently bounded tasks, a compact workflow may coordinate several activities in one session when useful. The level of ceremony and number of steps should match the problem.

Hive has no separate workflow definitions. Coordination comes from reusable skills and central guidance (D8, D17, D25). A complex custom workflow engine or persistent orchestration service is not required.

### 10.3 Entry points and guidance

Users should be able to invoke individual capabilities directly, including starting technical design from existing delta specifications or performing a focused specification review without repeating discovery.

Hive should also provide a central guidance capability that can inspect the relevant project artifacts and current change, identify missing prerequisites and potential next steps, and recommend or help initiate an appropriate activity.

It should respect existing work, avoid regenerating completed artifacts, recognize when a previous discussion needs to be revisited, and support continuation across sessions and participants.

Progress should be inferred from the available artifacts and existing engine mechanisms as far as practical. A file's existence alone does not prove an activity is complete. Hive should not introduce a mandatory parallel status-tracking system without a demonstrated need.

### 10.4 Temporary session persistence

Long-running or interactive activities may need to preserve working context before a final artifact is available, especially during brainstorming, grilling, product definition, or technical discussion.

A temporary session log can record relevant working decisions, rationale, assumptions, alternatives, and unresolved questions. BMAD's memory-log concept is a useful reference for this capability.

In Hive, this is a persisted working session, not a permanent decision log, a project memory system, or a second authoritative knowledge source.

When the activity is complete and all relevant information has been transferred to its proper destination, the temporary log should be removed. Any material unresolved question must be resolved or retained in the appropriate ongoing artifact before removal.

There is no requirement to archive completed session logs as part of the specification history. The authoritative artifact is the result of the activity, not its temporary working context.

The format, naming, location, update behavior, and recovery mechanism of temporary session logs are open design decisions.

## 11. Project knowledge and responsibility boundaries

### 11.1 Project-owned knowledge

The software project remains responsible for its technical documentation, engineering guides, project-specific instructions, and their organization.

Technical specifications are project-owned knowledge as well. Ownership and the authority to decide what they require remain with the project. What differs is that Hive prescribes their authoritative location, their format and their lifecycle: technical requirements, among them the conventions and architecture decisions the project decided to keep, have their authoritative home in the technical specifications, where they have identities, are changed through deltas and are consolidated like product requirements. Instructions for agents govern how agents work in the project and give orientation, and point to the specifications instead of repeating their rules.

Beyond the specifications, Hive must not impose a documentation directory layout, a naming convention, a specific documentation format, or a mandatory project knowledge structure. The project may describe the location and usage of its knowledge in existing project instructions, such as `AGENTS.md`, or through other mechanisms appropriate to its coding environment.

Hive is not responsible for generating a complete initial set of engineering guides, coding conventions, architecture documentation, or project instructions when a project starts. It is also not a general-purpose tool for generating or managing user documentation.

Its responsibility in this area is to discover and respect the relevant project knowledge during development, identify deficiencies encountered in practice, and support the reviewed consolidation of useful findings into the appropriate project-owned artifacts.

This is not a prohibition on creating a missing guide when the user decides, during consolidation, that a finding warrants one. It is a boundary against making comprehensive guide generation, documentation bootstrapping, or imposing a documentation architecture a mandatory Hive activity.

### 11.2 Knowledge discovery and consumption

Development activities should identify and use the relevant project documentation, instructions, specifications, and source code. The information loaded should be proportionate to the activity and should not indiscriminately include every available document.

For example, an implementation skill should discover the project's relevant Event Sourcing guide if the feature affects Event Sourcing. The reusable implementation skill should not itself contain instructions for how a specific project uses Event Sourcing, which libraries it employs, or how its aggregates are structured.

Missing, outdated, ambiguous, or contradictory project instructions should be identified where they materially affect the activity. An agent should not silently invent a project convention or assume that all projects use the same engineering practices.

The concrete mechanism for context discovery and resolving the location and applicability of project knowledge remains an open design decision.

### 11.3 Distinguishing the types of knowledge

The following distinctions describe purposes, not a mandatory file taxonomy for projects.

| Knowledge | Purpose |
| --- | --- |
| Living specifications | Authoritative, established intent: product specifications for behavior and business constraints, technical specifications for the technical requirements that bind the realization. |
| Delta specifications | Proposed changes to that intent. |
| Engineering guides and conventions | How software is developed in the relevant project. What of it binds the software and is to last stands in a technical specification. |
| Technical and architecture documentation | How the existing system is structured and how its components work together. |
| Architecture decisions | Significant technical decisions and their rationale. A decision in force as a lasting requirement stands in a technical specification, and the record of how it came about stays with the project. |
| Project instructions | How coding agents should interact with and work in the project, including where relevant knowledge can be found. |
| Reusable Hive skills | How recurring development activities are carried out across projects. |
| Hive personas | Stable professional identities, responsibilities, and perspectives. |
| Temporary session logs | Working context that has not yet been transferred into its intended artifact. |
| Optional project memory | Contextual or historical information retained through user-selected tooling. |

The authoritative location for a particular piece of knowledge depends on what it describes. The same rule should not become independently maintained instructions in a skill, guide, project memory, and specification.

## 12. Continuous improvement and knowledge consolidation

### 12.1 Scope of improvement

Continuous improvement is a fundamental Hive capability. It applies to the entire development ecosystem, not only to the reusable skills shipped with the framework.

Development experience may reveal opportunities to improve:

- Project engineering guides, conventions, technical documentation, and project instructions.
- Living or delta specifications where an omission or ambiguity is identified.
- Architecture decisions and other project artifacts.
- Reusable Hive skills, personas, templates, shared instructions, and activity coordination.
- Context discovery and handover mechanisms.
- Verification and evaluation mechanisms.

Nobody can anticipate all useful project instructions, engineering decisions, or conventions at the beginning of a project. Knowledge develops as the software is developed. The framework should help turn relevant practical findings into durable, applicable knowledge without introducing unnecessary documentation work.

Project-level improvements and framework-level improvements must remain separate. A particular project's Event Sourcing convention must not become a universal Hive implementation rule. Conversely, a generally defective Hive skill should not be repaired solely through instructions in one project.

### 12.2 Sources of improvement

Relevant input may arise from:

- Human code reviews and corrections to AI-generated code.
- Feedback on incorrectly formatted, incomplete, or unsuitable skill outputs.
- Repeated mistakes, missed conventions, or unnecessary questions.
- Existing guides or instructions that were not discovered or were misunderstood.
- Conflicts between project documents, specifications, memory entries, or instructions.
- Newly discovered technical limitations, constraints, and edge cases.
- Failed tests, architecture checks, or other verification activities.
- Decisions taken during implementation and departures from specifications or technical designs.
- Ineffective handovers, context loss, or excessive context consumption.

The framework should make it possible to initiate an improvement review when needed, including independently of a completed feature.

### 12.3 Root-cause analysis before adding instructions

A problem does not automatically justify a new rule. If an existing instruction was ignored, repeating it elsewhere may make the problem worse.

The consolidation activity should determine whether the cause is missing knowledge, ambiguous wording, incorrect context discovery, conflicting guidance, a defective skill, an unsuitable template, a workflow issue, a code defect, or another problem.

For example, if an agent persists domain events directly inside a command handler despite the project's established aggregate persistence abstraction, the appropriate response depends on the cause:

- If the rule is missing, it may need to be established: as a technical requirement where it binds the software, or in a project engineering guide.
- If the rule is present but ambiguous, the existing guidance may need clarification.
- If the guide was not loaded, context discovery or the implementation skill may need improvement.
- If two instructions contradict each other, the conflict should be resolved instead of adding a third instruction.
- If the behavior can be checked deterministically, an architecture test or another automated check may be more effective than additional prose.

A targeted correction is preferable to continually accumulating isolated instructions.

### 12.4 Implementation findings and departures from specifications

Coding agents often identify issues during implementation that were not evident during design. They may report these in a final summary such as "Where I departed from the specs."

Hive should treat these findings as important inputs to the closing review and knowledge consolidation.

Examples include reuse of an existing abstraction instead of introducing a planned one, discovery of a framework limitation, an overlooked business edge case, a necessary architectural adjustment, or a technical choice that establishes a new project convention.

Material departures affecting agreed business behavior or significant technical decisions should be raised when discovered. The concluding review should examine remaining findings and determine whether they require correction, approval, specification changes, or updates to project knowledge.

The framework must not automatically make an incorrect implementation acceptable by changing the specification to match it. Changes to requirements of either kind must be accepted on their own merits before consolidation.

Not every implementation decision is worth recording permanently. Routine choices and one-off details should not be promoted to conventions merely because they occurred during development.

### 12.5 Consolidation rather than synchronization

Knowledge consolidation is the preferred concept. Continuous synchronization of duplicated instructions is not the goal.

A consolidation capability should identify useful findings, determine their scope and purpose, locate existing authoritative knowledge, detect duplication or contradictions, and propose appropriate changes.

A finding may result in an addition, correction, replacement, removal of redundant guidance, update to a specification, new test, or no change at all.

The actual update should respect the project's existing organization and the user's decisions. Relevant proposals should be reviewable before they are incorporated, without introducing a mandatory new approval platform or duplicating the project's normal review and Git processes.

## 13. Optional project memory

Hive should not build or require its own general-purpose project memory system.

Users remain free to use existing memory solutions, native coding-agent memory capabilities, or no additional memory system. The framework should remain useful independently of that choice.

Memory and authoritative project knowledge are different concerns. A memory entry describing a historical bug or failed AI interaction is not automatically a current engineering instruction or business requirement.

For example, a historical bug report may say that an agent persisted events incorrectly. The durable engineering lesson belongs in the project's relevant guide or, where it binds the software, in a technical specification, if it is not already present. The historical report should not become another independently maintained version of that rule.

Memory may be useful for contextual information, incomplete work, operational incidents, tool failures, historical observations, and similar material. A bug log should not become an alternative specification database or an unstructured duplicate of the project's engineering guides.

Knowledge consolidation should be able to recognize relevant lessons originating from memory, when that context is available, and determine whether they are already recorded in the appropriate authoritative artifacts. Conflicting or redundant entries are a concern, not an invitation to create another copy of the same information.

Whether and how Hive interacts with external memory systems, including how redundant or obsolete entries might be handled, remains deliberately open. No specific memory adapter, synchronization protocol, or automatic cleanup mechanism is required for the initial implementation.

Temporary session persistence is distinct from optional project memory. A session log exists only to preserve the state of an unfinished development activity and is removed after its relevant information has been transferred.

## 14. Quality assurance and test-driven improvement

Hive should be treated as an engineered system. The quality of its behavior should be assessed through the usefulness, consistency, and correctness of its outcomes rather than the number of available skills or personas.

A significant or recurring problem should, where practical, be turned into a reproducible evaluation scenario before changing the relevant instructions.

The improvement approach is analogous to test-driven development:

1. Observe and describe the undesired behavior.
2. Reproduce the problem where practical.
3. Determine the underlying cause.
4. Improve the relevant instruction, artifact, or mechanism.
5. Verify the desired behavior and check for regressions where appropriate.
6. Simplify or consolidate the resulting guidance rather than retaining unnecessary duplication.

This approach applies to project engineering knowledge as well as to reusable framework behavior.

| Component | Possible verification |
| --- | --- |
| Skill | Reproducible agent-behavior evaluations and expected outputs. |
| Persona | Assessment of its reasoning perspective, responsibilities, and discussion behavior. |
| Development activity or workflow | Scenarios for prerequisites, transitions, independent execution, and handovers. |
| Engineering guide | Representative implementation tasks and checks against the expected engineering practices. |
| Convention | Compiler checks, linting, static analysis, architecture tests, or evaluations. |
| Specification | Structural validation and relevant behavioral or acceptance tests. |
| Documentation | Consistency checks against its intended subject and the actual system. |
| Template | Structure and formatting validation. |
| Context discovery | Scenarios requiring the agent to find and apply the correct project knowledge. |

Deterministic, executable verification is preferable where available. Agent-based evaluation is useful for behavior that cannot be reduced to a simple deterministic check, but its results may vary between models and executions.

Not every small wording correction requires a costly test suite. The amount of evaluation should be proportional to the significance, recurrence, and risk of the problem. The initial foundation need not include a comprehensive automated evaluation platform.

## 15. Greenfield and brownfield development

### 15.1 New projects

For a new project, Hive provides the development activities needed to explore the product, define behavior, make technical decisions, establish specifications, implement the software, and verify the result.

Hive does not need a separate workflow for generating a comprehensive project knowledge system at project inception. The project remains responsible for its technical documentation and guide organization. Applicable knowledge can emerge and be consolidated organically during development.

### 15.2 Existing projects without specifications

Existing software may have extensive code and documentation but no maintained specifications. Hive should support three ways of establishing an initial living specification base:

| Approach | Description |
| --- | --- |
| Full bootstrap | Analyze the existing software and establish initial living specifications across the project. |
| Selective bootstrap | Establish living specifications for selected functional areas or subjects. |
| Incremental bootstrap | Establish and expand living specifications progressively as the relevant areas are developed or modified. |

No one approach should be mandatory for all existing projects.

The agent may derive candidate specifications from existing implementation, tests, documentation, and available business knowledge. Observed behavior should not be assumed to represent correct intended behavior in every case; existing defects, inconsistencies, and ambiguities may need to be surfaced.

Technical intent is established in the same way, from evidence and with the user's confirmation. That the code is built in some way establishes no technical requirement.

Generated specifications are subject to the user's normal review process before being committed or otherwise adopted. Hive should not introduce an additional mandatory approval mechanism solely for bootstrap-generated specifications.

### 15.3 Existing projects with specifications

A project may already maintain specifications using another format or specification-driven development framework.

Hive should support a migration path for those specifications into the selected compatible engine or artifact organization rather than requiring the entire behavioral specification base to be recreated.

Migration should preserve meaning, applicable requirements, scenarios, and meaningful relationships wherever possible. The same path transfers technical requirements that are written down and in force, such as rules in agent instructions, architecture documents or decision records, into technical specifications. Unsupported constructs, uncertain mappings, conflicts, and potential information loss should be identified rather than silently discarded.

The goal is a usable migration capability, not an initial commitment to implement dedicated converters for every existing specification framework. The concrete supported formats and migration approach depend on the engine selection and subsequent design.

## 16. Reuse of existing frameworks and standards

### 16.1 Multi-framework approach

Hive should actively benefit from the work of multiple existing frameworks, tools, open standards, and reusable skills. It must not assume that one upstream project provides the best solution for every capability.

Different reuse strategies may be appropriate:

| Strategy | Description |
| --- | --- |
| Adopt | Use an existing mature component or engine directly where it meets the requirements. |
| Adapt | Incorporate and modify an existing skill, template, instruction, or other component to fit Hive's methodology. |
| Learn | Use an existing implementation or methodology as a reference and apply its useful concepts without necessarily adopting its implementation. |

Direct dependencies are appropriate where they avoid unnecessary reimplementation and provide a clear integration benefit. Selective adoption is appropriate where an upstream component can become part of Hive without requiring the surrounding framework. Neither a complete fork nor a complete rewrite is assumed.

Adopted components should align with Hive's own command conventions, terminology, persona model, artifact handling, and development methodology.

### 16.2 Relevant standards and conventions

Examples of standards and established conventions relevant to the design evaluation include:

- [Agent Skills](https://agentskills.io/) for portable skill definitions.
- [AGENTS.md](https://agents.md/) as an established convention for project-level agent instructions.
- [Gherkin](https://cucumber.io/docs/gherkin/reference/) for behavioral scenarios where applicable.
- [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) for normative requirement terminology where appropriate.
- [OpenAPI](https://www.openapis.org/), [AsyncAPI](https://www.asyncapi.com/), and [JSON Schema](https://json-schema.org/) for relevant technical contracts and structured data, when required by the project.
- Established Markdown conventions for human-readable and AI-consumable artifacts.

This is a set of relevant references, not a requirement to adopt all of them. The choice of formats should follow the actual responsibilities and compatibility needs of the selected components.

### 16.3 Research candidates

The following projects were identified during earlier research and discussions as useful comparison candidates. They are not a fixed dependency list or a ranking of measured quality.

| Project | Areas of interest |
| --- | --- |
| [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) | Personas, registries, collaborative discussions, brainstorming, product discovery, facilitation, temporary session logs, and central next-step guidance. |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Specification engine, living and delta specifications, change lifecycle, artifact dependencies, validation, archiving, and planned-change dependencies. |
| [Superpowers](https://github.com/obra/superpowers) | Implementation, testing, debugging, review, delegated work, and test-driven skill development. |
| [Matt Pocock's Skills](https://github.com/mattpocock/skills) | Grilling, decision discovery, focused and composable skills, technical discussion, and retrospectives. |
| [ADEV](https://github.com/agentic-development/adev-plugin) | Lifecycle integration, behavioral specification, specification review, context discovery, and guidance. |
| [AWS AI-DLC](https://github.com/awslabs/aidlc-workflows) | Adaptive development activities, lifecycle coordination, persistent artifacts, and proportional planning. |
| [Squad](https://github.com/bradygaster/squad) | Persistent persona identities, collaboration, retrospectives, and reviewed improvements. |
| [Metaswarm](https://github.com/dsifry/metaswarm) | Reflection, independent verification, and improvements to development instructions. |

Additional implementations may be relevant if they address an actual unresolved design question. The framework does not need to adopt a capability simply because another project provides it.

Prior comparisons were exploratory and documentation-based, with selected implementation details considered. Current source files, behavior, compatibility, licenses, and integration constraints need verification during the concrete design phase. No practical benchmark has established that any of these candidates is superior.

### 16.4 Licensing and provenance

Third-party reuse must respect the applicable licensing terms, copyright notices, attribution obligations, and other relevant restrictions. The license of a repository must not be assumed to apply identically to every bundled component without verification.

Where components are adopted or adapted, retaining their origin and relevant source revision is useful for provenance and future maintenance. The exact mechanism is a design decision.

## 17. Maintainability and upstream improvements

Hive should be maintainable without requiring continuous large-scale manual synchronization with external projects.

A functioning skill does not need to change merely because its original source has released a new version. Changes to unrelated upstream infrastructure, installers, commands, directory layouts, or unsupported capabilities may be irrelevant to Hive.

Where useful, a future or optional upstream review capability may identify changes since the last reviewed source revision, filter them by relevance, analyze the actual behavioral improvements, compare them with Hive's current components, and propose selective adaptations.

The purpose is to adopt valuable fixes and insights, not to maintain an exact fork or blindly apply upstream patches. A useful improvement may be incorporated semantically even when Hive's adapted skill no longer resembles the source files structurally.

Approved adaptations should be evaluated where appropriate. Routine upkeep should be needs-driven and should avoid excessive infrastructure or maintenance obligations.

Prefer the capabilities of existing coding environments and established tools over building a dedicated execution platform. Reusable declarative instructions and straightforward mechanisms are preferred where they meet the requirements. No specific implementation language, runtime architecture, or package distribution mechanism has been selected.

## 18. Initial scope

The long-term vision is a comprehensive development ecosystem, but the first implementation should establish a coherent, functional, extensible foundation. It should not attempt to reproduce the full functionality of every reference framework.

The initial development paths are:

1. **New project development:** From the initial idea through discovery, behavioral specification, technical design, implementation, and verification.
2. **Feature development:** From the definition of a change to an existing project's behavior through implementation, verification, specification consolidation, and knowledge consolidation.
3. **Bug resolution:** From understanding the defect and expected behavior through diagnosis, correction, verification, and relevant consolidation, using a compact process where appropriate.

The following capabilities belong to the agreed initial conceptual scope. Their implementation depth may be modest initially; the exact decomposition and sequencing of work remain design decisions.

| Capability | Initial position |
| --- | --- |
| Stable reusable personas and appropriate collaboration modes | In scope |
| Brainstorming, research, idea refinement, and grilling | In scope |
| Product definition and behavioral specification | In scope |
| Specification engine and living/delta lifecycle | Central, in scope |
| Living technical specifications beside the product specifications | In scope |
| Specification review and change-dependency handling | In scope |
| Technical design and implementation planning | In scope |
| Implementation, testing, debugging, verification, and review | In scope |
| Specification and knowledge consolidation | In scope |
| Continuous improvement of project knowledge and framework behavior | In scope |
| Independent activity entry points and next-step guidance | In scope |
| Temporary session persistence and context handover | In scope |
| Full, selective, and incremental specification bootstrap | In scope |
| Migration from existing specification systems or formats | In scope, without a requirement for every possible converter |
| Proportionate evaluation and regression checking | In scope |
| Dedicated upstream review tooling | Optional; not a prerequisite for the foundation |
| Backlog or project-management integration | Deferred; at most a future improvement |
| Dedicated project memory integrations | Optional and open; not a prerequisite |
| Distribution, installation and updates | Native plugins of the supported coding agents, without infrastructure of Hive's own (D56 to D63) |

This scope is a statement of intended capabilities, not an assertion that every capability requires its own command, skill, artifact, or independently implemented subsystem.

## 19. Explicit non-goals

Hive is not intended to:

- Build a new AI coding agent, model, general-purpose AI runtime, or dedicated execution platform.
- Force a user to operate exclusively through automated end-to-end workflows or one persistent conversational session.
- Replace specification-driven development with unstructured autonomous coding.
- Restrict experienced users from making detailed technical decisions.
- Enforce a particular technology stack, software architecture, team structure, or assignment of human roles.
- Introduce a proprietary specification language when suitable established formats or engines exist.
- Automatically adopt the command names, directory layouts, and complete methodologies of upstream frameworks.
- Create separate proposed and reviewed copies of the same delta specifications.
- Build a mandatory custom status-management system or elaborate orchestration engine.
- Build or require a product backlog, issue tracker, ticketing system, sprint management system, or mandatory epics and user stories.
- Manage the organization of project guides, conventions, documentation, architecture records, or user manuals. For the project's technical specifications Hive prescribes the location, the format and the lifecycle, and nothing of what they require.
- Automatically bootstrap all project engineering documentation at project inception.
- Build or require a general-purpose project memory system.
- Retain completed temporary session logs as a parallel source of authoritative knowledge.
- Automatically promote every observation or implementation choice to a permanent rule.
- Keep every adapted upstream component synchronized with its origin at all times.
- Establish publication, packaging, installation, or update infrastructure before the conceptual and technical foundation warrants it.

Existing project management or memory tools may still be used independently. Optional interoperability can be considered later if a concrete need arises.

## 20. Established decisions

The preceding sections define the agreed conceptual foundation. The following distinctions are particularly important to preserve:

- Behavioral specification and implementation planning are separate development responsibilities. A product participant can establish behavior before a developer creates tasks.
- Living specifications are the authoritative statement of established intent, product and technical; delta specifications describe planned changes to it. Review does not create a separate type of specification.
- Product and technical specifications are told apart by what a requirement defines. Product definition changes product specifications and technical design changes technical specifications, and both are consolidated together when a change is closed.
- Verification and acceptance precede consolidation of a change into living specifications.
- Hive adopts its own coherent identity and structure while reusing established standards and the strengths of multiple frameworks.
- Personas are reusable professional identities; coding agents provide execution.
- Large development activities may use independent sessions. Compact workflows are useful for smaller tasks, but a complex execution engine is not an agreed requirement.
- Session logs are temporary persisted working context, removed after relevant information has been transferred.
- Project-specific guides, documentation, conventions, and memory remain project-owned, and so do the project's technical specifications. Hive consumes and helps consolidate relevant knowledge rather than imposing its organization. For the binding technical requirements it prescribes the authoritative location, the format and the lifecycle; ownership and the authority to decide remain with the project.
- Continuous improvement covers both project artifacts and reusable framework components, with root-cause analysis and appropriate verification.
- Backlog management, mandatory project memory, and distribution infrastructure are not part of the initial foundation. Distribution itself uses native plugins and adds no infrastructure.

The design questions this section originally left open have since been settled in the design sessions. The decisions are recorded in [decisions.md](docs/design/decisions.md), [skills.md](docs/design/skills.md) and [personas.md](docs/design/personas.md); the table below shows where each question was answered. Those records are authoritative where they are more specific than this description, except where a later decision revised them: the living specifications in `specs/` hold what applies now.

| Design area | Original question | Settled in |
| --- | --- | --- |
| Specification engine | Which existing engine best satisfies the requirements? Which capabilities are native, configurable, extensible, or missing? How can engine replacement or migration be supported without needless abstraction? | D1 |
| Specification formats | Which established formats and conventions are suitable? How can semantic compatibility and portability be maintained? | D2, D13 to D15, D91 |
| Change dependencies | How does the selected engine recognize ordering, conflicts, overlap, and stale assumptions? Which checks require skills or supplementary mechanisms? | D4, D46 |
| Artifact model | Which intermediate artifacts are genuinely necessary? How are product decisions, technical designs, tasks, review findings, and accepted specifications related without duplicating information? | D3, D8, D16, D36, D43 to D45, D49, D52, D53 |
| Directory structure | How should Hive organize its own framework components and managed artifacts while respecting established standards and engine constraints? | D3, D5, D57, D91 |
| Persona definitions | What representation supports reusable identities, responsibilities, meaningful behavior, and collaboration? Which initial personas are actually needed? | D6, D29 to D31, D51; the persona documents are in `plugin/docs/personas/` |
| Persona execution | How should single-persona activities, simulated discussions, independent review, delegated subagents, and runtime-specific capabilities be handled? | D7, D32 to D34, D39 |
| Skill design | What conventions, granularity, composition mechanisms, shared references, and output expectations best support consistent portable skills? | D5, D17 to D27, D48; each skill's shared-document references are recorded with its decision, and none has helpers (D42) |
| Commands and guidance | Which coherent Hive commands and entry points are appropriate? How should central next-step guidance recognize the active change and its state? | D25, D28 |
| Workflow representation | Are explicit declarative workflows useful, or are independently invocable skills with prerequisites, outputs, and guidance sufficient? How should compact tasks be coordinated? | D8, D17, D25: no workflow definitions |
| Temporary session persistence | What format and lifecycle reliably preserve unfinished discussions and allow safe removal after consolidation? | D9, D37, D38, D50 |
| Context discovery | How should relevant project instructions, guides, documentation, living specifications, and pending changes be located and selectively loaded? | D10 |
| Knowledge consolidation | How should findings be classified, existing knowledge located, conflicts resolved, and reviewed changes applied without imposing a project documentation architecture? | D11, D23 |
| Evaluation | Which lightweight evaluation and regression mechanisms are useful for the foundation, and how should project-level instructions be tested where practical? | D12 |
| Brownfield and migration | How should specification bootstrap and migration be implemented without silently treating existing code or incompatible source specifications as unquestionably correct? | D26, D27 |
| Reuse and maintenance | Which existing components should be adopted, adapted, or used as references? How should licensing, provenance, and selective upstream improvements be handled? | D47, [research-findings.md](docs/design/research-findings.md) |
| Runtime integration | Which mechanisms are portable and which genuinely require coding-agent-specific support? How are unsupported capabilities handled transparently? | D5 (Agent Skills standard), D7 (no second agent available), D56 to D63 (native plugins, activation, read permissions, unreadable resources) |

Distribution, installation, updates and how framework findings travel from projects back to Hive are settled in [distribution.md](docs/design/distribution.md) (D56 to D63). Renaming a capability and relocating its file is deferred until a concrete requirement arises (D14).

---

## 21. Desired outcome

Hive should enable an individual or team to turn an initial idea into verified software through a coherent, professional, specification-driven development process.

A product owner should be able to define business behavior without being required to design the implementation. An architect should be able to engage deeply in technical decisions, and to keep those that are to last where later work finds them. A developer should receive sufficiently defined behavioral specifications rather than having to invent missing product requirements while writing code. An individual should be able to assume all of these responsibilities with AI assistance.

The resulting specifications should remain useful after the implementation is complete and form the basis for future product and technical decisions. Their first purpose is developing and continuously evolving the software. Producing an implementation again, in part or as a whole and possibly with another technology, stays possible and is secondary. Project knowledge and the framework's own behavior should improve through practical experience, without accumulating redundant instructions or requiring the project to adopt unrelated systems.

The measure of success is not the number of integrated frameworks, personas, skills, artifacts, or automated steps. It is whether Hive provides a consistent, technically sound, adaptable, and maintainable way for humans and AI coding agents to develop software together.
