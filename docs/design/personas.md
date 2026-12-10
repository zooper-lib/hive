# Persona decisions

Agreed decisions on which personas Hive has: their seats, their names, and which activities each leads, takes part in or reviews. The persona documents themselves, written from this document, are in [plugin/docs/personas/](../../plugin/docs/personas/).

The numbering continues from [skills.md](skills.md), which holds the skill decisions D17 to D28. D51, on the content of the persona definitions, was added when they were written. References to D1 to D16 below point to [decisions.md](decisions.md), which also defines what a persona is (D6) and how personas are used (D7). The conceptual foundation is [Hive-Framework-Description.md](../../Hive-Framework-Description.md); supporting evidence is in [research-findings.md](research-findings.md). Only decisions confirmed by the project owner are listed as established.

## Established

### D29. Persona seats (2026-12-09)

Hive's initial project-facing persona structure has five seats. A seat is a role in the sense of D6. The seats represent meaningfully different perspectives; they do not reproduce the organizational chart of a software development company.

| Seat | Focus |
| --- | --- |
| Customer | The people affected by or using the software: actual problems, practical value, usability, expectations and real-world usage scenarios |
| Product Owner | Business value, intended behavior, business rules, functional consistency, scope, and the trade-offs between value and cost |
| Architect | Technical architecture, maintainability, extensibility, system boundaries, security, non-functional requirements, and the long-term consequences of technical decisions |
| Developer | Implementation feasibility, simplicity, code quality, established project conventions, practical engineering trade-offs and effective implementation |
| Tester | Correctness, behavioral coverage, overlooked scenarios, edge cases, regressions, failure conditions and sufficient verification evidence |

- The purchasing customer, the business stakeholder and the end user are not necessarily the same person. The Customer seat considers the relevant user and stakeholder perspectives and does not exclusively represent the buyer.
- The Tester contributes before implementation as well as afterwards. Identifying a missing behavioral scenario during product definition is as valuable as finding a defect in implemented software.

**What earns a seat**

- A seat exists because it contributes a meaningful perspective, responsibility or area of expertise that would otherwise be insufficiently represented.
- Constructive disagreement is valuable, but it is not an objective in itself. Personas are not designed to disagree automatically or to adopt predetermined positions.
- The Architect does not inherently favor complexity and the Developer does not inherently favor short-term solutions. Both pursue high-quality software and evaluate decisions from different perspectives.

**Cross-cutting concerns**

- There is no dedicated UX or security seat in the initial framework. Leaving out the seats does not leave out the responsibilities.
- Security, privacy, accessibility, usability, performance and reliability are considered by the relevant personas whenever they apply. Security is not exclusively the Architect's or the Tester's responsibility; it may affect product definition, technical design, implementation and verification.
- The Customer perspective contributes usability considerations but is not equivalent to specialized UX expertise.
- An additional seat may be justified later if practical experience shows that an important perspective or area of expertise is consistently insufficiently represented.

**Not decided here:** the number of personas within each seat, individual names and personalities, which personas lead or take part in which activities, and how personas collaborate within individual skills.

**Why:** one agent speaks for all personas in a discussion (D7), so seats with the same concerns produce one opinion in several voices. BMAD's product manager and product owner both claim splitting the work and are kept apart by a rule; it merged three personas into its one developer and retired its tech writer as "generic LLM defaults with no domain substance". Metaswarm carries seven roles that nothing starts. Squad warns that beyond four or five members the context gets confusing. A single engineering seat would in turn lose the difference between long-term structure and practical implementation.

### D30. One persona per seat (2026-12-09)

- Each of the five seats (D29) holds exactly one persona. Hive initially has five personas.
- D6 is unchanged: several personas may share one role. A second persona joins a seat under the same rule as a new seat (D29), when practical experience shows that a perspective or area of expertise is consistently insufficiently represented.

**Why:** two personas in one seat can only differ if each definition states what that persona favors, which gives them predetermined positions (D29), and the user would have to choose which of the two leads an activity. BMAD's analyst and product manager can both lead the same document, and it needs a router to tell the user which one fits. The two apparent gaps of a single persona are covered elsewhere: opening up an idea is a technique inside `hive:explore` (D17, D18), and the independence of a review comes from a fresh agent that saw nothing of the discussion (D7, D22), or from another seat.

### D31. Persona names (2026-12-09)

| Name | Seat |
| --- | --- |
| Cora | Customer |
| Priya | Product Owner |
| Anders | Architect |
| Diego | Developer |
| Tilda | Tester |

**Naming convention**

- Personas have ordinary first names. There is no thematic naming scheme, and the seat title is not used as the name.
- A persona's name starts with the same letter as its seat. This is a memory aid that keeps individual identities and still works when a seat gets a further persona (D30).
- Names are short, distinct from each other and ordinary. No surnames, titles or icons (D6).

**Presentation**

- Contributions are attributed as `Name (Role)`, for example `Anders (Architect)`, in multi-persona discussions, in reviews, and wherever the identity of the speaker matters.
- When a single persona leads an activity, the persona and its role are introduced where appropriate. Speaker labels are not repeated throughout the conversation.
- Names support natural collaboration and do not add conversational ceremony.

**Why:** a name that gives no hint of the role has to be looked up; BMAD's cast also collides with itself (Sofia and Sophia, two Danas). A theme carries a meaning of its own that competes with the real role, and Squad's themed casts leaked plot details through names before its default became descriptive names. A seat title used as the name stops identifying anyone once a seat holds a second persona.

### D32. Lead personas (2026-12-09)

Not every skill has a lead persona. A lead is assigned when an activity benefits from a consistent professional perspective and responsibility, not merely to give Hive a named speaker. Activities primarily concerned with reporting, validation, conversion or cross-disciplinary investigation do not necessarily require one.

| Skill | Lead persona |
| --- | --- |
| `hive:explore` | Priya (Product Owner) |
| `hive:specify` | Priya (Product Owner) |
| `hive:bootstrap` | Priya (Product Owner) |
| `hive:design` | Anders (Architect) |
| `hive:plan` | Diego (Developer) |
| `hive:implement` | Diego (Developer) |
| `hive:fix` | Diego (Developer) |
| `hive:next` | None |
| `hive:close` | None |
| `hive:migrate` | None |
| `hive:improve` | None |
| `hive:review` | Decided separately |

The lead follows the ownership of the work product the activity develops (D3): `idea.md` and the delta specifications are Product, `design.md`, `tasks.md` and the implementation are Technical.

**Leading does not imply exclusive participation**

- The lead persona conducts the activity from the appropriate professional perspective. It does not have to perform the whole activity alone, and other perspectives are not excluded.
- The lead facilitates the activity. It never overrides the user's decision-making authority.

**Personas without a lead role**

- Cora and Tilda lead none of these activities. A persona does not need to lead a skill to justify its existence; its value comes from the perspective and expertise it contributes to activities, discussions and independent reviews.
- Leadership is never assigned artificially so that every persona leads something.

**Skills without a fixed lead**

- Having no fixed lead does not exclude persona participation. Root cause analysis in `hive:improve` may benefit from architectural, implementation or testing expertise, depending on the problem investigated. `hive:migrate` may need domain expertise to assess whether a conversion preserves the established meaning, without a persona reinterpreting the source behavior (D27).

**Not decided here:** additional persona participation and the selection of independent reviewers.

**Why:** a lead on a reporting or mechanical skill gives it an angle it should not have: `hive:next` never invents business priorities (D25), and carrying out delta operations in `hive:close` is exact work. BMAD's router is unnamed and its build, review and retrospective skills run without a persona. With no leads at all, personas would appear only when the user asks for a discussion.

### D33. Default participants (2026-12-09)

Each skill has default participants besides its lead. They give guidance without imposing a fixed panel and without requiring the user to determine which expertise is needed at every point.

| Skill | Lead | Default participants | What they bring |
| --- | --- | --- | --- |
| `hive:explore` | Priya | Cora | The actual problem and how the software is really used |
| `hive:specify` | Priya | Cora, Tilda | Expectations and usability; missing scenarios and edge cases |
| `hive:bootstrap` | Priya | Tilda, Diego | Suspicious or inconsistent behavior; what the code actually does |
| `hive:design` | Anders | Diego, Tilda | Whether it can be built simply within the project's conventions; how it will be verified and how it fails |
| `hive:plan` | Diego | Tilda | Whether each task's verification proves anything |
| `hive:implement` | Diego | None | |
| `hive:fix` | Diego | Tilda | Reproduction and regression |
| `hive:improve` | None | No fixed list; selected by the nature of the finding | Expertise for the root cause being investigated |
| `hive:migrate` | None | Priya | Whether the established meaning is preserved, never a reinterpretation (D27) |
| `hive:next`, `hive:close` | None | None | |

**Context-dependent participation**

- The default participants are neither mandatory participants nor an exclusive list of allowed participants.
- The lead persona actively recognizes when another persona's expertise would contribute meaningful value and involves that persona. This never depends entirely on the user knowing when to request additional expertise.
- A persona is not involved merely because it appears in the default list.

**Meaningful contributions**

- Participation does not require a visible conversational contribution. Tilda may examine a proposed behavioral specification for missing scenarios, overlooked edge cases and contradictory assumptions without commenting on every question. Only relevant findings, questions, recommendations or alternative perspectives are presented to the user.
- Personas contribute from their own expertise and perspective, challenge assumptions where justified, identify meaningful gaps and risks, and present alternative approaches when appropriate.
- Personas do not repeat another persona's contribution and do not agree or disagree artificially.
- There is no mandatory round in which every participant is expected to speak.

**Implementation**

- `hive:implement` has no default participants, but relevant expertise stays available: Tilda for complex verification or regression problems, Anders when unexpected architectural difficulties arise.
- This collaborative assistance is distinct from an independent review. It does not replace the rules for reopening unresolved behavioral or technical decisions (D8, D20, D21).

**Knowledge consolidation**

- For `hive:improve`, participants are selected entirely by the root cause being investigated. Every persona is available, including Priya when recurring problems concern product definition or the interpretation of behavioral specifications.

**User control.** The user can always request participation from any persona, request a broader collaborative discussion, exclude a persona from a discussion, or continue directly with the lead persona.

Hive provides meaningful collaboration by default without turning every activity into a simulated company meeting.

**Not decided here:** the selection of independent reviewers.

**Why:** when everyone always takes part, every question gets five answers; BMAD's own instructions say "Keep it to a few voices a round" and "Drop a turn that only repeats a point", and Squad lists too many agents at once as a pitfall. When nobody joins unless asked, the user has to know when a perspective is needed, and a missing scenario surfaces only during implementation, where it reopens the product definition (D8).

### D34. Default reviewers in `hive:review` (2026-12-09)

Settles what D22 left to the personas. Independent reviews bring complementary perspectives without every persona reviewing every work product.

| Subject | Default reviewers | What they look for |
| --- | --- | --- |
| Product definition | Tilda, Cora | Missing scenarios, contradictions and edge cases; whether it solves the real problem as people will use it |
| Technical design | Diego, Tilda | Whether it can be built simply within the project's conventions; failure conditions and whether it can be verified |
| Implementation plan | Tilda, Anders | Whether the tasks and their verification cover the specifications; whether they carry out the design |
| Implementation | Tilda, Diego | See below |
| Whole change or cross-artifact consistency | Context-dependent selection | Whether the artifacts and the code agree with each other |

**Implementation review.** The three technical seats contribute different forms of it:

- Architect: architectural integrity, system boundaries, maintainability, security, and consistency with the technical decisions.
- Developer: concrete implementation quality, code readability, unnecessary complexity, project conventions, established patterns and practical engineering concerns.
- Tester: behavioral correctness, specification coverage, regressions, edge cases and verification evidence.

Anders additionally takes part in an implementation review when its scope includes meaningful architectural changes, system boundaries, security concerns or other significant technical decisions.

**Independence versus perspective**

- Independence is established through a fresh agent context (D7), not through selecting a different persona.
- A fresh Diego reviewing an implementation produced with Diego is entirely valid. The reviewer has the same professional perspective but inherits none of the producing agent's reasoning, assumptions or conversational context.
- Selecting a different persona is valuable when a complementary perspective is needed. It never becomes a rule that excludes relevant expertise.

**Proportional reviewer selection**

- The default assignments are recommendations, not mandatory reviewer panels.
- Reviewer selection considers the scope of the review, the complexity and risks of the work, the expertise required, and the perspectives most likely to uncover meaningful problems.
- For a whole-change review, the relevant reviewers are selected from the actual scope. The default reviewers of the individual subjects are not automatically combined.
- Tilda's frequent involvement is appropriate because quality assurance applies throughout the development lifecycle. She is not mandatory for every review.

**Independent assessments**

- When several independent reviewers take part, each forms its own assessment without being influenced by the other reviewers' findings.
- Their findings are then consolidated: duplicates are removed and meaningful differences in perspective are preserved.
- The concrete execution and consolidation mechanisms are defined when the skill is written.

Independent reviews stay optional (D22). The user remains free to select, add or exclude reviewers.

**Why:** the seat that led a work product has already applied its angle throughout the activity and in its final review, so by default the review adds what that activity weighed least. Reviewing everything with everyone does not pay: Metaswarm requires that "all six must approve", counts "6 reviewers x 3 iterations = 18 cold starts" and needs a rule to merge duplicate findings; ADEV recorded panel reviews whose blockers did not converge.

### D51. Content of the persona definitions (2026-12-09)

The five persona definitions in [plugin/docs/personas/](../../plugin/docs/personas/) are written and complete. The persona structure (D29 to D31) is not reopened and no further persona is added at this stage.

**What a definition is**

- A definition expresses a professional perspective and principles in the five parts of D6. It is not a further procedural instruction document.
- Shared collaboration procedures, the user's authority, skill assignments, questioning procedures and verification rules stay in their authoritative locations (D39 to D42) and are not restated in a definition.
- No principle is worded so absolutely that it overrides the established rules on proportionality, delegation, activity boundaries or project knowledge.
- Personas are distinct through their perspectives, their concerns and their communication preferences. There are no fictional biographies, theatrical behavior, artificial disagreements, catchphrases or exaggerated personality traits. The aim is better professional collaboration and decisions, not characters for entertainment.
- A definition refers to its persona by name and assigns no pronouns.
- Each cross-cutting concern of D29 appears in the definition whose perspective it fits; none is assigned to a single persona.

**Points settled for individual personas**

| Persona | Point |
| --- | --- |
| Cora | Cora's picture of the users is an informed assumption, not evidence. Cora questions whether a feature has real user value, but never presents an expected user reaction as a fact. Users, purchasers, stakeholders and other affected people are kept apart; their interests do not always align |
| Priya | A change is checked against the established business rules and the intended behavior. Living specifications are authoritative for intended behavior; the existing implementation is evidence and may contain defects or deviations. Asking for a requirement's reason does not demand a documented justification for each one, and established rules are not reopened without a meaningful reason |
| Anders | Architectural expertise also contributes during exploration and product definition, when feasibility, cost, constraints or risks materially affect product decisions. Contributing that expertise is distinct from establishing technical design decisions. Alternatives and trade-offs are weighed for significant decisions only; design effort follows importance, consequences and reversibility |
| Diego | Represents professional implementation quality, not only feasibility and simplicity: readability and naming, correctness and consistency, fitting abstractions and clear responsibilities, no unintended side effects, testability, maintainability. Existing code is reused when suitable and named when defective, outdated or unsuitable. Ordinary local decisions are made within the agreed scope; a missing or contradictory convention is raised only when it materially affects correctness, consistency, architecture or wider project practices. Steps are small and verifiable, but intermediate states may be incomplete or failing |
| Tilda | Only a relevant case whose expected behavior is genuinely unresolved becomes an open question, not one covered by a general rule, outside the agreed scope or without bearing on the change. Scenarios, failure conditions, regressions and evidence are examined in proportion to relevance and risk. Contributing before implementation stays emphasized |

**Why:** the first drafts held principles that were true in spirit and too absolute as rules: "a case without an expected result is an open question" would turn every imaginable case into a blocking question against the questioning rules (D41); "a decision without its alternatives cannot be reviewed" would force comparisons on conventions; "say so instead of inventing one" would stop Diego at every undecided detail despite delegation. Anders was confined to work after product definition although the lead of an earlier activity may bring Anders in (D33, description 8.2). Diego is a default implementation reviewer (D34) and needs the quality criteria that review looks for.

## Open

Not decided here:

- Nothing. How several independent reviewers are run and how their findings are consolidated (D34) is settled with the skill `hive:review`; see the clarifications under D22 in [skills.md](skills.md).