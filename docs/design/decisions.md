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

**Living specifications** keep the established structure: one Markdown file per capability with a purpose, requirements, and scenarios under each requirement.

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

- Requirement statements use SHALL/MUST as defined in RFC 2119 and RFC 8174.
- Scenario steps use the Gherkin vocabulary (GIVEN, WHEN, THEN, AND) as Markdown bullets.
- Identity is by name: capability, requirement name, scenario name. There are no requirement IDs.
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

- Living specifications use one Markdown file per capability (`specs/clubs/lifecycle.md`); domain folders are optional. No folder-per-capability with a fixed `spec.md`, and no framework-named root.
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
| Dependency | Declared | A `## Depends on` section in the dependent change's `idea.md`, naming the other change with one line of reason |
| Stale assumption | The living spec changed after the delta was last edited | None; Git history of the two files answers it |

- Cycles are found by following the `## Depends on` sections.
- A dependent change may be specified and designed before its prerequisite is built, and its delta may build on behavior that exists only in the prerequisite's delta. Implementation and consolidation wait for the prerequisite.
- When a change is consolidated or dropped, the same activity updates the changes that depend on it.
- Known limit of the stale check: it needs committed work and covers only capabilities the change modifies, not ones it merely relies on.

**Why:** this is change and dependency management, not backlog management. Overlap, conflict and staleness can be read from the files and Git, so recording them would create a second source that goes out of date.

### D5. Skill architecture (2026-12-08)

- Every Hive skill name starts with `hive-`, for example `hive-specify`. The command is then the same in every coding agent (`/hive-specify`, `$hive-specify`) and cannot collide with built-in commands or other frameworks.

- **A skill is a command that starts an activity.** It says what the activity does: what to read, who to talk to, what to produce, and when it is finished. It does not define how something is written.
- **Shared knowledge lives as documents in the Hive repository, each written once.** The specification format is one such document.
- **This is a general principle (2026-12-09).** Whenever several skills need the same procedural instructions, conventions or behavioral rules, these have a single authoritative definition in a shared document. Possible examples, not a list of documents to create: project knowledge discovery, handling open questions, artifact creation and refinement, session log handling, dependency handling, persona collaboration.
- A skill explicitly references the shared instructions it requires. Where they apply, reading and following them is mandatory, not optional.
- Shared documents are loaded selectively; a skill does not load every shared document because it exists.
- Avoid both duplicated instructions across skills and fragmentation into many small documents that add context-loading overhead.
- No skill invocation mechanism, inheritance, instruction-composition engine or other infrastructure is introduced for this.
- **Skills refer to these documents and never repeat their content.** For example, `hive-specify` says "write the delta specs following the specification format document"; the document says what a requirement, a scenario and a delta look like.
- **How the documents reach a project where Hive is used is decided together with installation, later.**

- **Skills live in `skills/`, one folder per skill, with the instructions in `SKILL.md`.** This is the shape the Agent Skills standard defines.
- **Each skill file starts with two fields:** its name, and a sentence saying when to use it.
- **Hive's documents live in `docs/`.** The documents skills refer to sit there directly; design records stay in `docs/design/`.
- **Whether a skill needs scripts, helpers or examples is not decided here.** It is decided for each skill when that skill is written.

```text
skills/
  hive-specify/
    SKILL.md
docs/
  specification-format.md
  design/
```

- **A skill refers to another skill by its name,** for example "continue with `hive-design`", never by file path. Coding agents install skills in different folders, so a path breaks between agents. A single file that several skills need is a shared document in `docs/`.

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
- Each persona is one document in `docs/personas/`, written once. A role is a label inside it for now; it becomes its own document only if several personas end up repeating the same text about it.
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
| says `None` | The final completeness and consistency review was performed and found nothing open |

- `None` is written only after the final completeness and consistency review. Finding no questions during initial creation does not make an artifact complete.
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
| Delta specs developed, no behavior question open | Behavior settled | Technical design, or a review first |
| `design.md` has open questions | Design not settled | Continue technical design |
| `design.md` settled, no `tasks.md` | Design settled | Plan the tasks |
| `tasks.md` has unchecked boxes | Being built | Continue implementation |
| All boxes checked, including verification tasks | Built and verified | Consolidate into the living specs and delete the change |

- Hive recommends and the human decides. A missing `design.md` can mean "not yet" or "not needed"; Hive offers both.
- There are no workflow definitions. Each skill states what it needs and what it produces.

The artifact names and directory structure of D3 are unchanged. The templates, their required sections and their content conventions are designed together with the corresponding skills.

### D9. Temporary session log (2026-12-08)

The session log is persisted working context for an ongoing development activity. It is not project memory, permanent documentation, a decision registry or an additional source of workflow state. D8 remains authoritative.

**Five rules**

1. It holds only what the artifact does not: reasons and rejected alternatives, temporary working assumptions and their context, and where the conversation stopped. A decision or an open question never lives only in the log; it goes into the artifact.
2. It sits next to the artifact it serves, inside the idea or change folder.
3. It is written as the conversation goes, entry by entry (append-only), never only at the end.
4. A new session reads the artifact and the log, says where things stand, and continues.
5. It is deleted when its activity is successfully completed. Before deletion, information with lasting relevance is consolidated into its authoritative destination. Nothing is archived.

**Assumptions and open questions**

- An unconfirmed assumption that materially affects the expected outcome of an artifact is immediately recorded as an open question in the responsible artifact. It must not stay only in the log until the final review.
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

- What happened during the work: the user's corrections, review comments, failed checks, departures noted in `tasks.md`, and the knowledge problems from D10. Existing project memory systems may add input; they stay optional and independently managed.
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
- How findings travel from consuming projects back to Hive is deferred until installation is designed. No feedback system, issue tracker integration or separate findings store is introduced for this.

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
- Not decided: where cross-component cases sit inside `evals/`.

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

## Scope of the design sessions

The owner limited the first sessions to the core of the framework (D1 to D16). The skill roster was decided in its own session and is recorded in [skills.md](skills.md) (D17 to D28). The personas were decided in their own session and are recorded in [personas.md](personas.md) (D29 to D34). Decided in separate sessions, not here:

- The writing of the persona documents (D6).
- The writing of each skill, including its templates, the shared documents it needs, and whether it needs scripts, helpers or examples.

## Open

The core topics (D1 to D16) are settled here, the skill roster (D17 to D28) in [skills.md](skills.md) and the personas (D29 to D34) in [personas.md](personas.md). Still open:

- D12: where cross-component evaluation cases sit inside `evals/`.
- Points left open for the persona documents are listed under "Open" in [personas.md](personas.md).
- Points left open for the writing of the skills are listed under "Open" in [skills.md](skills.md).

Deferred: how Hive's skills and documents reach a project (installation), including how framework improvement proposals travel from projects back to Hive (D11) and how internal and distributable resources are separated (D28).

Deferred until a concrete requirement arises: renaming a capability and relocating its file (D14).
