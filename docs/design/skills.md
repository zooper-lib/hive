# Skill decisions

Agreed decisions on which skills Hive has: their names and, for each, what activity it starts, what it reads, what it produces and when it is finished. The skills themselves are written separately, from this document.

The numbering continues from [decisions.md](decisions.md), which holds the core decisions D1 to D16. References to D1 to D16 below point there. The conceptual foundation is [Hive-Framework-Description.md](../../Hive-Framework-Description.md); supporting evidence is in [research-findings.md](research-findings.md). Only decisions confirmed by the project owner are listed as established.

## Established

### D17. What qualifies as a skill (2026-12-09)

A skill represents an independently meaningful development activity with a clear purpose, defined responsibilities, expected outcomes and completion criteria. This sets the criteria for defining skills, not the roster; the boundaries between individual activities are decided separately.

A capability qualifies as a standalone skill when:

- it provides independent value to the user;
- it is a clearly distinguishable development activity;
- it has defined responsibilities and completion criteria;
- it does not introduce unnecessary overlap with another skill;
- the user has a meaningful reason to start it on its own.

**Techniques are not skills.**

- Brainstorming methods, grilling, research, critical questioning and collaborative refinement may all contribute to one activity. The responsible skill chooses the techniques that fit the context; the user does not select and coordinate them.
- A technique that several skills need is defined once in a shared document (D5).
- No standalone technique command is introduced merely because the technique is reusable or because another framework exposes it as a command. One may be added later if practice shows a genuine independent use.

**Outcome.** A meaningful outcome does not require creating or changing a persistent artifact. Guidance may recommend the next step, a review may conclude that nothing needs to change, and a consolidation may find no lasting improvement justified.

**Completion.** A skill owns the completion of its activity: the applicable final review (D8), the artifact updates, and the removal of its session log (D9).

**Why:** when several commands edit the same artifact, the user has to pick between them and none of them owns the final review or the log cleanup. OpenSpec has five skills that create or revise the same plan and added a sixth only to choose among them; ADEV has 31 skills and added a "single front door". Pocock's standalone grilling commands are wrappers that call another skill, a mechanism D5 excludes.

### D18. Skill `hive-explore`: discovery (2026-12-09)

Discovery is one skill. Brainstorming, research, idea refinement, critical questioning and feasibility exploration are techniques inside it; the skill selects and combines them as the discussion needs, and the user never switches commands as the conversation evolves.

| | `hive-explore` |
| --- | --- |
| Starts | Exploring a new thought, or continuing an idea already in `ideas/` |
| Reads | What the user brings; the existing idea folder and its session log, if any; the living specifications, pending changes and project knowledge that bear on the idea |
| Produces | `ideas/<name>/idea.md`, with discovery material beside it where justified |
| Finished when | The user has enough information to decide whether to pursue, park or discard the idea |

**Boundary to product definition**

- Exploration establishes whether an idea is worth pursuing and a sufficiently understood concept. Product definition then determines precisely how the software behaves.
- `hive-explore` is not responsible for completely defining business behavior, resolving every behavioral question or producing delta specifications.
- It does not artificially limit the depth of a discussion. Requirements and behavioral decisions that emerge are kept in `idea.md`, not rediscovered later.

**Open questions**

- Exploration may end while `idea.md` still holds unresolved questions. This is consistent with D8: product definition is the activity that resolves them and does not need them resolved to begin.
- Unresolved behavioral questions keep blocking the activities that depend on settled behavior.

**Artifacts**

- Simple research findings go directly into `idea.md`. A separate research document is created only when the amount, complexity or lasting relevance of the research justifies it, never merely because research was done.
- A broad exploration may yield several ideas. Separate idea folders are created only for genuinely distinct concepts worth keeping independently; a coherent idea is not fragmented.

**Lifecycle**

- Parking leaves the idea's artifacts in place for later exploration or product definition. This is not backlog management.
- Discarding deletes the idea folder, after the user's explicit decision.
- The session log follows D9.

**Techniques**

- Research, brainstorming, grilling and the other exploration techniques stay internal to the skill. Where other skills need them too, their instructions are shared documents (D5).
- No standalone research or brainstorming command in the initial framework. One may follow if practice shows an independent outcome that qualifies under D17.

**Why:** real exploration flips between generating, checking and narrowing, so separate commands force the user to say which one they are in. BMAD splits this into three skills with three records for one idea, and its brainstorming skill grew a convergence step that overlaps its idea-hardening skill.

### D19. Skill `hive-specify`: product definition (2026-12-09)

Taking up an idea, establishing its scope and defining its expected behavior are one activity. Creating, naming, moving or splitting a folder does not justify a command of its own.

| | `hive-specify` |
| --- | --- |
| Starts | Product definition for a change, from any of three entry points: taking up an idea from `ideas/`, starting a change directly from the user's description, or continuing a change already in `changes/` |
| Reads | The idea or change folder and its session log; the living specifications; the deltas and `Depends on` sections of other pending changes (D4); relevant project knowledge; the specification format document |
| Produces | `changes/<name>/idea.md` refined in place (what and why, scope, exclusions, `Depends on`, `Open Questions`), and delta specifications beside it where behavior changes |
| Finished when | See Completion below |

- Prior exploration is not a prerequisite.
- Existing findings, decisions, research and context from exploration are reused, not worked out again.

**Scope and splitting.** Taking up only part of an idea is a product definition decision. When an idea is split, the skill:

- establishes clearly what belongs to the current change and what stays outside it;
- keeps the remaining idea in `ideas/` with its relevant information;
- keeps established decisions and research where they apply;
- identifies dependencies between the resulting change and other planned functionality;
- makes sure questions that belong only to the remaining idea do not block the current change.

It never silently discards part of an idea and never widens the scope beyond what was agreed.

**Delta specifications**

- `idea.md` and its delta specifications are one logical product definition with one completion point (D16).
- A delta is not mandatory when the change does not modify business behavior. A bug fix that restores behavior already defined in a living specification references that specification and adds no redundant delta. The same holds for refactoring and other technical changes that preserve behavior.
- If a bug reveals missing or ambiguous behavioral requirements, those questions are resolved and the necessary deltas are written.

**Completion.** Product definition is complete when:

- scope and expected behavior are sufficiently defined;
- relevant living specifications and pending changes have been considered;
- dependencies, overlaps and conflicts have been addressed;
- all necessary delta specifications exist;
- the combined final completeness and consistency review has been performed;
- `Open Questions` in `idea.md` says `None`.

The session log follows D9. This final review establishes completion of the skill's own activity; whether a separate independent specification review exists is a distinct decision.

**Why:** deciding which part of an idea is built now is scoping, and scoping is product definition. OpenSpec's separate `new-change` skill creates an empty change folder and stops, leaving a second command to write anything. ADEV's `specify` refuses to run without a prior brainstorm artifact, which gives a bug fix no direct entry.

### D20. Skills `hive-design` and `hive-plan`: technical design and implementation planning (2026-12-09)

Technical design and implementation planning are two skills. They have different responsibilities, outcomes and completion criteria, and the separation matters for context management, independent sessions and collaboration between different people.

| | `hive-design` | `hive-plan` |
| --- | --- | --- |
| Starts | Technical design for a change, new or continued | Implementation planning for a change, new or continued |
| Reads | The change's `idea.md` and deltas; the affected living specifications; the code; project knowledge such as guides, architecture and conventions; the design of changes it depends on; its session log | `idea.md`, deltas, `design.md` if there is one; the current code; the project's testing and verification conventions; the state of changes it depends on; its session log |
| Produces | `design.md`: the technical decisions with their rationale, and `Open Questions` | `tasks.md`: the implementation tasks and verification activities, each task stating how it is verified, and `Open Questions` |
| Finished when | The final review is done and `Open Questions` in `design.md` says `None` | All necessary tasks and verification activities are defined, the final review is done and no planning question remains open |

Both need settled behavior: an open behavioral question in `idea.md` blocks them (D8).

**Responsibility boundaries**

- `hive-design` owns the technical decisions needed to implement the agreed business behavior.
- `hive-plan` translates the agreed behavior and the applicable technical decisions into concrete, actionable tasks. It never silently becomes another technical design or product definition.
- Planning that finds an unresolved architectural decision reopens technical design by adding an open question to `design.md`.
- Either activity that finds an unresolved behavioral decision reopens product definition by adding an open question to `idea.md` (D16).
- Ordinary implementation details that do not materially affect established behavior or technical decisions may be settled during planning or implementation.

**Task coverage**

- The plan covers all work needed to satisfy the specifications, the relevant technical decisions and the verification requirements.
- There is no one-to-one mapping: a task may address several requirements, and a requirement may need several tasks.
- Tasks are actionable, appropriately scoped, ordered by their dependencies, and understandable in a fresh session by an agent or developer who took no part in the design discussion.
- The plan references the authoritative specifications, designs and project guides and does not duplicate their contents.

**Planning's own open questions**

- Questions within planning's responsibility, such as task dependencies, sequencing or execution prerequisites, belong in `tasks.md` and follow the `Open Questions` convention of D8.
- Questions that belong to product definition or technical design are recorded in `idea.md` or `design.md`.
- Completion of planning does not mean the tasks themselves are done.

**Optional activities**

- Not every change needs a technical design or a task list. Neither skill produces an artifact merely to satisfy a sequence.
- `hive-design` may conclude that the change warrants no `design.md`.
- `hive-plan` works without a `design.md` when no unresolved technical decision requires one.
- A trivial change may proceed without `tasks.md` when implementation and verification can be done directly.

**Sessions.** Both are independently startable and resumable. Each owns its final review and its session log (D8, D9). They may be run one after the other, but never have to share a conversation.

**Why:** D8 already lists "continue technical design" and "plan the tasks" as separate next steps with separate artifacts. A combined skill would have two finish lines, would write the task list at the end of a long design discussion, and would leave a small change that needs tasks but no design without a clean entry. Superpowers and Pocock separate the two; Superpowers writes its plan explicitly for someone who has seen neither the code nor the specification.

### D21. Skill `hive-implement`: implementation (2026-12-09)

Implementation is one skill. Testing, debugging and task-level verification are integral parts of it: techniques used to reach the implementation outcome, not activities with commands of their own. This follows directly from D17.

| | `hive-implement` |
| --- | --- |
| Starts | Building a change, new or continued |
| Reads | `tasks.md`, or for a trivial change `idea.md` and the deltas directly; the specifications, `design.md` and project guides the tasks refer to; the code; whether the changes it depends on are built (D4); whether the living specifications moved since the delta was written (D4) |
| Produces | Code and tests; boxes ticked in `tasks.md`, each task verified the way it states; departures and findings noted in `tasks.md` for the closing review |
| Finished when | Every box is ticked, including the verification tasks, each backed by evidence actually obtained, not by the agent's assertion |

- Open questions in `idea.md`, `design.md` or `tasks.md` block it (D8).
- A gap found while building goes to the responsible artifact as in D20 and is not silently decided in code.
- **Several sessions.** The skill never assumes the implementation happens in one session. It resumes from the existing artifacts, the current code, the completed tasks and the recorded findings, without repeating completed work and without relying on an earlier conversation.
- Working directly or delegating tasks to subagents is an internal execution decision, not a reason for separate skills.
- Reusable testing, debugging and verification procedures may be shared documents where appropriate (D5).
- Running the planned verification during implementation and independently reviewing the resulting implementation are two different responsibilities. Independent review is decided separately.

**Why:** separate commands would work the same checklist and reload the same context. Superpowers has two skills that execute the same plan and differ only in whether work is delegated. ADEV splits implementing, test writing, debugging, recovery and validation into five commands and measured about 31K tokens of duplication from re-invoking skills within one lifecycle. OpenSpec's apply skill and BMAD's build skill treat this as one activity.

### D22. Skill `hive-review`: independent review (2026-12-09)

Independent review is one skill. Its procedure is the same whatever is reviewed; the criteria, the relevant knowledge and the participating personas differ with the subject.

| | `hive-review` |
| --- | --- |
| Starts | An independent review of a change: one work product (product definition, technical design, implementation plan, implementation), the consistency between several, or the whole change. The user sets the scope, or the skill recommends one from the state of the change |
| Reads | The work under review and what it must agree with: the relevant artifacts, authoritative project knowledge and independently obtained evidence. No session log and nothing from the conversation that produced the work |
| Produces | Findings. "Nothing to change" is a valid result (D17). No findings file, approval status or review artifact (D3) |
| Finished when | Every finding is either dismissed by the user or recorded where it belongs |

**Independent assessment**

- The reviewer first produces its findings without modifying the work under review. The findings are then discussed, evaluated and addressed with the user.
- The reviewer does not inherit the assumptions, rejected alternatives, temporary reasoning or conversational context of the producing activity.
- The reviewer works as D7 describes. Because the skill is its own command, it can also be started in a new session, which gives a fresh context where the coding agent cannot start a second agent.

**Findings**

- A finding does not have to be a violation of an existing requirement or convention. Missing requirements, overlooked edge cases, contradictory assumptions, architectural weaknesses, security concerns, insufficient verification and other meaningful gaps are valid findings.
- The reviewer distinguishes actual defects, unresolved questions and optional improvement suggestions. Subjective preferences are never presented as mandatory corrections.
- Accepted findings are addressed in the responsible artifact or as an implementation task, following the existing rules (D3, D8, D16): an evident correction is made directly, anything that needs a decision becomes an open question in the responsible artifact, implementation work becomes a task in `tasks.md`.
- Completion or verification evidence that a finding invalidates is reconsidered.

**Optional**

- Independent review is optional. It does not replace the mandatory final review each producing skill performs.
- There is no mandatory review gate and no second review command. Producing skills and guidance may recommend `hive-review` by name.
- Which personas review what is decided with the personas.

**Why:** a reviewer who followed the discussion tends to agree with it (D7). Per-subject review skills would repeat the same procedure; BMAD ended up with two review commands for code. ADEV's specification review writes a review file and a status field, which D3 and D8 exclude. Metaswarm's automatic gates make review mandatory at every stage, which the description rejects.

### D23. Skills `hive-improve` and `hive-close`: knowledge consolidation and closing a change (2026-12-09)

Knowledge consolidation and change closure are two skills with independently meaningful outcomes. `hive-close` guards the order between them, because closing deletes the `tasks.md` that records the findings.

| | `hive-improve` | `hive-close` |
| --- | --- | --- |
| Starts | Knowledge consolidation (D11): learning from a change before it is closed, or from a single finding at any time, with or without an active change | Closing a change, with two distinct outcomes: consolidating a built and verified change into the living specifications, or discarding a change that will not be built |
| Reads | The findings: what the user reports, departures and findings in `tasks.md`, review comments, failed checks, optional project memory; the project instructions and knowledge each finding concerns | The whole change; the living specifications its deltas target and their Git history (D4); the `Depends on` sections of other changes; the consolidation rules in the specification format document |
| Produces | Per finding a root cause and, where justified, a concrete proposal; after approval, the applied change, verified where practical. "No improvement justified" is a valid result | Consolidating: living specifications with every delta operation carried out, dependent changes updated, the change folder deleted. Discarding: the folder deleted and dependent changes updated, nothing merged |
| Finished when | Every finding has ended in an applied improvement, a rejected proposal, or no change | The living specifications reflect the change and the folder is gone; or the change is discarded and its consequences are recorded; or nothing was changed because a check failed |

**`hive-improve`**

- It improves project-owned knowledge and mechanisms: project guides, architecture documentation, coding conventions, project instructions, knowledge discovery and references within the project, and project-specific validation and verification mechanisms.
- Every improvement follows the root cause analysis, approval and verification principles of D11.
- It respects the project's existing knowledge organization and introduces no knowledge structure or lesson store of its own.
- **Framework boundary.** In a consuming project it never modifies Hive itself. A cause that lies in Hive is identified and reported to the user (D11). No feedback system, issue tracker integration or findings store is introduced.
- **Specification integrity.** It never modifies living specifications directly. A proposed improvement that changes specified business behavior follows the specification lifecycle. An incorrect implementation is never legitimized by changing the specifications to match it.

**`hive-close`: preserving improvement opportunities**

- Before deleting a change folder, it identifies the relevant recorded findings, departures and unresolved improvement opportunities.
- If there are any, the user explicitly decides whether to investigate them through `hive-improve` first or to proceed without. Running `hive-improve` stays optional; silently discarding relevant findings does not happen.
- If there are no meaningful findings, no improvement activity is recommended.
- This holds for discarded changes too: unsuccessful or abandoned work may also hold lessons.

**`hive-close`: consolidating versus discarding**

- Consolidating requires completed implementation and verification, no open questions, consolidated prerequisites and successful delta validation. A recorded departure that contradicts the deltas blocks it.
- Discarding requires neither completed implementation nor verification.
- Dependent changes are considered in both cases (D4). When a prerequisite is consolidated, the dependency is resolved. When a prerequisite is discarded, the dependency is never simply removed as if it had been fulfilled: the resulting behavioral, technical or planning gaps are recorded in the responsible artifacts of the affected changes.
- If a discarded change is already partly implemented, its code changes are addressed explicitly, neither silently left behind nor silently reverted.

**`hive-close`: safe closure**

- All applicable checks succeed before any consolidation or deletion is performed. A failed validation never leaves partly consolidated specifications or a deleted change folder (D15).
- A failed check sends the problem to the responsible artifact.

No lesson store, closure status, mandatory retrospective gate or separate discard command is introduced.

**Why:** closing deletes the material that learning needs, so two unconnected commands lose it when run in the wrong order, while one combined command mixes two unrelated outcomes and cannot serve a single finding outside a closing. OpenSpec spreads closing over three skills and none looks at lessons. Metaswarm keeps reflection separate and fixes its place before the work is handed off. The word "consolidation" names both activities in the description, so neither command uses it.

### D24. Skill `hive-fix`: defect resolution (2026-12-09)

Defect resolution is its own skill. A compact bug-fixing process creates no temporary change artifacts when there is no meaningful product definition, technical design or implementation planning to perform.

| | `hive-fix` |
| --- | --- |
| Starts | Resolving a defect: the software behaves differently from its established expected behavior |
| Reads | The report (description, error output, failing test); the living specifications that cover the behavior; pending changes that touch it; the code; the project's guides and testing conventions |
| Produces | The root cause; the correction; evidence that the defect is corrected. No change folder |
| Finished when | The defect is corrected and this is shown by sufficient evidence, or the defect has been handed over as a regular change |

**Established versus explicitly specified behavior**

- A defect does not have to violate an explicit requirement of a living specification. Technical defects such as null reference exceptions, memory leaks, deadlocks, resource disposal problems or incorrect error handling may have an objectively correct resolution without a new behavioral specification.
- The deciding factor is whether the expected behavior is sufficiently established and whether the correction needs a new behavioral or significant technical decision. The absence of an explicit requirement alone does not force a regular change.
- If the investigation reveals missing or ambiguous business behavior, `hive-fix` never defines that behavior silently in code.

**Escalation to a regular change.** The defect becomes a regular change when:

- the expected business behavior needs clarification or a new decision;
- the correction changes existing specified behavior;
- significant technical decisions need discussion and documentation;
- the complexity, risks or dependencies justify dedicated technical design or implementation planning.

There are no thresholds based on the number of files, lines of code or implementation steps. A regular change that results from a defect investigation needs no delta specifications if it preserves the existing business behavior (D19). When handing over to `hive-specify`, the investigation results, reproduction steps, evidence, identified root cause and remaining questions are preserved so the investigation is not repeated.

**Verification**

- The skill verifies that the defect is corrected without unintended behavioral changes or regressions.
- Where practical, the defect is reproduced with a regression test before the correction, and the test is shown to pass afterwards.
- Where automated reproduction is impractical, other appropriate verification is used and remaining uncertainty is communicated.
- Successful resolution is never claimed without sufficient evidence.

**Pending changes.** Relevant pending changes are considered to identify conflicts or dependencies. A bug fix never implicitly implements proposed behavior from an unconsolidated delta specification.

**Knowledge consolidation.** If the investigation identifies a meaningful improvement opportunity in the project's knowledge, conventions, instructions or verification mechanisms, the skill recommends `hive-improve`.

**Shared techniques.** Debugging and root cause investigation are shared instructions used by both `hive-fix` and `hive-implement` (D5). There is no separate debugging command and no duplicated debugging procedure.

**Small features** get no quick-change skill. The existing activities already support a proportional process with only the artifacts the change warrants (D20).

**Why:** with only the change lifecycle, diagnosis has no home: the what-and-why of a change cannot be written before the cause is known, and a fix that restores established behavior would create a change folder only to delete it. OpenSpec treats a bug fix exactly like a feature. ADEV keeps a standalone debugging skill that checks the specifications for the expected behavior first.

### D25. Skill `hive-next`: guidance (2026-12-09)

Guidance is one independent, read-only skill. It helps the user understand the current situation and decide which development activity to perform next. It executes no other activity, modifies no artifact and orchestrates no lifecycle.

| | `hive-next` |
| --- | --- |
| Starts | Finding out where things stand and what can be done next |
| Reads | First only what the state is derived from (D8): the folders in `ideas/` and `changes/`, the `Open Questions` sections, the task checkboxes, the `Depends on` sections, session logs of unfinished activities; further context where reliable guidance needs it |
| Produces | No artifact. An account of where things stand, what blocks what, how changes relate (D4), which activities are available, and a recommended next step with the name of its skill where one is justified |
| Finished when | The user knows what can be done next and with which skill |

**Scope.** These are scopes of one activity and do not justify separate commands:

- an overview of all existing ideas and changes;
- guidance for one idea or change;
- identification of blockers, dependencies, overlaps, conflicts and stale assumptions;
- which skill to use for a new request that has no artifacts yet.

**Proportional context discovery**

- The skill starts with the information needed to derive the state and is not artificially restricted to particular sections when more context is needed.
- Two changes that target the same capability are a potential overlap, not necessarily a conflict. Deciding whether they conflict may require reading their delta operations and the affected requirements.
- Confirmed findings are distinguished from potential problems that need further investigation.
- Discovery stays proportional to the requested scope.

**Available and recommended activities**

- There is not necessarily one correct next activity. Several changes may be ready for independent work, and a change may be ready for technical design while an independent review remains an optional alternative.
- The skill identifies the available activities, explains blockers and prerequisites, and recommends a next step where justified.
- It never invents business priorities, imposes a mandatory workflow or makes a decision that belongs to the user.

**Responsibility boundary.** The skill derives its understanding exclusively from the existing artifacts and relevant project evidence. It introduces no stored workflow state, no status registry, no workflow definitions or execution infrastructure, no prioritization or backlog management, and no automatic invocation of other skills. The user decides which activity to start.

**Why:** the name says what the user gets without implying that Hive keeps a project status or controls execution. OpenSpec's router is told to name the next step and not start it until the user says so. ADEV spreads guidance over three skills, and its conductor mode, which drives stage after stage, needs its own limits on re-runs. A conductor would also contradict the description (the methodology is not a single session) and D5 (no skill runs another).

### D26. Skill `hive-bootstrap`: specifications for existing software (2026-12-09)

Bootstrapping behavioral specifications for existing software is its own skill. `hive-specify` defines intended behavior through product decisions; `hive-bootstrap` investigates an existing system to establish and document its intended behavior. It reuses the change lifecycle and introduces no draft format, completion mechanism or artifact structure of its own.

| | `hive-bootstrap` |
| --- | --- |
| Starts | Writing down the behavior of existing software: comprehensively, for selected areas, or incrementally for the behavior a pending change is about to touch |
| Reads | The evidence: the existing implementation, automated tests, existing documentation, established business rules, the user's knowledge and confirmation, existing living specifications; pending changes for the same area; the specification format document |
| Produces | A change in `changes/` whose `idea.md` states the scope and holds the open questions, with delta specifications describing the intended existing behavior |
| Finished when | The investigation is complete: every behavior in scope is written down as a delta or recorded as an open question in `idea.md` |

**Observed versus intended behavior**

- The existing implementation is evidence, not automatically the authority on intended business behavior.
- Clearly established behavior may be specified without the user approving every requirement individually.
- Suspicious, inconsistent, contradictory or ambiguous behavior is never turned into a normative requirement without sufficient clarification. Unresolved behavioral questions belong in the change's `idea.md` (D16).

**Existing defects**

- An existing defect is never legitimized by turning the incorrect behavior into a requirement.
- `hive-bootstrap` never silently becomes an implementation activity and never modifies the application's behavior. Correcting a defect follows the appropriate development activity.
- If the candidate specifications describe intended behavior that the implementation is known not to satisfy, the discrepancy is addressed before those specifications are consolidated as a verified baseline.

**Proportional lifecycle**

- A bootstrap change that only documents existing behavior needs no artificial implementation work: no `design.md`, no `tasks.md`, no technical design, no implementation planning and no `hive-implement`.
- Verification here means establishing that the candidate specifications accurately represent the intended existing behavior, with evidence from the system, tests, documentation and user knowledge.
- Once the final review is complete and all questions are resolved, the change proceeds directly to `hive-close`. The absence of implementation work does not prevent consolidation.
- Independent review stays optional (D22).

**Scope**

- Comprehensive, selective and incremental bootstrapping are scopes of this one skill.
- A large scope may be divided into several changes when that improves manageability, context usage, independent review or consolidation. Splitting is never mandatory merely because several capabilities are involved; boundaries follow meaningful business areas and dependencies.

**Incremental bootstrapping**

- Another activity that finds relevant existing behavior without a specification may recommend `hive-bootstrap` to establish the baseline.
- A missing living specification does not automatically call for bootstrapping. Genuinely new capabilities and behavior go through regular product definition.
- Bootstrapping is appropriate when existing behavior must be understood and specified before it can reliably be changed.
- Where a pending change depends on that baseline, the relationship is handled by the existing dependency and conflict rules (D4).

**Completion**

- Bootstrapping may be paused and resumed across sessions through the existing artifacts and the session log (D9).
- Completing the investigation and completing the specification are distinct. The investigation may end with questions still open; the specifications are ready for consolidation only when those are resolved and the final completeness and consistency review has succeeded. `None` is written under `Open Questions` only after that review, by `hive-bootstrap` when nothing remains open, otherwise by `hive-specify` continuing the change (D19).
- No unconfirmed draft specification is written directly into `specs/`.
- No bootstrap-specific status fields, draft directories, approval mechanisms or lifecycle infrastructure are introduced.

**Why:** writing living specifications directly would need new rules for where doubts live, where drafts wait and how a long bootstrap resumes; the change lifecycle already answers all three. ADEV's extraction mode writes down what the code does and marks doubts inside the specification text. OpenSpec has no bootstrap, so the behavior around a change is never written down and a delta has no baseline to modify.

### D27. Skill `hive-migrate`: specifications from another format or framework (2026-12-09)

Migration is its own skill, distinct from bootstrapping. Bootstrapping establishes intended business behavior from existing software and other evidence. Migration preserves already established business behavior while transforming its representation into Hive's specification format. Authoritative living specifications do not become proposed changes merely because a project adopts Hive.

| | `hive-migrate` |
| --- | --- |
| Starts | Bringing existing authoritative specifications and their pending changes from another format or framework into Hive |
| Reads | The source's specifications and pending changes with their artifacts; the specification format document; Hive specifications and changes that already exist |
| Produces | Living specifications in `specs/` with the same business meaning; pending changes in `changes/` with their artifacts and actual progress; an account of what was migrated, what remains unresolved and what was intentionally excluded |
| Finished when | Every source specification and pending change in scope is migrated and verified, or left unmigrated by the user's explicit decision or because of an unresolved ambiguity |

**Source format independence**

- Migration is not limited to sources with a requirement and scenario structure. OpenSpec specifications, Gherkin specifications, Markdown documents, business rules in prose, user stories with acceptance criteria and other established formats qualify.
- The deciding factor is whether the source represents authoritative, sufficiently established business behavior whose meaning can be preserved, not whether its structure resembles Hive's format.
- A source that merely provides evidence of potentially intended behavior, or whose authority cannot be established, belongs to `hive-bootstrap`.

**Semantic preservation.** Conversion restructures and may reformulate, but never reinterprets.

- The skill may: extract explicitly established requirements from prose; derive scenarios from existing behavioral rules; restructure requirements and capabilities; normalize terminology and formatting where the meaning stays unchanged; translate equivalent operations between specification formats.
- The skill never: introduces new business rules; invents missing behavior; resolves existing behavioral ambiguities on its own; silently removes requirements, scenarios or behavioral constraints; changes the scope or meaning of existing specifications.
- Deriving a scenario from an explicitly established rule is different from inventing one. From "only club owners may archive a club", scenarios for authorized owners and rejected non-owners may be derived. An error message, HTTP status code or further authorization condition that the source does not establish would be new behavior and is not permitted.
- A requirement without written scenarios does not by itself make faithful migration impossible.

**Ambiguous or incomplete source content**

- Where the source cannot be converted faithfully without a new behavioral decision, the skill identifies the problem and obtains clarification. It never silently chooses an interpretation to satisfy Hive's format.
- If the ambiguity cannot be resolved, the affected living specification stays unmigrated; unconfirmed behavior never enters `specs/`.
- If resolution requires a genuine change to established behavior, that decision belongs to the regular specification lifecycle.

**Pending changes**

- A pending change is migrated together with its artifacts where they exist: the product definition, delta specifications, technical design decisions, implementation tasks, recorded dependencies, existing implementation progress and relevant verification evidence.
- The actual progress of a change is preserved wherever it can be established reliably. A completed activity does not become unfinished merely because its artifacts were converted.
- Uncertain semantic mappings, missing information, unresolved questions or invalidated verification evidence reopen the responsible activity under the existing rules (D8, D16).
- Example: when a source delta replaces a whole requirement and it is unclear whether an omitted scenario was removed on purpose, the omission is never silently read as a removal. The uncertainty goes into the migrated change's `idea.md` and is resolved through `hive-specify`.
- Dependencies between migrated changes stay intact. Migrated changes reference the migrated living specifications and capability names.

**Existing Hive specifications.** Migration never overwrites or silently merges an existing Hive specification. A collision is reported. The user may leave the affected source unmigrated or resolve the collision through the existing development activities. Migration never bypasses the specification lifecycle to modify existing Hive behavior.

**Source preservation**

- Source artifacts stay unchanged by default and are removed only on the user's explicit decision. Migration and source cleanup are separate concerns within the activity.
- The continued existence of a source artifact is not evidence that it has not been migrated; keeping the original may be intentional.
- No permanent migration registry, draft directory or status mechanism is introduced.
- Archived changes of the source are not converted. Their history stays in the source or in Git.

**Scope**

- Complete project migration, migration of selected capabilities or areas, incremental migration, and migration of living specifications together with their pending changes are all supported.
- A large migration does not have to happen in one session.
- A migrated specification or group of related artifacts stays internally consistent. A pending change is never treated as ready while its required specification baseline has not been migrated.

**Verification**

- The skill verifies that the resulting artifacts conform to Hive's format and preserve the established meaning of the source, considering behavioral coverage, constraints, delta operations, references, dependencies and anything that could not be represented faithfully.
- The normal Git review is sufficient. There is no additional approval mechanism and no separate migration lifecycle.
- Already authoritative living specifications are created directly in `specs/` after successful migration and verification. This does not violate the specification lifecycle (D11), because migration neither introduces nor changes business behavior.

**Why:** sending an established specification base through `hive-bootstrap` would turn specifications a team already works by into proposals and would block its pending changes until those close. No inspected framework takes over specifications from a different framework; their migration skills only move their own older setups forward.

### D28. The project-facing skill roster (2026-12-09)

These twelve skills are the complete initial roster of project-facing Hive skills. Every in-scope capability of the description (section 18) has an assigned responsibility.

| Skill | Activity | Decision |
| --- | --- | --- |
| `hive-next` | Where things stand and what can be done next | D25 |
| `hive-explore` | Discovery of an idea | D18 |
| `hive-specify` | Product definition and behavioral specification | D19 |
| `hive-design` | Technical design | D20 |
| `hive-plan` | Implementation planning | D20 |
| `hive-implement` | Implementation, including testing, debugging and planned verification | D21 |
| `hive-review` | Independent review of a work product or a whole change | D22 |
| `hive-improve` | Knowledge consolidation | D23 |
| `hive-close` | Consolidating or discarding a change | D23 |
| `hive-fix` | Defect resolution | D24 |
| `hive-bootstrap` | Specifications for existing software | D26 |
| `hive-migrate` | Specifications from another format or framework | D27 |

A later addition to this roster must satisfy D17 and address a demonstrated need. Replicating a capability another framework exposes is not a reason.

**Deliberately not skills**

- Session persistence, knowledge discovery and debugging are shared documents, not commands (D9, D10, D24).
- Standalone research, brainstorming or grilling (D17, D18).
- Separate commands for testing, debugging or verifying (D21).
- A quick-change skill, a take-up command, a discard command (D24, D19, D23).
- A status dashboard or a conductor (D25).
- A standalone validation command. Validation happens inside `hive-specify`, `hive-review` and `hive-close`; D1 leaves room for a small script if practice shows the need.
- An evaluation runner (D12).
- Installation, setup and upstream review tooling, which the description defers or marks optional.

**Project-facing versus internal skills**

- The roster is the project-facing one. It is not necessarily every skill that may exist in the Hive repository.
- Hive may eventually have internal skills for its own development and maintenance, for example skill evaluation and regression testing, framework maintenance, upstream framework research and comparison, or framework-specific quality assurance. These are examples, not requirements for the initial scope.
- Internal skills serve only the development and maintenance of Hive itself. They are never distributed to, installed in or exposed as commands within projects that consume Hive. The same holds for internal development instructions, evaluation fixtures and other resources relevant only to maintaining the framework (D12).
- Consuming projects receive only the project-facing skills and the framework resources needed to execute them.
- `hive-improve` stays a project-facing skill for improving project-owned knowledge. It never becomes a mechanism for maintaining or modifying the installed Hive framework (D11, D23).
- How internal and distributable resources are separated, including directory organization and installation mechanics, is decided later.

## Open

Not decided here; to be settled when the skills concerned are written:

- D9: where the session log sits for an activity that has no idea or change folder (`hive-fix`, `hive-improve`, `hive-migrate`).
- D3: where `hive-implement` records departures and findings for a trivial change that has no `tasks.md`.
- Which personas take part in which skill. Decided with the personas.
- Templates, the shared documents each skill needs, and whether a skill needs scripts, helpers or examples (D5, D8).
