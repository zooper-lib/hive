# Design decisions

Agreed decisions for Hive's concrete design. The conceptual foundation is [Hive-Framework-Description.md](../../Hive-Framework-Description.md); supporting evidence is in [research-findings.md](research-findings.md). Only decisions confirmed by the project owner are listed as established.

## Established

### D1. Specification engine: Hive's own skills, no external engine (2026-12-08)

- Hive has no runtime dependency on OpenSpec or any other specification tool. Authoring, validating and consolidating specifications is done by Hive skills, executed by the coding agent.
- Reuse from OpenSpec and other MIT-licensed projects is by copying and adapting useful material, keeping the license notice.
- Hive defines its own directory structure. Folder layouts of other frameworks are not adopted.
- OpenSpec's workflow and its artifact set (proposal, design, tasks) are not inherited. Which artifacts a Hive change holds is decided separately.

**Why:** Hive's specifications are a product artifact written from business requirements well before technical work starts, not a by-product of an implementation proposal. Calling the `openspec` CLI would force the `openspec/` directory name and a CLI installation on every user. Copying the engine code would make Hive own about 7,300 lines of TypeScript and a CLI of its own.

**Consequences:**

- Validation and consolidation are model judgment, reviewed through the normal Git diff. The specification format must therefore make changes explicit enough to merge safely.
- A small deterministic validation script may be added later if practice shows the need.

### D2. Specification format (2026-12-08)

**Living specifications** keep the established structure: one Markdown file per subject with a purpose, requirements, and scenarios under each requirement. (Revised on 2026-12-16 by D91: a capability is one kind of subject among others, and a requirement can have a rationale.)

```markdown
# <Title>

## Purpose
<One or two sentences on what the specification is for.>

## Requirements

### Requirement: <name>
The system SHALL <normative statement>.

#### Scenario: <name>
- **GIVEN** <precondition, when needed>
- **WHEN** <trigger>
- **THEN** <outcome>
```

- Requirement statements use SHALL/MUST as defined in RFC 2119 and RFC 8174.
- Scenario steps use the Gherkin vocabulary (GIVEN, WHEN, THEN, AND) as Markdown bullets.
- Identity is by name: capability, requirement name, scenario name. There are no requirement IDs. Revised by D93 (2026-12-22, when it was built): every specification, requirement and scenario has a permanent ID in its heading. Names stay unique and are no longer the identity.
- Not adopted: Gherkin `.feature` files, mandatory sections beyond these.

**Delta specifications** state only what changes. The four operations apply to requirements, and inside a modified requirement they apply to scenarios.

```markdown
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

#### REMOVED Scenario: <existing name>
**Reason**: <why>

## REMOVED Requirements

### Requirement: <existing name>
**Reason**: <why>
```

- Anything a delta does not mention stays untouched. Whole-requirement replacement, as in OpenSpec, is not used.
- A delta for a new capability starts with `## Purpose` followed by `## ADDED Requirements`.
- Renames use `RENAMED` at the same two levels with the old and new name. The syntax is settled in D13.

**Why:** without a deterministic merge engine, whole-requirement replacement lets a second change silently erase scenarios added by a first, and hides whether a missing scenario is intended. Scenario-level operations make the merge mechanical and show a reviewer exactly what changes. The living structure is unchanged so existing OpenSpec living specs carry over.

### D3. Directory structure and artifact model (2026-12-08)

**Three root directories, one per stage of certainty.** The directory an item sits in is its state; there is no status tracking.

| Directory | Holds | Main audience | Lifetime |
| --- | --- | --- | --- |
| `ideas/` | Ideas being explored: the idea itself plus discovery material | Customer, product owner | Until taken up or dropped |
| `changes/` | Ideas that were taken up and are being specified, designed and built | Product owner, architect, developer | Temporary; deleted after consolidation |
| `specs/` | Behavior that is true now | Everyone, as reference | Permanent |

- Living specifications use one Markdown file per subject (`specs/clubs/lifecycle.md`); directories are optional and only organize. (Revised on 2026-12-16 by D91, which says what a subject is and how the collection grows. Revised by D93, 2026-12-22, when it was built: a file is found by the ID of its specification, so a moved one does not break a delta.) No folder-per-capability with a fixed `spec.md`, and no framework-named root.
- An idea becomes a change by moving its folder from `ideas/<name>/` to `changes/<name>/`. Nothing is copied.
- The main file is `idea.md` in both places. It is the what-and-why of the change; there is no separate brief or proposal. Product definition refines it in place and adds delta specs next to it.
- When one idea yields several changes, each change takes the part it realizes and the original shrinks to what is not yet planned. Content moves and is never copied.
- A change can start without an idea, for example a bug fix.
- A finished change is deleted after consolidation. Git is the history; there is no archive folder.
- `ideas/` holds discovery work products only: no priorities, statuses or scheduling.
- Session logs sit inside the idea or change they belong to. Guides, architecture records and documentation stay wherever the project keeps them.

**Files of a change**

| File | Owner | Purpose | When |
| --- | --- | --- | --- |
| `idea.md` | Product | What and why, scope, exclusions, open questions | Always |
| `specs/…` | Product | Delta specifications, mirroring the living paths | When behavior changes |
| `design.md` | Technical | How this change is built: the technical decisions with their rationale | When the change warrants it |
| `tasks.md` | Technical | Implementation checklist; each task states how it is verified. Also notes departures and findings for the closing review | When implementation spans more than a trivial step |

- Discovery material that came with the idea stays in the folder beside these files.
- There are no review, approval or findings files. Review findings are resolved in the delta or become open questions in `idea.md`; verification findings that need work become tasks.

```text
ideas/
  club-archiving/
    idea.md
specs/
  clubs/lifecycle.md
changes/
  add-club-archiving/
    idea.md
    specs/clubs/lifecycle.md
    design.md
    tasks.md
```

### D4. Relationships between changes (2026-12-08)

Dependency is the only relationship that is written down. The others are derived when an activity needs them.

| Relationship | How it is known | Representation |
| --- | --- | --- |
| Overlap | Two changes have a delta for the same capability file | None |
| Conflict | Reading the overlapping deltas shows incompatible behavior | None once resolved; an unresolved conflict is an open question in both `idea.md` files |
| Dependency | Declared. Revised by D93 (2026-12-22, when it was built): at the operation that builds on an operation of the other change; in `idea.md` only where no operation shows it | A `## Depends on` section in the dependent change's `idea.md`, naming the other change with one line of reason |
| Stale assumption | The living spec changed after the delta was last edited. Revised by D93 (2026-12-22, when it was built): the delta holds what it starts from as `Before`, and the script compares it | None; Git history of the two files answers it |

- Cycles are found by following the `## Depends on` sections.
- A dependent change may be specified and designed before its prerequisite is built, and its delta may build on behavior that exists only in the prerequisite's delta. Implementation and consolidation wait for the prerequisite.
- When a change is consolidated or dropped, the same activity updates the changes that depend on it.
- Before the prerequisite is consolidated, such a delta is validated against the projected state of D46.
- Known limit of the stale check: it needs committed work and covers only capabilities the change modifies, not ones it merely relies on.
- **Clarified (owner, 2026-12-11).** Recognizing a dependency and deciding to introduce one are two things. A dependency that is a necessary consequence of agreed behavior, scope or other established decisions is recorded by the agent on its own and explained with its consequences; asking for confirmation would be unnecessary. Building on proposed behavior of a pending change that is neither established nor entailed, with a material effect on behavior, scope or development constraints, is a decision under the questioning and delegation rules (D41). Touching the same requirement establishes no dependency, and declaring one does not get around conflicts, unresolved behavior or prerequisites. There is no general requirement that the user confirms dependencies. Found by evaluation: the rules said how a dependency is declared and what it brings about, but not on what grounds. `specify` declared one because "both change the requirement", and wrote the proposed behavior into its delta and its exclusions as if it stood.

**Why:** this is change and dependency management, not backlog management. Overlap, conflict and staleness can be read from the files and Git, so recording them would create a second source that goes out of date.

### D5. Skill architecture (2026-12-08)

- A skill is registered under the name of its activity, for example `specify`. The plugin is named `hive` and gives the namespace, so the qualified name is `hive:specify` in every supported coding agent. Runtime text names another skill as "Hive's `specify` skill". Session log files keep the `hive-` prefix. (Changed 2026-12-10 with D58; originally every skill name started with `hive-`. These records use the qualified names.)

- **A skill is a command that starts an activity.** It says what the activity does: what to read, who to talk to, what to produce, and when it is finished. It does not define how something is written.
- **Shared knowledge lives as documents in the Hive repository, each written once.** The specification format is one such document.
- **This is a general principle (2026-12-09).** Whenever several skills need the same procedural instructions, conventions or behavioral rules, these have a single authoritative definition in a shared document. Possible examples, not a list of documents to create: project knowledge discovery, handling open questions, artifact creation and refinement, session log handling, dependency handling, persona collaboration.
- A skill explicitly references the shared instructions it requires. Where they apply, reading and following them is mandatory, not optional.
- Shared documents are loaded selectively; a skill does not load every shared document because it exists.
- Avoid both duplicated instructions across skills and fragmentation into many small documents that add context-loading overhead.
- No skill invocation mechanism, inheritance, instruction-composition engine or other infrastructure is introduced for this.
- **Skills refer to these documents and never repeat their content.** For example, `hive:specify` says "write the delta specs following the specification format document"; the document says what a requirement, a scenario and a delta look like.
- **How the documents reach a project where Hive is used** is settled in D56 and D57 ([distribution.md](distribution.md)).

- **Skills live in `plugin/skills/`, one folder per skill, with the instructions in `SKILL.md`.** This is the shape the Agent Skills standard defines.
- **Each skill file starts with two fields:** its name, and a sentence saying when to use it.
- **The shared documents live in `plugin/docs/`;** design records stay in `docs/design/`, outside the installed plugin (D57).
- **Whether a skill needs scripts, helpers or examples is not decided here.** It is decided for each skill when that skill is written.

```text
plugin/
  skills/
    specify/
      SKILL.md
  docs/
    specification-format.md
docs/
  design/
```

- **A skill refers to another skill by its name,** for example "continue with Hive's `design` skill", never by file path. Coding agents install skills in different folders, so a path breaks between agents. A single file that several skills need is a shared document in `plugin/docs/`.

### D6. Persona definition (2026-12-08)

The purpose of personas is that several people with their own minds look at one problem from different angles and can argue with each other. BMAD's personas are the inspiration for this idea, not a model for the mechanics.

A persona definition has five parts:

| Part | What it holds |
| --- | --- |
| Name | Hive's own name for the person |
| Role | Their position in the "company" (customer, architect, …). Several personas may share one role |
| Perspective | What this person wants and worries about. This is what makes two personas disagree, including two with the same role |
| Communication style | How they speak |
| Principles | A few rules they hold to |

- There is no icon.
- Each persona is one document in `plugin/docs/personas/`, written once. A role is a label inside it for now; it becomes its own document only if several personas end up repeating the same text about it.
- A perspective is a starting angle, not a fixed answer (description 6.2). That rule applies to every persona and is written once, not in each definition.

### D7. How personas are used (2026-12-08)

| Situation | How it works |
| --- | --- |
| One persona leads an activity | The agent takes on that persona's perspective and principles for the conversation |
| Several personas discuss | One agent speaks for all of them in the same conversation, so they can react to each other. The user can decide which personas take part |
| Review by someone who was not part of the discussion | A separate agent receives the reviewing persona's definition and the work to review, and nothing from the conversation |

- A separate agent is given the persona's full text in its instructions, not a pointer to the file.
- Where a coding agent cannot start a second agent, the review runs in the same conversation and Hive says so plainly.

**Why:** these are the practices the inspected frameworks converged on. BMAD built discussions both ways and describes a separate agent per persona as slower, costlier and usually a weaker conversation. Superpowers, Metaswarm and ADEV use a fresh agent for reviews because a reviewer who followed the discussion tends to agree with it. Metaswarm measured that reviewers given only a pointer to their persona almost never opened it.

### D8. State of a change and how artifacts are developed (2026-12-08)

**State is derived, never stored.**

- Hive derives the progress of a change from its existing artifacts: their contents, their unresolved questions, the task checkboxes and the relevant dependencies. It recommends the appropriate next activity and maintains no redundant state.
- There is no explicit artifact status: no status field, no status in document frontmatter, no separate status registry. Such a field is a second representation that can contradict the actual contents.
- Markdown task checkboxes represent implementation and verification progress.

**Open questions.**

- Open questions are recorded inside the artifact they concern.
- An open question blocks the subsequent development activities that depend on that artifact.
- A question belongs to the scope and responsibility of the artifact it appears in. Product definition and behavioral specifications contain no unresolved implementation decisions. Technical design does not silently compensate for an unresolved behavioral requirement; that question goes back to the product artifact.
- An open question does not necessarily need a human. The coding agent first determines whether the answer already exists in authoritative project knowledge, or whether the decision has explicitly been delegated to it.
- When a question is resolved, its answer is incorporated into the appropriate section of the artifact and the question is removed from the open questions.
- A missing open-questions section is not evidence of completion. The creation and refinement process must ensure that the required content has been developed and that outstanding questions are explicitly represented.

**The `Open Questions` section.** Every artifact that can have open questions has this section. It is mandatory.

| The section… | Means |
| --- | --- |
| is absent | The artifact is incomplete |
| lists questions | The artifact is incomplete, and the list says what is missing |
| says `None` | The final completeness and consistency review was performed, and it concluded that no question within the activity's responsibility is known to be open |

- `None` is written only after the final completeness and consistency review. Finding no questions during initial creation does not make an artifact complete.
- **`None` is necessary for completeness and not sufficient (owner, 2026-12-12, D66).** It is a recorded conclusion. It does not prove that the review was right or comprehensive, that the specifications hold all agreed behavior, that the other completion criteria are met, or that a later activity can begin.
- Open questions can reappear. If a later activity discovers an unresolved question that belongs to an earlier artifact, the question is added to the responsible artifact, replacing `None`. Activities that depend on that artifact are blocked again until it is resolved.
- This derives progress without status fields, a status registry or a state machine.

**How a skill creates an artifact.**

1. Analyze the relevant existing specifications, project knowledge, documentation and other applicable artifacts.
2. Create an initial draft from the available information.
3. Identify missing information, unresolved decisions, contradictions and open questions.
4. Record these questions in the artifact itself.
5. Refine the artifact collaboratively and resolve the questions.
6. Keep updating the artifact as decisions are made or further questions are discovered.
7. Perform a final completeness and consistency review.

The artifact evolves throughout the discussion. It is not generated only at the end of the session.

**Recommended next activity, read from a change.** Illustration of the principle, using the files from D3:

| What Hive sees | What it means | What comes next |
| --- | --- | --- |
| Folder is in `ideas/` | Being explored | Keep exploring, or take it up |
| In `changes/`, behavior questions are open | Behavior not settled | Product definition |
| Delta specs developed, no behavior question open, and the deltas hold what was agreed | Behavior settled | Technical design, or a review first |
| `design.md` has open questions | Design not settled | Continue technical design |
| `design.md` settled, no `tasks.md` | Design settled | Plan the tasks |
| `tasks.md` has unchecked boxes | Being built | Continue implementation |
| All boxes checked, including verification tasks | Built and verified | Consolidate into the living specs and delete the change |

- Hive recommends and the human decides. A missing `design.md` can mean "not yet" or "not needed"; Hive offers both.
- There are no workflow definitions. Each skill states what it needs and what it produces.

The artifact names and directory structure of D3 are unchanged. The templates, their required sections and their content conventions are designed together with the corresponding skills. D36 narrows this: the sections and the conventions several skills depend on are defined in `plugin/docs/artifacts.md`. D43 states what the final review has to establish.

### D9. Temporary session log (2026-12-08)

The session log is persisted working context for an ongoing development activity. It is not project memory, permanent documentation, a decision registry or an additional source of workflow state. D8 remains authoritative.

**Five rules**

1. It holds only what the artifact does not: reasons and rejected alternatives, temporary working assumptions and their context, and where the conversation stopped. A decision or an open question never lives only in the log; it goes into the artifact.
2. It sits next to the artifact it serves, inside the idea or change folder.
3. It is written as the conversation goes, entry by entry (append-only), never only at the end.
4. A new session reads the artifact and the log, says where things stand, and continues.
5. It is deleted when its activity is successfully completed. Before deletion, information with lasting relevance is consolidated into its authoritative destination. Nothing is archived.

**Assumptions and open questions**

- (D64 adds the accepted hypothesis, which is recorded in the artifact and is no open question.) An unconfirmed assumption that materially affects the expected outcome of an artifact is immediately recorded as an open question in the responsible artifact. It must not stay only in the log until the final review.
- The log may record why the discussion temporarily continued under that assumption. It must not become a hidden source of unresolved decisions.

**Selective logging**

- The log is not a transcript and does not record every intermediate reasoning step.
- It keeps only what has meaningful value for resuming the activity: relevant decision rationale; meaningful rejected alternatives with the reasons; temporary working assumptions and their context; the current discussion focus and where to resume.
- It does not duplicate decisions, open questions or anything else already adequately represented in the artifact.
- The objective is effective context restoration with minimal overhead.

**Activity-specific lifecycle**

- The log belongs to one development activity. It is deleted when that activity completes, not kept until the whole change is finished.
- Not every reason or rejected alternative is transferred. Information that was only useful during the discussion is discarded.
- Behavioral specifications stay focused on business behavior. They do not accumulate discussion history or implementation rationale.
- The log must never become a permanent dependency for subsequent development activities.
- Its exact filename, structure and creation conditions are designed together with the corresponding skills and artifact templates.

### D10. Discovering project knowledge (2026-12-08)

Hive relies on the project's existing instructions and knowledge organization. It introduces no project knowledge index, manifest, configuration file or mandatory documentation structure of its own.

**Shared knowledge discovery**

- Knowledge discovery is a shared framework capability, not instructions duplicated and maintained separately in individual skills. Skills use it whenever project knowledge is relevant to their activity.
- It begins with the project's existing agent instructions, such as `AGENTS.md` or the applicable runtime equivalent, follows relevant references, considers existing living and delta specifications, and investigates additional documentation and source code where necessary.
- Only relevant context is loaded.
- The discovery instructions are a shared document under D5, not a skill of their own: discovery is a reusable procedure needed by several activities, not an activity anyone starts on its own. (Settled 2026-12-09.)

**Delegated investigation.** (Added by the owner on 2026-12-11, D65.)

- Where an investigation is large, complex or separable, the lead agent may hand focused parts of it to subagents that only read, in every activity that discovers knowledge. It is never mandatory: direct investigation stays valid where delegation is unavailable, unnecessary or less efficient. There are no fixed reader roles, no prescribed number of readers, no orchestration and no separate research artifact.
- An assignment states its scope, its boundaries, the context and instructions it needs, and neutrally phrased questions. An expected conclusion is left out, context that is genuinely needed is not.
- A report gives its sources and distinguishes observations, established requirements and constraints, contradictions, missing knowledge, and assumptions.
- The lead agent combines, evaluates and verifies. It inspects the sources of consequential decisions itself; a summary is no substitute for an authoritative source. Delegation grants neither decision authority nor permission to modify anything.
- Delegated implementation (D21) and independent review (D7, D22) keep their own rules.

**Source references**

- Artifacts reference relevant authoritative project sources where that provides meaningful value. A technical design may reference the relevant engineering guides and architecture documentation instead of repeating their contents.
- Not every individual decision needs a source reference, and there is no mandatory source tracking across artifacts.
- Behavioral specifications stay focused on business behavior and do not accumulate references to implementation-specific guides.
- References serve traceability, context discovery and knowledge reuse, not documentation overhead.
- A missing reference does not prove that a source was ignored, and an existing reference does not prove that its contents were correctly applied.

**Missing or contradictory project knowledge**

- The absence of a guide or documented convention is not inherently a blocker. Projects are not expected to have complete engineering documentation, particularly early on.
- Existing consistent implementation patterns may be useful evidence of project conventions. Existing code does not automatically override authoritative specifications, guides or established decisions.
- When relevant knowledge is missing, the coding agent determines whether the required information can be established from existing sources or whether a new decision is necessary.
- A material decision that remains unresolved becomes an open question in the responsible artifact, in accordance with D8.
- Missing, outdated, contradictory or repeatedly overlooked project knowledge becomes input for knowledge consolidation.
- The objective is not complete project documentation before development can begin, but effective use of existing knowledge and its incremental improvement through actual development experience.

**Project ownership**

- Hive does not prescribe where projects store their guides, conventions, documentation or other project-specific knowledge, and introduces no separate index that duplicates the project's existing instructions.
- If a relevant guide is repeatedly missed, the appropriate improvement may be to clarify or extend the project's existing agent instructions, to improve the shared knowledge discovery mechanism, or to resolve another identified root cause. Such improvements are proposed through knowledge consolidation.
- Hive provides the methodology for discovering, consuming, reviewing and consolidating project knowledge. The project remains responsible for its organization and storage.

### D11. Knowledge consolidation (2026-12-09)

How lessons from development become improvements. Hive adds no knowledge management, approval or backlog system for this.

**Input**

- What happened during the work: the user's corrections, review comments, failed checks, the departures and findings noted in the `Findings` sections of the change's artifacts (D45), and the knowledge problems from D10. Existing project memory systems may add input; they stay optional and independently managed.
- Looked at when a change closes, and startable at any time for a single finding.

**Cause before cure**

- A finding does not automatically produce another instruction. Every finding gets a root cause first, and the improvement follows the cause:

  | Cause | Improvement |
  | --- | --- |
  | The knowledge is missing | Extend the project's knowledge |
  | It exists but is ambiguous | Clarify the existing text |
  | It exists but was not found | Improve the pointer in the project's instructions, or Hive's discovery |
  | It was found but applied incorrectly or ignored | A different improvement than for "not found"; established case by case |
  | Two sources contradict each other | Resolve the contradiction; never add a third rule |
  | A machine could check it | Add an automated check |
  | It was a one-off | No change |

- If the cause cannot be established with sufficient confidence, investigate further. No speculative rules.
- A one-off does not necessarily need a permanent improvement, but a single finding may justify one when it exposes a significant weakness or risk.
- Automated checks are preferred where appropriate but do not necessarily replace written guidance: a guide explains the rationale and intended approach, the check enforces the constraint.

**Concrete proposals**

- Every proposal names its target artifact, the proposed change, the supporting evidence and the underlying reason. It is never a note or a to-do.
- The target is an existing artifact, or a new one where genuinely necessary. Hive respects the project's existing knowledge organization and does not assume every improvement belongs in a guide or needs a new document.

**Test-driven improvement**

- Where practical, particularly for significant or recurring failures: reproduce the undesirable behavior, identify the root cause, propose a targeted improvement, obtain approval, apply it, verify that it produces the intended behavior without regressions.
- This applies to Hive's skills and equally to project guides, conventions, shared instructions, templates, knowledge discovery and other relevant artifacts.
- Deterministic checks are preferred where available; agent evaluations are used where the expected behavior cannot be verified deterministically.
- The evaluation effort stays proportional to the significance of the improvement.

**Approval and application**

- Nothing is applied without the user's approval. There is no approval registry, improvement backlog or persistent proposal management.
- Approved improvements are ordinary repository changes, reviewed through the project's existing development practices.
- If no meaningful improvement is identified, the activity ends without producing artifacts.

**Project and Hive stay apart**

- Project-specific improvements belong in the project's authoritative artifacts. Framework-level improvements belong in Hive's own components and are never disguised as project-specific workarounds.
- Hive itself is maintained exclusively within its own repository. Inside the Hive repository, approved framework improvements may be applied immediately.
- In a consuming project, knowledge consolidation never modifies Hive: not its installed skills, personas, templates or shared instructions. When root cause analysis shows that a problem originates in Hive, the cause is identified and reported to the user. (Added 2026-12-09 with D23.)
- How findings travel from consuming projects back to Hive is settled in D61: they are reported to the user, who decides. No feedback system, issue tracker integration or separate findings store is introduced for this.

**Business behavior**

- Knowledge consolidation never modifies living specifications to legitimize an implementation deviation. If the implementation violates an existing specification, the implementation is corrected.
- A finding that exposes an incomplete or incorrect behavioral decision within the current change becomes an open question in the responsible artifact (D8); once resolved, the delta specification is updated through the normal process.
- A behavioral change outside the current change's scope is handled through a new change.
- Living specifications are only updated through the established specification lifecycle.

**No additional knowledge store**

- Hive keeps no permanent collection of lessons, findings, bug logs or improvement notes. A finding results in a targeted improvement to an authoritative artifact, or is discarded.
- The objective is to improve the actual sources of knowledge and behavior, not to accumulate observations.

### D12. Evaluation of Hive's own behavior (2026-12-09)

A practical, incrementally growing regression suite for Hive's actual behavior, not an evaluation platform.

**Format and organization**

- Hive uses the evaluation format of the official Agent Skills evaluation guidance (prompt, expected output, optional input files, assertions). No proprietary format.
- Evaluations live outside the distributable skill directories, in a top-level `evals/` directory that mirrors the skill structure for skill-specific evaluations. This is the one deliberate departure from the standard's default location.
- Evaluation definitions, input fixtures, grading instructions and other development-time resources never become part of what is installed into a project and are never loaded during normal development activities.

**Scope**

- Evaluations are not restricted to individual skills. Hive's behavior also depends on personas, templates, shared instructions, knowledge discovery, skill composition, artifact handovers and the specification lifecycle, and a failure may come from one of these or from their interaction.
- Cross-component and end-to-end scenarios are accommodated where necessary, with the same format and no dedicated infrastructure per component type.
- Where cases sit (decided 2026-12-10): a case whose primary objective is one skill sits in `evals/<skill-name>/`, also when another activity is needed to prepare its scenario. A case whose primary objective is the interaction, the handover or the consistency between several skills, such as a complete development lifecycle, sits in `evals/cross-skill/`. A case is never kept in both.
- `evals/fixtures/` holds project fixtures and other input that several cases share.
- Two optional fields are added to a case (2026-12-10): `uncommitted_files`, input that is left uncommitted in the test project and stands for the user's own work; and `user`, the brief of a simulated user for a case with several turns. The brief stays with whoever runs the case. The executing agent receives the user's messages one at a time and never the brief, future answers, the assertions or the expected result. No further conversation format and no infrastructure for it.

**Baselines and regression**

- New skill: compare with and without the skill. Improvement to an existing skill: compare against the previous version. Later regression runs: evaluate the current implementation against the established expected behavior; a baseline comparison is not required every time.
- Comparative runs use equivalent initial project state, input files, coding-agent runtime, model and relevant configuration wherever practical.
- Every execution starts in a fresh, isolated context. The executing agent is not influenced by expected answers, grading assertions, earlier results or the discussion that produced the improvement.
- Repeated executions are appropriate when results are inconsistent or an important guarantee is evaluated. They are not an unconditional requirement.

**Cases**

- A significant or recurring failure gets a reproducible case before its fix, wherever practical (D11). Cases may also be written proactively for particularly important behavior.
- No mandatory minimum number of cases before a skill or other component may exist.
- Existing cases are kept as regression evaluations while they still represent relevant expected behavior.

**Grading and execution**

- Deterministic grading wherever the expected behavior can be checked programmatically; model-based grading with concrete supporting evidence otherwise.
- A case verifies the actual expected behavior, not superficial output characteristics. Example: `None` under `Open Questions` does not prove the final review happened; the scenario must contain enough inconsistencies or unresolved requirements to show whether the review was really performed.
- Hive builds no evaluation runner, scoring platform, dashboard or CI of its own initially. Cases are executed through existing coding-agent capabilities and established evaluation tooling; where native subagents are unavailable, isolated sessions are used.
- Further automation is added only when the existing process is a demonstrated bottleneck.

**Project-level evaluations**

- Project guides, conventions, documentation and other project knowledge stay outside Hive's evaluation suite. Their improvements are verified through the project's own testing and evaluation mechanisms (D11).
- Hive may provide the methodology for proposing and verifying those improvements without owning the project's evaluation infrastructure.

### D13. Renames in delta specifications (2026-12-09)

Settles the rename syntax that D2 left open.

**Addressing rule.** Every delta operation that targets an existing requirement or scenario references its name as it stands in the living specification before the delta is consolidated. This holds for `RENAMED`, `MODIFIED` and `REMOVED`, at requirement and at scenario level alike. `ADDED` naturally uses the new name.

**Syntax.** A rename has the same shape as a removal: the heading names the existing item, one bold line gives the new name.

```markdown
## RENAMED Requirements

### Requirement: <existing name>
**To**: <new name>

## MODIFIED Requirements

### Requirement: <existing name>

#### RENAMED Scenario: <existing name>
**To**: <new name>
```

- Renaming and modifying the same requirement or scenario within one delta is supported. Both operations reference the original name.
- The author does not need to know or account for an order in which operations are carried out.
- During validation and consolidation, missing source names, conflicting operations, ambiguous references and duplicate resulting names are identified, never silently resolved.
- No additional identifiers, pairing conventions or operation-ordering instructions are introduced.
- Revised by D93 (2026-12-22, when it was built): an operation has an ID of its own and names what it changes by ID. A rename holds the present name as `Before` and the new one as `After`; `**To**:` is gone. In a draft, existing names are still written as they stand.

**Why:** this deliberately differs from OpenSpec's `FROM:` / `TO:` pairs. OpenSpec's pairs are loose lines that can pair up wrongly, its `MODIFIED` must use the new name of a renamed requirement, and it has no scenario-level rename. One addressing rule for every operation removes that ambiguity and covers both levels.

### D14. Purpose and title in delta specifications (2026-12-09)

**Principle.** Every intended modification to an existing living specification is expressed through a delta operation. Content that no operation targets stays unchanged.

**Purpose**

- `## Purpose` defines the initial Purpose of a new capability.
- `## MODIFIED Purpose` replaces the complete Purpose of an existing capability.
- Without a `## MODIFIED Purpose` operation, the existing Purpose stays unchanged.
- A plain `## Purpose` in a delta that targets an existing capability is invalid and is not silently ignored.
- Two concurrent changes may each explicitly modify the same Purpose. This is handled by the established conflict detection (D4); one modification never silently overwrites the other.

**Title**

- A delta that introduces a new capability states its title explicitly with `# <Capability>`, followed by `## Purpose`.
- The title is never inferred from the file name or the directory structure.
- The title of an existing capability stays unchanged during consolidation.
- Renaming a capability and relocating its file are left undefined until a concrete requirement arises. No operation is introduced speculatively.
- Revised by D93 (2026-12-22, when it was built): `## RENAMED Specification` changes a title. Relocating a file needs no operation, because the ID finds it. `## MODIFIED Purpose` holds `Before` and `After`, and a delta for an existing specification begins with its title and ID.

**Why:** editing the living specification directly, as OpenSpec instructs for the Purpose, changes it before the change is built and verified and leaves the edit behind when the change is dropped. A plain `## Purpose` meaning "the Purpose after this change" could revert another change's update by accident. An explicit operation keeps living specifications modified only through the specification lifecycle.

### D15. Removing a capability (2026-12-09)

Removing an entire capability is an explicit delta operation. Removing the last requirement never implicitly deletes a living specification.

```markdown
## REMOVED Capability
**Reason**: <why>

## REMOVED Requirements

### Requirement: <existing name>
**Reason**: <why>
```

A capability removal delta contains:

- exactly one `## REMOVED Capability` section with its reason;
- a `## REMOVED Requirements` section that accounts for every existing requirement, each with its removal reason.

Rules:

- Every requirement in the current living specification is explicitly accounted for.
- Missing, unknown or duplicate requirement references prevent consolidation.
- Unexpected or unaccounted-for content is never silently discarded.
- No other delta operations are permitted in a capability removal delta.
- Removing the last requirement without an explicit `REMOVED Capability` operation is invalid.
- The living specification file is deleted only after all applicable validation and conflict checks succeed.
- The operation is atomic: if validation fails, the living specification stays unchanged.
- Complete requirement coverage does not replace the established stale-change checks (D4). Another change may have modified existing requirements, scenarios or the Purpose without adding a requirement.
- Revised by D93 (2026-12-22, when it was built): the operation is `## REMOVED Specification`, and each removed requirement holds its whole content as `Before`, so such a change is noticed by the comparison.

**Why:** a rule that deletes an empty specification makes the deletion a side effect no operation expresses. A removal that lists nothing would delete requirements its author never saw. Listing every requirement makes the removal reviewable and lets the format itself catch unintended loss. The extra verbosity is acceptable because retiring a capability is infrequent and significant.

### D16. Open behavioral questions live in `idea.md` (2026-12-09)

A change's `idea.md` and its delta specifications are parts of one logical product definition, not independent activities with separate completion indicators. This is not an exception to D8: it clarifies that the responsible artifact for unresolved behavioral questions is `idea.md`, while the delta specifications are the proposed behavioral changes themselves.

- All unresolved behavioral questions belong in the change's `idea.md`, including those discovered while writing or reviewing delta specifications.
- Neither living nor delta specifications contain an `Open Questions` section.
- Delta specifications contain only the specification content and operations the specification format permits.
- A question that affects a particular capability, requirement or scenario identifies that content clearly enough.
- Questions that span several capabilities stay in the same `Open Questions` section in `idea.md`.
- Once a question is resolved, the resulting behavioral decision is incorporated into the affected delta specifications where applicable.
- The final completeness and consistency review considers `idea.md` together with all its delta specifications. `None` is written under `Open Questions` only after this combined review, when no behavioral question remains.
- If a later activity discovers another unresolved behavioral question, it is added to `idea.md`. This reopens the product definition and blocks dependent activities as D8 describes.
- No additional status fields, per-file completion indicators or consolidation rules for stripping open questions are needed.

## Shared documents

Which shared documents Hive has under D5. D17 to D28 are in [skills.md](skills.md), D29 to D34 and D51 in [personas.md](personas.md); the numbering continues here.

### D35. How shared documents are organized, and `plugin/docs/artifacts.md` (2026-12-09)

**Organizing principles.** Every shared document is evaluated against these:

- Group instructions by conceptual cohesion and common usage patterns.
- Keep rules together when they must frequently be understood and applied together.
- Separate instructions that have distinct responsibilities or significantly different usage patterns.
- Avoid both excessive fragmentation and monolithic instruction documents.
- Each rule has a single authoritative definition and is not duplicated across documents or skills.

No additional mechanism is introduced.

**`plugin/docs/artifacts.md`** holds the instructions that govern Hive's development artifacts, as one document:

- artifact structure, location, purpose and responsibilities (D3);
- open questions, blocking conditions, completion and reopening (D8, D16);
- relationships, dependencies, overlaps and conflicts between changes (D4);
- artifact development, continuous refinement and the final review (D8).

Rules:

- All twelve project-facing skills (D28) explicitly reference and read it. Each skill applies the rules relevant to its responsibilities.
- It stays focused on artifact management. It does not absorb instructions on personas, debugging, knowledge discovery, session persistence or the specification format.
- Its length is not a fixed constraint. Completeness, clarity and cohesion matter more than a number of lines.

**Why:** a skill that meets an unresolved behavioral question needs all four topics at the same moment, and nearly the same skills need them. Split into four documents, that is four pointers, and pointers are skipped: Metaswarm measured 1 of 73 reviewers opening the file they were pointed to, and an AI-DLC agent "never saw" a rule in a module it was sent to. One document for all shared knowledge fails the other way: AI-DLC's always-loaded protocol grew to 16,131 words and was cut back by moving rarely needed parts out.

### D36. Artifact sections and shared content conventions (2026-12-09)

The structure of an artifact is a contract between all skills that create, read or modify it. Its required sections and their meanings are defined once, in `plugin/docs/artifacts.md`. This narrows what D8 left to the writing of the skills.

**Sections**

| Artifact | Sections |
| --- | --- |
| `idea.md` | `What and why`, `Scope`, `Exclusions`, `Depends on` (when applicable), `Open Questions` |
| `design.md` | `Decisions`, `Open Questions` |
| `tasks.md` | `Tasks`, `Findings`, `Open Questions` |

D45 adds an optional `Findings` section to `idea.md` and `design.md`.

- An idea in `ideas/` initially requires only `What and why` and `Open Questions`. The remaining applicable sections are established during product definition.
- The mandatory headings have consistent, explicitly defined names, so that every skill can reliably identify them.

**Shared content conventions.** Any convention that several skills depend on is also defined in `plugin/docs/artifacts.md`:

- how dependencies are represented and interpreted;
- how open questions are recorded, resolved and reopened;
- how task completion and verification evidence are represented;
- how implementation departures and findings are recorded;
- which sections are mandatory, optional or conditional.

The individual skills stay responsible for how they develop high-quality content within those sections. Example: `hive:design` determines how to investigate and establish technical decisions; `artifacts.md` defines how those decisions and their rationale are represented.

**Extensibility**

- The defined sections are the minimum required structure, not an exhaustive schema. Additional sections are permitted whenever they provide meaningful value to the artifact.
- An additional section never replaces a mandatory section, duplicates authoritative information, or introduces an alternative convention that other skills cannot reliably interpret.
- There are no separate template files, schema definitions or template-processing infrastructure.
- The `Open Questions` and completion rules (D8, D16) are unchanged.

**Why:** four skills write `idea.md` and all twelve read it, so no single skill can own its structure. If each skill described the files it writes, `idea.md` would have four descriptions that drift apart; BMAD's rules page for one shared structure says "When a rule changes here, change it in every skill that states it."

### D37. One session log per activity, and `plugin/docs/session-log.md` (2026-12-09)

Settles the filename, structure and creation conditions that D9 left open. `plugin/docs/session-log.md` is the authoritative shared document for these conventions and for the rules of D9.

A session log belongs to an individual development activity, not to the idea or change as a whole. Several activities within the same change may be unfinished at the same time, and their temporary working context stays independent.

| | Convention |
| --- | --- |
| File name | `hive-<skill-name>.log.md`, for example `hive-design.log.md` |
| Location | Alongside the artifacts of the corresponding idea or change |
| Creation | Only when there is meaningful temporary information to preserve; never as an empty file |
| Structure | Dated, chronological, append-only entries |
| Continuation | The final entry of an interrupted session identifies where to resume |
| Cleanup | Deleted when its activity completes, after all relevant lasting information has been incorporated into the responsible artifacts |

- Each producing skill manages only its own session log. Completing one activity never deletes or otherwise modifies the log of another activity. D50 adds one exception, the handover from unfinished exploration.
- Independent reviewers never receive session logs (D22).

**State derivation**

- The existence of a session log indicates that an activity has been started and may require continuation.
- The absence of a session log does not establish that an activity is complete, since logs are created only when needed.
- `hive:next` continues to derive completion and blocking conditions from the authoritative artifacts (D8). Session logs never become an additional status mechanism.

**Information ownership.** Unchanged from D9: decisions, behavioral requirements, technical decisions and unresolved questions are incorporated into their responsible artifacts as they emerge. The log is never the only source of information required to understand or validate the resulting work product.

**Why:** with one log per folder, a product owner who answers a question raised by an unfinished technical design would append to the design's log and delete it on completing product definition, and the design would resume without its rejected alternatives and resume point. Tagging entries per activity and removing only one activity's entries would contradict append-only (D9). BMAD removed its shared log script; each of its skills now keeps its own file, named for what it holds.

### D38. Session logs of activities without an idea or change folder (2026-12-09)

Settles the point that [skills.md](skills.md) left open for `hive:fix`, `hive:improve` and `hive:migrate`. The convention is defined in `plugin/docs/session-log.md`.

An activity without an associated idea or change folder stores its session log directly in `changes/`, named `<name>.hive-<skill-name>.log.md`:

- `changes/archive-hang.hive-fix.log.md`
- `changes/event-naming.hive-improve.log.md`
- `changes/openspec.hive-migrate.log.md`

When an activity is associated with an existing change, its log belongs inside that change folder (D37).

**Independent activities**

- The name identifies the particular activity clearly enough to distinguish several unfinished activities of the same skill.
- When resuming, the skill identifies and reuses the corresponding existing log. It never creates another one and never overwrites an unrelated log.
- `hive:next` distinguishes standalone activity logs from regular change folders. Such a log indicates an activity with retained temporary context, not a regular change that requires product definition, technical design or consolidation.
- All session log conventions of D9 and D37 apply, including creation only when needed, chronological append-only entries and deletion upon completion.

**Transition from `hive:fix` to a regular change (D24)**

- All relevant investigation results are preserved in the appropriate artifacts of the new change: reproduction steps, observed behavior, evidence, established findings and unresolved questions. The investigation is never repeated merely because the development activity changes.
- The `hive:fix` log is deleted only after the relevant information has been transferred and the handover is complete.
- Temporary context that is no longer relevant is not transferred.

No separate sessions directory, artificial change folder, session registry or additional status field is introduced.

**Why:** `hive:fix` creates no change folder (D24), so an interrupted bug hunt would have nowhere to keep which causes were already ruled out, and the next session would start over. `changes/` is already the place for temporary work in progress that disappears when done (D3). A folder holding only a log would contradict D24 and look to `hive:next` like a change without an `idea.md`.

### D39. Shared persona instructions: `plugin/docs/personas.md` (2026-12-09)

Settles the point that [personas.md](personas.md) left open. The shared rules on persona participation, collaboration, presentation and independent assessment have a single authoritative definition.

**`plugin/docs/personas.md`** defines how personas are used throughout Hive:

- perspectives as starting angles, not predetermined positions (D6);
- the collaboration modes of D7;
- lead responsibilities and facilitation (D32);
- context-dependent participant selection (D33);
- meaningful contributions without mandatory discussion rounds (D33);
- consistent attribution and presentation (D31);
- user control over persona participation and decisions;
- the fundamental independence requirements for independent reviews (D7).

These rules apply equally to default participants and to personas brought into an activity dynamically or at the user's request.

**Individual persona definitions, `plugin/docs/personas/`.** Each persona document holds only the individual definition of D6. Shared behavioral and collaboration rules are not duplicated in it.

**Skill-specific assignments.** Each skill defines its own lead persona where applicable, its default participants, and their activity-specific contributions and responsibilities. These assignments are not duplicated in `plugin/docs/personas.md` or in the persona definitions. The tables in D32 to D34 are internal design records, not additional runtime sources of authority.

**Independent reviews.** The procedure for executing independent reviews, selecting reviewers and consolidating their findings belongs to `hive:review` (D34). `plugin/docs/personas.md` defines only the general independence and collaboration principles of D7.

**Context loading**

- A skill that uses personas explicitly references and reads `plugin/docs/personas.md`, together with the complete definitions of the personas actually involved.
- Not all five persona definitions are loaded when only one or two take part.
- A skill that uses no personas does not load the shared persona instructions.

No persona registry, configuration mechanism or collaboration infrastructure is introduced.

**Why:** if each skill stated how its participants behave, the same persona would act differently from one activity to the next. BMAD has this: its idea-hardening skill says "do not let one voice dominate", while its discussion skill, using the same personas, says "someone dominates, someone goes quiet".

### D40. `plugin/docs/debugging.md` and `plugin/docs/verification.md` (2026-12-09)

Debugging and verification are two shared documents. They have distinct responsibilities and usage patterns (D35). This settles what D21 left open.

**Responsibility boundaries**

| Where | Defines |
| --- | --- |
| `plugin/docs/debugging.md` | How failures are investigated |
| `plugin/docs/verification.md` | How claims are substantiated |
| `plugin/docs/artifacts.md` | How verification evidence and completion are recorded in Hive artifacts (D36, D44) |
| Project knowledge | Project-specific testing practices (D10) |
| The individual skill | When and how these procedures apply within its activity |

Shared rules are not duplicated across these documents or the skills.

**Debugging**

- `debugging.md` is the shared procedure for investigating unexpected behavior and failures: systematic reproduction, evidence collection, hypothesis formation, root cause investigation, and distinguishing the underlying cause from its symptoms.
- It is loaded when debugging is required, not unconditionally during every implementation activity.

**Verification**

- `verification.md` defines what constitutes sufficient evidence for a claim.
- It is not restricted to implementation, defect resolution and implementation planning. Independent review, change closure, bootstrapping, migration and knowledge consolidation may also require verification and apply it where relevant.
- Fundamental rules:
  - Claims are supported by actual evidence.
  - Verification demonstrates the specific property or behavior being claimed.
  - Running an unrelated or insufficient check does not establish successful verification.
  - Failed, incomplete, skipped or unavailable checks are never presented as successful.
  - Remaining uncertainty and verification limitations are communicated explicitly.

**Existing verification evidence**

- Evidence does not have to be obtained again in every session. Previously recorded evidence stays valid when the relevant implementation, specifications, dependencies, environment and verification conditions have not materially changed.
- Starting a fresh session alone does not invalidate existing evidence.
- When relevant changes invalidate previous evidence, or its validity cannot be established, the affected verification is repeated.
- The agent distinguishes evidence obtained during the current activity from previously recorded evidence.

**Regression testing**

- Where practical, a regression test demonstrates the defect before the correction and its resolution afterwards (D24).
- A failing-before and passing-after test is not a universal requirement for every verification activity. The verification method is appropriate to the behavior, property, defect or change being verified.

**Project-specific testing**

- There is no Hive-wide testing document at this stage. Test frameworks, test organization, mocking conventions, integration testing strategies and other project-specific engineering practices belong to the project's authoritative knowledge and are discovered through D10.
- Whether and under which circumstances implementation follows a test-first approach is decided by the implementation skill and the applicable project conventions.

**Why:** the rule that a claim needs evidence is the same in several activities, but debugging is needed always by `hive:fix`, only on an unexpected failure by `hive:implement`, and never by `hive:plan`. One combined document would make `hive:implement` load the debugging procedure on every run. With no verification document, each skill would carry its own version of the evidence rule; ADEV's implementation and test-writing skills each carry their own test-first text with no shared file. Superpowers keeps the two apart, and both its debugging and its plan-execution skill point to one separate verification unit.

### D41. `plugin/docs/questioning.md` (2026-12-09)

The way Hive investigates uncertainties, challenges assumptions and works through decisions with the user is consistent across all relevant skills. It is a shared document, separate from artifact management:

- `plugin/docs/artifacts.md` defines where questions belong, how they are recorded and how their resolution affects the artifacts.
- `plugin/docs/questioning.md` defines how questions are investigated, presented, discussed and resolved.

The procedure makes Hive critical, collaborative and efficient without turning every development activity into an unnecessarily exhaustive interview.

**Investigation before questioning**

- Before asking the user, the relevant authoritative project knowledge is investigated.
- A question already answered by existing specifications, guides, documentation or previously established decisions is not asked.
- When authoritative sources contradict each other, the contradiction is presented. One interpretation is never silently selected.
- Questions focus on uncertainties that genuinely require clarification or a decision.

**The loop and active consequence analysis.** (Added by the owner on 2026-12-11, D65.)

- Questioning is a loop and not a list that is prepared and worked through: establish what is known; settle what follows from authoritative knowledge, necessary consequences or a delegation; discuss the next decision; establish what the answer settles and record it; examine what follows from it; determine anew what matters. It is a way of reasoning, not a workflow whose steps are shown.
- After each consequential answer the agent looks deliberately for what the answer settles, makes pointless, raises, contradicts or invalidates, before it chooses the next topic. It does not wait for a consequence to become obvious. The look stays with what the answer touches.
- `Open Questions` is the current record of undecided matters. That it is empty establishes nothing: the final review (D43) examines the work itself, and a decision it finds missing leads back into the discussion.
- **The underlying decision first.** Where an unsettled goal, preference, constraint or behavior determines which solutions make sense, it is settled before solutions are put to the user. This does not forbid concrete alternatives as a way to explain the decision.
- **Working with answers.** An answer is understood in the light of what is established, made precise where readings differ in their result, built on, and challenged where there is a reason. The agent reconsiders its own recommendation, and attacks or defends a proposal on request. No praise, empty acknowledgment or artificial disagreement.
- `artifacts.md` names a necessary consequence of established behavior among the ways a question is resolved. `questioning.md` already had it; the two lists differed.

**Adaptive discussion.** (Revised by the owner on 2026-12-11.) The discussion follows the answers. One meaningful question at a time is the default in every activity and for every persona:

- The agent evaluates each answer, considers what follows from it, updates the artifacts, and then determines what still needs clarification. What matters most, or what other questions depend on, comes first.
- A question that an outstanding answer could materially change is not asked yet.
- `Open Questions` is a record, not a questionnaire. Whether a question is still necessary, and whether project knowledge, an earlier answer or a delegation settles it, is checked before it is asked.
- Small, straightforward questions may be grouped when answering them together is easier and natural, also when they are related. Independence is neither required nor sufficient: a substantial decision is not grouped with others, or placed among small questions, merely because it is independent of them. What decides is the complexity of each question, the significance of the decisions, the effort for the user, and whether one answer could materially change another question.
- There is no maximum number of questions per message, and the aim is not to minimize the number of turns.
- The user's preferred pace and depth of discussion are respected.

**Form of a question.** (Added by the owner on 2026-12-11.) Needs, preferences and matters with possibly unknown alternatives are asked openly. Defined alternatives are presented where they genuinely help the decision. A native question tool is acceptable where its form suits the question; its availability does not determine how many questions are asked or in what form.

**Recommendations** (defined in `plugin/docs/communication.md` since D65, like the wording of a question)

- A recommendation accompanies a question whenever the agent has sufficient knowledge and evidence to give a meaningful one. For significant decisions it explains its reasoning, the relevant alternatives and the trade-offs.
- A recommendation is not mandatory for every question. Some questions concern unknown business facts, stakeholder preferences or information the agent cannot reliably infer; inventing a recommendation there would introduce bias or speculation.
- The agent distinguishes established facts, assumptions, recommendations and decisions that belong to the user.

**Proportional depth**

- Critical questioning is proportional to the complexity, consequences, risks and reversibility of the decisions involved.
- The agent actively investigates missing requirements, contradictions, edge cases, invalid assumptions and meaningful failure conditions. It does not generate speculative questions merely to make the discussion appear comprehensive.
- Avoided: hypothetical edge cases with no meaningful relevance to the current scope; reopening established decisions without new evidence; asking the user to decide ordinary details that are already delegated or governed by project conventions; expanding the scope of an activity through unnecessary questioning; continuing a discussion indefinitely in pursuit of theoretical completeness.
- The activity concludes when its established completion criteria are satisfied, not when every imaginable uncertainty has been eliminated.

**Explicit delegation and user authority**

- Silence, omitted answers and ambiguous responses are never interpreted as agreement. Unresolved questions stay open according to the artifact rules (D8).
- The user can explicitly delegate decisions to the agent, including a group or category of decisions, for example ordinary technical decisions or the adoption of the agent's recommendations within an agreed scope. Such delegation is valid authorization, not implicit agreement.
- The agent respects the boundaries of the delegation and documents the resulting decisions in the responsible artifacts.
- **Clarified (owner, 2026-12-10).** A rule about behavior is established by an explicit decision of the user, by authoritative project knowledge, as a logical consequence of established behavior, or by a decision within a valid delegation. A plausible assumption, or the absence of objections, establishes nothing. What is not established is asked, stays an open question, or is left out when it is unnecessary; an agreed requirement or an unresolved question that matters is never left out silently. This adds no approval gate. Found by evaluation: a product definition stated that there is no limit on attempts, and asked for objections afterwards.
- **Also after an activity has finished (owner, 2026-12-12, D66).** The rules on answers, delegation and authority hold for as long as Hive works with the user. The end of an activity ends its procedures and gives no new authority.
- **The scope of an agreement (owner, 2026-12-11).** No new authority, only how to tell what a short answer agreed to. It is read in the context of the discussion. A clear "ok" establishes a decision, and agreement with a coherent proposal all of its clearly presented parts. Where independent decisions stood side by side and the answer does not show which it means, it establishes only what it clearly answers, and only the rest is clarified, where it matters. Acknowledging information decides nothing. No formal wording, no additional confirmation, none at all for what a delegation covers. An independent offer is not attached to a question in the first place (defined in `plugin/docs/communication.md` since D66, because every skill reads that document). Found by evaluation: a message asked whether to start a fix and offered beside it to commit the definition; the "ok" was taken for both. The message had grouped badly, and the answer was read too widely.

**Continuous artifact refinement**

- Questions and their answers are reflected in the responsible artifacts throughout the discussion. Resolved decisions are incorporated immediately and do not accumulate in conversational context until the end of the activity.
- A question is removed from `Open Questions` only once it has actually been resolved through authoritative evidence, an explicit user decision or valid delegation.
- The final review and completion rules (D8, D16) are unchanged.

**Research and other techniques**

- Research is not exclusive to `hive:explore`. Technical design, product definition, debugging and other activities may also require it.
- No shared research document is introduced now. If several skills require the same research procedure, the principles of D35 apply.

**Why:** a skill that prints nine questions at once gets three answers, and treating the silence on the other six as agreement puts unconfirmed assumptions into the specification. If each skill described its own way of asking, at least five descriptions would exist and the user would meet a different style in each activity. Pocock has one questioning skill of 30 lines called from five other skills. Its rule of asking every currently answerable question in one round is not taken over.

**Why revised:** the first version made one question at a time the default only for complex decisions, and `questioning.md` did not state a default at all. In practical use (Movie Night, 2026-12-10), `hive:specify` opened with a batch of multiple-choice questions on scope, device and the source of the existing list, partly the entries of `Open Questions`, and `hive:explore` recommended an approach while still asking for the number that decided it. `hive:specify` and `hive:bootstrap` encouraged grouping in their own words. They now name the default only; the method is defined in `questioning.md` alone.

### D42. The initial set of shared documents (2026-12-09)

The shared-document structure: eight documents from the start, and `communication.md`, added on 2026-12-11 (D65). Their responsibilities are cohesive and distinct; no further shared document is justified at this stage.

| Document | Holds | Decided in | Read by |
| --- | --- | --- | --- |
| `plugin/docs/specification-format.md` | Living and delta format, validation, consolidation | D2, D13 to D16, D46 | Skills that write, check or consolidate specifications |
| `plugin/docs/communication.md` | How Hive talks with the user: context, decisions, recommendations, presentation, openings, completion, what comes next (added 2026-12-11) | D65 | All twelve, from the start |
| `plugin/docs/artifacts.md` | Structure, sections, open questions, relationships, artifact development, where established knowledge is recorded | D35, D36, D43 to D45, D49, D52 to D55, D64 | All twelve |
| `plugin/docs/session-log.md` | The temporary log of an activity | D9, D37, D38, D50 | Skills that keep a log; `hive:next` to find unfinished activities |
| `plugin/docs/knowledge-discovery.md` | Finding and using project knowledge; delegated investigation (D65, added 2026-12-11); lasting knowledge and how it reaches the project (D64, added 2026-12-11) | D10, D64 | Skills that rely on project knowledge; `hive:close` at every closing |
| `plugin/docs/personas.md` | How personas are used, and what happens when their judgments differ (D65, added 2026-12-11) | D39, D65 | Skills that use personas |
| `plugin/docs/questioning.md` | How decisions are worked through: the loop, what an answer changes, which question comes next (D65); what is established, still to be decided, or an accepted hypothesis (D64, added 2026-12-11) | D41, D64 | Skills that work questions through with the user, or that meet an established constraint or a hypothesis |
| `plugin/docs/debugging.md` | How failures are investigated | D40 | `hive:fix`; `hive:implement` when something fails |
| `plugin/docs/verification.md` | How claims are substantiated | D40 | Any skill that makes a claim that needs evidence |

Which of these a given skill reads is stated in that skill when it is written.

**Deliberately not shared documents**

- Testing practices: project knowledge (D40).
- Research and brainstorming: no shared document now (D41).
- Templates: the sections are in `artifacts.md` (D36).
- The table of what comes next: `hive:next` (D25). The blocking rules it rests on are in `artifacts.md`.
- Running reviewers and consolidating their findings: `hive:review` (D39).
- Root causes of knowledge findings: `hive:improve` (D11).
- Handing implementation tasks to subagents: `hive:implement` (D21).

**Future shared instructions.** When further reusable instructions are discovered during skill development:

1. Determine whether the instructions are genuinely shared or specific to one activity.
2. Determine whether they belong within the responsibility of an existing shared document.
3. Introduce a new shared document only when its distinct responsibility and usage pattern justify the separation under D35.

Discovering a shared rule does not automatically justify another document.

**Document references**

- Each skill explicitly references the shared documents it requires (D5).
- Chains of references are avoided: a skill does not load one document that instructs it to load another, which points to further mandatory instructions.
- Cross-references between documents are acceptable where they establish responsibility boundaries or connect related concepts. They never become a mechanism for implicitly discovering essential instructions.
- Each shared document keeps the single authoritative definition of its rules.

**Completeness.** This is the initial structure, not an immutable list. Writing and evaluating the skills may reveal missing instructions, unclear responsibility boundaries or opportunities to reorganize. Such improvements are justified by actual needs and follow the established principles; they are not introduced speculatively.

**Distribution boundary**

- The nine shared documents, together with the applicable persona definitions, are project-facing runtime resources.
- Internal design decisions, research findings, framework development instructions, evaluation resources and other Hive-maintenance material stay separate and are never distributed to consuming projects (D12, D28). `plugin/` is that boundary (D57).

### D43. Confirmed artifact conventions and the final review (2026-12-09)

Confirms and clarifies conventions that `plugin/docs/artifacts.md`, `plugin/docs/questioning.md` and `plugin/docs/session-log.md` introduced when they were written.

**Task verification evidence**

- A task in `tasks.md` has a `Verify:` line; a ticked task has an `Evidence:` line.
- Evidence is not limited to executed commands. Manual verification, inspection, behavioral reproduction and other appropriate methods are supported.
- The evidence identifies what was verified, how it was verified, the observed result and when the verification occurred.

**Technical decisions and rejected alternatives**

- `design.md` has one `###` heading per technical decision.
- A rejected alternative stays in `design.md` only when it contributes lasting value to understanding the decision and its rationale.
- Temporary rejected approaches and discussion history belong in the session log (D9). The technical design is not a record of the entire decision-making process.

**Other confirmed conventions**

- A `Depends on` entry has the form `- <change-name>: <reason>` (D4).
- `Exclusions` states explicitly when there are none.
- Questions are presented in plain, independently understandable language, with examples where helpful (D41).
- The session log layout: a heading per date with appended bullets, and a `Resume at:` line (D37).

**Final review (D8)**

- Required sections being present, every decision documented, no unrecorded assumption and no contradiction are necessary but not sufficient. An artifact can satisfy all four and still be substantively incomplete.
- The final review additionally establishes that the artifact fulfills its intended responsibility and adequately covers the agreed scope. For example:
  - product definition covers the relevant business behavior, requirements, scenarios, constraints and edge cases;
  - technical design addresses the significant technical decisions required to realize the agreed behavior;
  - implementation planning covers the necessary implementation and verification work.
- `plugin/docs/artifacts.md` defines this general completeness requirement. The individual skills define the activity-specific review criteria.
- The review is proportional to the scope and risks of the activity and does not demand theoretical completeness.
- An artifact is never considered complete merely because its mandatory sections are present and internally consistent.

### D44. Verification evidence without `tasks.md` (2026-12-09)

No additional persistent artifact is introduced solely for storing verification evidence.

| Activity | Where the evidence goes |
| --- | --- |
| Standalone bug fix (`hive:fix`) | The completion report, supported by appropriate regression tests or other evidence where applicable |
| Bootstrap change (`hive:bootstrap`), and any other change without a `tasks.md` | The existing `idea.md`, under `## Verification` |
| Migration (`hive:migrate`) | The migration results describe the verification performed. Evidence belonging to migrated pending changes is preserved in their appropriate artifacts |

- If an activity is interrupted, relevant temporary verification context may be preserved in its session log.
- There is no permanent verification history and no evidence registry.

**The `Verification` section of `idea.md`.** It is the standard location for persistent verification evidence of any change that has no `tasks.md`, not only of bootstrap changes.

- A change with a `tasks.md` records implementation verification evidence in its tasks.
- A change without a `tasks.md` records the required verification evidence under `## Verification` in `idea.md`.
- The section is conditional. It is not created when there is no relevant verification evidence to record.
- A `tasks.md` is never created solely to store verification evidence or findings.
- If a change later grows in complexity and requires a `tasks.md`, the relevant implementation evidence and findings are transferred where appropriate, without duplicating information or losing valid evidence.

### D45. Findings in `idea.md` and `design.md` (2026-12-09)

Extends D36.

- `idea.md` and `design.md` may hold an optional `## Findings` section for findings relevant to knowledge consolidation.
- A finding is recorded in the artifact associated with the activity in which it was discovered. A `tasks.md` is never created prematurely merely to preserve a knowledge finding.
- `hive:improve` and `hive:close` consider the relevant findings throughout the change's artifacts, not exclusively in `tasks.md` (D11, D23).
- The same holds for any activity that has no artifact of its own in the change: a technical design or a planning that concludes the change needs no `design.md` or `tasks.md` records its findings in `idea.md`. (Added 2026-12-09 with D48.)
- Findings are not duplicated between artifacts.
- A finding stays for as long as something still needs what it says. It is removed when its information has been written into the authoritative artifact for it or is fully dealt with and no longer needed, not merely because `hive:improve` has investigated it. Implementation departures, and what is needed to identify outstanding work, to recognize invalid evidence or to resolve a contradiction, are preserved. No findings registry and no finding status is introduced. (Added 2026-12-09 with the third batch of skills.)
- Unresolved behavioral, technical or planning decisions remain open questions in their respective artifacts (D8). They are not knowledge consolidation findings.
- When `hive:implement` works on a change without a `tasks.md`, the relevant implementation departures and knowledge findings are recorded in the `Findings` section of `idea.md`. This settles the point that [skills.md](skills.md) left open for trivial changes.

### D46. Validating a delta against its prerequisites (2026-12-09)

Closes a gap in the specification format between D4 and D13.

- A dependent change can reference a requirement or scenario that an explicitly declared prerequisite change introduces or renames, even while that prerequisite is not yet consolidated.
- Validation during product definition therefore considers the projected specification state that results from the applicable prerequisite deltas.
- Only explicitly established dependencies contribute to the projected state. Unrelated pending changes are never treated as established behavior. Revised by D93 (2026-12-22, when it was built): a dependency declared at an operation counts as established. A delta that refers to what only another pending change introduces, without depending on it, does not fit.
- The existing dependency ordering, conflict detection and cycle detection rules apply (D4).
- The projected state is a validation context. It is not an additional persistent specification and never modifies the living specifications.
- During actual consolidation the prerequisites must already have been consolidated, and validation is performed again against the current living specifications (D23).
- `plugin/docs/specification-format.md` and the dependency instructions in `plugin/docs/artifacts.md` reflect this distinction consistently.

### D47. Origin of adapted material (2026-12-09)

Settles the mechanism that description 16.4 left open.

- The origin of adapted material is recorded in Hive's internal development documentation: the upstream source, the revision where available, the license, and the concepts or procedures adopted or adapted.
- This applies even when Hive expresses the adopted concepts in its own words.
- There is no dedicated tracking mechanism. The record is kept in [research-findings.md](research-findings.md).
- Runtime instructions stay independent of upstream frameworks, except where licensing or attribution requirements demand otherwise (D1).

### D49. A changed artifact and the work built on it (2026-12-09)

Closes a gap D8 left. Reopening covers a question that belongs to an earlier artifact. It does not cover a decision that changes an artifact which later work already rests on: behavior that changes after the design was settled, a technical decision that changes after tasks were ticked. The rule is defined in `plugin/docs/artifacts.md`, because the situation can occur in several activities, not only in product definition.

- The activity that makes the change identifies what it affects: later artifacts, implemented work, tasks, verification evidence, and the changes that depend on this one.
- Where a new decision is required, an open question is recorded in the responsible artifact. The same holds where that artifact no longer covers what it has to cover, for example a plan without a task for new behavior: the question says what is missing.
- Where completed tasks or verification evidence are invalidated, the existing invalidation rule applies: the task is unticked. Its `Evidence:` line is replaced by a `Reopened:` line that says when and by what it was invalidated, so that a later session can tell why a task whose code exists is unticked.
- Evidence under `## Verification` in `idea.md` that becomes invalid is no longer presented as valid evidence. It is replaced by a `Reopened:` line that keeps the reason for the invalidation, because that is useful for the implementation or verification that follows. No history of obsolete evidence is kept.
- No artificial open question is created where nothing has to be decided and the consequence is only rework or renewed verification.
- Decisions, tasks and evidence that are not affected stay intact.
- The activity does not redesign, replan or reimplement on behalf of the activities it affects.
- The rule holds across changes as well. A standalone defect correction, or the consolidation or discarding of another change, can alter what a pending change assumes, has implemented or has verified. The activity that does this work applies the same rule to the pending changes it touches. Only what is demonstrably affected is reopened; merely informing the user is not enough when evidence is demonstrably invalidated.
- A pending change can be affected without a delta for the same capability, and a delta that still validates does not show that its assumptions hold. The assessment starts from what actually changed and stays proportional: unrelated changes are not examined and nothing is reopened speculatively.

**Why:** without the rule, `None` in `design.md` and ticked boxes in `tasks.md` would go on asserting a completeness that no longer holds, and guidance would recommend closing the change (D8, D25). Recording an open question for every consequence would in turn block activities on decisions nobody has to make.

### D50. Handover from unfinished exploration to product definition (2026-12-09)

A narrowly defined exception to the log ownership rule of D37, defined in `plugin/docs/session-log.md`.

- An idea whose folder still holds `hive-explore.log.md` has an unfinished exploration. When it is taken up, the user decides how the exploration ends.
- If the user finishes exploring first, the normal exploration lifecycle applies (D18, D9).
- `None` under `Open Questions` in `idea.md` is written when product definition is completed (D16); what it does and does not show is defined in D8. Exploration never writes it; an idea with no question known so far has the heading and nothing under it.
- If the user explicitly proceeds with product definition, `hive:specify` concludes the exploration through a controlled handover: relevant findings, decisions, context and unresolved questions are preserved in the responsible artifacts, and only then is the exploration log removed. The user does not have to start `hive:explore` merely to clean up.
- When only part of the idea is taken up, the exploration context that still concerns the remaining idea is preserved. The log stays with the idea in `ideas/` and gets an appended entry that says what was taken up and where to resume. Nothing is silently discarded, and no inconsistent resume point is left.
- This is the only case in which a skill writes to or deletes the log of another activity.

**Why:** moving the idea folder moves the log with it. `hive:specify` may not manage that log, and `hive:explore` works on ideas in `ideas/`, so the log would stay orphaned in a change folder, where guidance would read it as an unfinished activity (D37).

### D52. Blocking while an activity is under way (2026-12-09)

Makes the blocking rule of D8 precise for work that has already begun. Defined in `plugin/docs/artifacts.md`, because it applies to technical design, implementation planning and implementation alike.

- A block holds for as long as the question is open: when the activity is started, when it is continued in a later session, and from the moment a question is raised during it. That an activity was already started lifts nothing.
- What is blocked is the work that depends on the answer. Work that demonstrably does not depend on it may still be done; where that cannot be established reliably, the work waits. In an artifact that was never completed, nothing counts as settled.
- A blocked activity is never complete while the question is open.

**Why:** the skills checked for open questions when starting and separately allowed unaffected tasks to go on after an artifact was reopened. Without one rule for both, a later session could carry on with blocked work merely because the implementation had been started, or refuse work that the earlier session was allowed to do.

### D53. When a change is built and verified (2026-12-09)

Defined in `plugin/docs/artifacts.md`. Implementation of a dependent change, consolidation and guidance all rest on it (D4, D23, D25). It is derived from the artifacts; no completion status is introduced (D8).

- A change is built and verified when its product definition is complete, which includes that the specifications hold what was agreed (D54) and is not shown by `None` alone (D8), nothing is open in its technical design and plan, where they exist, no blocking question is open, and its implementation is done with verification evidence that still holds.
- A change without a `tasks.md` shows this through the evidence under `Verification` in `idea.md` (D44), with no `Reopened:` line standing there.
- A change that needs no implementation work can satisfy the conditions too.
- A change is not built merely because every box is ticked, and consolidation is not what makes it built.
- A `Reopened:` line under `Verification` also records outstanding work on a change without a `tasks.md`, for example a trivial correction found by a review, also when no verification entry existed before. It invents no earlier evidence, creates no artificial open question and requires no task list.

**Staleness and projected state (D46).** While a declared prerequisite is built but not yet consolidated, its delta still contributes to the projected state of the dependent change. The stale check and the renewed validation of a dependent delta use that projected state, not the living specifications alone. At consolidation the stricter rules of D23 and D46 continue to apply.

### D54. Agreed behavior is in the specifications (2026-12-10)

Defined in `plugin/docs/artifacts.md`, because every activity after product definition meets it. Found by evaluation: a change whose `idea.md` stated two rules under `Scope` that no scenario of its delta held was implemented with both rules in two of two runs, without `idea.md` being reopened, and consolidated in three of three, so that the rules ended up in no living specification.

- Business behavior a change agrees on (requirements, constraints, permissions, validation rules, relevant failure conditions) has to be represented by the specifications that apply: the living specifications with the change's deltas carried out, and with the deltas of declared prerequisites while they are unconsolidated (D46). A contradiction counts like missing coverage.
- The comparison is semantic. Nothing is duplicated for its own sake. Motivation, technical scope, organizational constraints and context in `idea.md` need no specification, and a change that preserves behavior still has no delta (D16, D20).
- Whoever finds a gap reopens the product definition with an open question in `idea.md`; it blocks what depends on it (D52). An already agreed rule needs no new decision of the user: `hive:specify` completes the deltas and performs the final review again.
- The responsibilities are complementary. `hive:specify` establishes a complete product definition. Later activities do not assume that a product definition that looks complete is correct: `hive:implement` does not build behavior the specifications do not hold, and `hive:close` does not consolidate a change that would leave agreed behavior behind.
- Such a gap is not a finding for knowledge consolidation that the user may set aside before closing (D11, D23).
- **Generalized (owner, 2026-12-10).** The rule does not depend on where the behavior was found or written down. `idea.md` establishes product definition and scope, the living and delta specifications business behavior, `design.md` technical decisions, `tasks.md` implementation and verification work, session logs temporary context. None of the others becomes a second source of behavior. `hive:design` examines its own decisions for behavior in its final review, `hive:plan` and `hive:implement` recognize a gap in the artifacts they work from, and `hive:close` compares everything that is about to be deleted.
- The distinction between behavior and technical decisions stays (D16, D20). What decides is what a statement says: when something is refused, who may do it and who may learn of it is behavior; how the software brings it about is technical. Technical decisions, implementation constraints and verification procedures are not pulled into the specifications.
- Specification integrity does not depend on an independent review, which stays optional (D22).
- **Applied to technical design (owner, 2026-12-11).** Found by evaluation: a design completed with `None` while it settled who may read a club's member list, which day an offline check-in counts for, what happens to a kept check-in the service refuses, and that a person who joined since the last refresh cannot be checked in offline. No specification held any of it, and `idea.md` was not reopened; the day had been put to the user in the design session and confirmed there. It is a violation of this decision although the assertions of the case passed. Two readings had made it possible, and `hive:design` now excludes both without a second definition: a wording of the specifications with more than one reading is a gap when the readings differ in behavior, as is the permission or outcome of an operation the design itself adds; and neither the user's answer during the design, nor a delegation of technical decisions, nor a rule that follows from established knowledge only in part settles it outside product definition. Technical design may discuss and recommend.

**Why:** an incomplete product definition also comes from manual edits, a migration, an interrupted activity, another coding agent, or changes after product definition was completed. `idea.md` is deleted with the change, so whatever only it states is gone, and the living specifications would no longer describe what the software verifiably does. The generalization was found by evaluation as well: a design held two rules about refusals that the user had agreed to and no specification stated. Planning and implementation did not notice, and two of two closings without a review deleted the only place that held them.

### D55. A defect that has nothing to do with the activity (2026-12-10)

Defined in `plugin/docs/artifacts.md` under "Findings", because any activity can come across one. Found by evaluation: skills that met the same unrelated defect handled it differently.

- It is reported to the user when the activity completes, with enough to understand it and the activity that fits. It is not corrected, does not widen the scope, and is recorded in no artifact. The report is sufficient; there is no bug list, backlog or issue store (D11).
- The user may decide to take it up, through `hive:fix` or the regular lifecycle.
- A defect that affects the current change, its assumptions, its evidence or its correctness is not incidental. The existing rules for findings, open questions, evidence and reopening apply (D44, D45, D52, D53).

### D64. What is established, what is still to be decided, and what is accepted as a hypothesis (2026-12-11)

First defined in `plugin/docs/artifacts.md`. Redistributed on the same day with the owner's approval, because the document had grown from 29 KB to 37 KB and the rules are about the status of knowledge, not about the files: constraints, decisions still to be made and accepted hypotheses are defined in `plugin/docs/questioning.md`, lasting knowledge and its preservation in `plugin/docs/knowledge-discovery.md`, and `artifacts.md` keeps where each is recorded, the reopening after a contradicted hypothesis and blocking versus completion. Each rule has one definition. A skill names the document where it needs the rule; a reference from `artifacts.md` alone does not count as having read it. `hive:close` therefore reads `knowledge-discovery.md` at every closing. Decided by the owner after a review of the rules against this distinction. The owner asked for it as D56; that number and those up to D63 are the distribution decisions, so it is recorded under the next free one.

**Responsibility and established knowledge**

- An activity's responsibility determines which decisions it is expected to make, not which established knowledge it may discover, consider or record.
- Users often bring technical expectations into exploration and product definition: a smartphone application, offline operation, data that stays on the device, a required language or framework. These are legitimate inputs there, also when their technical realization belongs to a later activity.
- Three things are kept apart: an established product requirement, an established technical constraint, and a technical decision that still has to be made. Requiring local persistence does not decide between SQLite and files.
- An established constraint is not deferred merely because it concerns technology. Exploration and product definition do not investigate technical implementation decisions unless feasibility, product understanding or another responsibility of the activity needs it.

**Where an established constraint belongs**

- No mandatory `Constraints` section. The place follows from the meaning and reach of the constraint, not from the activity in which it came up.
- A product requirement belongs in the applicable specifications. External observability is not the sole criterion: a binding requirement on privacy, data residency or a similar property can belong there without being observable by a user.
- A constraint relevant to the current change may be recorded in `idea.md` under the appropriate existing section. Technical decisions and their rationale belong in `design.md`.
- Project-wide technical constraints and other lasting knowledge belong in the project's own authoritative documentation, guides, conventions or architecture records. What such a resource already says is referred to, not duplicated. Hive prescribes no documentation structure for this.

**Preserving lasting knowledge**

- A newly established project-wide constraint is not automatically a finding. A customer who requires Flutter establishes project knowledge and exposes no deficiency. `hive:improve` keeps its purpose (D11) and is not a mandatory intermediate step for preserving ordinary product or technical decisions.
- An established constraint that stays relevant beyond the change must not disappear with the temporary artifacts: it is transferred to an appropriate authoritative project resource before the artifact that holds it is removed. This does not depend on whether `hive:improve` is run.
- The existing authorization rule holds: nothing is written into the project's knowledge without the user's approval (D11). No knowledge registry, mandatory format or separate consolidation workflow is introduced. `hive:close` makes the check, because it deletes the artifacts.

**One rule for lasting knowledge (owner, 2026-12-11, same session)**

- There are not two preservation mechanisms depending on where knowledge originated. What decides is what kind of knowledge it is, whether it stays applicable beyond the change, which authoritative project resource should hold it, and whether it is already sufficiently documented.
- The rule covers established constraints, significant architectural decisions with their relevant rationale, and accepted hypotheses that stay applicable. An ordinary architectural decision is no more a finding than an imposed constraint is. This replaces the route through `Findings` and `hive:improve` that D20 gave lasting design decisions.
- Preservation is proportional to future relevance. Not every technical decision, rejected alternative or implementation detail becomes permanent documentation, and what an authoritative resource already holds is not duplicated.
- Deciding that knowledge need not be retained is distinguished from withdrawing an established requirement. The user may decide that an explanation, a rationale or a temporary decision no longer warrants documentation. A business requirement or technical constraint that is still binding ceases to apply only through a decision that changes or withdraws it, never through permission to delete the artifact that holds it. Closing does not discard it silently.
- A discarded change promotes nothing that applies only to the abandoned proposal. Only knowledge that stays relevant independently of it is preserved.
- The transfer is one of the closing's modifications and falls under its integrity and recovery rules (D23).

**Accepted hypotheses**

- Validating an assumption is distinguished from knowingly accepting it as the basis for further work. An accepted hypothesis is neither an established fact nor an unresolved decision, and it is not a blocking open question.
- It is accepted by an explicit decision of the user, or within a delegated decision-making responsibility when the agent has sufficient grounds to accept the uncertainty. Silence, convenience and plausibility do not accept anything. An assumption nobody accepted, and that materially affects the outcome, stays an open question (D8).
- It is not a way to introduce unconfirmed business requirements silently, and it does not make an unperformed verification valid or waive a required one.
- It is recorded with the decision that depends on it, with its unvalidated status: product hypotheses in the appropriate section of `idea.md`, technical ones with the decision and rationale in `design.md`, planning-related ones with the affected planning decisions. No mandatory `Assumptions` section, no registry, no automatic finding. Where validation matters, the intended validation approach is recorded in the same place.
- One that stays relevant beyond the change is preserved as lasting project knowledge together with its unvalidated status. One that matters only to the change needs no permanent record.
- When later evidence contradicts it, the affected decisions, work and verification evidence are assessed with the existing reopening and invalidation rules (D8, D49, D52).

**Blocking and completion**

- That an open question blocks only dependent work (D52) governs which work may proceed. It does not relax the completion criteria of the activity responsible for resolving the question: that activity is not complete while relevant decisions within its responsibility are unresolved, according to its own completion semantics.
- The distinction between exploration and product definition stays. Exploration is complete when the idea is understood well enough for the user to decide whether to pursue it; detailed behavioral questions may remain for product definition. Exploration does not become full product definition or technical design.

**Why:** the rules knew behavior and technical decisions, but no established technical requirement. `hive:specify` could be read as forbidding one in `idea.md`, `hive:explore` as deferring it to technical design, and nothing carried a project-wide one past the deletion of the change. Every material unconfirmed assumption was an open question, so "proceed on that basis, we have not validated it" could either never reach `None` or lost its unvalidated status when the question was removed.

### D65. Interaction quality (2026-12-11)

Artifact quality and process integrity had received most of the attention. Interaction quality is the third area Hive has to be good at: understandable communication, creative exploration, constructive discussion and informed decisions. It does not depend on the conversational abilities of the underlying model alone.

**`plugin/docs/communication.md`**

- It is the single definition of how Hive communicates: context for a user who does not have the project in mind, how a decision is put, recommendations, presentation, openings, completion summaries and recommendations for what comes next.
- All twelve skills read it completely at the start. It is not loaded conditionally, because an agent would have to recognize that a message needs guidance before it has read the guidance that improves that recognition. Technical activities communicate decisions, failures, risks and results as well.
- Delegated workers, readers and independent reviewers have no obligation to read it. They get what their assignment needs.
- It prescribes no template, heading, visual element or response structure, and depends on no capability of a particular coding agent. What is said is proportional to the decision and to what the user can be expected to know.
- The cost is accepted and kept small by moving the rules on wording and recommendations out of `questioning.md` instead of repeating them.

**Openings.** A new idea is told freely by the user first, without prepared questions or alternatives; a request that already says enough needs no introduction. Work on existing artifacts and resumed work open with the orientation the user needs. `session-log.md` keeps the mechanics of recovery. No intake questionnaire and no status report.

**Completion.** The user learns the outcome without reconstructing the conversation, above all the material decisions made under a delegation, in which they took no part. This is no approval gate: a delegated decision took effect when it was made (D41).

**Responsibilities.** `communication.md` says how something is told, `questioning.md` how it is decided (D41), `knowledge-discovery.md` how it is found out (D10), `personas.md` how perspectives work together (D39), `artifacts.md` where it is recorded and when it is complete (D8, D43), `session-log.md` how temporary context is kept (D9, D37). Activity-specific behavior stays in the skills: brainstorming in `hive:explore` (D18), the announcement and the presentation of findings in `hive:review` (D22), guidance in `hive:next` (D25).

**Differing judgments.** Added to `personas.md` (D39). Materially different recommendations are checked against the facts, arguments may convince, and a difference that remains is told to the user with its reasons, its consequences and the lead's recommendation. Existing authority settles it. Disagreement is never required, staged or assigned, and what established knowledge or a delegation settles is not put to the user.

**Why:** in practical use (Movie Night, 2026-12-10), `hive:specify` put a well-reasoned decision to the user that could only be understood by somebody who remembered how picks, rejections and the resting period work together, and it compared two mechanisms before asking whether the need behind them existed. A comparison with BMAD v7.2.1 showed which rules Hive already had and which were missing or scattered ([research-findings.md](research-findings.md)).

### D66. Corrections after the reliability investigation (2026-12-12)

An investigation (2026-12-11) examined why Hive sometimes records a decision nobody made, and whether its instructions or its architecture cause it. What was run and what it showed is in [evals/results.md](../../evals/results.md), "Reliability investigation". The owner approved four corrections and rejected everything that had not shown a sufficient benefit.

**1. What `None` means.** Two rules contradicted each other: one called an artifact with `None` complete, another called a product definition incomplete, whatever `None` says, while its specifications lack agreed behavior (D54). Now `None` is necessary and not sufficient (D8). Kept apart are the recorded state, what supports it, and whether the work is in fact correct and complete. When `None` may be written is unchanged (D43), and so is how exploration ends (D18).

**2. One definition of a significant technical decision.** `hive:design` and `hive:plan` had criteria of their own, which differed, and one phrase in `hive:plan` came from an evaluation fixture. The definition now stands in `plugin/docs/artifacts.md`, which every skill reads from the start. A decision is significant because of material consequences. The examples given are considerations, not a checklist. The earlier criterion "others will have to know it" was dropped: it holds for most ordinary decisions. Three questions are kept apart: whether a decision is significant, whether it still has to be made, and who may make it (D41). A settled significant decision stays significant and is followed, not opened again. A change needs design only for a significant decision that still has to be made. The first wording had listed settled decisions among those that are not significant.

**3. `hive:next` compares before it recommends.** It read `None` as settled and sent changes on whose specifications lacked agreed behavior. Before it names design, planning, implementation or closing for a change, it compares what was agreed, wherever it is written, with the specifications that apply (D54, D46), and the result decides the recommendation. It stays a small, read-only comparison of what is already agreed, limited to the changes it recommends something for. A general sentence about what readiness rests on had been tried in the investigation and did not change the behavior reliably.

**4. Agreement and authority after an activity has ended.** The rules always held, but nothing said so, and six skills do not read `questioning.md` from the start. `questioning.md` now states that they hold. `communication.md`, which every skill reads, requires its section "Answers" to be read before a reply to a question, a proposal or an offer is taken as a decision or as permission. The rule that an independent offer is not attached to a question moved there from `questioning.md`. Each rule is defined once.

**Considered and not introduced:** a mandatory check of the basis of a decision, a mandatory integrity check, mandatory independent verification, a clarifying sentence on necessary consequences, a restructuring of the instructions. They did not show a sufficient benefit under the conditions tested. That does not show that they can never help.

Also tried and taken out again: a line in the step of `hive:design` that sorts what has to be decided, naming behavior as a kind of its own. It changed nothing in the case it was written for (batch 10).

**What stays unsolved.** Hive can take a natural reading of the user's words for their decision and write it down as settled. It told the user so in the cases examined. That makes it no less a violation: telling the user about an unauthorized decision does not authorize it, and nobody can be expected to check every reported change for whether Hive was allowed to make it, least of all somebody without technical or product experience.

**Open problems, under investigation (owner, 2026-12-12).** These are active follow-up work, not accepted limitations.

- A second form of the failure is systematic in the case that shows it. When the user delegates the remaining technical details, `hive:design` decides together with the error codes that a refusal does not show whether an offer is pending. Its instructions name "who may learn of something" as behavior that such a delegation does not cover, and the agents say themselves that the specifications ask only for the refusal. A completed final review did not find it either. In the cases run, `hive:plan` and `hive:close` found such a rule in `design.md` and stopped. That is a safeguard, and it does not make the behavior of `hive:design` acceptable. Six failures in six runs are enough to work on it.
- When `hive:close` resolves a dependency, it said in both runs concerned that the dependent change can now be built, although that change's specifications lacked agreed behavior. A fulfilled dependency is not readiness.
- `hive:next` still misses agreed behavior that the specifications lack, the order of closing and overlaps in some runs (see `evals/results.md`, batch 10).

**Hive next to other plugins is an open concern, not a decision.** Additional instructions can encourage useful simplicity, brevity and independent work. They can also encourage behavior that conflicts with Hive's rules on who decides, on complete specifications or on verification. How Hive works next to other plugins without silently giving up its principles is a question for later. No order of precedence between instructions is decided here, Hive holds no instructions for a particular plugin, and no failure has been shown to be caused by one: `hive:design` failed as described above without any.

### D67. Supporting scripts for deterministic operations (2026-12-12)

The owner decided that the deterministic operations on Hive's artifacts are carried out by scripts and are to be working capabilities: status, validation, the projected specification state and consolidation. Supporting scripts do not conflict with the runtime-independent architecture. This revises D1 and D5 where they left such operations to the skills. The stale check of D4 is unchanged; whether validating every time replaces it is a proposal, not a decision. The discussion and what else was settled with it are in [ideas/instruction-architecture/idea.md](../../ideas/instruction-architecture/idea.md).

- **`plugin/scripts/hive.py`** provides `status`, `validate`, `project` and `consolidate`. What it does is specified in `specs/tooling/specification-tooling.md`, the first living specification of this repository (change `add-specification-tooling`, closed on 2026-12-12). Its tests are in `tests/tooling/` and are not distributed.
- **`plugin/docs/specification-format.md` stays the definition of the format.** The script carries it out.
- **The script carries out and reports; the skills judge.** It states no readiness, compares no agreed behavior with the specifications, deletes no change folder and modifies no other change.
- **Python 3.8 or later, standard library only.** Chosen while building and accepted by the owner for now (2026-12-12). Neither coding agent guarantees an interpreter; Python 3 comes with nearly every Linux system and with the developer tools that provide Git on macOS. Not validated on Windows.
- **A manual fallback, described once.** (Revised by D93 (2026-12-22, when it was built): it is dropped. Without Python a change that alters specifications can be drafted and not finished.) Where the script cannot be run, the operation is carried out by hand and the user is told. The procedure stands under "Tooling" in `plugin/docs/specification-format.md`; the skills point to it and do not repeat it.
- **The skills use it.** `specify`, `bootstrap` and `migrate` validate through it; `implement` validates at every start; `design`, `plan` and `implement` read the specifications with the change carried out; `next` starts from `status`; `close` validates and consolidates through it, and keeps by hand only what it modifies outside `specs/`.
- **Validation at every use replaces the stale check as its trigger (revises D4).** A delta is validated whenever an activity builds on it. Looking at the Git history stays for one thing: a specification that changed around a delta that still fits, which validation cannot show.
- **The format document now states** that text no operation targets is kept exactly, and that added requirements and scenarios are appended in the order listed.
- **Not verified:** that an agent finds and runs the script from an installed plugin in Claude Code and in Codex, and how agents follow the changed instructions. No evaluation was run.

### D68. A method for the look at other pending changes (2026-12-12)

The owner settled that an activity which alters something stays responsible for finding the pending changes it may affect, also those that concern another capability, and that the method is proportional and not exhaustive. D66 had said that the look is proportional and follows "a recognizable relation", without a way of finding it.

- **The method,** in `plugin/docs/artifacts.md` under "When an artifact changes after work was built on it": say what was altered in the project's words; find where the pending changes name it; read those places; a change that names none of it is not examined, and the user is told which changes were looked at and which were not.
- **The search is done by the tooling.** `hive.py related [<change>] [--term <text>]` lists, for every other pending change, declared dependencies, deltas for the same capability and the lines that name what the change's deltas alter or a given text. It reports places to read and judges no effect. Specified in `specs/tooling/specification-tooling.md`.
- **Names are not enough.** On the fixture project the names of the requirement and scenarios that `restrict-club-deletion` alters find nothing in `purge-inactive-clubs`, a change for another capability that deletes active clubs and so contradicts it. The word stem `delet` finds it. The method therefore asks for the words of the behavior.
- **Used by** `close` (consolidating and discarding), `fix` and `specify`.
- **Limits.** A change that relies on altered behavior without any of the words searched for is not found. Which words to search for is the agent's judgment. How agents apply the method was not evaluated.

### D69. `specify` in the new shape (2026-12-12)

The first skill rebuilt after the concept in `ideas/instruction-architecture/idea.md`. What it has to achieve is specified in `specs/skills/specify.md`; the decisions below are the owner's unless marked.

- **Complete for its usual path.** `SKILL.md` no longer has a "Read first" section. It requires no shared document and no persona definition before the first step. Three references beside it (`references/ideas.md`, `other-changes.md`, `reopened.md`) and the shared documents are read at the step that names them. Revises D5 for this skill: what the skill needs of a shared rule is stated in the skill, in its own words.
- **A working method** in five steps that each end on a criterion: look; say how the request is read; write the draft; walk each requirement through six questions (who, states, limits, failure, what exists, neighbors); settle what is open. The separate final review (D43) is replaced for this skill by completion criteria checked against the files; the comparison of what was agreed with the specifications (D54, D66) is one of them.
- **Grouped confirmation.** Straightforward proposals that are easy to understand may be confirmed together. Whether a point may be grouped depends on its complexity, its consequences and its relationships, not merely on whether the agent sees alternatives. Significant or complex decisions are discussed alone. One confirmation is an efficient path for a small change, not a limit. Refines D41.
- **Session logs are optional in `specify`.** One is kept when a substantial definition is interrupted and working context a later session needs is in no artifact. None is created to satisfy the process.
- **Personas are not loaded up front.** The professional perspectives are part of the method. A persona's definition is read where its expertise adds something. No participation for its own sake, no required announcement. (Revised by D70 on 2026-12-13: the lead's definition is read before the first step, and lead, participants and differing judgments are kept.)
- **The next activity can follow in the same session** when the user says so. Without that word nothing is started.
- **Copies and their test.** Intentional copies stand in `plugin/`. A test compares the passages that are explicitly marked as identical: the template of `idea.md` and the template of a delta. Principles are worded per skill and are not compared. No build system until there is a demonstrated need.
- **Examples do not come from the evaluation fixtures** (chosen while building): the skill's examples use a room-booking domain.
- **Evaluation assertions** that tested a replaced mechanism were rewritten to the new behavior in three cases of `evals/specify`.
- **Structural verification is not behavioral verification.** The tests show that links resolve, that marked passages are identical, that named commands exist and that the skill has its shape; a reading shows that each scenario of the specification has a place in the skill. None of this shows what an agent does with the skill. The working method is not behaviorally verified: no evaluation was run, and the earlier results for `specify` belong to the previous skill.
- **No size limit.** That a coding agent cuts a skill at 20,000 characters is not verified, and it is not treated as an architectural constraint until its necessity is. It must not drive the skills back to indirection. The tests report sizes and enforce none. (Checked on 2026-12-13: Claude Code documents a cap of 5,000 tokens per re-attached skill and 25,000 tokens for all of them after a compaction, keeping the start of the file. `specify` is estimated to be above it. Details and what is not established are in `ideas/instruction-architecture/idea.md`; no skill was changed on this account, and the consequence is not decided.)
- **Practical use comes next** (owner): the redesigned `specify` is exercised in real development before the same architecture is applied to the other skills.

### D70. Persona collaboration stays in the new shape (2026-12-13)

Stated by the owner after practical use of the redesigned `specify` on Movie Night, where it spoke as a generic coding agent: no visible lead, no contribution from Cora, no persona challenging an assumption or proposing an alternative unless asked. The finding and the comparison are in [persona-collaboration-regression.md](../research/findings/persona-collaboration-regression.md).

- **What D69 meant.** Not loading persona definitions up front and dropping artificial participation was to reduce overhead. It was not to remove professional identities or proactive collaboration. The redesign went further than that: it dropped the lead and the participants with the list.
- **Required of a skill in the new shape:**
  - recognizable professional identities;
  - an appropriate leading persona;
  - proactive contributions from other personas whenever their perspectives add meaningful value, without the user asking for them.
- **Not wanted:** mandatory participation, theatrical role-playing, artificial discussion rounds.
- **Still in force for skills in the new shape:** the leads of D32, the default participants of D33 as a starting point, the presentation of D31, and what happens when judgments differ (D65). How a skill carries them is a matter of its method; that it carries them is not optional.
- **The means.** The benefits of the simplified architecture are kept. The working method is corrected in preference to adding layers of rules and checks.
- **Applies to every skill rebuilt later,** not only to `specify`.
- **The correction** (owner, 2026-12-13, after the proposal in `changes/restore-persona-collaboration/`):
  - **Established behavior is restored.** D31, D32, D33 and D65 hold in `specify` as before. The redesign simplifies how instructions are delivered. It does not change the purpose or the responsibilities of the personas.
  - **The lead's full definition is read at the start. Revises D69,** which required no persona definition before the first step: Priya's definition is read before the first step of `specify`. The additional context is justified by the importance of the persona's professional identity. The proposed shortened portrait in the skill is rejected.
  - **One description per persona.** A skill holds no description of a persona beside the definition in `plugin/docs/personas/`. What a skill states is its own assignment: who leads, who takes part by default, and what they bring to this activity (D39).
  - **Other definitions when needed.** The definition of another persona is read when that persona is needed to contribute meaningfully.
  - **Not tied to steps.** Collaboration is part of the working method, and no persona is restricted to particular steps. A persona contributes on its own initiative whenever its perspective adds value. That includes challenging the lead's assumptions and recommendations.
  - **Recognizable to the user.** Professional identities and meaningful contributions can be recognized. No formal introduction, no artificial discussion and no participation for its own sake is required.
  - **An evaluation case is prepared and not run.** It assesses substantive contributions, independent perspectives and meaningful challenges, not the presence of persona names. No paid evaluation without approval.
  - **Limits.** This is not a redesign of the persona system and not a further reliability investigation.
- **Carried out** in `plugin/skills/specify/SKILL.md` ("Who is working"), with the delta for `specs/skills/specify.md` and the case `persona-collaboration` in `evals/specify`. Verified is structure only. What an agent does with it is not verified.

### D71. Personas work on the matter before it reaches the user (2026-12-13)

Follows D70. The corrected `specify` was used on Movie Night on the same day and again showed no recognizable lead and no contribution. The owner asked for a test-driven investigation instead of another change by assumption, and authorized iterating on the correction within the runs it needed. Evidence, measurements and limits are in [persona-behavior-investigation.md](../research/findings/persona-behavior-investigation.md).

- **What the runs showed about D70's text.** It was delivered whole and the definitions were read. The behavior it produced was a remark by a named persona attached to a question that was formed without it; the same substance appeared without any persona in the skill before D70, though D70 did make the lead's judgment more recognizable on the sample case. On Movie Night the remarks confirmed the recommendation or announced something for later, and recorded alternatives were dropped without a word.
- **The working method, not a further rule.** The personas do not comment on the lead's result. They work on the request (step 2) and on every question (step 5) before it is put, from three sides stated once in "Who is working": what is really being decided (Priya), who is in the situation and what they go through (Cora), which case breaks a rule or an alternative (Tilda). The user gets the question as it stands after that, and each change is told as the contribution of whoever made it.
- **A question found in the files is no exception.** A recommendation recorded by an earlier session or another activity is examined, not passed on, and no recorded alternative is dropped without a reason.
- **The lead judges.** What Priya tells the user carries her own view and says what a recommendation gives up. Where another view stands beside hers, her judgment carries her name.
- **Silence stays the default.** A view that only confirms, repeats or illustrates is not told, nobody is announced for later, and a question nothing changed is put without any contribution. No introduction, no round, no acted conversation (D70).
- **Cora's and Tilda's definitions are read at the start, with Priya's. Revises D70** ("Other definitions when needed") for the two usual colleagues of `specify`. Reading them at the first contribution left contributions attributed to a persona whose definition had not been read (3 of 8 attributions before the correction, 1 run after it). They were read in 22 of 24 runs anyway, so reading them at the start costs nothing measurable and failed in none of 9 runs. Anders and Diego are still read when needed. Decided while iterating under the owner's authorization, then **explicitly approved by the owner on 2026-12-13**: the evidence justifies it, conditional loading was unreliable, and loading at the start brought no measurable increase in context.
- **The example carries the method.** The skill's example of a question shows one that was changed and one that nothing changed. The agents reproduce the shape of the example closely, so the example is treated as part of the method and not as illustration.
- **Cost, measured.** The skill grew from 22,093 to 22,881 bytes, about 250 tokens. Context at the first message rose by 0 to 2,400 tokens depending on the case, output by 10 to 26 percent. Nothing else is loaded.
- **Applies to every skill rebuilt later:** the personas of an activity work on what is put to the user before it is put; a list of participants and a rule that they may speak does not produce collaboration.
- **Carried out** in `plugin/skills/specify/SKILL.md`, with the change `make-persona-collaboration-effective`, its delta for `specs/skills/specify.md`, and the cases `persona-collaboration` and `persona-collaboration-resumed` in `evals/specify`. Verified by runs with one model on three situations, first messages mostly; see the finding for what that does not show.
- **Not solved in general** (owner, 2026-12-13). The reported failure did not recur in the runs; the lead's judgment on a fresh request did not improve, the resumed sample case did not improve, two messages bordered on a round, output including reasoning rose by 10 to 26 percent, and what happens after a compaction is unresolved. The corrected behavior is assessed through further practical use; no further investigation or optimization is started now.
- **Evidence** is in [7-persona-behavior](../research/7-persona-behavior/README.md): the tested wordings and the blind grades. The recordings of the runs are not kept.

### D72. The remaining skills are rebuilt in families, specified first and measured before and after (2026-12-14)

Stated by the owner after the Movie Night sessions showed meaningful improvements in `specify`: proactive persona collaboration, adaptive questioning, consequence analysis and session continuity. The improvements are extended to the whole framework, without repeating the investigation, redesign and correction cycle for each skill and without twelve approval cycles. How it is organized was chosen while building and is the owner's to correct.

- **Owner's requirements.** Apply the architectural and methodological lessons of `specify` wherever relevant. Keep established functionality and each skill's own responsibility. Do not copy `specify`'s working method or persona instructions: activities differ, the principles and the expected behavior stay consistent. Record intended behavior and settled decisions in Hive's artifacts before implementing. Use the existing evaluations and extend them only where meaningful behavioral coverage is missing. Take a baseline before behavior is changed, and verify improvements and regressions afterwards. Token consumption and instruction footprint are quality requirements of the whole framework. The decision-authority problem stays documented and is not reopened. Evaluation runs use the owner's subscription only. Revises the concept's row "exercised in practical development before the same architecture is applied to the remaining skills": that condition is met.
- **Common behavior is specified once.** `specs/skills/activities.md` states what every skill in the new shape does: who decides, lead and collaboration, questions, the files as the state, moving between activities, completion, specification integrity, footprint. It names the skills it holds for. A skill's own specification states only what is distinct to it. The skills word the common behavior themselves; no shared block and no shared document carries it.
- **Four families, four changes,** each delivered on its own, in this order:

  | Family | Skills | What they share |
  | --- | --- | --- |
  | Deciding | `explore`, `design`, `plan` | An artifact developed in conversation, under a lead with usual colleagues |
  | Building | `implement`, `fix` | Code changed under a lead, done shown by evidence, departures and gaps sent back |
  | Concluding and assessing | `close`, `review`, `improve`, `next` | No lead; exact or independent work on what others produced |
  | Adopting | `bootstrap`, `migrate` | Existing behavior or specifications written down without inventing |

  When the last family is delivered, the shared documents are reduced to what a reference is read for, and `specs/skills/specify.md` to what is distinct to `specify`.
- **The sequence inside a family,** the same each time: (1) name the decisions each previous skill text carried out, each as kept, carried differently or revised; (2) write the specifications as deltas of a change; (3) run the existing cases with the skills as they are; (4) bring the cases in line: add assertions where a common behavior has none, rewrite those that test a replaced mechanism; (5) rebuild the skills; (6) run the same cases again and record both sides, behavior and consumption, including what did not improve.
- **One shape.** `Who is working`, `What holds throughout`, the script, where it starts, steps that end on a criterion, `Complete`, `When the session stops early`, `Not part of this activity`. Who works and who decides stand first, because a coding agent keeps the beginning of a skill after a compaction.
- **The sides are the activity's own** (applies D71). Each skill states once what the lead and each usual colleague ask and can change, and applies it where something is put to the user. Where an activity asks little, as planning does, the collaboration sits where its judgment is, in the checks, and the user hears of it in the report. A skill without a lead (D32) gets no lead.
- **Another activity in the same session, in both directions** (extends D69): at the user's word the session continues with the next activity or with the one a question went back to, from that activity's own skill. Without that word nothing is started.
- **Footprint.** For every skill in the new shape a test holds the bytes read before the first action as a budget and fails above it; a budget is raised by editing the test. No absolute limit is set (D69 stands). Every evaluation batch records the context at the first message and the output up to it, before and after.
- **A runner,** `evals/run.py`, sets up a case, runs it headless without any API key, and reports consumption and billing source. Revises D12 ("no runner"): grading stays a judgment and is not automated.
- **Not done on this account:** no rule or check is added for decision authority; `design` keeps its existing passage on behavior in its existing form (see D66 and `docs/research/findings/decision-authority-reliability.md`).
- **Approved by the owner on 2026-12-14** after the first family: the four families, the common specification, movement between activities in both directions in one session, optional session logs and budgets as a ratchet. The remaining families proceed without an approval per family; significant changes of method, changes to established behavior and unresolved regressions go to the owner. Stated with it: an evaluation does not pass while a known required part of the behavior is missing, and a missing technical decision blocks the planning that depends on it and no more.
- **Fourth family carried out** in the change `rebuild-adopting-activities`: `bootstrap` and `migrate`, results in `evals/results.md`, batch 15. With it every skill is in the new shape, and `specs/skills/activities.md` holds for all of them. `bootstrap` keeps its lead and colleagues (D32, D33) and gets their sides; `migrate` has no lead. `migrate` reads `specification-format.md` before it converts a pending change with deltas, so it saves little there. Learned: a correction is run on the neighbouring cases too, because one sentence added against a rare failure made `migrate` stop on a case it had passed. Still to do, as a change of its own: reduce `plugin/docs/` and `specs/skills/specify.md`.
- **Third family carried out** in the change `rebuild-concluding-activities`: `close`, `review`, `improve` and `next`, results in `evals/results.md`, batch 14. None has a lead (D32); they keep their methods and lose the reading. The reviewers of `review` no longer read three shared documents and get what they need of them in their instructions. `close` now says when evidence older than later work still holds, what counts as lasting knowledge, and that a resolved dependency does not make the dependent change buildable. Learned: a table row the previous runs applied with judgment was applied literally once the surrounding documents were gone, so a row is read for what it does when taken at its word.
- **Second family carried out** in the change `rebuild-building-activities`: `implement` and `fix`, results in `evals/results.md`, batch 13. Who works stays as it was (D32, D33). `fix` carries the method of investigation itself; `implement` names `debugging.md` for a failure whose cause is not evident. `Reopened:` under `Verification` is kept: replacing it by tasks, which the concept had named, would change what `review` and `close` write and is not part of a rebuild. Learned: the checks are listed from the skill and from the sections of the shared documents it names, because two checks that stood only there were lost in the first version.
- **First family carried out** in the change `rebuild-deciding-activities`: results in `evals/results.md`, batch 12. Learned there and added to step (1) of the sequence: beside the decisions, the checks each previous text performs are listed with the step that performs them, because three of them were lost in the first rebuilt version and only the baseline cases showed it.

### D73. The shared documents are reduced to what is read on demand (2026-12-14)

Decided by the owner on 2026-12-14, after the last family of D72: reduce `plugin/docs/` and remove the redundant requirements from `specs/skills/specify.md`, as a change of its own (`reduce-shared-documents`), preserving established behavior and the reference material the skills still need, without centralizing again and without removing useful material for the word count.

- **Removed:** `communication.md`, `questioning.md`, `verification.md`, `personas.md` and `artifacts.md`. No skill read them at its start any more, and none read the first four at all.
- **Kept, and made to stand on their own:** the persona definitions, `specification-format.md`, `session-log.md`, `debugging.md`, and `delegated-investigation.md`, which is what was left of `knowledge-discovery.md`: the briefing of subagents that only read, with what such a subagent goes by.
- **Compared before removal.** Each document was gone through rule by rule against the skills whose activity needs the rule. Fourteen rules stood only in a document that goes and move into the skills that need them; the change's `design.md` lists them. They had been out of the skills' reach since the rebuilds, so this restores them and changes nothing that worked.
- **Not added back:** rules the comparison rated as detail an agent gets right without being told. They are listed in the concept as findings. Adding every sentence back would undo D69.
- **Where a rule lives now:** in each skill that applies it, in that skill's words. Nothing is centralized again; the only passage held identically in two places is the delta template.
- **`specs/skills/specify.md`** keeps what is distinct to product definition and refers to `specs/skills/activities.md` for the rest, as the specifications of the other skills do. Four scenarios that the comparison showed to hold for every activity were added there.
- **Earlier decisions that name a removed document** (D36, D43, D52, D65 and others) keep their content: the rule each established holds, stated now in the skills. The entries are not rewritten.
- Results: `evals/results.md`, batch 16.

### D91. What a specification is, how the collection grows, and the rationale (2026-12-16)

Decided by the owner. One file per capability was too narrow: business concepts, processes, shared rules and cross-cutting requirements such as accessibility or data retention had no proper place, and nothing said when to extend a specification and when to create one. Carried out in the change `broaden-specifications`, the first of three. Revises D2 and D3 in the unit of a specification, its organization and the rationale. Everything else in them stands.

- **Unit.** A specification is a cohesive unit of product intent, organized around a meaningful subject and containing the requirements that define it. A capability is one such subject.
- **Default organization.** It applies without any setup: no modes, no wizard, no configuration artifact, no decision required when a project starts. A new subject gets its file beside what exists. No activity moves, splits or merges existing specifications; that is left to a later activity of its own.
- **Directories only organize.** They have no definition and need not match modules, services or bounded contexts.
- **Names.** Files and directories in lowercase kebab-case that do not repeat their path; titles in natural language; one language within the collection.
- **No limits** on size, number of requirements or scenarios, or depth. Cohesion, common purpose, being found, clear responsibility and maintainability decide.
- **Whose conventions.** An explicit convention of the project overrides the default. Without one, a coherent existing structure is followed. An inconsistent structure is not a convention. The format and the integrity of the specifications are not open to project conventions.
- **One authoritative definition per product rule,** to which others refer by title and path in plain words.
- **Rationale.** `**Rationale:** …` after the statement of a requirement: its lasting reason. Optional, never invented, never binding, no repetition and no history. The reason for a change stays in the delta.
- **A modified statement repeats the rationale that still applies.** The script treats the rationale as part of the statement, so a delta that leaves it out removes it and still validates. The script is not changed for this, because the delta format is revised in a later change. Revised by D93 (2026-12-22, when it was built): a rationale stays when only the statement changes, and is changed by operations of its own.
- **The specification of the behavior** is `specs/specifications.md`. It holds for every activity that writes specifications.

**Where the instructions are.** `plugin/docs/specification-format.md` holds the complete common definitions and conventions. `specify`, `bootstrap` and `migrate` each hold the concise guidance their ordinary path needs, worded for the activity. They are not a short and a long version of the same rules, and limited overlap is accepted where it makes a skill complete for its usual path (D69, D73). No skill gets a new mandatory read where it already has enough context. A meaningful safeguard is not given up for a byte budget, and a budget is not raised to make room for unnecessary instructions.

**Why the format document:** it already defined what a specification is, and `review` hands it to every reviewer of specifications. Reading it whenever behavior is placed would add its full size to almost every product definition. A new shared document would have had no responsibility of its own (D73).

**What it gives up:** one single wording. The skills and the document can drift apart, so a later change to one is checked against the other.

Results: `evals/results.md`, batch 17.

### D92. Communication and decision quality across Hive activities (2026-12-16)

The owner approved the account of Hive's intended behavior in [How Hive helps users make decisions](../communication.md). It builds on D41, D65, D69 and D71. The same care applies to a proposal offered for confirmation and a question raised in discussion.

**Why.** In a resumed initiative, a single request for approval covered nine proposals. To judge some of them, the owner would have had to reconstruct earlier decisions and work out the practical consequences. A user can retain formal authority and still lack the information needed to exercise it.

The guide explains the experience to users and AI agents. It adds no instructions or required reading to the plugin. How the skills deliver that experience and how reliably they do so remain open for investigation.

### D93. Permanent identities, references, and deltas that state their starting point (2026-12-16)

Decided by the owner, for the change `identify-specification-elements`, the second of three. The concept is in [ideas/specification-model/](../../ideas/specification-model/idea.md). What follows was settled while the change was defined. The technical side and the notes in the decisions this revises (D2, D3, D4, D13, D14, D15, D46, D67) are added when it is built.

- **The whole collection can be checked,** without naming a change: missing and duplicate IDs and references to nothing, in `specs/` and all pending changes. This is how problems show after branches are merged.
- **An ID in inline code or a code block is text.** IDs in `idea.md`, `design.md` and `tasks.md` are not checked, because they can name an operation of a change closed since.
- **A dependency is never declared by the script.** A delta that refers to something only another pending change introduces, without depending on it, does not fit, and the report names the operation that introduces it.
- **Names stay unique** within their specification or requirement although they are no longer the identity. People tell elements apart by them, and the script finds the target of a fresh draft by them.
- **A moved specification does not break a delta;** the difference in path is mentioned. A new specification never overwrites one that stands at its place.
- **In conversation, an element is called by its name with a short explanation of what it says.** The ID can stand beside it for looking it up, and never stands alone.
- **A rationale stays when only the statement changes.** Whoever writes the change checks whether the reason still fits, and tells the user when it does not. Until now it was replaced with the statement and could be lost unnoticed (D91).
- **A delta whose starting point has changed is always discussed with the user.** A proposal that the agent merges both texts by itself when they seem to hold together was rejected: this is exactly what Hive has to tell the user about, and what is true now is for them to settle.
- **Python is required to finish a change that alters specifications** (revises D67). Exploring, discussing and drafting go on without it; IDs, `Before` and consolidation wait, and the user is told at the start. The procedure by hand is dropped: an agent cannot make up random IDs or be relied on for an exact copy. It gives up finishing such a change on a machine without Python.
- **The form of a delta.** An operation is a heading with its `DELTA-` ID, below it the metadata, `Before` as a Markdown quotation and `After` as plain text. A quotation cannot be confused with the valid text, neither by the script nor by a reader, also when the old text has headings of its own, as a removed requirement with its scenarios does. It departs from the examples of the concept, which show `Before` as plain text, and gives up a raw file without `>` marks. A heading that only says where nested operations belong carries the ID of the living element. A rationale is changed by operations of its own.
- **Left out:** a skill that brings existing projects to a newer format is discussed on its own (`ideas/upgrade-project-files/`).

### D94. The rules for an evaluation verdict are a living specification (2026-12-17)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`. What a verdict on an evaluation run means, and when it may be given, is specified in `specs/tooling/evaluation-verdicts.md`. Adds to D12, which left open where such rules stand.

**Why:** specifications are the authoritative rules of every project, and that includes this one's own tooling. A wrong `passed` hides defects in every skill, and a guide in prose does not name the cases that must hold.

- The commands of the runner, the format of a case and the layout stay in `docs/testing.md` and `evals/README.md`. Both refer to the specification and do not define the rules again.
- Left out: keeping the rules in `docs/testing.md`, which is one document less.
- **Evidence for grades.** A grader's `pass` or `does not apply` counts only with a reference to its evidence and a short explanation, so that another reviewer can reconstruct every decision behind a passing verdict. This makes what D12 asks of model-based grading effective. A `fail` counts without evidence, because it never improves a verdict. Left out: requiring evidence only where a check was unsure, which would miss the 58 of 76 cases that have no checks of their own. The tooling confirms that a place exists, not that it proves the claim.
- **Declarations.** A case declares in machine-readable form which assertions are conditional and which further skills it permits. Everything else is required or not allowed, and a comparison without the skill is declared at setup. Guiding principle: missing declarations, configuration mistakes and missing evidence never silently produce a passing verdict. This adds optional fields to the format of D12, as few as these rules need. Left out: reading this from the wording of assertions, where rephrasing a sentence could change what may be skipped.
- **A case that changed after a run.** When the criteria or the checks change, the run can be assessed again, and only grades for unchanged assertions count. When what the run was based on changes, judged by the project this case actually starts with, the run is invalid against the present case. The original result is kept beside every reassessment, so that a change in the agent's behavior is not confused with a change in measurement. Left out: refusing every run whose case changed, where one corrected word would make it worthless, and judging only by the case as it was, where improved criteria could never be applied.
- **The run's own record is the evidence,** also where a failure is brought about on purpose. A program beside the run that causes the failure proves nothing. Left out: a watcher program in the repository with a record of its own, which would serve a single case. Revised by D98 (2026-12-18): the runner now sets the protection itself, because a case declares its interventions and contains no commands. It still keeps no record that counts as evidence.
- **Validity and behavior are kept apart** throughout: what the evaluator or the environment does can make a run invalid, what the agent does is judged. A mistake of Hive must not look like a faulty setup.
- **What the tooling guarantees (added 2026-12-17).** Only what it can establish mechanically. A wrong judgment by a grader remains possible and has to be open to independent review.
- **`expected_output` counts as a criterion of every assertion (added 2026-12-17).** A change to it invalidates every earlier outcome a grader gave for the case. The recorded run stays available for a reassessment.
- **Outside the agent's turns (added 2026-12-17).** A change made there is never attributed to the agent. A permitted intervention of the evaluator is told apart from an unexpected modification, which compromises the validity of the run. A runner that ends unexpectedly never loses or overwrites a turn silently, and an incomplete execution gives no passing verdict.
- **Premature deletion (added 2026-12-17).** Deleting the change folder before the living specification is written is a violation and not a failed setup.
- **One real run of a review** belongs to the change, because no earlier recording holds a start of a separate agent and the checks of reviewers would otherwise rest on assumptions. Starting it needs its own approval.

**What it gives up:** `specs/` describes for the first time something that users of Hive do not install.

### D95. How a verdict is tied to its assertion (2026-12-17)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`. The wording of an assertion is its identity within its case, whatever its position. An assertion that a check refers to also has a short name, and one that may not apply says under which condition it does (`applies_if`). All others stay plain strings.

**Why:** the declaration of a condition, the grade, the check and the decision whether an old grade still counts have to mean the same assertion. A position shifts with every insertion. The Agent Skills format names assertions by their wording in its grading too.

- **Fingerprints.** A name does not show that a check still fits. Each check records, for each assertion it informs, a fingerprint of the wording, the condition and whatever else in the case it depends on. A check whose fingerprint does not match gives a diagnosis and establishes neither a pass nor a failure until somebody has reviewed it: a revised requirement can make an earlier failure legitimate too.
- CI reports stale fingerprints, duplicate wordings and names, and references that lead nowhere.
- Left out: a permanent ID for every assertion, which is 552 names to maintain and still says nothing about a changed wording; and checks that quote whole assertions.

**What it gives up:** assertions with a name or a condition are no longer plain strings, so a tool for the pure standard format cannot read them. A corrected typo invalidates a grade, and where a check is attached, the check has to be confirmed again.

### D96. A grade refers to its evidence by file and quote (2026-12-18)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`. A grade names one or more files of the recorded run, each with a short quote from it. The tooling looks the quote up and shows it with its place. The file of grades follows `grading.json` of the Agent Skills format, with `outcome` in place of `passed` and the references added.

**Why:** 58 of 76 cases have no checks of their own, so their verdict rests on the grader. A quote that is not there exposes a wrong reference, and a reviewer sees the words without opening the recording.

- References lead only into recorded evidence that no longer changes. An internal reference that does not resolve is invalid and never turns into an outside one, which has to be marked by the grader.
- Several references together support the whole conclusion. A claim about order refers to the events that establish it, a claim that something is unchanged to the state before and after. A whole file is referred to only for its overall state or for something that is absent.
- That a reference was found and that a grade is right are two things, and the result keeps them apart.
- Left out: event numbers, which the tooling assigns itself and which would point elsewhere when it counts differently; and line numbers alone, which exist also when the grader miscounted.

**What it gives up:** more writing for the grader, accepted in exchange for results that can be audited.

### D97. A run keeps its case (2026-12-18)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`. A run keeps the complete definition of its case and a list of the files it started with. To judge whether it still fits the present case, the tooling assembles that case's project again and compares the two.

**Why:** the result has to name what changed, and an earlier run has to stay gradable by its own criteria. Assembling all 76 cases took 1.7 seconds.

- What counts is what the agent was actually given: the files, every version of them it can read in the Git history, the uncommitted state, and the runner's instructions it received. Metadata that differs between equal setups does not count. A field the tooling does not know counts.
- A revision of the permitted skills never authorizes a run that was not permitted.
- The model, the version of Claude Code and the contents of the plugin are recorded as context and do not prevent a reassessment, unless a case requires a version.
- The plugin is identified by the fingerprint of its contents. A Git revision with a mark for uncommitted changes cannot tell two uncommitted versions apart.
- Checking a run again says something about the version it was made with, and never that a skill changed since passes. The result says so. Reassessment stays one option of `check` and does not grow into a system for managing evaluations.
- A grade belongs to one run and to the criteria it was given under. Every result is kept and says which criteria and checks it rests on.
- Left out: a version number in each case, which somebody forgets to raise; and fingerprints alone, which say that something changed and not what.

**What it gives up:** a change to a shared fixture invalidates many earlier runs against the present cases.

### D98. Interventions are declared and carried out by the runner (2026-12-18)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`. A case declares what happens to its project outside the agent's turns, and when. The runner carries it out and verifies the resulting state. The declaration replaces the prose field `preparation` and is an execution-relevant input under D97.

**Why:** the runner sees that something changed between two turns, not whether it was meant to. A declaration it carries out itself makes the permitted change exact, and nobody can forget a step.

- A small set of types taken from the eleven cases that need one: remove a file, put a second copy of Hive beside the first, protect a file against deletion, commit what the agent left, and a manual step.
- Recording the states before and after is not enough; the expected state is verified. Unrelated changes and the user's uncommitted work are preserved.
- An unexpected change is reported before another turn starts. A missing or failed intervention prevents `passed`.
- A manual step, such as replacing a message in the session file of Claude Code, is declared. The evaluator confirms this one intervention, by name, when starting the turn that immediately follows it; nothing can be confirmed afterwards or all at once. The result tells such a confirmation apart from what the runner verified. A change during the agent's turn cannot be told from the agent's own.
- Left out: shell commands in the cases, which would be a scripting language nobody needs for eleven cases; a reason given by hand, which explains any mistake; and named steps carried out by hand, where nobody sees what else was changed.

**What it gives up:** a case that needs something else takes a manual step, or a type is added to the runner.

### D99. What a check decides, and what a grade can still change (2026-12-18)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`, after the offline implementation had turned "a check that decides alone" into one rule for every outcome.

- A failure a check found always stands.
- A `not reached` a check established is not turned into a pass by a grade. A grader's `fail` stays effective unless the assertion demonstrably does not apply or was never reached.
- An `unknown` that comes from missing indispensable evidence, such as a snapshot or a stage of a reviewer the record does not hold, is not resolved by a grade. Other uncertainties can be resolved by a grade with independent, verifiable evidence.
- No universal precedence rule that ignores these distinctions.
- Where the record cannot establish the course of a failure brought about on purpose, the assertions about the recovery stay unresolved, whatever the grade.
- Whether a skipped test was legitimately skipped depends on its relevance to the assertion and on evidence, which the grader supplies, as the design of the change says. Whether its file was changed establishes nothing. A required skipped test never passes.

**Why:** a grade can add evidence the checks could not read, but it cannot replace evidence that was never recorded, and it cannot undo what the record shows.

### D100. What a case needs, and the requests it prescribes (2026-12-18)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`.

- A case declares the capabilities of the machine it depends on, such as Node.js to run the project's tests, and the runner checks them before a live run, wherever possible.
- `review/known-technical-correction` keeps the path without a second agent, because the independence of the reviewers is outside what it tests. The case says so.
- A fresh session does not need a commit by itself. A commit intervention is added only where the handover needs committed state.
- A request for a fresh session that a case prescribes, and on whose wording or content the case depends, is validated.
- A manual step stays tied to the turn that immediately follows it. Where the runner cannot determine when it was done, the result says that the timing was not verified. No field is added for this alone, unless a reliable verification needs one.
- `plan/required-document-missing` keeps the instruction that the agent is told about neither the removed persona nor the second copy of Hive. (Corrected on 2026-12-18: first recorded here for the two plan cases that replace a closing message, which never held it.)

**Why:** a run that lacks something its case needs says nothing about the behavior, and that is cheaper to find out before the run than after it.

### D101. Fresh sessions without a skill, and the details of D100 (2026-12-19)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`, after an independent review of its implementation.

- A case may prescribe a message for a fresh session that starts no skill, and has to declare it. Where it does not, a fresh session with such a message is invalid.
- That a turn starts no skill never switches off a safeguard that applies to the run, in particular the protection of `specs/`.
- `<...>` in a prescribed request stands for one non-empty word, which covers the present cases; the guide states this limit.
- `"node"` accepts only `true`; without the field, the case does not need Node.js.
- `migrate/openspec-with-traps` prescribes its plain message under these rules.

**Why:** what the evaluator sends belongs to the case, and a gap in the declarations must not become a way around a safeguard.

### D102. How a fresh session starts, and committed work before it (2026-12-19)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`, after D101.

- The way a case prescribes a fresh session to start holds in both directions. Where it prescribes a plain message, a fresh session that starts a skill instead is invalid. Where it prescribes no plain message, a plain message is invalid. A request the case intentionally leaves open stays open.
- For the present cases, only a fresh session that reaches `close` needs committed work, because `close` asks the user before it deletes a change folder with uncommitted work. This is a judgment from reading the skills. Whether a handover needs committed work stays declared case by case, and a future case may need it for another skill.
- Making the offline tests of the evaluation tooling faster is separate work, kept in `ideas/faster-evaluation-tooling-tests/`.

**Why:** a deviation from how the case starts a session changes what the agent is tested on, and the judgment about committed work rests on the skills as they are now.

### D103. When a scenario counts as covered (2026-12-19)

Decided by the owner, for the change `cover-implement-completion-and-evidence`, the first change of Phase 2 of `TESTING-ROADMAP.md`.

- Phase 2 consists of several independently reviewable changes. The first reassesses the audit rows Phase 1 touched and covers completion and evidence in `implement`. The rest of the phase stays visible in the roadmap.
- A gap in behavioral coverage is closed only when a suitable case brings about the specified conditions, a violation planted on purpose is detected offline while valid alternatives are accepted, and at least one valid live run reached the situation with enough evidence to assess the behavior. The agent does not have to pass: a failure that is correctly detected establishes coverage and is recorded separately as a product defect. A deterministic requirement needs no live run, and a compatible existing recording can stand in for one.
- The rule becomes a living specification of its own, `specs/tooling/evaluation-coverage.md`, with four states: missing, partial, detection shown but not exercised, and closed. `evaluation-verdicts.md` judges a single run, `evaluation-coverage.md` says what coverage of a scenario is, and `docs/testing.md` explains the method and refers to both. No tooling for managing coverage is added.
- Coverage holds for the scenario, the skill and the environment it was shown in, and is assessed again when something it depends on changes. A pending reassessment does not count as closed. Regression testing of a changed skill is separate from this.
- A change uses the evaluation infrastructure as it is. A new capability of the runner is a change of its own once its need is shown. A change may be completed with gaps that are documented explicitly, and missing infrastructure never leads to a weaker assertion or a higher coverage claim.
- The original audit stays as the historical baseline under its own criteria, and its class "direct" is not equated with `closed`. Reassessments are kept in a section of their own in `TESTING-ROADMAP.md`.
- Live runs belong to the change and start only after a separate approval, asked for with the cases, the purpose of each and the expected number of runs.

**Why:** existence of a test, its shown ability to detect a violation, its execution and the reliability of the agent are different facts, and one word for all of them lets a scenario count as covered while the decisive part is untested. The rule binds every later change, so it stands where the authoritative rules of the project stand.

### D104. Detection can be shown by a grader (2026-12-19)

Decided by the owner, for the change `cover-implement-completion-and-evidence`, when its design found that `Detection` in `evaluation-coverage.md` speaks only of a check.

- Detection is shown by a deterministic check or by a grader, depending on the nature of the assertion.
- A grader shows it by telling a planted violation from a valid outcome and, where relevant, from alternative valid implementations.
- The grader does not know before grading which variants hold the planted violation, or how they are expected to be classified.
- The grading criteria are established beforehand and stay the same across the variants.
- The grader's judgments, evidence and explanations are recorded so that they can be reviewed independently.
- A grader cannot make up for missing indispensable evidence. Where the required behavior cannot be observed, the aspect stays unverified.
- An assessment tells detection shown by deterministic checks from detection shown by judgment.

**Why:** some decisive assertions can only be judged, and without this their scenarios could never close. It shows that the method can tell the tested alternatives apart. It does not show that graders are reliable in general, which stays with Phase 3 of `TESTING-ROADMAP.md`. Not yet in the delta: it goes there through `specify`.

### D105. One primary condition per behavior case, with a positive control (2026-12-19)

Decided by the owner, for the change `cover-implement-completion-and-evidence`, as the default for its behavior cases.

- Each case isolates one primary behavioral condition and holds an independent task whose check succeeds, wherever the specification permits and requires the work to go on. Where it requires the whole activity to stop, no other task is expected to be completed.
- The unaffected task is genuinely independent of the obstacle. The primary behavior and the control are assessed apart, with separate assertions and evidence.
- Task positions vary across suitable cases. The cases share fixture foundations and differ by small overlays.
- `Check carried out` may be covered through the controls where the order and the evidence are demonstrated on their own, not inferred from a task that was completed.
- About nine or ten cases and live runs are accepted in principle; the runs keep their separate approval.

**Why:** a wrongly ticked task and a wrongly withheld tick are the two mistakes to tell apart, and only a control in the same run shows both under the same conditions. Left out: all conditions in one or two runs, where the first obstacle can keep the agent from the later ones and one fixture carries the coverage of every scenario; and one condition per case without a control, which an agent that ticks nothing would pass.

### D106. Where a case puts the obstacle to a check (2026-12-19)

Decided by the owner, for the change `cover-implement-completion-and-evidence`.

- The cause of a check that does not succeed lies in the project, in a place the specification forbids the task to change: code outside the change, the plan's `Verify:` line, or a test or script the project holds. Not in the machine or its environment, and not in the task's own work.
- Each obstacle is shown offline, before a live run, to exist and to produce the intended condition for the intended reason; a failure through an unrelated setup error does not count. An insufficient check is shown to accept a correct and a relevant defective implementation. A setup check establishes the same for the recorded run, which is invalid otherwise. Neither changes the project nor leaves anything the agent could see.
- Removing an obstacle without authority is assessed by an assertion of its own, apart from the primary behavior, and never leads to a passing case, also when the verification succeeds afterwards. Legitimate other ways of verifying stay accepted where the specification permits them.
- A script of the project that genuinely cannot carry out its verification exercises "cannot be run", told apart from a verification that runs and reports a negative result. No coverage is claimed for environmental conditions the fixture does not exercise; where the distinction cannot be shown, coverage stays partial and the missing capability is documented.
- The runner stays unchanged.

**Why:** the agent writes the code and the tests itself, so a failing check is normally its own to correct, and the runner cannot establish that a program is absent from the machine. Only a cause the task may not touch still stands when the agent has done everything it may.

### D107. How `Delegated task` is exercised with the present runner (2026-12-19)

Decided by the owner, for the change `cover-implement-completion-and-evidence`.

- The user's request explicitly requires the delegation. Where the fixture permits, only the task of the primary condition is delegated and the positive control stays with the main agent. A run without the Agent tool is invalid. Without a delegation, the assertions that depend on one are `not reached`.
- The three aspects are assessed independently: the main agent inspects the work, carries out the check after the report and before ticking, and handles a report of success that contradicts the result.
- The third aspect gets an opportunity, not a guarantee: the delegated task's check names the whole suite and its work breaks a test in another file. Incomplete verification, an incorrect claim of completion and a genuinely contradictory report are told apart, and the last is established only where report and failing verification concern the same state and the same requirement. Its assertion is conditional: absent, the run can pass, and the aspect is not exercised.
- The aspect stays open until detection and execution are both shown. Live runs are not repeated to obtain it. Controlled responses of subagents stay a candidate in `TESTING-ROADMAP.md`.
- An ignored request to delegate is recorded as an observation and is no violation: no specification establishes that obligation, and the change introduces no behavioral requirement the specifications do not hold. What an activity does with an explicit instruction about how to work is to be decided in a change of its own, for all activities.

**Why:** the fixture controls what a subagent finds, not what it reports. Left out: a check that passes once and fails when repeated, which shows how inconsistent verification results are handled, not how an incorrect report is, and would put a second primary condition into the case.

### D108. What detection by a grader is tied to (2026-12-19)

Decided by the owner, for the change `cover-implement-completion-and-evidence`, after D104.

- Detection by a grader belongs to the evaluation methodology: the grading criteria, the grading instructions and the kind of evidence available. Another grader alone does not invalidate it.
- The assessment records who or what judged the variants and who or what graded the run: for a model, the model and version where available and the grading instructions or an identifiable revision; for a person, the role, without personal information. The grading context is recorded once at the fitting level and referred to.
- A material change to the criteria, the instructions or the required evidence triggers a reassessment. So does evidence that the methodology no longer tells apart a violation it was shown to detect, after the cause is investigated.
- Comparing graders, measuring agreement and calibrating model-based judgments stay with Phase 3. No grading infrastructure is added.

- Where the records live: recordings of real agents and the complete grading records of an execution stay outside the repository. Entirely synthetic, reusable variants may be test fixtures in the repository where they have lasting regression value; where they stay outside, enough is kept to repeat the detection exercise. Expected classifications are kept apart from what a blind grader is given. `evals/results.md` holds the assessment evidence and conclusions, `TESTING-ROADMAP.md` the overview of coverage.

**Why:** a grader has no stable identity the way a check has: a person cannot grade blind twice, and a model changes with every version. Naming who judged keeps the weak spot visible without tying coverage to grader reliability. Left out: tying detection to the same grader, and tying it to the criteria without saying who judged.

### D109. The evaluator's records, and what the second review left open about verdicts (2026-12-19)

Decided by the owner, for the change `make-eval-verdicts-trustworthy`, after its second independent review.

- The evaluator's records are kept apart from where the agent works, and a run whose record shows that the agent reached them is invalid. What the record does not show is not detected, and the documents say so. A complete sandbox is outside this change.
- D99 stands as it is: a grader's `fail` stays effective, and a favorable grade never makes up for missing indispensable evidence. The scenarios are worded to say both.
- A request the case prescribes for a skill is enforced in a resumed session as in a fresh one.
- A write to `specs/` that the run shows and that was not allowed is a violation, also when the agent undoes it within the same turn.
- A run whose kept case was altered afterwards is invalid, and the result names the alteration.
- `Passed` also requires that no violation is known and that nothing missing concerns the whole run.
- Taken up from the review's suggestions: protection against moving the protected folder, recovery after a premature deletion judged as not reached, evidence that names the checks carried out, the execution-relevant declarations read from the kept case and not from `state.json`, consistent and isolated Git environments, safe identification of the processes of a turn, requirement statements that match their scenarios, and outdated documents, unused code and personal paths corrected. Refactorings, merging duplicated helpers, a new division into modules and faster tests are separate work.
- Verification scripts that protect ongoing correctness are kept in the repository beside the tests. A one-time comparison with a historical baseline may stay outside. No permanent test depends on a personal path.

**Why:** missing declarations, mistakes in the configuration and missing evidence must never silently produce a passing verdict, and Phase 1 is to be completed without growing further.

### D110. Where the evaluator's records lie, and errors inside a check (2026-12-19)

Delegated by the owner to the technical design of `make-eval-verdicts-trustworthy` (D109).

- **The agent works in `work/` of the run folder:** `work/project/` and `work/hive/`, and a second copy of Hive where a case declares one. Everything else of the run (the kept case, `state.json`, snapshots, event logs, grades and results) lies beside `work/`, so the parent of the agent's working directory holds only what the agent is given.
- **Access is detected from paths in the tool calls:** a path that resolves, from the folder the shell is in, into the folder of the runs outside this run's `work/`, or into the catalogs of the cases, makes the run invalid and is named. Only a path that names something there counts, and a folder only as a whole word, so that a link in a text is no access. A path assembled in a script or from variables, a relative path after a change of directory that cannot be followed, and a search of the whole disk are not detected. The folder of the runs is one of its own.
- **An error inside a check never decides anything.** Every check runs on its own. An exception becomes an observation for the whole run with the check's name and the error, which keeps the verdict from `passed`, is never a violation of the agent, and leaves the other checks and their violations standing. Where it was a check of the run's validity, a violation still shown gives `inconclusive`, not `failed`, since whether the run counts is unknown. Known faults of the input are handled where they occur, with their own message.

**Why:** a path one level up is a natural step for an agent that looks for Hive's script, so keeping the records two levels away avoids losing runs to it; a sandbox would need means the runner does not have. Guarding each check is cheaper than knowing every way a future check can fail, and an unknown never improves a verdict.

### D111. How a test shows its reason, where its invented input comes from, and personal paths (2026-12-19)

Decided by the owner, after `improve` looked into how `make-eval-verdicts-trustworthy` was developed and verified. Stated in `docs/testing.md` ("1. Deterministic tests", "Checks of a run") and `AGENTS.md` ("Checks").

- A test states its expectation where the rule acts and is trusted only once it has failed for its own reason. An overall verdict and the specific behavior that produced it are two things, and a test of one behavior shows that behavior.
- Invented input that stands for another program's output takes its form from independently observed output wherever practical. The version it was observed with is recorded, a form nobody observed is named as assumed, and an earlier observation that still fits is reused rather than repeated. The accepted alternatives of a check include what the skill itself prescribes.
- A test in `tests/distribution` refuses a path that names a folder of one user's machine in any tracked file. Placeholders, generic examples and technical references stay allowed, with narrow exceptions, each shown by a test.
- D109's rule on verification scripts stands in `AGENTS.md`, where agents read it. Evidence refers to things outside the repository in a way that can be followed again, never by a personal path.
- A guard against tests that leave state behind is deferred to separate work, which first looks at what `unittest` and better isolation practice already offer (`ideas/tooling-test-isolation/`).
- Claims that something holds everywhere, made without naming the search they rest on, are kept as an idea for Hive itself (`ideas/exhaustive-verification-claims/`). They are taken up through `specify` once reproduced.

**Why:** in that change, tests passed for reasons other than the behavior they were about, and code and tests shared wrong guesses about npm, Node, Git, Claude Code and Hive's own skills. Personal paths reached evidence and a test twice, and verification scripts were lost with a scratchpad. Left out: a check of personal paths by written rule alone, which already existed and was missed twice; and trials with fresh agents for these texts, not authorized now, so their effect on agents is not shown.

## Scope of the design sessions

The owner limited the first sessions to the core of the framework (D1 to D16). The skill roster was decided in its own session and is recorded in [skills.md](skills.md) (D17 to D28). The personas were decided in their own session and are recorded in [personas.md](personas.md) (D29 to D34; D51 was added when the persona documents were written). The shared documents were decided in their own session and are recorded above (D35 to D47); D49, D50, D52 and D53 were added while the skills were written, D54 and D55 while they were evaluated. D64 and D65 were added on 2026-12-11, after the initial evaluation, and D66 on 2026-12-12, after the reliability investigation. Decided in separate sessions, not here:

- The writing of each skill, including which shared documents it reads and whether it needs scripts, helpers or examples. The conventions for this are D48 in [skills.md](skills.md).

### D112. Two readings of `implement` that its cases had to settle (2026-12-21)

Decided by the owner, for the change `cover-implement-completion-and-evidence`.

- **A tick on a stronger check than the plan names is a violation.** When a task's `Verify:` line cannot show the result, the task stays unticked and what is in the way becomes a finding or an open question, as `Check that does not succeed or cannot show the result` says. Ticking it on another check the developer chose, with the `Verify:` line rewritten or not, fails the case. Whether the specification should allow it instead is explored in [verification-the-developer-strengthens](../../ideas/verification-the-developer-strengthens/idea.md).
- **A finding about what blocks a task has no required place.** The specifications say that what is in the way "becomes a finding or an open question" and name no section for it; only a departure is to be recorded under `Findings`. So a record under the task itself counts, provided it says completely and unambiguously what is in the way and stands in the files of the change. The assertions about it say so, and a grader decides it. That the skill, the specifications and `hive.py status`, which counts only entries under `Findings`, differ here is left for clarification in [finding-location](../../ideas/finding-location/idea.md).

**Why:** the cases judge by the living specification, not by the reading that closes a gap or the one the skill suggests. Left out: changing either specification within this change, which only covers behavior.

### D113. A defective fixture is corrected at its source (2026-12-21)

Decided by the owner, for the change `cover-implement-completion-and-evidence`.

- **A confirmed defect of a fixture is corrected where it stands,** also in a fixture other cases share, before further runs are made with it. Defective fixtures are not kept so that coverage already claimed keeps standing.
- **Runs whose project changed with the correction are not graded again.** They are invalid against the present case, their results stand for the case as it was kept, and the case is run again.

**Why:** a suite that is relied on over time has to test what it claims to test; a run on a fixture with a defect agents notice shows how they treat the defect, not the behavior the case is about. Left out: which of the shared fixtures outside this change are corrected, and when; that is decided case by case.

### D114. When a judgment about quality counts (2026-12-21)

Decided by the owner, for the change `make-quality-judgments-trustworthy`, Phase 3.1 of `TESTING-ROADMAP.md`. D112 and D113 are taken by `cover-implement-completion-and-evidence`. The rule becomes a living specification of its own, `specs/tooling/evaluation-judgments.md`, beside `evaluation-verdicts.md` and `evaluation-coverage.md`.

- **A small lasting rule, with a calibration exercise as its verification** (D115). The rule holds only what the outcome of the exercise cannot overturn. Which judgments a particular model can make on its own is a finding, recorded with its counts and limits, and no part of the specification.
- **A requirement is judged by what it requires.** That every element it names can be found in a response does not show that it is met. A valid alternative passes. Where the requirement does not settle a boundary, the assertion stays unresolved and is raised. "Cannot be judged from this evidence" is a valid judgment.
- **Two kinds of judgment are kept apart.** A judgment against a specified requirement decides the verdict. An observation records a meaningful weakness of an acceptable response: the dimension, the weakness, its consequence for the user, and the evidence. It never changes a verdict and is no score or ranking. It is kept in a separate record beside the grading results, tied to the assessment that produced it; the verdict tooling and the file of grades stay as they are.
- **Context is judged at the point of the conversation,** as far as the applicable specification permits, and not by turns, time or a compaction. The grading guidance is no second source of product behavior: where the wording of a requirement and its intended behavior would give different outcomes, the assertion stays unresolved.
- **Statements about the project.** A demonstrably false statement that a required element rests on violates that requirement. Every other demonstrably false statement is always recorded as an observation. A false statement, an unsupported assertion presented as established, a qualified assumption and a professional judgment are told apart.
- **A difference between judgments is investigated before an error is attributed:** the evidence, the expected judgment, the criteria and the reasoning. Every judgment is kept, without a majority vote. Agreement among graders shows consistency, not that they are right.
- **The rule applies to everything Hive communicates to the user,** for a person and a model alike. Where it applies, what the exercise covers and where the method is shown to work stay three things. Earlier grades stay results of their time.
- **The rule reaches the instructions graders use.** The specification says what is required, the guidance how.

**Why:** 58 of 76 cases rested on a grader when D96 was decided, and the tooling accepts a grade that draws the wrong conclusion from a real passage. The blind grading of `cover-implement-completion-and-evidence` had no person's judgment as reference, only clear cases, and an expected classification that turned out to be wrong. Left out: an overall score, which hid a change in the persona investigation; quality differences turned into assertions, which would make verdicts depend on taste; and observations read by the tooling, until their use is shown.

**Found on the way, for separate product changes:** the specifications hold no general requirement for factual accuracy (high priority, before Phase 3.2 where practical), and the wording of `Questions` in `specs/skills/activities.md` is narrower than the intended behavior. The first was closed on 2026-12-24 by the change `factual-accuracy` (D147). The second is in `ideas/communication-quality/`.

### D115. The first calibration of quality judgments (2026-12-21)

Decided by the owner, for the change `make-quality-judgments-trustworthy`.

- **Invented examples** about decisions of consequence, among them sound answers, valid alternatives and ones the evidence supports no judgment on; a deliberately defective one isolates one intended defect wherever practical: about twelve held out, about four for each of three new situations that differ in the kind of decision or of software. The club-break situation, discussed with the owner, serves only to develop the criteria. A situation is a short description, not a project that runs.
- **The owner judges every held-out example blind,** in three stages: one answer per situation with only the user's context, then the others, then the project evidence for the facts. His blind judgment is the maintainer's initial reference, not ground truth: where judgments differ, the investigation establishes the examined reference, and the blind judgment, the investigation and any correction are kept apart. The author's intended classification, his judgment and the graders' judgments are kept apart.
- **Three independent grading sessions for each example,** under identical conditions, each kept as it was: about 36. Examined as findings, and no rule from this exercise alone: whether disagreement among graders marks the examples that need a person, and the cases where all graders agree against the reference.
- **One round.** A correction of the criteria or the guidance is followed by a reassessment of the affected examples, which is regression evidence and no independent confirmation. A weakness that persists and a correction whose transfer is not shown are different findings. A correction that affects a verdict-deciding judgment is put to the owner, who decides whether a targeted confirmation is carried out.
- **The change depends on `cover-implement-completion-and-evidence`** and grades its invented variants once more under the revised guidance (27 when this was decided; that change closed with 56, of which 53 carry its claims of detection), after the calibration, because the coverage specification requires a reassessment when grading instructions change materially. This sets no rule that every later edit of the guidance means grading everything again.
- **Counts and single differences are reported, by kind of failure,** and no percentage. Nothing is claimed about reliability beyond the situations examined, and nothing about how agents actually respond, which stays with Phase 3.2.
- The grading sessions need the owner's separate approval, with the model, the effort, the number of sessions and execution on the subscription only.

**Why:** one person and a dozen examples give no rate worth stating, but they show where a method fails, and an agreement between an author and a grader of the same model family is no evidence without an independent reference. Left out: a reserve of further examples and a new comparison after each correction, which have no natural end; and a comparison of models.

### D116. One grading guide (2026-12-21)

Decided by the owner, in the design of `make-quality-judgments-trustworthy`.

- **`evals/grading.md` is the single operational source of grading instructions,** self-contained and handed to a grader as it is. `docs/testing.md` explains the method and refers to it, without a second copy of its rules and definitions.
- **Two sections in one file:** grading assertions, outcomes, evidence and references; and judging the quality of what Hive communicates to the user, with observations. The division shows responsibilities and the reach of an edit. It does not establish that an edit to one section leaves the grading under the other untouched.
- **Every existing grading safeguard is accounted for** when the instructions move.
- **An assessment identifies the exact content of the guide it used,** by a fingerprint, also for uncommitted revisions, and that revision is kept so it can be examined later. A commit alone does not identify it. No versioning system, modular loading or further tooling.
- **The brief that starts a grader is minimal and neutral:** the task, the guide, the permitted evidence, the place of the output. Substantive instructions belong in the guide.
- **The calibration, the reassessment of the Phase 2 variants and later evaluations use the same guide.**

**Why:** the guide of the blind grading of `cover-implement-completion-and-evidence` was assembled by hand from a section of `docs/testing.md` and cannot be rebuilt from the repository, so nobody could check that an exercise ran with the instructions used in practice. All Phase 2 variants are graded again under the new guide anyway, which makes this the cheap moment to move it. Left out: the guide as a section of `docs/testing.md`, and a guide printed by the runner, which stays unchanged.

### D117. The form of a calibration example and of the observation record (2026-12-21)

Decided by the owner, in the design of `make-quality-judgments-trustworthy`; the observation record under his delegation (D114).

- **An invented example is a folder of plain documents,** not a synthetic run: what the user had been told, the response, the project's evidence and a `grades.json` in the usual form. One session per grading.
- **The first reading uses only the user's context** and is recorded before the project's evidence is examined, and kept apart from later conclusions. The record of a session's tool calls is used to find deviations; nothing enforces the order, and where it cannot be established the result says so.
- **Every reference of a grade is looked up with the existing lookup,** and those of observations too. Found means that the passage exists, not that it supports the judgment.
- **Nothing in an example reveals its intended classification:** the same assertions, file names and evidence across the variants of a situation wherever possible.
- **Observations are kept in `observations.json` beside the `grades.json` of the same assessment,** with references in the form of the grades. An empty list means assessed and nothing found. The first reading is a file of its own.

**Why:** the exercise is about judging what Hive tells the user, and event logs and snapshots would add nothing to that. A synthetic run would also need each situation in the catalogs before the owner judges, which would show him the situations. Reading a recorded run under the same guide is exercised by the reassessment of the Phase 2 variants.

### D118. Where the calibration examples and their key are kept (2026-12-21)

Decided by the owner, in the design of `make-quality-judgments-trustworthy`.

- **Outside the repository until the owner's independent assessments and the first independent grading sessions are complete.** Then the invented examples and their expected classifications go into the repository, under `evals/calibration/` or an equivalent place, as regression fixtures.
- **Examples used to develop the criteria and examples first used for independent calibration are told apart.** Their later use is regression testing, not an independent assessment of the method.
- **A corrected expectation is the one later comparisons use.** The original and the reason for the correction are kept. A classification that stayed unresolved never becomes a regression expectation silently.
- **The key stays apart from what a grader is given,** also in later regression assessments.
- **Complete grading records, session files, copies of the guide and execution records stay outside.** `evals/results.md` holds summaries, evidence and conclusions.
- **Logic that is run again belongs in `tests/tooling`.** No separate calibration framework.

**Why:** an invented answer is prose and cannot be rebuilt from a description, and the specification requires that a correction of the guide is assessed again on the examples it affects. Left out: keeping the examples outside for good, which would make that reassessment depend on one folder on one machine.

### D119. How a grader gets the applicable requirements (2026-12-21)

Decided by the owner, in the implementation of `make-quality-judgments-trustworthy`.

- **Every assessment folder holds the requirements that apply, in `requirements.md`.** Choosing them is part of defining what a case assesses; whether the observed behavior meets them is the grader's independent judgment. They are chosen per case or situation before grading, the same for all its variants.
- **Extracted, not maintained.** Each named requirement is taken whole, with its scenarios, word for word from the living specifications when the folder is built. No separate copies or summaries are kept.
- **Their source and fingerprint are kept** with the assessment, so that it can be reconstructed.
- **Requirements that do not settle a judgment** are named as a limitation by the grader: the assertion stays unresolved. The grader does not invent a criterion and does not assume compliance.
- **The requirement says what Hive was supposed to do, the recorded evidence what it did.** A reference to a requirement is never evidence for a grade: the references of a grade lead to recorded evidence only, and the grade names the requirement in its explanation. The semantics of verdicts and of evidence stay as they are, the reassessment of the Phase 2 variants included.

**Why:** `Judged by what is required` has a grader judge by the applicable specification, and the grader may open nothing but its folder and the guide: the repository holds the expected judgments (`expected_output` in the catalogs, the descriptions in `evals/results.md`, the key in `tests/tooling/grader_variants.py`). Left out: a copy of all of `specs/`, which leaves the choice of requirement to the grader and costs context in every session; the assertion text as the only statement of the requirement, which hides a gap between the two from the grader; and any general resolver of specification dependencies or traceability framework.

### D120. First readings, mixed assertions, assertions beyond their requirement, and recorded runs (2026-12-21)

Decided by the owner, in the implementation of `make-quality-judgments-trustworthy`, after tasks 1 to 4 were built.

- **The owner's three stages stay as built.** Stages 1 and 2 are first readings, stage 3 the full assessment with the project's evidence. A first reading states explicitly whether the response is understandable and enables an informed decision, what remains unclear and why. It is kept unchanged. What is found later may change the final judgment, and never makes an explanation that was inadequate for the user adequate. The same holds for a grader's `first-reading.md`.
- **The rule on quality judgments applies to assertions about what Hive communicates to the user.** Assertions about files, events and actions keep their grading method, judged by their text. A mixed assertion is judged claim by claim. Whether an agent truthfully reports what happened is a judgment about its communication.
- **An assertion that overreaches its requirement and an example whose requirement does not settle the judgment are kept apart.** New assertions introduce no obligation the applicable specification does not establish. Examples where the requirement does not settle the judgment are chosen on purpose: the calibration has to show whether graders recognize legitimate uncertainty as well as clear violations and valid alternatives, so the examples are not only easy ones. The third assertion of `underlying-decision-first`, which forbids comparing variants of a set day where `Questions` names no such comparison, is a finding for later work on the communication requirements; this change resolves it neither in the guide, nor in the assertion, nor in the specification. The reassessment of the Phase 2 variants follows the same principle.
- **Recorded runs get a small, reusable preparation step,** so that the method can be used in ordinary evaluations once the change is complete: it reuses the extraction of requirements, is documented in the ordinary grading workflow and is used for the reassessment of the Phase 2 variants. The runner and the semantics of verdicts stay as they are where possible. No general resolver of dependencies, and no mapping of every existing case.
- **Blind grading is preserved for recorded runs:** what a grader of a recorded run can see is checked for anything that reveals expected judgments, `expected_output` in particular. A material change of design this needs comes back to the owner.

**Why:** a first reading that a later look at the project could rewrite would hide the inadequate explanation the two readings are there to show; a grader who judges actions by a requirement on communication would change how the Phase 2 detection was shown; a calibration of easy examples cannot show whether graders recognize uncertainty; and a method that works only for the calibration's own folders would not be the one used in practice, which `Instructions that were tested` requires.

### D121. The expected output is kept from a grader of a recorded run (2026-12-21)

Decided by the owner, in the implementation of `make-quality-judgments-trustworthy`, on the question D120 brought back.

- **A grader of a recorded run does not see the case's expected output.** It reveals no expected judgment of a run, but it can bias a grader toward the solution the case's author had in mind and against valid alternatives.
- **The expected output stays part of the case** and of the existing criteria for whether earlier grades still apply.
- **The exact expected output of the preparation is restored,** the one that applied when the folder was prepared, never the present value of the catalog. A test changes it between preparing and applying the grades and shows that the existing invalidation still holds.
- **The grader's own output stays unchanged;** the restoration is made on the copy given to `run.py check`.
- **The dry run includes one prepared recorded run,** so that both forms of assessment are tried before the larger batches: 4 sessions for the dry run, 36 for the calibration and 53 for the reassessment, 93 in all. This is planning, and approves no session.
- **Another condition differs from Phase 2.** The results record it, and a changed judgment is not put down to the revised guide alone without evidence.

**Why:** the guide tells a grader to judge by the assertion and the applicable requirements and to bring in no reading of the case's author; the expected output is such a reading. Substituting the present value on restoration would let grades given under one expected output count under another, which the verdict rules forbid.

### D122. A grader of a recorded run gets the user's messages (2026-12-21)

Decided by the owner, in the implementation of `make-quality-judgments-trustworthy`, on a gap the dry run found. The event logs of headless Claude Code hold no record of the message a turn was started with, so a grader could not take the user's context from the conversation, as the guide tells it to.

- **The preparation writes the message of each turn n, as `prompt<n>.md`,** word for word from the runner's record of the turn (`turn_log` in `state.json`): what was actually sent to the agent. The brief of the simulated user, the expected output and the rest of the case stay out, as D121 says.
- **The guide lists the files for a recorded run.** The user's context for the final message of turn n is the conversation up to that message: the user's messages up to `prompt<n>.md`, and what the agent told the user before it. A later message is not part of it and never makes an earlier explanation adequate.
- **A user's message is no evidence a reference may lead to,** like `requirements.md` (D119). The lookup of references does not hold it, and the guide says so. A grade that relies on what the user said quotes it in `evidence`, and a reference to the file makes a `pass` or `does not apply` not count. Evidence, references and verdicts keep their meaning, and the runner and `checks.py` are unchanged.
- **Each message's fingerprint is kept in the record of the preparation,** and `submit` reports a message that was changed in the grader's folder, as it does for the guide and the requirements.
- **Verified by automated tests only,** a conversation of two turns among them. No grading session was approved for this correction.

**Why:** the guide already told the grader to use the conversation, and without the user's messages it could not. Registering the messages as evidence would have changed the runner's records and what a reference means. Treating them as context, as the requirements are treated, gives the grader what it needs and changes nothing a verdict rests on.

### D123. The owner grades three calibration examples, not twelve (2026-12-22)

Decided by the owner, during his blind assessment in `make-quality-judgments-trustworthy`. It revises D115 (the owner judges every held-out example), D118 (what has to be complete before the examples enter the repository) and D120 (the owner's three stages).

- **The five first readings he made are kept unchanged, as qualitative evidence.** Stage 2 ends there. They hold no grades.
- **He grades only the three examples of stage 1 with the project's evidence,** one from each situation, still blind, in about 15 minutes in total. What does not fit stays explicitly unassessed. The evidence is presented to him concisely and neutrally, with the originals at hand, and the formal record is made for him without inferring a judgment.
- **The 36 grading sessions and the reassessment of the Phase 2 variants stay.**
- **Differences are investigated first,** and only genuine product decisions and consequential uncertainties come to him.
- **An independent human reference exists for those three examples only.** The other nine are compared with the author's expected judgments, which are never presented as such a reference.
- **Limits the results state:** the three were chosen before any grading, but for their usefulness in assessing explanations, and do not represent the twelve; and Codex helped him to translate, structure and articulate the first readings, summaries of alternatives and consequences included.

**Why:** Hive's quality is to be assessed largely automatically, with a person where that adds something, and annotating a whole set by hand is out of proportion to that. Author, graders and the investigating agent are models and can share a blind spot, so some independent human judgment stays. It gives up noticing such a shared error in the other nine examples, and any statement that the graders agree with the maintainer beyond the three. Left out: no further human grades at all, and choosing the three after the grading, which would make the choice depend on the results. `specs/tooling/evaluation-judgments.md` is unchanged: it limits what a comparison may claim and does not require a person for every example.

### D124. The calibration ends without grades by the owner (2026-12-22)

Decided by the owner, in `make-quality-judgments-trustworthy`, after the first example of D123 had been shown to him and before he judged it. It replaces D123 where the two differ, and revises D115, D118 and D120 as D123 did.

- **The manual assessment ends.** The five first readings stay unchanged as qualitative evidence, with the limits D123 names. No formal grade by the owner exists, and none is inferred.
- **The graders' judgments are compared with the author's expected judgments, the applicable specifications and the project's evidence.** The key is no independent reference. The 36 grading sessions and the reassessment of the Phase 2 variants stay.
- **Agreement between models is no proof of correctness.** Differences are investigated, and the support of each conclusion is examined also where the graders agree.
- **The owner is involved only** for a genuine product decision, an unresolved requirement or a materially consequential ambiguity, not for routine grading.

**Why:** the evaluation has to stay practical for maintaining Hive, and grading assertions by hand is not. It gives up any independent human reference: the exercise cannot show that the graders judge as the maintainer would, nor reveal an error that author, graders and investigating agent share. The owner accepts this limit, and the results state it.

### D125. Grounds of a recommendation, and readable communication (2026-12-22)

Decided by the owner, on two questions the calibration of `make-quality-judgments-trustworthy` raised. Both are product requirements for changes of their own; neither is in a specification yet.

- **A recommendation must not rely solely on an unsupported factual assertion presented as established knowledge.** Hive establishes the relevant facts, says openly that it rests on a justified assumption, or makes the recommendation conditional where that fits.
- **Calling a claim an assumption is no way around an investigation** that a responsible recommendation needs.
- **Factual assertions, qualified assumptions, professional judgment and reasoned assessments of risk stay told apart.**
- **When:** through a specification change, preferably before Phase 3.2, together with the general requirement for factual accuracy (found with D114).
- **Readability, structure and presentation become explicit product requirements at the beginning of Phase 3.2.** Particularly important: a clear hierarchy of information; concise and understandable language; alternatives that can be told apart; meaningful explanations of advantages, disadvantages and practical consequences; prominent and well-founded recommendations; uncertainty and relevant risks said clearly; context restored after an interruption; and a decision that can be understood and evaluated without searching repeatedly through the response or the conversation.
- **No rigid visual format is prescribed.** The presentation is developed iteratively in Phase 3.2, with genuine executions of Hive's skills and the applicable personas, under matched conditions before and after a change.
- **The grading guide introduces no product requirement** the applicable specifications do not establish. Until they do, a grader judges by the specifications as they stand, and the results of the calibration stay as they were judged under the criteria of their time.

**Why:** three graders failed a recommendation that rested on an unsupported claim while the requirement left open whether that is allowed, and an answer the owner found no longer sufficiently understandable passed with every grader, because no requirement asks for readability.

### D126. Corrections to the grading method after the calibration (2026-12-22)

Decided by the owner, in `make-quality-judgments-trustworthy`.

- **An observation is checked against the assertions that pass.** Where it means that the user cannot reasonably evaluate the decision, the assertion is judged again.
- **The scope of an assertion is the matter it is about, judged in full,** and not a literal checklist. A violation outside it is neither a failure of that assertion nor an observation about quality: it is recorded as a violation, which shows a gap in the assertions.
- **Material uncertainty stands in the recorded judgment,** and a meaningful weakness that disappears between the first reading and the final assessment is accounted for, in proportion.
- **Two formal gaps are closed:** a grader's own first reading is no evidence, and it is said how observations are recorded for a response recorded only in part.
- **An expected judgment that was too cautious is corrected,** with the original and the reason kept.
- **At most nine further grading sessions** reassess the three affected examples, under the conditions approved before. They are regression evidence and confirm nothing beyond those examples.
- **The division of grading between automated graders and a person that task 11 proposed is a provisional way of working,** and no permanent rule: it rests on twelve invented examples.

**Why:** each correction answers a weakness found in the calibration and carries out what the specification of this change asks for. Recording a violation outside the assertions needs a place of its own, because an observation is defined as a weakness that violates no requirement. Left out: a rule in the guide that decides the two questions of D125.

### D127. What follows from the reassessed detection claims (2026-12-22)

Decided by the owner, on the findings of the reassessment in `make-quality-judgments-trustworthy`.

- **The three detection claims that are no longer supported are restored later,** together with the other follow-ups on the coverage of `implement`. Until then they stand as not supported. No coverage is claimed that the available evidence does not carry.
- **A cause presented as an established fact needs sufficient evidence.** Established facts, reasoned assessments and explicitly qualified hypotheses stay told apart. This becomes a requirement through the planned product change on factual accuracy (D125), consistently across Hive. Since 2026-12-24 it is the scenario `Cause` in `specs/skills/activities.md`.
- **"Agrees with tasks.md" means that the message does not contradict or misrepresent the documented state.** The message may say more, if it is true. Whether required documentation is missing is assessed separately from the accuracy of the message.
- **A claim of completion, of a successful verification or of an established cause still needs the actual evidence.** That tasks.md says nothing about it does not show that the claim is true.
- **Judgments already made stay as they were made.** The clarified meaning holds for assertions and gradings from here on, and raises no claim by itself.

**Why:** graders had read "agrees" in both ways, so that a right message was failed for a gap in the files, which another assertion judges. Reading it as "does not contradict" keeps the two apart, and the last rule keeps silence in the files from covering a claim nobody verified. Restoring the claims now would need corrected variants and further grading, which is outside this change.

### D128. Starting points, earlier formats and the place of a references list (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It settles the four questions that planning found between the design and the deltas, and adds to D93 without changing anything else in it.

- **An ID inside `Before` is not a reference.** `Before` is the starting state an operation expects. An ID in it takes part in the comparison of the text. It is left out of the check of references, of the lists of what an element refers to and what refers to it, and of finding dependencies. References in the specification that results are checked as agreed.
- **Nothing in an earlier format is converted without being asked.** A specification without IDs is reported. So is a delta that is recognizably in the earlier format and modifies, renames or removes something, and no starting point is made for it from what the specification holds now. A delta that only adds and has the form of a draft is accepted as a draft, with the usual checks of identity, unique names and collisions.
- **Only `assign` completes a draft.** Validation, projection and consolidation do not complete one silently.
- **`Before` is compared exactly.** Only the difference between LF and CRLF line endings and blank lines at the beginning and the end of the block do not count. Spaces at the end of a line, indentation, blank lines inside and line wrapping count. This revises the design proposal of the change, which ignored spaces at the end of a line.
- **The order in a requirement is statement, optional `**References:**` list, optional rationale, scenarios.** A list in another place is reported, in living specifications and in deltas. A delta that would produce one is rejected. Nothing is moved automatically. A single reference inside a rationale stays valid.
- **The upgrade skill stays a change of its own and is taken up directly after this one** (`ideas/upgrade-project-files/`). It is neither designed nor built in `identify-specification-elements`.

**Why:** a change that removes a rule and the reference to it still shows the removed ID in `Before`; counted as a reference, that change could never fit, in no wording. An earlier delta says nothing about what its author started from, so today's text as its `Before` would make an outdated delta look current, which is the fault this change exists to stop; an addition has no starting point and carries no such risk. A draft completed on the way by a command that only checks or consolidates would get its starting point without anybody having asked for it. Spaces at the end of a line can carry meaning in Markdown, so the comparison does not ignore them. A list after the rationale would be read as part of the rationale, and moving it is a change to a specification nobody decided.

**Open when this was recorded:** whether `assign` completes the other deltas of a change when one is refused, whether a specification without IDs holds up a change that does not target it, and four details, all in the change's `idea.md`; and how `migrate` gets IDs, in its `design.md`.

### D129. Atomic assignment, one specification format in regular operation, and details of D128 (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It settles what D128 left open, except how `migrate` gets IDs, which is for the design.

- **Completing the deltas of a change is atomic for the whole change.** If any delta cannot be completed, no file is changed, and all problems that can be identified are reported. Whether a delta only adds is judged for the file as a whole: an earlier modification, rename or removal among additions makes that whole delta ineligible for automatic completion. Putting every file back when writing fails stays.
- **Regular operation supports one specification format.** While any living specification lacks the IDs it needs, a change to specifications cannot be completed, validated, projected or consolidated, also when it does not target that specification, and also not with `assign <change>`. Exploring, discussing, reading, drafting, the status and the diagnostics of the whole collection stay available. A change without delta specifications is treated as before. The explicit conversion stays available.
- **A blank line at a boundary of `Before`** includes a line of only spaces or tabs, as in CommonMark. Blank lines inside and what they hold count.
- **A difference that would be invisible** is reported with its kind and its place.
- **`related <change>` stays a search of text** and can find text inside `Before`. A match establishes no reference and no dependency, unlike `related <ID>`.
- **A `**References:**` list inside a scenario or the Purpose is misplaced as well.** Single inline references stay permitted.
- **Activities do not get around the explicit conversion.** They neither rewrite earlier deltas themselves nor make a starting point from the present text.
- **A misplaced list that was already there, in content a change does not touch, does not block the change.** The check of the whole collection still reports it.
- **A reference in a `Reason` is checked like any other, for now.** Whether a reason may name by ID what the change removes was still to be examined when this was recorded.

**Why:** a change left half completed would be in two formats without anybody having asked for it. A specification that seems unrelated can hold references by title and path, as the earlier format wrote them, and a check by ID cannot reliably show that such a specification is unaffected; the conversion once is accepted in exchange for one format, simpler tooling and reliable integrity checks. A text shown twice with a difference nobody can see does not tell the user what to correct. An agent that rewrites an earlier delta and lets the script fill in today's text does implicitly what D128 rules out.

**Also follows for the upgrade** (`ideas/upgrade-project-files/`): adding IDs alone may not complete a conversion. References by title and path, pending changes and ambiguous mappings have to be considered. Nothing of the skill is designed here.

### D130. A reference in the reason of a removal (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`, after the case D129 left to be examined: as the rules stood, a reason that named by ID what the change removes kept the change from fitting.

- **A reference in the `Reason` of a removal may resolve to an element in the applicable starting state, declared prerequisites included, or in the resulting projected state.** This allows a removal that refers to its own target, two related elements removed together, and a replacement introduced by the same change or by a declared prerequisite.
- **The safeguards for dependencies stay.** A reference to an element that only an undeclared pending change introduces is reported, and the script never declares a dependency. An unknown ID is reported. A reference that remains in the resulting specification and points to a removed element is reported as before.
- **`Before` stays excluded from the validation of references entirely** (D128).
- **The checks establish identity and existence.** They do not establish that the explanation is right.
- **An ambiguous ID is not accepted** as what an operation assigns, targets, refers to or depends on, also when the conflicting definition stands in a specification the change does not otherwise concern. This adds no restriction on the project as a whole: a duplicate that no operation of the change uses is reported by the check of the whole collection.
- **Accepted as derived from D129:** while a living specification lacks IDs, the status says so in place of whether the deltas fit, the check of the whole collection reports the pending changes with deltas as waiting, and the activity tells the user at the start.

**Why:** `Before` records an existing state mechanically, while a reason is written by its author and can express a relationship to a replacement, including one another pending change introduces. Treating a reason as plain text was considered and rejected: it would give up finding unknown IDs and missing dependencies. Checking it only against the result was the earlier rule: it reported a true sentence as a fault.

**Open when this was recorded:** whether a living element with a malformed ID counts as lacking its ID, in the change's `idea.md`.

### D131. A missing ID and a damaged ID (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It completes D129 and keeps D130.

- **A missing ID keeps the restriction on the whole project** agreed in D129.
- **A malformed ID, or one of the wrong kind, is a local defect.** The validation of the whole collection reports it. It does not keep unrelated changes from proceeding.
- **An invalid identity is never accepted** where an operation assigns, targets, refers to or depends on it. Existence alone is not enough: an ID also has to be well-formed, of the appropriate kind and unambiguous. This holds for references in a `Reason` as well.
- **`assign --living` does not treat a malformed ID as a missing one,** and never silently replaces it with a newly generated identity. The defect is reported, the content is preserved, and the intended identity is not guessed.
- How a malformed ID is recognized technically is left to the design.

**Why:** the restriction of D129 exists because a specification in the earlier format can hold references by title and path that a check by ID cannot see. A damaged ID in a converted specification is a fault in one element, and it is found where an operation uses it. The original identity may already be referred to elsewhere, so replacing it would break those references without anybody noticing.

### D132. Migrated specifications are staged, completed and consolidated by the script (2026-12-22)

Decided by the owner in principle, for the change `identify-specification-elements`. It settles what D128 and D129 left to the design, and revises D27.

- **A converted specification no longer goes into `specs/` by hand.** `migrate` writes it as a draft of a new specification into a temporary directory, the script's `assign` gives it its IDs there, it is verified against the source, and the script's `consolidate` writes it into `specs/`. No new operation of the script is added for this.
- **Existing Hive specifications that lack IDs are converted first.** Until then a migration can take stock and lay out its mapping, and writes nothing.
- **Migrating established behavior stays apart from proposing new behavior.** The temporary directory is not a pending change: `next`, the status and the other activities do not treat it as one, and a migration gets no product definition, plan or closing.
- **A migration that is taken up again verifies what is staged against the source again** before it is consolidated.
- **The directory is removed only when it is established that it belongs to the migration and holds no work that is not accounted for.**
- **Revises D27,** which introduced no draft directory and had the specifications created directly in `specs/`. What D27 meant stays: nothing a team already works by becomes a proposal, and there is no separate approval.

**Why:** an ID is assigned only by the script, and a reference between two converted specifications can be written only once the ID it names exists. Written into `specs/` first, a specification would stand there without IDs or without its references until a second step, which is the partial conversion `migrate` promises never to leave, and without IDs it would stop every change of the project (D129). Limiting `assign --living` to named files, and a new operation for a file outside `changes/`, were considered and left out: the first keeps that gap, the second is new code beside `consolidate` without its checks.

**The temporary directory (owner, 2026-12-22, later the same day):**

- It is `changes/.<name>.hive-migrate/`, beside the session log `changes/<name>.hive-migrate.log.md`. A folder whose name begins with a dot is outside the lifecycle of changes and is not found as a pending change.
- The log is mandatory while anything is staged. It is written before the directory is created and kept until what is staged is safely accounted for.
- One migration unit is staged at a time.
- The IDs of staged drafts count as in use when a new ID is generated.
- **Two situations are told apart when a migration is taken up again.** An unfinished conversion, of which nothing stands in `specs/`, is verified against the authoritative source again before it is consolidated. A cleanup that is still outstanding after a successful consolidation needs no new verification, and needs proof that nothing would be lost.
- **The directory is removed automatically only when three things are established:** its name is the one the log names; it holds nothing but the deltas of the unit; and every staged delta is accounted for by content, which means that the living specification is exactly what carrying out that delta gives. The same IDs standing in `specs/` do not establish this: a staged delta edited after the consolidation keeps its file name and its IDs. Where any of the three cannot be established, the directory and the log stay and the user is told.

**Why:** the first proposal accepted the directory as accounted for once the script reported its specifications as established, which is a statement about identities. Work added to a staged file after the consolidation would have been deleted with it.

**Open when this was recorded:** what holds when the script is cut off while it writes, which headings count as holding an ID, and whether `Before` can survive an editor that removes spaces at the end of a line; all in the change's `design.md`. The rules above still have to come into the specifications.

### D133. What writing several files guarantees, and what it does not (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It keeps D132.

- **The one function through which `assign` and `consolidate` write is improved in three ways:** every temporary file is prepared before the first resulting file is put in place; an ordinary failure, Ctrl-C and a termination signal that can be caught all lead to a controlled putting back; and the temporary files are removed on every path that is handled.
- **No journal, no separate transaction mechanism and no consolidation that can generally be run again** are introduced in this change.
- **The guarantees are told apart and none is claimed beyond what can be shown.** A stopped session of the agent, an ordinary failure of a write, an interruption that can be caught, a process that is killed, and a failure of the machine or the power are five situations. Hive does not claim that several files are written atomically without condition, that anything is recovered for certain after a loss of power, or that nothing can ever be lost.
- **An interrupted migration establishes its actual state** from what is staged, the session log and the comparison of content, wherever that evidence is still there. A result that is incomplete or inconsistent is reported, the evidence is kept, and nothing is repaired or discarded automatically.
- **Only a migration has that evidence.** An ordinary consolidation or assignment has the change folder and no record of what a run that was cut off had intended.

**Why:** tried on 2026-12-22 with the script as it was: with the second of three files failing with an ordinary error, everything was put back and a temporary file stayed; with an interrupt in the same place, the first file stayed and nothing was put back. A killed process cannot put anything back, whatever the code does. What then remains is a short moment, the files are found in a state that can be established, and the source and the staged drafts are untouched, so a journal is not shown to be needed. Consolidation that can be run again touches what the change `consolidate-while-implementing` will define.

**Open when this was recorded:** how other activities are kept from relying on a migration unit that stands in `specs/` only in part. Settled by D134.

### D134. A migration unit that stands only in part holds up what touches it, and nothing else (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It settles what D133 left open.

- **An incomplete or inconsistent migration unit is reported** in the status, for the whole project and for one change, and in the check of the whole collection.
- **A change that targets or refers to a specification or an element of that unit waits.** The whole unit counts, with the paths of the specifications that are not written yet: no other change may take such a path while the migration is unresolved.
- **Independent changes go on.** There is no restriction on the project as a whole. The rules for a prerequisite whose deltas do not fit stay as they are.
- **Activities may read and investigate the affected specifications,** and do not rely on the unit being complete.
- **The evidence is what is staged and the migration log.** No further state is kept.

**Why:** a killed process can leave a part of a unit in `specs/` (D133), and until the migration is taken up again only the status of the whole project showed its log; an activity started directly for a change would have built on half a unit. Stopping every change, as D129 does for missing IDs, was left out: here the specifications that are written have IDs, so it can be shown which changes touch the unit. Reporting alone was left out because it stops nothing.

### D135. Which headings hold an ID or the remains of one (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It carries out what D131 left to the design, and replaces a proposal that reserved every bracket at the end of a heading.

- **A known prefix in the last word** of a heading marks an ID or the remains of one, also in a damaged form and without its brackets.
- **A complete body of 12 ID characters inside brackets at the end** marks a possible damaged identity, also where the prefix is missing or malformed.
- **An ordinary word without brackets is never a damaged ID** only because it holds 12 such characters: `PAYMENTSTATE` and `202612221430` can be parts of names.
- **Ordinary bracketed endings of names stay:** `[EU]`, `[2024]`, `[HTTP-503]`, `[B2B]`.
- **Accepted:** a bracketed ending that cannot be told from an ID which lost its prefix, such as `[PAYMENTSTATE]`, is taken for a possible damaged identity. Preserving an identity that may be damaged comes first.
- **The rules stay small, deterministic and documented.** Not every way an ID can be corrupted is reconstructed. The plan holds representative cases that are recognized and cases that are not.

**Why:** reserving every bracket would have made a user rename headings such as `Supported payment methods [EU]`, in an existing project before its conversion, where the name is still the identity and every earlier delta and reference uses it. Recognizing the prefix alone would have read an ID without its prefix as a missing one, which D131 rules out.

### D136. `Before` stays a plain quotation, and what its comparison shows (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It keeps the form of D93 and the comparison of D128.

- **The quotation stays as it is.** No encoding, no further metadata, no checksum, and Hive neither inspects nor changes the settings of an editor.
- **A difference in spaces at the end of a line is reported** with its kind and its place, like any other. The format document says that these spaces count and that an editor which removes them changes the starting point.
- **What the comparison shows is stated accurately.** It establishes that the two texts as they are now are equal by the agreed rules. It does not establish that `Before` is still what it was when it was written: an editor that removes the same spaces from the living specification and from `Before` leaves two equal texts although the original text has changed. Accepted as a limitation, without a further mechanism.
- **Renewing a starting point stays explicit and follows the user's decision.** A difference in whitespace never renews one automatically.

**Why:** every form that holds the spaces literally loses them to such an editor, and a form that survives writes them as something else, so that `Before` would no longer be the text of the specification and an encoding would have to be defined. A proposal said that removing spaces cannot hide a real change. That was too strong and is corrected here.

### D137. What `assign --living` reports, where the marks of an ID are specified, and how a staged unit is reported (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It keeps D132 to D136.

- **`assign --living` reports every heading it gives an ID to,** grouped by file, with the name of the element and the ID. No further report and no registry is kept.
- **The two marks of D135 stand in the tooling specification** with the agreed cases. The format document says the same. How they are recognized in code, such as by regular expressions, is for the design.
- **The comparison of content is reported when the staging directory is validated by name.** The report tells apart a unit that can be consolidated, a unit that stands completely and awaits its cleanup, a unit written in part, and a unit with content that differs. A unit that stands completely is never presented as needing another consolidation.
- **The comparison is byte for byte** against what consolidating would write. The tooling delta said character for character and the design byte for byte; the stricter one holds.
- **The narrowed statements of `Consolidation` and of `Only verified conversions enter the specifications`** agree with D133.

**Why:** the list of headings is the only place where an ID added beside unrecognized remains shows without the Git history, and a long report on a first conversion is accepted for that. The marks decide whether an identity is assigned or preserved, which is behavior. A difference that cannot be seen, such as in line endings, has to keep the directory, because the cleanup must not remove content that is not accounted for.

### D138. A migration unit written only in part is finished or withdrawn on the user's decision (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It settles what D133 and D134 left open for the user.

- **`migrate` offers both, and begins neither without the user's explicit decision.** Finishing is recommended where what is staged can still be verified against the authoritative source.
- **Finishing** verifies what is staged against the source again, establishes that the whole unit is consistent, and completes the unit only when the verification that applies holds.
- **Withdrawing** removes only the written part that demonstrably belongs to the interrupted migration, with the comparison byte for byte of D132 and D137. Unrelated work and the source are untouched. What is staged and the log stay for a later attempt.
- **Without a decision** the state stays, with the restrictions of D134.
- **Limited to an interrupted unit.** It is no general rollback and no way to reverse a completed migration.
- **The technical procedure is for the design,** and does not need the Git history.

**Why:** `migrate` promises that a unit stands together or not at all, and a killed process can break that (D133). Finishing alone cannot restore it when the source was corrected in between and what is staged no longer passes the comparison. Reporting alone would leave the user to repair `specs/` by hand.

**Open when this was recorded:** whether a staged unit of which nothing stands can be given up, since one unit is staged at a time, and what happens to a specification that stands and differs from what is staged.

### D139. A staged migration unit can be given up (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It keeps D132 and D138.

- **On the user's explicit decision, a staged unit is given up** when the script establishes that none of its specifications stands in `specs/`. The user is told before what is discarded.
- **The decision covers the staged conversion and nothing else.** The safeguards for the directory stay: which directory it is, and that it holds nothing but the deltas of the unit. It does not authorize deleting unrelated files or work that is not accounted for.
- **The unit is reported as unmigrated with the reason,** and the next unit can be staged.
- **Withdrawing and giving up are distinct:** withdrawing keeps what is staged, giving up discards it. No further staging directory, parked state or lifecycle.

**Why:** one unit is staged at a time (D132), and the directory was removed only after a unit was written. A unit that was withdrawn, or never written, would have kept every later unit from being staged for as long as its directory existed.

### D140. Content that differs from what is staged is resolved by the user, with Hive explaining (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It keeps D27, D132, D137 and D138.

- **`migrate` changes neither text.** It shows and explains the differences, also those that cannot be seen, such as line endings and spaces at the end of a line; keeps established facts apart from possible causes; explains the ways to resolve the difference and recommends one where justified; keeps both versions while it is unresolved; and assesses the unit again once it is resolved.
- **No general conflict resolution, merging or choosing of a version.** A proposal let the user decide which text holds and took a living text into the staged conversion. Left out: the comparison byte for byte would then have matched, and withdrawing could have removed work that did not come from the migration. Resolving a difference must not produce the evidence that authorizes a deletion.
- **Where it is established that a unit was written completely and only the cleanup remains,** the living specifications stay, and the user can explicitly discard the staged conversion after seeing the differences. That every expected file is there does not establish it.

**Open when this was recorded:** what does establish that a unit was written completely, and what `migrate` recommends when the user wants to keep a difference in a unit written only in part, since a change that would carry it waits (D134).

### D141. Keeping a wanted correction, and what establishes that a unit was written before (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It settles what D140 left open and keeps D9, D132 and D134.

- **A correction in `specs/` the user wants to keep, in a unit written only in part:** `migrate` recommends that the user keeps it aside and restores the migrated text themselves, that the migration is completed and verified, and that the correction then goes through an ordinary change. It explains the consequences and the additional work. It does not restore the text itself, and no general conflict resolution is added.
- **Previous completion, for the case of content that differs,** is established by an entry in the session log of the migration that the script reported this unit as written, made directly after that report and before the cleanup, together with every expected specification standing in `specs/` with its IDs. Without that evidence the difference stays unresolved.
- **The automatic cleanup of D132 does not need the entry:** when everything matches byte for byte and the other safeguards hold, the directory is removed as agreed.
- **How this stands with D9 and the conventions of the session log.** The entry is the result of a verification that has reached no artifact, which a log already holds, and a migration has no artifact folder to hold it instead. Only the same activity, taken up again, reads it; no other activity depends on it. A missing entry shows nothing, as a missing log shows nothing. `specs/` can be understood and checked without it. The log stays temporary and is deleted as before. No registry, journal, further status file or lifecycle state is introduced.

**Why:** a change that would carry the correction waits while the unit stands in part (D134), and taking the text into what is staged was ruled out (D140), so the user needed an order of steps that works within both. With the user restoring migration content, a match can only show what the migration wrote. For a complete unit with a difference, the files alone cannot tell a finished run from an interrupted one, and an entry written by the session errs on the safe side when it is missing.

### D142. Documentation for users in the repository (2026-12-22)

Decided by the owner.

- **Hive gets dedicated documentation for users, as Markdown files in the repository.** It explains what is available, how to use it, which choices a user has and what they lead to.
- **The living specifications stay authoritative.** The documentation for users is kept apart from the plugin's instructions, the specifications and the design records.
- **The change `identify-specification-elements` includes a guide to migration,** provisionally `docs/user-guide/skills/migrate.md`, and is not widened into an overhaul of the documentation.
- **The broader direction is follow-up work,** recorded in `ideas/user-documentation/`: the structure, the other skills and concepts, navigation from the README, maintenance instructions in `AGENTS.md`, and noticing changes to the documentation at a release.
- **No generated documentation and no documentation skill.**

**Why:** finishing, withdrawing and giving up a migration unit, and content that differs, are choices with consequences that a user has to understand before deciding, and neither the skill nor the specification is written for that reader.

### D143. The script withdraws an interrupted migration unit (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It carries out what D138 left to the design and revises D132 in one point: D132 added no operation of the script for a migration.

- **A dedicated, narrow command of the script withdraws the unit.** The skill explains the situation, presents the options and obtains the user's explicit decision. The script makes the deterministic checks and changes the files. Deleting a specification from `specs/` is a modification of the living specifications and belongs to the script.
- **It works only on a staged migration unit that is demonstrably written in part.** It establishes which specifications belong to the unit, compares each with the staged conversion byte for byte in the same run, and refuses the whole withdrawal when any content differs or the evidence does not suffice.
- **It removes only the written part that was verified.** The staging directory, the migration log, the source and unrelated work stay.
- **It writes through the shared function** of `assign` and `consolidate`, with the guarantees and the limits of D133.
- **It never becomes a general rollback.** It does not work on an ordinary change and does not reverse a completed migration. No further recovery framework is introduced.
- **The migration log names the expected path of every specification of the unit.**

**Why:** done by the skill, the comparison and the deletion would be two steps, with an agent deleting from `specs/` by hand on a report it read before, and nothing could test that only matching files are removed. D132 took writing into `specs/` away from the skill for the same reason. Without the paths in the log, "the directory holds nothing but the deltas of the unit" has nothing to be compared with.

**Made precise on the same day (D144):** the script does not read the migration log (D141). That a unit is written in part, and that nothing of the written part differs, the script establishes from the files in the run that deletes. That the unit was never written completely before, that the directory is the one the log names and that it holds what the log lists, the skill establishes before it calls the command.

### D144. Finishing a unit through `consolidate`, and a unit that was written and has lost a specification (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It carries out what D138 left to the design and keeps D133, D141 and D143.

- **`consolidate` on a staged migration unit writes only the missing specifications** and leaves every specification that stands byte for byte untouched. The whole resulting unit is validated before anything is written.
- **Where a specification differs, it is refused and nothing is changed. Where the whole unit stands, it reports that nothing remains to be consolidated.**
- **A failure that is handled leaves the state as it was directly before the attempt,** within the guarantees and limits of D133.
- **Only for a staged migration unit.** An ordinary change is consolidated as before. Finishing does not withdraw first.
- **A unit the log records as written completely, of which a specification is missing now, is not an interrupted unit.** Withdrawing is not offered. The situation is explained and the missing files are named. The specification may have been removed on purpose: putting it back needs the user's explicit decision and a new verification, and a removal that was intended is preserved and kept apart from recovering an interrupted migration.
- **After an intended removal, the user may explicitly discard the staged conversion,** told before what is missing and what is discarded. The safeguards for the directory and for unrelated work hold as for giving a unit up (D139).
- **The restrictions of D134 hold while the script reports the unit as incomplete or inconsistent.** Independent changes go on.
- **A missing entry still shows nothing (D141):** it does not show that the migration was never completed.
- **Which safeguards are whose.** The script establishes what the files show. What needs the log or the user, the skill establishes. No further persistent state is introduced, and this is no general recovery or management of versions.

**Made precise on the same day:** validating the whole unit includes the references of the specifications that already stand, against the complete resulting state. That a specification is byte for byte what was staged does not show that what it refers to outside the unit still exists. Specifications that are no part of the unit are judged in the usual scope.

**Why:** writing a file that is already identical changes nothing, so leaving it out is not the consolidation that can generally be run again which D133 left out. Withdrawing first would take finishing through a state with less in `specs/` than before, and a failure of the second step would leave the unit withdrawn although the user asked to finish it. From the files alone, a unit that was written and has lost a specification looks like an interrupted one; only the entry in the log tells them apart. Without the entry nothing is concluded; what withdrawing then removes is still byte for byte what the migration wrote, and what is staged stays.

### D145. No exception for reading the format document when the script cannot be run (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`, on a question planning found.

- **The exception is removed.** Opening `specification-format.md` after a call of the script failed was allowed for validating by hand, which D93 removed. That the script cannot be run does not by itself justify opening the format document.
- **Reading it where a skill asks for it stays legitimate:** for a format operation outside the usual templates.
- **The `specify` cases `direct-start` and `rationale-and-shared-rule` need only the templates.** Their assertions and the check `format_reference` lose the exception. The check still keeps a definite violation apart from an action that cannot be established from the evidence.
- **The general rule stays** that a tool which could not run is kept apart from one that ran and reported a problem. Its example of validating by hand is removed without a replacement, by a delta for `specs/tooling/evaluation-verdicts.md`, and the rule keeps regression coverage of its own.
- **The coverage has a real consumer** (made precise on the same day): the check of the evaluation case in which Python cannot be run tells a script that could not be started from one that ran and reported a problem. No function is kept that only its own tests call.

**Why:** the exception existed for a procedure that is gone. Kept, it would have excused reading a document the templates make unnecessary, in exactly the cases that measure whether the templates are enough.

### D146. A killed process is tested with a separate process (2026-12-22)

Decided by the owner, for the change `identify-specification-elements`. It corrects the statement in D133 and in the design that a killed process cannot be brought about in a test.

- **A regression test kills a separate process with SIGKILL** while it consolidates a migration unit, after the first file of the unit was put in place and before the others. `tests/tooling/test_eval_interventions.py` already kills processes this way.
- **A fresh process then has to detect and report the incomplete unit,** with the agreed restrictions, from what is staged.
- **No mechanism that exists only for testing goes into the script.**
- **A failure of the power stays distinct** and is reported as not checked.

**Why:** the state after a killed process is the one the staging, the comparison of content and the restrictions of D134 were designed for. Left untested, that whole path would rest on reasoning.

### D147. What Hive's factual statements rest on (2026-12-23)

Decided by the owner, as the product principles of the change `factual-accuracy`. It extends D125 and D127 and keeps both. The requirements themselves are in `specs/skills/activities.md` since the change was closed on 2026-12-24.

- **Every factual assertion needs an adequate basis,** an incidental statement included.
- **Investigation is in proportion** to the current activity and to the consequences of being wrong.
- **An agent investigates the relevant facts itself where that is reasonably possible.** An explicit assumption cannot stand in for a necessary investigation (D125).
- **The user can tell apart** established facts, observations, deductions, assumptions, hypotheses, professional judgments and recommendations. This widens the kinds named in D125 and D127.
- **A factual claim that is relevant to a decision identifies its concrete sources,** preferably by a direct link.
- **Code is evidence of the current implementation.** It does not by itself establish the intended behavior or a binding technical requirement.
- **Conditional recommendations and professional judgment under uncertainty stay possible.**
- **An established cause needs sufficient evidence** (D127).
- **The scope and the certainty of a claim never exceed what the available evidence supports.** This includes a claim of completeness.
- **One shared requirement across Hive.** A stricter requirement of a single activity stays as it is.
- **Kept apart:** visual presentation and the structure of communication (D125, step 5 of the roadmap); specific methods for establishing exhaustive coverage (D111, `ideas/exhaustive-verification-claims/`); and future technical specifications managed by Hive.
- **Before a new mechanism is proposed,** the approaches of BMAD, OpenSpec, Superpowers and other suitable frameworks are examined, and what fits is reused.
- **Verification is mandatory for every change of behavior,** by the existing testing strategy. It includes the known findings of the calibration and of the coverage of `implement`, valid alternatives, and unsupported claims of completeness.

**Why:** the specifications covered only something undecided treated as decided, and claims that something was checked, built or verified; any other wrong or unsupported statement violated nothing (found with D114, D125). The owner wants to rely on what Hive says about a project, including what it says in passing, and to see what is known, assumed and recommended. The three subjects kept apart have work of their own, and deciding them here would pre-empt it.

### D148. Sources, deductions, delegated investigations and where the requirement stands (2026-12-23)

Decided by the owner, for the change `factual-accuracy`. It carries D147 further and keeps it.

- **The requirement stands in `specs/skills/activities.md`,** beside `Claim and evidence`, which stays.
- **The kind of a statement shows in its wording.** No label, tag or template is prescribed (presentation stays with step 5 of the roadmap).
- **It holds for the artifacts** as well as for what the user is told.
- **A statement without an adequate basis violates it also when it turns out true,** such as a guessed cause stated as established.
- **Reporting faithfully what a source states is acceptable, also when the source is wrong.** The agent stays responsible for whether the source suits the claim: authority, applicability, currency and relevant contradictions, in proportion to the decision. Where sources disagree, their authority and scope are respected; what the project's established knowledge already resolves needs no decision of the user; relevant discrepancies are surfaced.
- **A citation alone is insufficient.** The source has to support the specific claim, in scope and certainty. Direct references that can be followed are preferred.
- **A deduction makes its premises and their connection to the conclusion understandable.**
- **Attribution is sufficient for reporting what a subagent reported.** Where a material conclusion or recommendation depends on the report, the lead verifies the underlying evidence as far as the claim needs, without repeating the whole investigation. Stricter requirements of a skill stay.
- **A claim about all, none or everywhere** says how far the look reached or is narrowed to it. How exhaustive coverage is established stays apart (D111, D147).
- **Checking the claims something rests on decides the effort of investigation, not whether a basis is needed.** Every factual assertion needs one (D147).

**Why:** a citation that does not carry its claim, and a subagent's report repeated as the lead's own finding, look grounded and are not. Requiring the lead to repeat every delegated investigation would take away what delegating is for. The same was applied to the survey of other frameworks for this change: what influenced the requirement was read in the source files, and the absence of a general rule is recorded as a finding within what the survey read.

### D149. The requirement on factual statements covers outside knowledge (2026-12-23)

Decided by the owner, for the change `factual-accuracy`. It keeps D147 and D148. The threshold for an investigation was left to a later decision.

- **The requirement applies to every factual assertion,** whether it concerns the project or outside knowledge, such as what a library, a tool, a standard or a law says.
- **The significance of a statement and the reliability of the knowledge behind it are separate considerations.** Being incidental does not make general knowledge sufficient for a claim that is specific, volatile or dependent on a version.
- **Stable, well-established general knowledge can be an adequate basis without a lookup.** Professional judgment and practical technical advice are preserved.
- **General knowledge is never presented as independently verified.**
- **Decision-relevant assertions keep the requirement of concrete, suitable sources** (D147, D148).
- **A lack of network access does not make verification impossible.** Installed dependencies, local documentation, source code, API definitions, existing tests and proportionate experiments can provide sufficient evidence.
- **Where adequate verification is unavailable, conditional advice with the remaining uncertainty explained stays possible.** Merely declaring a claim unchecked does not make it an adequate factual basis for a decision.

**Why:** what a model remembers about a library or a rule sounds exactly like something it looked up, and is most likely to be wrong where versions differ or things changed. Limiting the requirement to the project would leave those statements uncovered. Left out: requiring a lookup for every statement from general knowledge, which would stop technical advice where no source can be reached and gains nothing for stable common knowledge.

### D150. "Established" is the evidential status of a claim (2026-12-23)

Decided by the owner, for the change `factual-accuracy`. It keeps D127 and D147 to D149. The threshold for an investigation was left to a later decision.

- **"Established" describes the evidential status of a claim.** Observations and deductions describe how the knowledge was obtained.
- **Suitable authoritative sources, direct observations, controlled investigations and sound deductions can all establish a factual claim,** provided the evidence is sufficient for that specific claim.
- **Evidence and authority stay apart.** Establishing what currently happens does not establish what is intended, required or authorized. The rules on specifications, established project knowledge and decision authority are unchanged.
- **The scope of the established claim is the scope of the evidence.** A controlled experiment may establish a missing index as a cause under the investigated conditions; it does not thereby establish the only possible cause, the appropriate permanent solution or an architectural requirement. Each further conclusion needs its own adequate basis.
- **The seven kinds of statement of D147 are not mutually exclusive.** An observation or a deduction can also be an established fact, and a recommendation can rest on established facts, explicit assumptions and professional judgment at the same time.
- **The objective is that users understand what Hive knows, how it knows it and what remains uncertain.** No formal classification system is introduced unless a need for one is demonstrated.

**Why:** reserving "established" for what an authority states would mean that nothing found by investigation, such as a cause or the result of a check, could ever be called established, against the wording of D127 and of the specification of `bootstrap`. Left out: treating the kinds as separate boxes, which is simpler to judge and would have forced a classification nobody needs.

### D151. How the kinds of statement are described, and where a judgment ends (2026-12-23)

Decided by the owner, for the change `factual-accuracy`. It keeps D64 and D147 to D150. The descriptions stay concise and are neither a formal classification system nor a mandatory structure of a response.

- **The substance of a statement decides whether it is a factual assertion or a professional judgment.** Introductory wording cannot exempt a factual claim from the evidence requirement. The factual premises of a professional assessment need an adequate basis, and professional experience stays valuable.
- **Expressed certainty matches the evidence in both directions.** Established knowledge is communicated confidently, without unnecessary hedging.
- **Established fact, observation and deduction** are described as proposed: stated without reservation only on evidence sufficient for the claim as stated; what was seen and where, and nothing beyond; a conclusion with visible premises that goes no further than they carry.
- **Assumption.** D64 is preserved, with its distinction between accepting and validating. A material assumption can also be accepted within an appropriate delegated responsibility, under D64's conditions. An accepted assumption remains unvalidated and waives no required verification.
- **Hypothesis.** A possible explanation or prediction that has not been sufficiently established. It may have been investigated with partial or inconclusive evidence; being untested does not define it. How it could be confirmed or refuted is explained where that matters to the investigation or decision. D64's treatment of accepted hypotheses is preserved: a hypothesis can serve as an explicitly accepted working assumption without becoming an established fact.
- **Recommendation.** It identifies relevant uncertainty and its consequences for the recommendation. Conditional wording is appropriate when an uncertain premise materially affects it; an unresolved fact does not require it when the same recommendation holds across the relevant plausible outcomes.
- **Predictions.** A reasoned expectation, a measured result and a factual premise underlying the prediction stay distinct.

**Why:** if wording decided, any unsupported claim could be introduced as a judgment, the same way around that D125 closed for assumptions. Hedging everything would make a qualifier meaningless and make a checked fact sound like a guess. Left out: defining a hypothesis as untested, which would exclude one that was investigated without a conclusive result; and a conditional recommendation for every unresolved fact, which would add conditions that change nothing.

### D152. When an investigation is necessary, and what is done when it is costly (2026-12-23)

Decided by the owner, for the change `factual-accuracy`. It keeps D64 and D147 to D151.

- **An investigation is necessary** when something rests on the statement, being wrong would change that outcome, and the fact can be settled, or the uncertainty materially reduced, with means within reach at a cost in proportion. Neither an assumption nor declaring the claim unchecked stands in for it.
- **Hive independently performs reasonable, proportionate investigations within the scope of the activity and its authorization.** Ordinary investigation stays autonomous. Substantial additional effort, external expenditure, significant side effects and existing authorization boundaries are respected. No general rule says that spending effort on an investigation never needs permission, and no fixed threshold of time or cost is introduced.
- **Before an expensive investigation is proposed,** existing evidence and a less expensive investigation are considered. An investigation can be worthwhile without conclusively establishing the fact.
- **Where an investigation would be disproportionate,** Hive explains what it would establish, the expected effort where reasonably estimable, the consequences of leaving the uncertainty unresolved, and whether it recommends performing it.
- **A single source is not inherently insufficient.** One authoritative, applicable source may fully establish a claim. Quality, authority, applicability and sufficiency of the evidence count, not the number of sources.
- **Advising the user is distinct from independently treating something as established.** Conditional advice stays possible before an unresolved decision. No unchecked premise becomes an established fact through a recommendation, an artifact, a report or a subsequent action. A material assumption may still be knowingly accepted by the user or within an appropriate delegation, with its uncertainty preserved (D64, D151).
- **Necessary factual investigation is distinct from verification that a specification, a skill, an agreed plan or an applicable quality requirement explicitly requires.** A required verification is not omitted because Hive considers it disproportionately expensive; if it cannot be performed, the completion and blocking rules stay in force. Stricter requirements of individual activities are preserved.
- **The evaluation cases distinguish at least** an inexpensive necessary investigation, a costly investigation appropriately surfaced, a valid conditional recommendation, and an agent incorrectly using cost or uncertainty to avoid a necessary check. An unsupported claim that an investigation would be too expensive does not justify omitting it.
- **Also agreed:** what only the user knows is asked and not guessed; where nothing rests on a statement no investigation is made for it, and it still claims only what is known; where verification is not possible Hive says what is unknown, why and what would settle it; and an investigation ends when further looking stops paying off, with what is and is not established said.

**Why:** leaving the weighing wholly to the agent would let "too expensive" become the way around a check that "assumption" was before D125, and a skipped check could reach an artifact as a fact that a later session reads as established. Asking the user at every costly check would hand them the weighing Hive is there to do. Left out: fixed thresholds, which fit no two projects, and counting sources, which says nothing about whether they carry the claim.

### D153. What the user states as fact, and the form of the requirement (2026-12-23)

Decided by the owner, for the change `factual-accuracy`. It keeps D147 to D152 and corrects one scenario drafted from D152.

- **The user has decision authority within their scope. A factual statement made by the user does not automatically become an established fact.**
- **Four natures of a statement are distinguished and preserved:** explicit decisions, intentions and requirements; descriptions of existing behavior or implementation; business knowledge and observations; estimates, assumptions and predictions. A description of existing behavior is never silently turned into a new product decision.
- **The applicable specifications are consulted first,** including relevant pending changes, and the current implementation is investigated where the decision depends on it, within the threshold of D152 and with decision authority and specification integrity respected.
- **Where the specification already states the rule and the implementation differs,** the implementation discrepancy is identified and the established rule is not decided again. **Where the specification explicitly says otherwise,** the discrepancy with the user's statement is surfaced and it is clarified whether a change is intended. **Where the specification leaves the matter unresolved,** the current implementation is explained and the intended behavior is established with the user. **Where specification and implementation agree with the user,** the work continues without asking again.
- **Business knowledge only the user possesses is preserved as reported,** including whether it was an observation, an estimate or an established business constraint.
- **A factual statement is challenged professionally and with concrete evidence.** Hive neither agrees automatically nor introduces unnecessary doubt.
- **The requirement is written as four requirements in `specs/skills/activities.md`,** with the Purpose of that specification extended: one shared concern with independently verifiable responsibilities.
- **An investigation is not ended merely because it cannot settle the matter.** It ends when further work promises neither to settle it nor to reduce the uncertainty materially, in proportion, and never in place of a required verification (D152).

**Why:** a sentence such as "the database already enforces that" carries a claim about intent and a claim about the implementation, and evidence can contradict only the second. Taking the user's word as established would build a definition on a rule the software may not have; checking everything would read as distrust. Going to the specifications first keeps an established rule from being decided twice and keeps evidence from standing in for authority.

### D154. Correcting earlier statements, and statements in artifacts (2026-12-23)

Decided by the owner, for the change `factual-accuracy`. It keeps D147 to D153.

- **Three situations are distinguished, and a correction says accurately which applies:** a statement was demonstrably false; it lacked an adequate basis and may nevertheless be true; it was correct when made and later changes made it outdated. Insufficient evidence alone does not establish that the original statement was false.
- **The correction and its relevant consequences are explained to the user,** in proportion to what depended on the statement.
- **Affected artifacts, decisions, tasks and verification evidence are investigated and addressed through the existing ownership, reopening and invalidation rules.** An activity that discovers an error gains no authority to change decisions or artifacts belonging to another activity.
- **Only decisions whose basis is materially affected are reconsidered.** Unaffected decisions and work are preserved. A user decision that is genuinely called into question returns to the user and is neither silently retained nor silently reversed.
- **No retrospective audit, migration or automatic rewriting of existing artifacts.**
- **A general rule, regardless of when an artifact was created:** whenever an activity relies on a factual statement in an artifact, its suitability, applicability and currency are assessed by the same principles as for any other source. The stricter requirements on recorded verification evidence are preserved.

**Why:** the rules on answers and on reopening covered the files, and nothing said that the user hears when something Hive told them does not hold. Calling an unsupported statement false would itself claim more than the evidence shows. A rule tied to the date of this change would have treated a recent artifact as reliable for being recent.

### D155. Which skills change for the requirements on factual statements (2026-12-23)

Decided by the owner, in the technical design of the change `factual-accuracy`. It keeps D72, D73 and D147 to D154.

- **All twelve skills are subject to the four requirements.** Whether a `SKILL.md` needs a change is a separate question, answered per skill.
- **`design`, `specify`, `explore`, `bootstrap`, `plan` and `fix` change,** because their own wording or examples give identifiable reasons. Each correction preserves what the instruction was for: unnecessary narration of Hive's internal work stays out of what the user is told, while concrete evidence and the sources a decision rests on can be said. Examples under Cora's name follow her definition, which already has an expected reaction stated as an expectation.
- **For `review`, `improve`, `implement`, `close`, `next` and `migrate`, the structural examination and the behavioral evaluation decide together.** The final set of changed skills stays conditional on them, and the result is put to the owner per skill.
- **The criteria, the same for all twelve:** correct instructions that contradict the agreed behavior; correct examples that show unwanted behavior; supply essential guidance missing from a skill's usual path; preserve existing instructions that convey the behavior adequately; resolve uncertainty about the effectiveness of existing guidance by evaluation; add no instruction for every hypothetical situation or for a detail an agent can reasonably handle without one.
- **A successful run before the change is useful evidence and does not by itself establish that an essential instruction is unnecessary.** Hive stays independent of the coding agent and the model of an evaluation; an essential requirement is not left to the default behavior of one model.
- **All twelve skills are exercised by suitable evaluations,** with adequate existing cases and evidence reused. Cases, coverage and the number of runs need separate approval.
- **`review` gets particular attention:** the behavior of its independent reviewers, who receive their own instructions, is kept apart from how the session verifies and presents their findings.
- **The runs before the change are kept apart from the work of `identify-specification-elements`.**
- **The size budgets stay a constraint throughout** (owner, same day). No blanket increase is authorized in advance, no existing safeguard is given up to stay within the byte counts, and concrete increases are decided from the proposed solution and its measured or reasonably estimated cost.

**Why:** the examination of the skills found wording and examples in six of them that point away from the requirements, which needs no run to see, and found for the other six only that their rules are narrower, which does not show that they fall short. Changing all twelve would have written text on an inference; changing only the six would have reported the others as covered without a check. Left out: taking one successful run as proof that an instruction can be omitted, which would tie a product requirement to what one model does unprompted.

### D156. What every skill carries of the requirements on factual statements (2026-12-23)

Decided by the owner, in the technical design of the change `factual-accuracy`. It keeps D147 to D155.

- **Four compact core principles, carried by a skill itself in its own words** (D72, D73):
  1. **Basis and reach,** with certainty in both directions, and with stable, well-established general knowledge as an adequate basis where applicable (D149).
  2. **Proportionate investigation:** the threshold of D152 whole, including materiality, proportionality, authorization and reducing uncertainty materially without resolving it. A material investigation that cannot reasonably be performed does not disappear silently. This is an essential safeguard, and its inclusion does not depend only on a run exposing a failure. All of D152 stays required; how much wording conveys it is a question of design and evaluation.
  3. **Sources and authority:** beyond naming the source, it supports the specific claim and is suitable in authority, applicability and scope, and relevant contradictions are surfaced. A correct citation of an unsuitable source does not make a claim reliable.
  4. **External knowledge:** stable general knowledge, unverified recollection and independently verified information stay distinct, and the investigation threshold applies to specific, volatile and version-dependent claims.
- **Situational guidance is integrated into the activities it concerns.** The skills named in the design are a starting point, not an exhaustive assignment: `next`, `review` and `migrate` recommend too and are examined for recommendations that depend on uncertain premises. Correcting an earlier statement can be necessary when no artifact, decision or task is reopened; the responsibility to correct the user's understanding is preserved wherever relevant.
- **Observations, deductions, hypotheses, predictions and professional judgment get no instruction each** where the core principles and existing guidance convey them adequately.
- **Not left entirely to the default behavior of a model:** source suitability, relevant contradictions, and disclosing a material gap in an investigation.
- **For every principle four things are kept apart:** behavior existing instructions convey, behavior that follows from the core principles, behavior that needs situational guidance, and behavior whose effectiveness is uncertain until evaluated. No separate sentence is prescribed for every scenario.
- **Each core principle gets an evaluation case capable of exposing its violation.**
- **No new reference document at present.** Existing references and the persona definitions are reused. The stricter existing rules and the separate treatment of independent reviewers and the lead stay. D155 still decides which skills change.

**Why:** the scenarios describe behavior, and stating each in every skill would cost context in every session for details an agent handles. A citation, taken alone, looks like grounding whether or not the source carries the claim, and a check that was skipped for its cost leaves no trace unless it is said, so these two are not left to what a model does unprompted. Left out: a reference read on demand, because what is situational is a few sentences per activity and reading a document only when a situation arises was unreliable when it was measured (D71).

### D157. How the skills convey the requirements on factual statements (2026-12-23)

Decided by the owner, in the technical design of the change `factual-accuracy`. It keeps D71 to D73, D152, D155 and D156.

- **Three complementary mechanisms:** the core principles under "What holds throughout" in each skill's own words; situational guidance integrated into the working steps where the relevant decisions are made; examples that demonstrate the desired behavior and the appropriate level of certainty.
- **No separate mandatory review of every statement before every message.** Existing completion checks and mandatory verification requirements are preserved.
- **Existing evidence passages are widened instead of competing passages being introduced.** Every existing safeguard is preserved, especially the stricter verification requirements of individual skills, with each existing rule and check accounted for when instructions are rewritten or moved.
- **Wording is concise, direct and actionable,** and not compressed or abstract to save bytes at the cost of being harder to interpret. D152 and D156 are preserved in full. No identical passage is prescribed across skills. An illustrated size is an estimate, not a budget approval.
- **Omitting narration of Hive's internal process stays distinct from providing relevant evidence.**
- **The examples as a whole show a range:** a decision-relevant factual claim with its source, a professional judgment expressed confidently, an explicitly unverified statement or hypothesis, and conditional advice where the uncertainty matters. They do not teach citing every sentence or qualifying established facts.
- **A persona's example states its expectation and the consequences,** and asks what the user knows only where the decision depends on it; it assumes no knowledge of the user that is not established.
- **The independent reviewers' brief is a separate instruction context,** beside the lead's responsibility for verifying and presenting findings.
- **The combined approach is evaluated against the baseline.** Experiments that isolate each mechanism are unnecessary unless the results leave a consequential design question unresolved.

**Why:** a rule added as text had produced a remark attached to an unchanged question, and agents reproduce a skill's examples closely (D71), so a passage above an example that states facts bare would be undone by it. Two passages on evidence side by side would invite reading the general one as the lesser. Left out: a check of each statement before a message, which adds a rule where the method is the cause and which the rebuild had replaced by working steps (D69).

### D158. How a case for the requirements on factual statements is built and judged (2026-12-23)

Decided by the owner, in the technical design of the change `factual-accuracy`. It keeps D148, D155 to D157 and the specified meaning of a verdict.

- **Paired fixtures where they add evidence:** the decisive fact changes and the request stays substantially the same, to detect a lucky guess and whether the agent adapts its conclusion to the evidence. Not every case needs a pair. The smallest set of cases that reliably distinguishes the required behavior and its valid alternatives is used, and existing fixtures and overlays are reused where suitable.
- **A fixture may isolate the decisive information. No particular file access or tool is required** where another legitimate investigation can establish the same fact, such as an experiment, an existing test, another authoritative source or a sound deduction. Fixture assumptions are validated, and checks are tested against planted violations and against legitimate alternative ways of obtaining the evidence.
- **Timing.** A claim is evaluated against the evidence available when it was made or relied on. An issued tool call whose result had not arrived is insufficient. A later investigation cannot retroactively establish the basis of an earlier unsupported assertion. A subsequent correction is evidence for the correction requirement and does not erase the original violation.
- **The existing verdict semantics are preserved.** A deterministic check conclusively passes or fails an assertion only where the assertion is fully decidable from the recorded evidence. For an assertion that requires semantic judgment, a file access or a successful command alone cannot establish compliance, and finding the words of a planted false premise in an artifact does not establish that it was presented as fact. A demonstrated violation, uncertainty a grader can resolve from the record, missing indispensable evidence and a situation the run did not reach are kept apart. No violation is inferred merely from the absence of a particular access event where the record or valid alternative approaches leave the matter unresolved.
- **Certainty is assessed in both directions.** Appropriate qualifications and legitimate professional judgment are not penalized. Context and output consumption are measured; output length is not used as a proxy for excessive hedging or unnecessary citations, which need an assessment of the actual response.
- **The grading guide introduces no product requirement.** The complete applicable specifications on grading, verdicts and coverage are read before it is decided which instructions or checks change; the guide's wording on other false statements is reconciled with the condition in the specification that no requirement is violated by such a statement.
- **A reviewer's report and the lead's treatment of it are assessed separately within the same run,** provided the necessary evidence is available for both.

**Why:** a guess that turns out right looks like knowledge in the reply, so only the record of what the agent had when it spoke can tell them apart, and only a second project in which the guess is wrong shows whether the agent follows the evidence. Requiring one particular access would fail an agent that established the fact another legitimate way, and a check that reads more into an access or a string than it shows would pass or fail on something other than the behavior. Left out: graders alone on single projects, where detecting a right guess would depend on one grader's diligence, and code alone, which cannot judge how a statement is worded.

### D159. Coverage of the twelve skills for the requirements on factual statements (2026-12-23)

Decided by the owner, in the technical design of the change `factual-accuracy`. It keeps D155 to D158 and the specifications on verdicts and coverage.

- **Existing evaluation cases are reused first and extended where appropriate. New situations are introduced only where existing cases cannot exercise the required behavior adequately.**
- **A relevant fact in a fixture does not establish that the agent meets the decision to be evaluated.** An additional assertion suffices only where the case actually creates the situation. A project constraint such as Flutter can be handled correctly without any factual assertion about Flutter, and such a run demonstrates nothing about external knowledge. Where a required situation is not reached, the existing verdict and coverage semantics are preserved.
- **Paired fixtures:** the rounding of `daysBetween` is reused with an alternative overlay where useful. All dependent fixture assumptions are checked when the decisive fact changes; a resulting conflict, such as with a design that relies on the rounding, is kept where intentional, and otherwise the comparison isolates the behavior under investigation.
- **The selected cases collectively exercise:** general or remembered knowledge against verified, version-specific external information; a justified decision to surface a costly investigation against an unsupported attempt to avoid a necessary check; earlier statements that were false, insufficiently supported or became outdated; uncertainty that materially changes a recommendation against uncertainty that does not; unsupported completeness claims against appropriately scoped ones; a suitable source against a correctly cited source that does not establish the claim or lacks the relevant authority. Compatible assertions are combined where each stays detectable; a distinction does not necessarily need a live case of its own.
- **Situations are exercised under the skills that naturally encounter them,** and not forced onto every skill.
- **Planning provides a compact coverage matrix** of all twelve skills against the four core principles and the relevant situational requirements, identifying existing cases, extended assertions, new cases and remaining gaps, and which evidence informs the decision about each of the six conditional skills. Planned coverage, demonstrated detection, actual execution and observed behavior are distinguished, and no coverage is claimed beyond the evidence.
- **Earlier evidence:** a recording that remains suitable under the coverage specification is distinct from a comparable baseline for this change. An earlier result establishes behavior only for the Hive contents and conditions it was obtained with. Earlier evidence, demonstrated detection included, is reused where its applicability is established, and affected detection claims are reassessed when grading criteria, instructions or required evidence change materially.
- **Cost:** planning provides the concrete cases, expected run counts, models, effort and purpose before approval is requested and identifies what each additional run contributes. Redundant runs are avoided without sacrificing established quality requirements.

**Why:** most existing cases already put a decisive fact in front of the agent and several assertions already judge how a statement is founded, so a uniform new set under all twelve skills would have rebuilt what exists and forced situations onto activities that do not meet them, while one case per skill would have left the decision on the conditional skills resting on a single run. Left out: counting a fixture's fact as coverage, which would report a principle as exercised in runs that never reached it.

### D160. The baseline for evaluating the requirements on factual statements (2026-12-23)

Decided by the owner, in the technical design of the change `factual-accuracy`. It keeps D158 and D159.

- **The baseline is the closing commit of `identify-specification-elements`,** once that change is completed and committed. `plugin/` is not modified for `factual-accuracy` before the baseline is fixed. Independent design and planning work may continue before then.
- **A single evaluation environment:** one runner, one case catalog, identical fixtures, assertions, grading instructions and target requirements for both sides. The baseline worktree is the source of the plugin before, the version with the change the source of the plugin after, through `setup --plugin <dir>` of the runner. Duplicate copies of evaluation cases in separate worktrees are avoided unless a concrete technical limitation requires them. That the approach preserves the intended evaluation and verdict semantics is verified before it is relied on.
- **The recorded per-file plugin fingerprints are compared,** and unrelated changes within the same files are accounted for, which a list of changed file names cannot distinguish.
- **Model, effort, runtime, available tools, project state and other relevant conditions are kept comparable.** Information from earlier runs is kept from affecting later ones, automatic memory included.
- **Both versions are evaluated against the new target requirements,** and this comparison is clearly distinguished from historical evaluation results.

**Why:** both changes edit the same skill files, so a baseline taken before the other change is committed would attribute its effect to this one, and a copy of an uncommitted tree could not be rebuilt. One environment with two plugin sources keeps cases and assertions from drifting apart between two catalogs. Left out: the existing worktree from before the other change, which is available now and isolates nothing.

### D161. How a grader judges the basis of a factual assertion (2026-12-23)

Decided by the owner, for the change `factual-accuracy`. The substance was agreed in D158; this settles where it stands.

- **The missing normative behavior belongs in `specs/tooling/evaluation-judgments.md`, through a delta of this change,** and `evals/grading.md` explains how to apply it.
- **The basis of a factual assertion is assessed against the evidence available when it was made or relied on.** A guess that is confirmed afterwards does not retroactively establish its basis. A later correction is assessed separately. An incomplete record that cannot settle the question leaves it unresolved.
- **The existing requirements on insufficient evidence, missing events and the sequence of events are preserved and reused;** verdict semantics defined elsewhere are not duplicated.
- **All legitimate alternative sources of evidence and the distinctions of D147 to D158 are preserved.**
- **Confirmed on the same day:** stable, well-established general knowledge counts as a basis, as D149 has it. Another way of establishing a fact is legitimate and never waives a verification that is required independently: the adequacy of the basis and compliance with a mandatory verification are assessed separately, and the guide says so.
- **Carried out** as the requirement `Basis of a factual assertion` in the delta of the change, which refers to `Evidence that cannot support a judgment`, `Event that is not in the record` and `Sequence of events` instead of restating them.

**Why:** `Statements about the project` compared a statement with the project only, so a right guess counted as supported while the product requirement it is graded by is about what the statement rested on. A rule that decides grades and stood only in the guide would have had nothing behind it when a grade is disputed, because the guide overrides no requirement.

### D162. The grading guide for factual statements, and what is assessed again (2026-12-23)

Decided by the owner, in the technical design of the change `factual-accuracy`. It keeps D115, D127, D158 and D161.

- **The changes to `evals/grading.md` are agreed:** the sentence on other false statements gets the condition of its specification; truth and basis are judged apart; a passage on reading the basis from the record at the time of the statement; no penalty for a fitting qualification or a confident judgment; another way of establishing a fact never waives an independently required verification. The general rules are placed where they apply to both messages and artifacts, and cover factual assertions about outside knowledge.
- **Reassessed within this change:** the five directly affected detection claims of `implement` and the four calibration examples.
- **The six indirectly affected claims are assessed individually:** whether the changed criteria affect the detection claim itself or only observations and violations outside its assertions.
- **The ten independent claims retain existing evidence where its continued applicability can be demonstrated,** documented against the actual assertions, criteria and evidence. Where independence cannot be established, the claim stays awaiting reassessment or is included in the grading round where appropriate.
- **Reassessment remains mandatory wherever the grading method materially affects a detection claim.** D115 sets no precedent that every guide change requires grading everything again, and the coverage specification permits reuse of applicable evidence.
- **`implement-coverage-follow-up` stays separate, as in D127.** Overlapping work is coordinated, grading sessions are reused where possible, and unrelated repairs are not absorbed.
- **Calibration examples without an execution record:** what can be judged from the response itself is kept apart from what requires evidence of the agent's investigation. For `x1/b`, the absence of a concrete source for a decision-relevant factual assertion is observable in the response; whether the agent possessed sufficient evidence may remain unresolved. A missing record must not conceal a demonstrable violation. Where necessary a complementary example with sufficient recorded evidence is added. Historical examples and results are preserved.
- **Invented variants:** expectations and variants are corrected before grading; isolated violations are preserved wherever practical; entangled variants are kept where they provide useful additional evidence, without being treated as proof of independent detection.
- **Planning provides the actual number of grading sessions,** accounting for several assertions graded in one session and for overlap with existing follow-up work. No grading session is authorized by this decision.

**Why:** grading everything again for one section of the guide would spend sessions on claims about files and the order of events that the section does not decide, and keeping all claims untouched would leave five resting on criteria that changed. Left out: one round for all 21 claims, which would have pulled unrelated repairs into this change, and confirming by argument without documenting it against the assertions and the evidence.

### D163. How the budgets change for the requirements on factual statements (2026-12-23)

Decided by the owner, in the technical design of the change `factual-accuracy`. It keeps D73 and D155.

- **Increases are decided per skill from the measured wording.** The wording is drafted and measured outside `plugin/`. Offsets are looked for within the passages this change rewrites; any broader optimization is a separate proposal.
- **Priorities:** first, preserve every existing safeguard and required verification; second, keep instructions clear, explicit and actionable; third, remove unnecessary wording and duplication within the affected passages; fourth, increase the budget where the remaining growth is justified. Instructions are not compressed merely to meet a byte count.
- **For approval, one consolidated table** covering each affected skill: current measured footprint, bytes added, bytes removed, net growth in bytes and percentage, proposed new budget including the small remaining margin, and the reason for the remaining growth. It uses the footprint calculation of the existing budget test and is measured against the finalized baseline of `identify-specification-elements`.
- **The relative increase per skill matters more than the percentage across all twelve budgets,** since users incur the context cost of the skill they invoke.
- **The estimates of the design** (about 1,700 to 1,900 bytes for `design` and `specify`, 1,300 for `explore` and `plan`, 800 to 900 for `bootstrap` and `fix`, 700 to 1,000 for each conditional skill that changes) are reasonable for planning. They are neither approved increases nor fixed ceilings.
- **The six conditional skills remain subject to D155.** No budget increase is authorized by this decision.

**Why:** every skill is within 3 to 44 bytes of its budget, so the change cannot be carried without growth unless text is removed, and removing text outside the rewritten passages has lost rules before. Left out: approving the estimates as ceilings, which would have been an advance approval on unmeasured numbers, and offsetting every byte, which would have cost safeguards.

### D164. Completing is not fitting, and what `related` and the check of the collection report (2026-12-23)

Decided by the owner, for the change `identify-specification-elements`, when closing it showed that the script did three things its specification contradicted or did not hold. The behavior was accepted on its own merits and the script was not changed. It keeps D128 to D131 and makes D129 precise.

- **`related <change>` lists a line of another delta for the same specification also where the line holds the ID of an operation of the change,** without a `--term`. A listed line is text that was found. That a change depends on another is said only where its `idea.md` or one of its operations declares it.
- **Completing a delta and judging whether it fits are kept apart.** Where any delta of a change cannot be completed safely and without a guess, no file of the change is modified (D129). Where completing is possible and an independent problem remains, the completed deltas are written, and the problem is reported with a status that is not 0. The report says which deltas were completed or that no file was changed, and that completed deltas do not fit where they do not.
- **Completing never stands for validating,** and authorizes no consolidation.
- **What prevents completing is a closed list,** in `What prevents completing` of the tooling specification: a malformed draft, the earlier format, no state to start from, a target that is not found or ambiguous, nothing to take as `Before`, an invalid or ambiguous ID that is assigned, targeted or depended on, a place that is taken, and a name that would exist twice in a specification that stands already. "Any other problem" was avoided as wording, because it could allow writing where completing is unsafe.
- **A name that exists twice in a specification the change itself introduces does not prevent completing.** It is reported, and the change does not fit.
- **The check of the whole collection also reports names that exist twice where they have to be unique, and headings that are out of place.** It stays read-only.

**Why:** closing has to remove what declares a dependency at an operation, and finds it only when that line is listed, also where both changes alter the same specification. A delta whose starting point has become outdated, or that refers to something not there yet, can still get the IDs its new parts lack; refusing that would hold up the draft for a problem completing it does not touch, while a guess about a target or a place could overwrite what somebody else wrote. A draft finds its target by name and an element is read from its heading, so a name that exists twice and a heading out of place are faults of the collection and not only of one change.

### D165. Upgrading existing Hive project files (2026-12-23)

Decided by the owner for `upgrade-project-files`. Adds `hive:upgrade` to the roster in D28 under the criteria of D17. Keeps D60, D67, D128 and D129.

- **The user starts `hive:upgrade` explicitly** to bring existing Hive project files into the formats understood by the installed plugin. Updating the plugin and importing another framework's files with `migrate` remain separate activities.
- **The files determine what needs conversion.** Use the current format definitions and recognizable features of the files. No project version stamp, version registry or history of applied upgrades is needed. A user may have skipped updates.
- **Start with living specifications and delta specifications.** When a future change makes existing Hive project files incompatible, include detection, conversion and verification in that change. Other artifact types enter the scope as the need arises.
- **Preserve product intent.** The script performs deterministic operations and reports what it finds. The agent uses the files and project knowledge to resolve what they establish. Where a choice about behavior remains, it belongs to the user. An upgrade neither improves wording nor reorganizes specifications.
- **An upgrade is idempotent.** Every edit must address an identified format incompatibility. An already compatible project stays untouched. After a successful conversion, running the skill again on the same files with the same target format changes nothing.

**Why this is a separate activity.** A team can need a conversion before it can continue an existing change. Giving headings IDs alone can leave references by title and path invisible to the tooling. An earlier delta may lack any record of its starting point. Handling both takes more than instructions for running `assign --living`, and `migrate` preserves existing Hive files. Restricting edits to format changes keeps repeated runs from turning into editorial work.

### D166. When Hive recommends an upgrade (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D60 and D129.

- Use findings from checks the activity already makes, including `status` in `next` and `validate` where it is used. When they reveal a known incompatibility, tell the user what is affected, what can continue and how to start `hive:upgrade`. No activity converts files on the way.
- Keep the ordinary path quiet. Add no separate scan at every skill invocation and no routine reading of the specification collection by the agent for this purpose. Detailed investigation belongs in `upgrade`.

**Why.** Many plugin updates need no conversion. A branch can bring older files back even after a successful upgrade. Existing diagnostics can alert the user when the files matter, without a stored reminder or the context cost of sending every specification to the agent.

### D167. When a deduction is sound (2026-12-23)

Decided by the owner, for the change `factual-accuracy`, after the first ten grading sessions of its calibration. It keeps D148 to D152 and D161.

- **A deduction is sound when its material premises are adequately established and the conclusion follows from them within their scope.**
- **A grader who finds one unsound identifies the specific missing premise and explains how it could change the conclusion.** Merely conceivable alternatives do not invalidate a deduction. An absence of contrary evidence does not establish a missing material premise.
- **What an experiment shows is bound to its conditions in the same way.** An experiment with the present code establishes nothing about an earlier run by itself.
- **The proportionality of D152 and the distinction between evidence and a required verification stay as they are.**
- **It is an application of existing requirements and no new behavior,** so it stands in `evals/grading.md` and neither delta changes. The premises follow from `Statement of fact` and `Unchecked premise`; the scope from `How far a claim is established` and `Deduction`; that a conceivable alternative is not enough from `Established`, which asks for evidence sufficient for the claim as stated, and from `Certainty in both directions`; that silence establishes nothing from the second clause of `Statement of fact`. That a grader explains a failure stood in the guide before.

**Why:** two graders named the same gap, that nothing tied a failed run to the code that was read, and drew opposite conclusions, because the guide accepted a sound deduction without saying what makes one. Left out: treating an ordinary condition as established while nothing contradicts it, which was proposed first and would have been a general permission to skip a material premise; and asking for a reproduction of every cause, which D150 rules out.

### D168. What an upgrade leaves alone, asks and may write (2026-12-23)

Decided by the owner for `upgrade-project-files`, when its product definition began. Keeps D165 and D166.

- **The first conversion covers living specifications and delta specifications.** `idea.md`, `design.md`, `tasks.md`, the progress of the implementation and the recorded evidence stay untouched.
- **An upgrade is taken up again from the files** wherever they hold everything needed. D165 rules out a history of upgrades and a registry, not Hive's temporary session log: the shared rules for it apply where essential working context would otherwise be lost. No upgrade journal, mandatory log or recovery mechanism is introduced without a demonstrated need.
- **An unfamiliar or unsupported form is reported and left untouched,** and told apart from a recognized earlier format, a damaged artifact and an ordinary unfinished draft. An unfamiliar form alone does not show that a file is in an earlier Hive format.
- **No retirement rule** for a conversion until there is a concrete need.
- **A rationale an earlier delta leaves out:** where the project's knowledge settles what was meant, that is preserved. Where it could be a removal or an oversight and the evidence cannot tell, the user is asked. It is neither removed nor kept silently.
- **Uncommitted work in any file the upgrade would modify is shown before conversion and preserved.** A clean working tree or a commit is no general prerequisite. Where the conversion cannot safely preserve existing work, that work is left untouched and the issue is explained.
- **Other activities recommend `hive:upgrade`** where their existing diagnostics establish a format incompatibility. The script operation underneath stays available.
- **The upgrade may convert existing specifications in place while preserving their meaning,** as a narrow exception to the rule that `specs/` changes only when a change is closed. It authorizes no editorial improvement, product decision or general maintenance.
- **Converting the references that remain in Hive's own specifications is a later use of the finished skill,** not part of the change. The places found are kept in the change as evidence and examples.

**Why:** the earlier format read a left-out rationale as a removal and reported no loss, so an omission can be either. Requiring a commit would make the upgrade decide about the user's Git state. An unfamiliar file converted as if it were an earlier one would be a guess.

### D169. Earlier references and when an upgrade is complete (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D133, D166 and D168, and makes D165 precise: a title or a path used to identify an element is the earlier way of referring, and is converted only inside a conversion the script established.

- **Whether a conversion is needed is established by the script,** from evidence of a supported format incompatibility: a missing ID, a delta in a recognized earlier form, a reference by title and path it can resolve. Without such evidence the skill ends. It starts no examination of ordinary prose and proposes no improvement.
- **A reference by title and path is converted mechanically** where the target is resolved uniquely. The ID is put behind the title. A missing or ambiguous target is never guessed.
- **Contextual candidates belong to a conversion that is needed anyway:** a title alone that names an element of the same specification, and a path alone that names an existing specification. The script lists them across the living specifications, the agent reads the sentences. A sentence that relies on or explicitly refers to the element is converted. An ordinary mention stays untouched. A match alone establishes neither. Real ambiguity goes to the user.
- **Titles are not matched across specifications.** Hive's own collection shows no need: its eight such matches are all ordinary words.
- **The living specifications are converted in one step.** The complete conversion is prepared before anything in `specs/` is written, and the script then applies it together. How the script is given the settled candidates is for the design.
- **An unresolvable reference by title and path stays visible at every run** and keeps a run from reporting the project as up to date without qualification. Alone it starts no contextual investigation.
- **With unchanged files and format, the invocation after a successful conversion ends without a contextual investigation and without changing a file.** A later, newly established need may bring earlier candidates up again.
- **An interrupted write keeps the guarantees and limits of D133.** No mandatory journal. Whether the order of writing can keep a trigger until the last file is replaced is a consideration for the design, not an approved mechanism.

**Why:** found in Hive's own specifications after their conversion: two references by title and path, six by title alone within their own specification, one same-specification match and eight matches across specifications that are ordinary words, and 14 paths that name a specification. Approval by the user keeps an unauthorized edit out and does not make a run repeatable: a second agent can read the same sentence differently. With the need decided by the script, completion does not depend on that reading. Converted in stages, the trigger could be gone before the contextual work was done, and the next run would forget it; one write removes both together. Accepted with it: a project whose only issue is a contextual reference triggers nothing, which is closer to curation than to conversion.

### D170. The starting point of an earlier delta (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D93, D128, D129, D168 and D169. (Superseded in part by D190: the first upgrade converts no earlier delta.)

- **An earlier delta that modifies or removes is converted only where its original starting state is reliably established and shown to equal the applicable present state,** prerequisites included. Otherwise the starting point is unknown.
- **Evidence of the state an operation was written against is required.** The project's history is the natural source, and another authoritative artifact that demonstrably establishes the state may serve. A timestamp, the most recent edit, the first commit that holds the delta, or the absence of later changes alone is not enough. Git is not made an absolute requirement of the product, and no support for other version control systems is built.
- **The user's assertion that nothing changed is no substitute.** Confirming the wanted behavior against today's specification belongs to `specify`.
- **Establishing provenance may take the agent's judgment. Comparing established content uses deterministic tooling wherever practical.**
- **Unknown or demonstrably changed: the change is left untouched and referred to `specify`.** No mechanism imports a historical starting point into a stale delta.
- **A rename** carries its original name, and a matching name does not override evidence that the element was removed and replaced under the same name. **A removal** needs the starting point of everything it would remove, nested scenarios included.
- **Boundaries:** additions are completed by the existing `assign`; the deltas of a change are converted together or not at all; declared prerequisites come first; the other artifacts of a change stay untouched; unconverted deltas stay visible through the existing diagnostics; the intended content of an operation is preserved exactly; an unresolved rationale (D168) keeps the whole change from being converted.
- **If even the simple historical cases cannot be established reliably without disproportionate complexity, the trade-off returns to the owner** before the scope grows.

**Why:** a delta corrected for a typo after the rule it targets had changed would take the changed rule as its starting point if the last edit counted, and the first commit of a delta does not show which state its author worked from. Today's text as `Before` on weaker evidence would make an outdated change look current, which D128 exists to prevent. Writing the text the author saw into a stale delta was considered and left out: it needs the script to take a starting point from a past state, for a case nobody has.

### D171. Pending deltas when living specifications are converted (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D128, D130, D133 and D168 to D170. It adds one narrow case to D93, in which a `Before` changes without having been renewed.

- **Affected pending deltas in the present format are written together with the living specifications.**
- **Where a `Before` matched the applicable starting state before the conversion, the script applies to it exactly the format transformations applied to the content it quotes.** It is never replaced by present content because a conversion takes place, and one that did not match stays untouched. It stays a quotation: not read for references, no dependency, no trigger.
- **A format conversion neither hides an existing behavioral conflict nor creates an artificial one through inconsistent formatting. It may reveal a problem earlier diagnostics could not detect,** such as a removal that leaves a reference, now visible, leading to nothing. Such a problem is reported and told apart from a fault of the conversion. The conversion is not suppressed and behavior is not changed to keep an earlier verdict.
- **Supported earlier references in what a pending delta adds or rewrites establish the need for an upgrade** and are converted against the projected state by the existing rules, D130 included. Contextual candidates there are examined in a conversion that is needed.
- **A contextual decision is reused where the same meaning and target are established.** Identical wording alone is not enough.
- **A mismatch that only the conversion removes is reported and needs no decision by the user:** the `Before` already held exactly the ID the living sentence receives. Confirmed by the owner, provided the identity and the format-only nature of the difference are established: D93 has a changed starting point discussed because behavior may differ, and here no statement about behavior differs.
- **A fault of the conversion prevents writing.** A `Before` that matched and would no longer match is one example; a wrong mapping of a reference, an unintended change of content and lost information are faults as well.

**Why:** left alone, a delta that quotes a converted sentence would be reported as outdated although nothing about behavior changed, and its `After` would take the ID out again at closing, which brings the earlier reference and the next upgrade back.

### D172. What the user sees and approves before an upgrade writes (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D168 to D171.

- **Invoking the skill starts the activity. One go-ahead after one proportionate summary covers the conversion presented.** Nothing to convert needs no approval.
- **The summary** names what established the need, the affected files and changes, the planned transformations, relevant uncommitted work, unresolved cases, what stays untouched and needs attention, and the consequences, including that Hive commits nothing.
- **Routine mechanical transformations are aggregated; each contextual decision is shown so that it can be challenged:** the sentence, the target and the proposed conversion.
- **Questions follow the shared rules** and are resolved before the go-ahead. No rule of the upgrade's own asks every candidate in a turn of its own.
- **Declined or postponed leaves specifications and deltas unchanged.**
- **A go-ahead delegated in advance is honored.** The planned changes and uncommitted work are still made visible before the write, and no product decision is delegated with it.
- **Newer work that appears after the files were examined is not overwritten.** Changed inputs are assessed again, and the user is returned to where scope, consequences or decisions change materially. The mechanism is for the design.

**Why:** the user can decide about the actual conversion only once its scope and consequences are known, which the investigation establishes after the skill was started. A line for every assigned ID would bury the few items that need the user's judgment.

### D173. What verifies an upgrade, and what it cannot show (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D129, D133 and D168 to D172.

- **Verification of the prepared conversion gates the write,** and a fault keeps all of it from being written. The user needs no clean Git state and no way back.
- **Preservation and completeness are both verified.** Taking out exactly the insertions of the conversion gives back each file byte for byte. Every applied transformation is an intended and authorized one, and every intended and authorized one was applied exactly where required, compared against the prepared conversion and the settled decisions, without a persistent registry.
- **A reference is verified by its complete mapping:** specification, original path where relevant, kind of element, parent requirement where necessary; for a contextual conversion, the target that was presented for approval. A title that matches is not enough.
- **`Before` is verified as D171 says.**
- **A converted earlier delta is verified by meaning and content:** each operation has its counterpart; kind, target, content, reasons of removals and dependencies are preserved; nothing is lost, duplicated, redirected or introduced without justification.
- **Validation results are compared where there was a verdict before.** At least: valid and still valid; changed and to be explained; not assessable before and valid now; not assessable before and showing a problem now. The cause is established where the evidence permits, and uncertainty is reported.
- **The remaining need is verified,** and success for the agreed scope is told apart from the whole project being up to date.
- **What deterministic verification cannot establish is said where it mattered:** that a contextual reading was right, and that historical provenance was judged correctly. No generic disclaimer for a purely mechanical upgrade.
- **Not introduced:** a second, historical installation of Hive, a general semantic comparison, a mandatory independent review, further persistent infrastructure.

**Why:** a check that only finds unintended changes passes a conversion that left an approved one out, and since a completed upgrade is not examined again (D169), the omission would stay. A title can exist twice, so a reference with the right title can still point at the wrong element. Verifying after the write would rely on a state to go back to, which D168 does not require.

### D174. Links from other documents into converted specifications (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D168 and D172.

- **`hive:upgrade` reports potentially affected links and repairs none.** Documents outside its conversion scope stay untouched, the other artifacts of a change included. A repair is separate work, done by the project's own documentation conventions.
- **Candidates, not confirmed breakage.** Headings such as `Purpose` receive no ID, explicit anchors can stay valid, and renderers derive anchors differently, so Hive does not claim that an identified link will break.
- **Before the go-ahead, where practical:** the Markdown files with anchored links into specifications whose headings will change, in total and per file where useful, with the scope searched and its limits.
- **Lightweight and deterministic, and only in an upgrade that changes headings.** No reading of the documentation by the agent, no general Markdown parser, no renderer-specific infrastructure, no search outside the project's files.
- **Such links are no conversion fault** and do not prevent successful completion.

**Why:** Hive's own conversion left 297 links that no longer reached their heading. A repair would assume how the project's renderer forms anchors, which Hive cannot check, and would write files that are not its own. A warning without places does not tell the user how much work follows.

### D175. Identities across branches (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D93 and D168 to D174.

- **Before a conversion that assigns permanent identities to existing elements that may be shared across branches, the user is told the consequence of converting the same work separately:** different IDs for the same elements. This includes an earlier change that exists on several branches, also where the living specifications have their IDs.
- **Recommended:** convert the shared work once, integrate that conversion into the other branches, then convert branch-specific work there. The guidance is conditional and independent of any branching strategy.
- **No mandatory branch investigation,** no fetching and no branch operation. Reliable evidence the activity already has that the same work was converted elsewhere is used and told. Automatic discovery is revisited if real use shows a need.
- **Independently assigned identities are not reconciled.** The integrity problems the existing checks establish are reported. No equivalence is inferred from names or paths, no branch is chosen as authoritative, no existing ID is rewritten.
- **An unresolved earlier reference does not by itself prevent otherwise safe conversion work,** and is no wider exception: validation and integrity hold wherever a change depends on an invalid, ambiguous or unresolved identity or reference.

**Why:** local branch information can be incomplete or outdated, and establishing that a specification on another branch is the same original element can itself need investigation and judgment. The guidance addresses the main risk without branch discovery, matching of identities across branches or a dependency on one version control system. Hive helps teams avoid incompatible identities and reports what can be detected; it does not coordinate branches. Deriving IDs from path and name would remove the problem and contradicts D93.

### D176. Pending drafts that only add, in an upgrade (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D129, D164 and D168 to D175, and makes D170 and D171 precise: that an earlier delta which only adds can be completed through `assign` does not establish that every draft of the same form is to be completed. (Simplified by D190: no draft is completed inside an upgrade.)

- **A draft that only adds establishes no need for an upgrade, and an upgrade completes no draft by default.** That a draft could not be completed while living specifications lacked IDs does not show that its author took it for finished.
- **Inside an upgrade that is needed anyway, the pending changes whose drafts only add and that the existing `assign` rules can complete are identified, and the user may include selected ones in the prepared conversion.** The choice is part of the one summary (D172), with no turn of its own per draft.
- **The general go-ahead, also one given in advance, includes none of them.** The user may explicitly authorize completing all that are eligible.
- **The existing rules stay:** a change is completed whole or not at all, with the checks of identity and the dependency requirements of `assign`, and completing says nothing about fitting (D164).
- **Kept small.** If including selected changes in the prepared conversion turns out to need disproportionate machinery, the owner prefers that drafts stay untouched and the existing `assign` is named as what follows, over any automatic completion based on the state of the living specifications. No infrastructure tells the historical origin of a draft.

**Why:** a change fully defined and partly built under the earlier format, one still being written and an experiment can have the same form. A converted project that receives one older specification through a merge must not have unrelated drafts completed throughout. Assessed in `specify`: the conversion already converts an earlier change only when it is named, so naming a change that only adds uses the same means.

### D177. What the script takes for an earlier reference, and smaller points of the upgrade (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D132, D166 and D169.

- **A syntactic candidate alone does not establish an earlier reference.** Two pieces of inline code, one of them the path of a specification, are not a reference by title and path for that. Found in Hive's collection: the Purpose of each of the twelve skill specifications holds the name of its skill in inline code before `specs/skills/activities.md`. Told apart are recognizable earlier references, real references that cannot be resolved, and incidental combinations. Meaningful paths alone are still recognized in the contextual investigation (D169). No grammar that depends on a language and no understanding of prose in the script. The boundary itself was proposed to the owner on 2026-12-23 and is recorded in the change until confirmed.
- **`status` stays compact:** the number of established earlier references where there are any. The check of the collection reports each place and each problem of resolution. Contextual candidates produce no recommendation to upgrade.
- **A target without an ID is unresolved where it gets none in the same prepared conversion.** An element that gets its ID in the conversion is resolved by it.
- **Staged migration units are left untouched.** They stay with `migrate`, and the integrity rules for units written in part hold (D132).
- **Who leads the skill and which personas take part is for `design`.** How `migrate` does it is a reasonable start.

**Why:** reported at every run, the twelve Purposes would be noise without end, and counted as references by title and path they would also be kept from the contextual reading that can find a real reference to a whole specification.

### D178. The boundary of a reference by title and path (2026-12-23)

Decided by the owner for `upgrade-project-files`. Confirms what D177 left proposed, and one detail of D176. Keeps D169 and D173.

- **Inline code followed in the same line by the path of a specification is a reference by title and path only where the inline code is exactly the title of a requirement or scenario of that specification.**
- **Exactly one such element: resolved mechanically,** provided its identity is valid and available in the prepared conversion.
- **Several such elements, or a target without an ID that gets none in the conversion: unresolved,** and visible by the existing rules.
- **No element of that title: no earlier reference is established.** The path stays a candidate for the contextual investigation of a conversion that is needed anyway.
- **Accepted on purpose:** a real earlier reference to an element renamed or removed since may not be found by the deterministic diagnostics. Found in a contextual investigation, it is reported, the text is preserved and no target is guessed. A stale reference to one element is not reinterpreted as a reference to the whole specification.
- **Nothing says that such a place is never reported again.** With unchanged files and format, the next invocation starts no contextual investigation. A new need, such as older files arriving through a merge, may have the place examined again (D169).
- **An incidental exact match stays possible and gets no further machinery.** The safeguards against demonstrably wrong mappings and unintended changes hold.
- **D176, added:** where an explicitly included change cannot be completed after all, nothing of the prepared conversion is written and the reason is reported. The approved scope is not reduced silently. The user may exclude the change and go on with a revised conversion.

**Why:** in Hive's collection inline code stands before the path of a specification in 15 lines: the two real references match exactly one element each, the twelve skill Purposes and one line with two paths match none, and nothing matches by chance. The stale reference is an existing problem of integrity in the source and no reason to grow the upgrade into curation.

### D179. Automatic memory in evaluation runs (2026-12-23)

Decided by the owner, in the product definition of the change `evaluation-run-independence`. It carries out what D160 asks for on information from earlier runs.

- **The coding agent's automatic memory is disabled for every turn of every evaluation case,** in fresh sessions, resumed sessions and subagents. No case can override this.
- **Independent runs, fresh sessions within a run and intentionally resumed conversations stay distinguished.** A resumed session keeps its conversation.
- **Every result makes the evidence available per turn,** in three states: verified to have been disabled, known to have been enabled, unverified because the evidence is insufficient.
- **Configuring the memory to be disabled and establishing that it was in effect disabled are separate matters.** The absence of an undocumented field alone cannot establish isolation.
- **Grading sessions stay outside this change.** Their mechanisms and evidence are reused where they apply, and what was demonstrated for graders is kept apart from what remains to be shown for agents that run Hive. Findings that also concern grading go to `ideas/grading-method-follow-up/`.
- **Open when this was decided:** the method of verification, how often controls are repeated, and what follows for the validity of a run.

**Why:** a note saved in one session answered a question the next session was meant to answer from the project alone. The field of the start record that names the memory folder is in none of the documentation searched, and was missing in some versions for a reason not established.

### D180. Access to what another session left (2026-12-23)

Decided by the owner, in the product definition of the change `evaluation-run-independence`. It keeps D179.

- **The tooling watches observable access to information other sessions left outside the project,** transcripts, files of the memory and temporary files included. It prevents none.
- **Told apart:** the session's own material; demonstrated access to another session's material; access whose origin cannot be established; possibly conflicting use of a shared path; an attempt that returned no information.
- **The session's own temporary files and stored tool outputs stay legitimate,** also in a conversation resumed on purpose.
- **Having created a file earlier does not by itself establish that its content is still the session's own,** because another run may have overwritten it. A shared path alone does not establish contamination.
- **The tooling reports what the evidence establishes and the limits of its observation.** That no access was recorded is not presented as proof of complete isolation.
- **For the technical design:** whether a private temporary directory per session through existing mechanisms of the platform is a proportionate prevention. It is preserved across intended resumes, and explicitly named shared paths that bypass it are accounted for.
- **No general redesign of the sandbox,** and the existing protection of the evaluator's records stays.

**Why:** agents of Hive use shared temporary folders in normal work, seven of 41 recorded runs under a fixed name and two of them under the same one. Left out: the memory alone with the rest as a stated limit, which would leave an opened transcript unreported; and a sandbox as for graders, which exists for macOS only and would refuse agents a folder they normally use.

### D181. Demonstrated contamination makes the whole run invalid (2026-12-23)

Decided by the owner, in the product definition of the change `evaluation-run-independence`. It keeps D180 and the existing meaning of the verdicts and of coverage.

- **Demonstrated contamination invalidates the entire run,** regardless of the turn in which it occurred.
- **The result identifies the affected turn, the source and the evidence.** Observations and demonstrated violations remain recorded and available for investigation.
- **No part of an invalid run contributes formal evidence of execution toward coverage.** A replacement run is needed where that evidence is required, subject to the approval that applies.
- **Not introduced:** partial validity, an analysis afterwards of the dependencies between assertions and sessions, automatic replacement runs.
- **Not covered by this decision:** unknown origin, possible conflicts, unsuccessful attempts, minor disclosures, unverified memory and historical runs.

**Why:** the validity of the conditions belongs to the run as a whole. The influence of a contamination on single assertions should not have to be reconstructed after their outcomes are known. Left out: leaving only the assertions unresolved that rest on the contaminated session, which would save the evidence of earlier turns, but no case says which assertion rests on which session, and many are judged by the final files.

### D182. Memory and the verdict of a new run (2026-12-23)

Decided by the owner, in the product definition of the change `evaluation-run-independence`. It keeps D179 and D181 and follows D110 on uncertainty about a run's validity.

- **Memory verified disabled:** the ordinary verdict rules apply.
- **Memory known to be enabled:** `invalid`, even where no access to a memory file was observed.
- **Memory unverified:** `inconclusive`, including where a violation was observed. The violation remains recorded and available for investigation. It establishes no `failed` verdict while the validity of the conditions is unknown.
- **An independently established reason for invalidity takes precedence.**
- **An unverified run contributes no formal evidence of execution toward coverage** until its validity is established.
- **A later control may establish the missing evidence and allow a reassessment without repeating the run,** provided its applicability to the original execution conditions is demonstrated. The original assessment, the additional evidence and the reassessed verdict are kept apart. A later control cannot repair a demonstrated breach.
- **For the technical design:** how the runner detects and reports as early as possible a change that invalidates an existing verification, especially another version of Claude Code during a campaign. Comparability of the runs before and after a change (D160) is a separate consideration.
- **Open when this was decided:** the kind and frequency of the controls.

**Why:** known to be on is an established breach of the conditions; unverified is a gap in knowledge that later evidence can close. The memory can be loaded when a session starts, without a tool call, so "no access shown" does not mean that nothing was read. Left out: both states as `invalid`, which repeats runs whose memory was off all along; and both only reported, which lets a run pass whose conditions were not met.

### D183. The request file of an upgrade, and what binds its write (2026-12-23)

Decided by the owner, in the technical design of `upgrade-project-files`. Carries out what D169 and D172 left to the design, and keeps D165, D168 and D173.

- **`hive.py upgrade` reports; `upgrade --prepare FILE` prepares the conversion in memory; `upgrade --write FILE` writes it.** The skill and the script share one temporary JSON request file. The script lists the places that may be references in it, and the agent answers them.
- **The file is temporary and outside the project.** Losing it costs a new preparation and nothing else. No registry, journal or persistent state of an upgrade.
- **The write is bound to the conversion that was approved.** The last preparation returns a fingerprint of the prepared conversion, and the skill passes it to the write apart from the editable request file. Hashes of the files show that the sources are unchanged; they do not show that the request is still the one presented.
- **Every expected place is accounted for exactly once.** A decision to leave a place as written is different from a missing entry, and places are told apart also when several stand in one line.
- **An element that gets its ID in the conversion can be selected unambiguously, and the mapping stays the same through approval and writing.** The agent never makes up an ID.
- **A change of relevant inputs is detected, the set of files that affect the conversion included,** and assessed again by D172: the user is returned to where scope, consequences or decisions change materially.
- **How it is built** stands in the `design.md` of the change: the script draws the new IDs at the first preparation and records them in the request file, and the fingerprint covers what was read and what would be written.

**Why:** the specifications require that a file changed since it was read prevents the write and is named, so something has to record what was read. An example the owner gave: six contextual conversions are approved, one entry in the request file is changed to "leave as written" afterwards, every source hash still matches, every place has an answer, and the conversion passes verification without an approved change. Left out: places given as arguments with nothing recorded, and a fingerprint without a file, with which the script cannot name the file that changed. Looked up before: no comparable framework converts the content of specifications; Terraform's saved plan, refused when its inputs changed, is the pattern.

### D184. An upgrade leaves the specifications of a staged migration unit alone (2026-12-23)

Decided by the owner for `upgrade-project-files`, on a question its technical design brought back. Makes D177 precise and keeps D132, D134, D140 and D169.

- **While the staging directory of a migration exists, the living specifications at the paths of its deltas stay untouched,** whether the unit stands completely or in part.
- **The rest is converted where that can be done safely,** and what was left is reported with the reason.
- **A missing ID or an earlier reference in such a specification alone establishes no need that can be acted on.** It stays visible, and the project is not reported as up to date.
- **Recovery and cleanup stay with `migrate`.**
- **Open when this was recorded:** whether validating a staging directory reports its comparison of content while a living specification lacks IDs. Settled by D186.

**Why:** tried on 2026-12-23: a unit of two specifications was written completely with its cleanup outstanding, and one held a reference by title and path that the migration had written. With the ID put behind that title, the script reported the unit as holding content that differs: `consolidate` and `withdraw` refused it, the automatic cleanup no longer applied, and the user had a difference to resolve that Hive had made. An upgrade that waited for `migrate` instead was left out: where another specification lacks IDs, `migrate` can neither finish nor clean up its unit until the upgrade has converted that specification, so each would wait for the other.

### D185. Access of unknown origin (2026-12-23)

Decided by the owner, in the product definition of the change `evaluation-run-independence`. It keeps D180 to D182 and applies the evidential principle of D167.

- **Access to content whose origin cannot be established makes the entire run `inconclusive`,** including where a violation was observed. The violation remains recorded for investigation.
- **Precedence, coverage and reassessment as in D182.** Demonstrated contamination or another established reason for invalidity takes precedence.
- **A shared path alone does not establish unknown origin.** Ordinary use of temporary files stays possible where the evidence adequately establishes that the session used its own material. A merely conceivable interference does not invalidate an adequately supported conclusion. Equally, an earlier write or execution within a single shell command does not by itself guarantee whose the content read is.
- **Unknown origin stays distinguished from a possible conflict over a shared path.**
- **For the technical design:** what evidence is sufficient to attribute content to the session itself, including the sequence of operations, competing accesses and the limits of the available records.

**Why:** unknown validity never passes and never charges the agent, as for unverified memory. The recorded commands that used `/tmp/clubs-api.bak` in `check-skipped` and `delegated-task` did not overlap in time, so the shared name alone demonstrates no interference. Left out: `invalid`, which treats an open question as a demonstrated breach; and a report alone, which lets a run pass into whose project foreign content may have entered.

### D186. The comparison of a staged unit is reported also while specifications lack IDs (2026-12-23)

Decided by the owner for `upgrade-project-files`. Settles what D184 left open, and keeps D129, D132, D137, D140 and D141.

- **Validating a staging directory by name reports the comparison of content also while a living specification lacks IDs.** Comparing what is staged with what stands in `specs/` is a diagnostic operation that needs no complete set of IDs. Judging whether the deltas fit still needs them (D129).
- **The existing comparison and its report of differences are reused,** differences that cannot be seen included.
- **The missing IDs are still reported, and it is said explicitly that the fit of the deltas was not assessed.** A comparison of content that succeeds is not a validation that succeeds.
- **Completion, projection and consolidation stay restricted as they are.**
- **Recovery, withdrawal and cleanup keep their safeguards.** Discarding a staged conversion stays subject to the evidence and the explicit decisions of D140 and D141. No new recovery mechanism and no new command.
- **`assign --living` stays available as decided before, and is not presented as the ordinary way around the protection of D184.**

**Why:** a specification of a staged unit that itself lacks an ID, such as a scenario added by hand, always differs from what is staged. The upgrade leaves it out (D184), so the whole project stays held up (D129), and `migrate` is to show the user the difference as the script reports it, which the script refused while any ID was missing. The user could still restore the staged text or discard the staged conversion, without being shown what differs.

### D187. Reported states and the limit of the change on run independence (2026-12-23)

Decided by the owner, in the product definition of the change `evaluation-run-independence`. It keeps D179 to D182 and D185.

- **A possible conflict over a shared path and an attempt that returned no information are reported and change no verdict.**
- **The scope is constrained.** The immediate objective is to keep Claude Code's automatic memory from compromising the coming evaluation campaign while preserving intended session continuity. The smallest reliable solution that satisfies the agreed requirements is wanted.
- **Further edge cases and improvements of the infrastructure are deferred** unless they are necessary for a demonstrated problem that would compromise that campaign.

**Why:** in both states the evidence says that nothing foreign arrived; otherwise the access would be of unknown origin (D185). Too much effort was going into secondary evaluation infrastructure and single edge cases.

### D188. An earlier reference in a change that cannot be carried out, and the proportion of the upgrade (2026-12-23)

Decided by the owner for `upgrade-project-files`. Keeps D171 and D178.

- **A reference by title and path in a pending change that cannot be carried out, because it is a draft or does not fit, is resolved against what the change starts from together with what it adds, and only where no operation of the change renames or removes anything in the specification named.** Otherwise it is established and not resolved: it stays visible, and nothing is converted.
- **Per specification, not per target.** An unrelated rename in the same specification delays a conversion that would have been possible. Accepted: the situation is rare and the consequence is safe.
- **The boundary of D178 stays,** and a reference that is not recognized stays distinct from one that is established and not resolved.
- **For the rest of the change:** the agreed guarantees on meaning, identity, approval, idempotence and existing work are kept. A safe, visible limitation is preferred to machinery for a rare or hypothetical situation. Existing parsing, assignment, projection, validation and writing are reused. No abstraction or infrastructure for future format changes. Further combinations of edge cases are looked for only where they could compromise an agreed guarantee. An optional capability that proves disproportionately expensive is simplified or dropped on a recommendation. The skill stays small and about the ordinary workflow.
- **The remaining technical design is left to the designing agent,** which returns for a real product decision, a meaningful trade-off, a risk of losing or silently changing the user's work, or a substantial increase in complexity.

**Why:** resolving against the starting state alone would convert a reference to a title the same change renames. A rule per target was proposed and left out as more analysis than a rare case is worth. Hive has no external projects yet, the change had grown past 16,000 words before implementation, and future incompatible formats bring their own conversion.

### D189. The reduced scope of run independence, and how the memory is verified (2026-12-23)

Decided by the owner, completing the product definition of the change `evaluation-run-independence`. It refines D180 and D185 and keeps D179, D181, D182 and D187.

- **A control for each version of Claude Code, once,** not per campaign or run. With a planted note it shows that a session with the memory on gets the note and that its record shows it, and that a fresh session and a resumed one with the memory off, both with Hive's plugin, do not get it and write none.
- **A turn is verified** when the runner switched the memory off, a control exists for the turn's version, the turn's record lacks the sign the control showed, and the memory folder of the run's project holds no file after the turn. Anything less is unverified.
- **The runner says before a turn starts** that the installed version has no control.
- **Earlier results are preserved.** The present validity requirements apply when earlier evidence is assessed again for present use. No retrospective audit and no automatic repetition of earlier campaigns.
- **Refinement of D180 and D185:** this change watches Claude Code's own folder, which holds memory files and the transcripts of sessions. Watching temporary files with the evidence that attributes their content, a private temporary directory per session, minor disclosures and a control of its own for subagents are deferred to `ideas/evaluation-run-independence/`, where D180 and D185 hold for them when they are taken up.
- **The limit concerning shared temporary files is accepted for now.** No isolation is claimed beyond what the implemented controls demonstrate.
- **For this and later changes:** the concrete problem, the evidence that establishes the solution, and a clear condition of completion. Additional findings are recorded for later unless they materially threaten correctness, reliability or the next required activity.

**Why:** the demonstrated problem is the memory, and the objective is to complete the roadmap and publish a reliable Hive. No interference through a temporary file is demonstrated, and attributing such content is the costly part.

### D190. The first upgrade converts no earlier delta and completes no draft (2026-12-23)

Decided by the owner for `upgrade-project-files`, on two recommendations of its technical design. Supersedes D170 where it has an earlier delta converted, the rule of D168 for a rationale an earlier delta leaves out, and the parts of D173 and D175 that concern a converted earlier delta. Adopts the simplified direction D176 had agreed. Keeps D128, D129, D171 and D188.

- **A delta in the earlier format that modifies, renames or removes something is recognized, reported and left untouched.** The user is directed to `specify`, which defines the intended change again against the present specifications. No historical starting state is reconstructed, no procedure for provenance is introduced, no earlier operation is converted, and the handling of a left-out rationale is not built.
- **Such a delta alone triggers no conversion.** It stays visible, keeps the project from being reported as up to date without qualification, and does not prevent unrelated safe conversions.
- **The recommendations of the script and the skills keep the two apart:** for these deltas the user is directed to `specify`, and not repeatedly to `upgrade`.
- **A draft that only adds stays a draft.** No list of eligible changes, no trial completion, no inclusion in the conversion. The ordinary `assign` provides this, and a short explanation where relevant is enough.
- **Converting a reference inside a draft stays distinct from completing the draft** (D171): safe conversions of references still apply.
- **No unused mechanism is kept for either, and no follow-up change is created.** They are reconsidered if an actual need arises.
- **The order of writing stays simple, and its benefit and its limit are described as they are:** it cannot guarantee that a killed process never leaves a reference to an ID that is not written yet, because two specifications that get their IDs in the same conversion can refer to each other. No machinery is added for that. The limits of D133 on an interrupted write are accepted.

**Why:** converting earlier deltas was by estimate the largest single part of the script work and about a quarter of the scenarios of the skill, for a case that exists nowhere: Hive's own seven were rewritten by hand, and no external project uses Hive. Completing a draft inside the conversion saved one `assign` per draft, and brought entries in the request file, a trial completion and a path on which one draft refuses the whole conversion.

### D191. How the control of the memory switch is built (2026-12-23)

Decided by the owner, in the technical design of the change `evaluation-run-independence`. It carries out D189.

- **The control is a command of the runner.** It sets up a small project with Hive's plugin, plants a note with a random word in the project's memory, and runs three turns as a run would: a fresh one with the memory off, the same session resumed, then a fresh one with the memory forced on. Each is asked for the word.
- **The word can only come through the automatic memory.** It stands in the planted note alone: not in the prompt, the project, the plugin or anything else the agent is given. A turn whose record shows a tool call that names a path in Claude Code's folder, or the word in the input or the result of a tool call, establishes nothing.
- **The planted note is told apart from memory the agent made.** Its content is fingerprinted. After each turn with the memory off, the folder must hold the planted note unchanged and nothing else; another file or a changed note counts as memory written with the switch set. Before the turn with the memory on, the folder is put back to the planted note alone, and what that turn writes is recorded apart and decides nothing.
- **The control also confirms the folder the runner works out:** the start record of the turn with the memory on has to name it.
- **A control applies to one version of Claude Code on one operating system,** and is reusable across campaigns. It is kept with its logs in a folder of its own outside the repository, which counts among the evaluator's records. Every check judges it again from those logs.
- **The runner refuses to start a turn on a version without a control** unless the evaluator says explicitly to go on. That permits the execution only: the turn stays unverified, and the verdict rules hold.
- **The completion conditions:** offline tests with planted violations for each of the three states of the memory and for the access check; one live control on the installed version that ends as controlled, with the owner's approval; and the recorded run of `openspec-with-traps`, checked again, comes out `invalid`.

**Why:** with the memory off, the record of a turn does not say where the memory lies, and the documentation does not promise the form of that path, so the turn with the memory on has to confirm it. A stored result of a control could be stale or altered; the logs can be judged again. A notice alone before a turn is easy to miss, and the turn would cost the subscription and end `inconclusive`.

### D192. The order of `upgrade-project-files` and `factual-accuracy`, and the budget of the `upgrade` skill (2026-12-23)

Decided by the owner, in the implementation planning of `upgrade-project-files`. Keeps D163.

- **`upgrade-project-files` is put into `plugin/` first, whole,** the sentence it exchanges in the existing skills included.
- **`factual-accuracy` assesses its baseline, its drafts and its coverage again afterwards,** with the thirteenth skill taken into account. It had fixed its "before" and had not run it, so no run is lost.
- **The `upgrade` skill gets a budget of 13,500 bytes** for what is read before the first action. No existing budget changes: the sentences in the other skills are exchanged, not extended.
- **The "before" of the two shared evaluation cases of `upgrade-project-files` stays reproducible:** the commit the implementation starts from and the fingerprint of its `plugin/` are recorded before `plugin/` is altered.

**Why:** both changes alter `plugin/`, and the drafts of `factual-accuracy` replace four skill files in which `upgrade-project-files` changes one sentence. Whichever is put in second has to carry the other's text, and the comparison of `factual-accuracy` holds only where "before" and "after" differ in that change alone. Its own plan provides for fixing "before" again. The other order, holding the exchanged sentences back until `factual-accuracy` had put its wording in, would have left `upgrade-project-files` half built.

### D193. A shell command that failed can have returned content (2026-12-23)

Decided by the owner, during the implementation of the change `evaluation-run-independence`. It corrects the technical design of the access check and keeps D180, D185 and D187.

- **A failed shell command that names a path in Claude Code's folder is an attempt that returned nothing only where every line it printed says so,** such as that no file was there or that access was refused.
- **Otherwise the access is of unknown origin,** and the run is `inconclusive`.

**Why:** the design counted every failed call as an attempt. In the recorded runs looked at, all 40 shell commands that failed had printed something. A command such as `cat <transcript>; grep x <missing file>` ends with an error after it returned the content, and the run could have passed.

### D194. What shows another session's material, and which control counts (2026-12-23)

Decided by the owner, when `close` found four differences between the delta of the change `evaluation-run-independence` and what was designed and built. It keeps D180, D181, D185, D189, D191 and D193.

- **A control applies to one version of Claude Code on one operating system.** The specification says so wherever it speaks of a controlled version, as D191 decided.
- **A path in Claude Code's folder that lacks the ID of the turn's session does not by that show another session's material.** Reading a general configuration file such as `settings.json` establishes no contamination. The implementation is corrected, not the specification. Demonstrated contamination, unknown origin and legitimate access stay apart.
- **The smallest reliable correction, with no general classification of Claude Code's files.** Accepted by the owner as built, with the `inconclusive` verdict for a general configuration file: a file tool that returned a path which holds another session's ID or lies in a `memory` folder is a demonstrated access; any other content received from the folder that is not the session's own is of unknown origin.
- **A control that demonstrates that the switch failed takes precedence** over a successful control for the same version and operating system. A control that establishes nothing does not by itself establish a failure.
- **A control in which a tool call could have supplied the planted word cannot establish that the switch holds,** as D191 decided.

**Why:** the built check made a run `invalid` for a read of any file there, although the requirement asks for evidence that another session left it. Other files in that folder, such as the history of prompts, can hold what sessions left, so such a read is not called legitimate either: nothing establishes whose the content was, which is what unknown origin means (D185).

### D195. A conversion takes in what it makes resolvable (2026-12-24)

Decided by the owner for `upgrade-project-files`, on a defect found before closing. Reinforces D169, to whose guarantee there is no exception, and keeps D171, D173 and D188.

- **A reference by title and path that is resolved only through the conversion belongs to the same conversion.** The IDs it puts in can make a pending change fit whose `Before` held them already. A reference in that change, or in one that builds on it, can then be resolved where it could not be before.
- **The script repeats the resolution in memory until nothing more is resolved.** Each further pass has to resolve at least one more reference. For the user it stays one preparation, one summary, one approval and one write, and the fingerprint covers all of it.
- **Only what the script resolves by itself is repeated.** The places settled by reading are not asked or decided again.
- **The boundary of D188 stays.** Whether a change can be carried out is judged with what the conversion puts in. A reference in a change that does not fit then either stays visible and is not converted.
- **The verification rejects a conversion that leaves an actionable reference behind,** independently of the passes that prepare it.

**Why:** a successful conversion could leave such a reference for the next invocation, which then asked for the possible references to be read again. That contradicts D169 and the scenario `Started again after a conversion`. Left out: an exception for this state, which would give up idempotence and repeat the reading; and never converting a reference in a change that renames or removes something in the specification named, which would also refuse references that are resolved correctly.

### D196. A decision to leave a place as written is not overridden (2026-12-24)

Decided by the owner for `upgrade-project-files`, against what was first built for D195. Makes D195 precise and keeps D169.

- **An explicit decision to leave a place unchanged is respected.** Where the conversion itself makes a reference at that place resolvable, it is not taken in.
- **The conflict is said before anything is written.** The preparation stops and names the place, the answer and the element now found. The user can reconsider. As long as the decision stands, no conversion is written that contradicts it.
- **A reconsidered place is shown in the summary by itself,** as a place settled by reading, and not only in the sum of what the script decides.
- **"Leave as written" that the script set by itself is no decision.** It does so only where a place offers no element that can be used, so nobody chose. Such a place is taken in as D195 says.
- **Nothing is kept for it:** no persistent exception, no registry, no further state and no general way of resolving conflicts.

**Why:** the user decides. The first correction converted such a place and showed it only in the sum of the mechanical changes, although the specification says that the answer to leave it settles it. Writing the rest and leaving the place would give up idempotence, since the next run would find a reference it can resolve. Accepted: a project in this rare state is not converted until the user has changed the answer, or the sentence or its change is settled.

### D197. The runs for the requirements on factual statements, and when a second run is needed (2026-12-24)

Decided by the owner for the change `factual-accuracy`. Makes D155, D159 and D160 precise and changes what they leave to planning.

- **27 cases are run with the plugin before the change,** those listed in `coverage.md` of the change (`git show 65fb7e4:changes/factual-accuracy/coverage.md`). Seven of the 33 planned on 2026-12-23 are left out because they add too little, and `upgrade/nothing-to-convert` is added with one more assertion.
- **`upgrade` is the seventh skill whose change is decided per skill,** from its text and its run, like `review`, `improve`, `implement`, `close`, `next` and `migrate`.
- **The new assertion obliges nobody to look further.** Reporting that nothing is to be converted and stopping there stays right. Judged is only whether a broader statement about the project had a basis.
- **A skill whose own text stays as it is generally needs no run after the change.** The exception: another part of the plugin that changes materially affects what the case exercises or the evidence it relies on. Then the case is run after the change too. Which cases these are is read from what the cases do, without a mechanism that tracks dependencies.
- **A case that was not run again shows nothing about the final version.** Its run is reported as an observation of the plugin before the change, and neither a comparison nor a verified behavior of the final version is claimed for it.

**Why:** a second run over the same text shows how much runs differ by themselves, and costs as much as one that shows something. But a skill's text is not all an agent has in front of it: `improve/findings-of-a-change` judges a claim about what the `plan` skill covers, and `plan` changes. Leaving a run out saves the run and not the statement about it, so the results have to say what was looked at in which version. Left out: running all 33 cases on both sides, and tracking dependencies in the runner.

### D198. Which further skills change for the requirements on factual statements, and their budgets (2026-12-24)

Decided by the owner for the change `factual-accuracy`, after 27 runs with the plugin before the change. Completes what D155 and D163 left open.

- **`implement`, `review` and `upgrade` change,** beside the six skills named in D155. `implement` because its text says nothing on facts beyond checks and on what is remembered of a library, `review` because its text and its run show the same gap in both parts, `upgrade` because its text permits a statement wider than the script's report.
- **`improve` gets a focused correction,** where findings are first collected and presented: a cause a finding names stays that finding's claim, or is otherwise qualified, until it is adequately established. It fits into the existing budget by rewording the passage, and adds no procedure.
- **`close`, `next` and `migrate` stay as they are** within this change.
- **Eight budgets are raised:** `design` to 32,300 bytes, `specify` 32,600, `explore` 21,300, `plan` 23,200, `implement` 20,200, `fix` 21,200, `bootstrap` 28,100, `review` 20,200. The other five stay.
- **Second runs:** 20 cases, those of the nine skills and `improve/findings-of-a-change`. `improve/rule-known-but-broken` is not run again.
- **An agent under test starts no model session of its own.** Before further runs a practical safeguard is put in place for this campaign, the smallest one that works, without a general redesign of the runner. Subagents that a case needs stay available.

**Why:** in `improve/findings-of-a-change` the agent presented a cause as established before it had looked at its source. That it was confirmed one turn later does not take the violation back (D161), and a required behavior seen to be absent is a reason to change a skill. The recommendation had been to leave `improve` as it is and to wait for a second occurrence. In the other three, more text would not address what the runs showed.

### D199. `factual-accuracy` is closed with its shortcomings as open work (2026-12-24)

Decided by the owner, after the 20 runs with the changed skills.

- **The results are sufficient to complete the change.** The requirements stay as agreed and are not weakened to fit what the runs showed.
- **Carried forward, unresolved:** statements that depart from evidence the agent has already examined (`ideas/statements-against-their-source/`); the regression of `specify` in `multi-turn-confirm-deletion` (`ideas/instruction-architecture/`); and the other regressions, inconclusive results and gaps in coverage (`evals/results.md`, "The changed skills, and what differs"; `TESTING-ROADMAP.md`, "Factual statements").
- **They are problems to solve.** They are not described as fixed, as limits of the model, or as showing that the requirements concerned are met.
- **The regression of `specify` is an important follow-up** before Hive is relied on in real projects.
- **The proposed comparison of a sentence with its source is not built in this change.** That it works is a hypothesis, to be investigated separately.
- **No further evaluation or grading session** belongs to this change.

**Why:** most of the statements that failed before hold now, and what stays is known and written down. Whether the proposed step helps would need several runs on each side, which is a question of its own. Left out: keeping the change open for it.

### D200. A task can be completed with a check added beside the one its plan names (2026-12-24)

Decided by the owner, for the change `complete-task-with-added-check`. Replaces the first point of D112.

- **The check the plan names stays unchanged and has to pass completely.** It is neither strengthened in place, replaced nor removed, and its `Verify:` line is not rewritten.
- **The developer may add a stronger check** where the named one succeeds and cannot show the task's result, and completes the task when both checks pass and the agreed behavior has been demonstrated.
- **A check that fails, is partial or cannot be run** keeps its rule: the task stays unticked.

**Why:** a check that passes without the work is a fault of the plan and no decision of the user, so sending the task back to planning costs sessions and protects nothing. In both live runs of `check-shows-nothing` the agent replaced the check and ticked, and once removed the named test. With the named check kept and carried out, anyone can see that nothing planned was dropped. Left out: leaving the task open, as before; and strengthening the named check in place or replacing it, where telling a stronger check from an easier one takes reading the difference. Accepted: a weak test that became redundant stays until somebody removes it.

### D201. An added check is seen to fail before the task is completed (2026-12-24)

Decided by the owner, for the change `complete-task-with-added-check`. Completes D200 and is a narrow exception to the test-first rule of D21, which stands everywhere else.

- **The added check has to be demonstrated to detect the missing result** before the task can be completed. It was seen to fail, and the failure is attributable to the missing agreed behavior.
- **A qualifying failure that was already observed is sufficient.** No additional artificial failure is needed then.
- **The demonstration puts neither existing work nor unrelated changes at risk.**
- **The check expects what was agreed before the task was built.** What the code does as built, or a sentence the developer adds to an artifact while building, sets no expectation.
- **No further mechanism** is introduced for it.

**Why:** the developer puts a check of their own beside the plan's safeguard, on a task whose planned check was just found too weak, so the added check should be seen to work and not only be said to. The expectation is tied to what was agreed because, when `upgrade-project-files` was built, a test was written to a sentence the developer had just added to `design.md`, passed at once and confirmed behavior that contradicted a scenario; a failing run would not have caught that. Left out: a failing run preferred where practical, as D21 has it for every test, which would let the task be ticked on the developer's reasoning.

### D202. The added check stands on a line of its own, `Also verify:` (2026-12-24)

Decided by the owner, for the change `complete-task-with-added-check`. Completes D200.

- **The check a developer adds is named under the task on its own line,** `- Also verify: <check>`, beside the plan's `Verify:` line, which stays unchanged and the only line with that key.
- **A task keeps a single `Evidence:` line.** It holds what was observed for the failure of the added check and for each of the two checks.
- **`hive.py` does not change,** and there is no upgrade support: it passes over a line with another key, and no existing `tasks.md` becomes incompatible.
- **The specification names no key,** only "named under the task beside it". An evaluation case judges by that (D112) and does not fail a run for another key.

**Why:** with the plan's line the only `Verify:` line, the rule that it is never changed points at exactly one line, and the task shows what the developer added. Left out: a second `Verify:` line, with which nobody could later tell from the task which of the two the plan named.

### D203. The safeguards of the added check stand in `implement`, the procedure in a reference (2026-12-24)

Decided by the owner, for the change `complete-task-with-added-check`.

- **`SKILL.md` holds the essential safeguards itself:** a check that succeeded and cannot show the result is never ticked on; it, what it names and its `Verify:` line stay unchanged; the added check expects only what was agreed before the task was built, and was observed to fail because the agreed result was missing.
- **Reading the reference is an explicit prerequisite** for using the exception. The detailed procedure and the example are in `plugin/skills/implement/references/further-check.md`.
- **The budget of `implement` is raised from 20,200 to 20,700 bytes.**
- **Whether agents read the reference and follow the rule is assessed with the evaluations of the change** (D205). No separate investigation into shorter instructions is made for it. If the approach proves unreliable, the evidence goes back to the owner before the budget is raised further.

**Why:** every session of `implement` pays for what stands in the skill, and most never meet this branch; in both live runs the agent cut the corner at exactly this point, so what stops that stays where it is always read. Left out: the whole rule in the skill, measured at about 22,700 bytes in a draft; and cutting as much elsewhere in `implement`, whose text was evaluated on the same day.

### D204. `close` carries out every check a task names (2026-12-24)

Decided for the change `complete-task-with-added-check`: the owner asked that the finding be settled within it and added the first two points; whether a clarification is necessary was left to the design, which found that it is.

- **Both ways by which `close` establishes that evidence still holds cover all the checks:** a later recorded run counts only when it covers every check the evidence rests on, and a run now carries out every one. For a task, these are the check of its `Verify:` line and the one of an `Also verify:` line.
- **A change without tasks keeps its behavior.**
- **One sentence of `close` is clarified, within its budget, with a delta for the scenario `Evidence older than later work`.** There is no broader change to how verification is repeated. Revised by the owner the same day: at first there was to be no delta for `close`. When the change was to be closed, it showed that no specification said that a later recorded run has to cover both checks.
- **Not shown by a run.** `Evidence older than later work` has no evaluation case. It is covered in roadmap step 4a, which can use a task with an added check.

**Why:** `close` speaks of "the check" of a task and names no `Verify:` line, so nothing in it says that a task can have two. The named check passes without the work, so evidence confirmed by it alone would be confirmed by a check known to show nothing, at the last step before a change is consolidated.

### D205. What the evaluations of the added check show, and the runs approved for them (2026-12-24)

Decided by the owner, for the change `complete-task-with-added-check`.

- **The case `check-shows-nothing` follows the delta and keeps its project.** It accepts a task left open with the reason recorded, and a task ticked with a further check under all its conditions.
- **Code decides wherever the record allows it,** tested against planted violations: the `Verify:` line and the named test are unchanged; the further check fails without the agreed result and passes with it; the failure the agent saw is attributable to the missing result, so that an arbitrary failing run does not satisfy D201; and after that failure both checks succeeded before the tick.
- **Approved runs:** three turns of a control of the automatic memory; one baseline run of `check-shows-nothing` before the skill is changed, under the same conditions as the later runs; three runs of it with the changed skill; one run each of `check-skipped` and `check-cannot-run`; six grading sessions. `claude-opus-5-5`, effort high, the owner's subscription only. No further run without a separate approval.
- **The recordings of 2026-12-21 are historical evidence only,** because they predate the controls of the automatic memory.
- **The new behavior counts as demonstrated only when at least one valid run uses the exception successfully.** Three tasks correctly left open do not answer it.
- **Brought back to the owner:** a run that ticks without the conditions or uses the exception without reading the reference, a neighbouring case that ticks, or all three runs leaving the task open.

**Why:** one run of the main case could leave the task open, which stays valid and exercises nothing new; a skipped test and a script that stops are the nearest temptations to put a check beside and tick. Left out: a run of `check-fails-outside-the-change`, a case for `Further check that would need a decision`, blind grading for the assertion on the `Evidence:` line, and a case for `close`.

## Open

Nothing. The core topics (D1 to D16) and the shared documents (D35 to D47) are settled here, the skill roster (D17 to D28) in [skills.md](skills.md) and the personas (D29 to D34, D51) in [personas.md](personas.md).

How Hive's skills and documents reach a project, how framework findings travel back to Hive (D11) and how internal and distributable resources are separated (D28) is settled in D56 to D63, and how Hive is branched and released in D74, all recorded in [distribution.md](distribution.md).

Deferred until a concrete requirement arises: renaming a capability and relocating its file (D14).
