# Skill decisions

Agreed decisions on which skills Hive has: their names and, for each, what activity it starts, what it reads, what it produces and when it is finished. The skills themselves are written separately, from this document.

The numbering continues from [decisions.md](decisions.md), which holds the core decisions D1 to D16. References to D1 to D16 below point there. The conceptual foundation is [Hive-Framework-Description.md](../../Hive-Framework-Description.md); supporting evidence is in [research-findings.md](research-findings.md). Only decisions confirmed by the project owner are listed as established.

**What a skill reads has changed since these entries were written.** They name shared documents in `plugin/docs/` that each skill read at its start. Since D69 to D73 in [decisions.md](decisions.md) a skill carries what it applies; `communication.md`, `questioning.md`, `verification.md`, `personas.md` and `artifacts.md` no longer exist, and `knowledge-discovery.md` became `delegated-investigation.md`. The rules the entries establish hold; where they say a document is read, the skill now states the rule itself. The entries are kept as they were decided.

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

### D18. Skill `hive:explore`: discovery (2026-12-09)

Discovery is one skill. Brainstorming, research, idea refinement, critical questioning and feasibility exploration are techniques inside it; the skill selects and combines them as the discussion needs, and the user never switches commands as the conversation evolves.

| | `hive:explore` |
| --- | --- |
| Starts | Exploring a new thought, or continuing an idea already in `ideas/` |
| Reads | What the user brings; the existing idea folder and its session log, if any; the living specifications, pending changes and project knowledge that bear on the idea |
| Produces | `ideas/<name>/idea.md`, with discovery material beside it where justified |
| Finished when | The user has enough information to decide whether to pursue, park or discard the idea |

**Boundary to product definition**

- Exploration establishes whether an idea is worth pursuing and a sufficiently understood concept. Product definition then determines precisely how the software behaves.
- `hive:explore` is not responsible for completely defining business behavior, resolving every behavioral question or producing delta specifications.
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
- **Brainstorming (owner, 2026-12-11, D65).** The skill says what makes it productive: starting from the problem, approaches that differ in kind, ideas before judgment where judging early would end the search, questioning unestablished restrictions, changing the angle when only variations come, then weighing and converging on one concept. The user may take part, leave the generating to Hive or delegate the choice. There are no quotas, rounds, technique menus, counters or session files, and an obvious, adequate solution goes straight to evaluation.
- No standalone research or brainstorming command in the initial framework. One may follow if practice shows an independent outcome that qualifies under D17.

**Why:** real exploration flips between generating, checking and narrowing, so separate commands force the user to say which one they are in. BMAD splits this into three skills with three records for one idea, and its brainstorming skill grew a convergence step that overlaps its idea-hardening skill.

### D19. Skill `hive:specify`: product definition (2026-12-09)

Taking up an idea, establishing its scope and defining its expected behavior are one activity. Creating, naming, moving or splitting a folder does not justify a command of its own.

| | `hive:specify` |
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

**Clarified when the skill was written (2026-12-09)**

- **A change that needs something outside its scope.** `Depends on` names changes only, never ideas (D4). The valid options are: bring the required behavior into the current scope with the user's agreement; take the prerequisite up as a change of its own and declare the dependency; leave the matter as an open question until scope or dependency is settled. The scope is never widened silently.
- **Final review.** It establishes that the expected business behavior within the scope is covered by the applicable living specifications and the delta specifications together. The deltas cover every actual behavioral change and introduce no behavior outside the agreed scope. A change that preserves or restores established behavior gets no artificial delta.
- **Validation problems.** An unambiguous mistake of form is corrected directly. A behavioral ambiguity is resolved under the questioning rules (D41), never silently.
- **Next activity.** Recommended from the work that actually remains (D48). A completed product definition does not necessarily lead to technical design, planning or implementation.
- **Knowledge discovery.** Enough discovery is done at the start to make consequential decisions about scope, about splitting an idea and about dependencies on facts. More detailed discovery continues throughout product definition.
- **Changes without a delta.** `idea.md` references the relevant living specifications where they apply and exist. A purely technical change never requires bootstrapping merely because no living specification describes the behavior it preserves; bootstrapping stays necessary when existing behavior must be established before it can reliably be changed (D26).
- **Purpose.** A delta updates the Purpose of a capability with `MODIFIED Purpose` when the change alters what the capability is for. The new Purpose reflects the agreed behavioral change and neither adds behavior nor widens the scope.
- Taking up an idea whose exploration is unfinished follows D50. A decision that changes behavior later work already rests on follows D49.

**Why:** deciding which part of an idea is built now is scoping, and scoping is product definition. OpenSpec's separate `new-change` skill creates an empty change folder and stops, leaving a second command to write anything. ADEV's `specify` refuses to run without a prior brainstorm artifact, which gives a bug fix no direct entry.

### D20. Skills `hive:design` and `hive:plan`: technical design and implementation planning (2026-12-09)

Technical design and implementation planning are two skills. They have different responsibilities, outcomes and completion criteria, and the separation matters for context management, independent sessions and collaboration between different people.

| | `hive:design` | `hive:plan` |
| --- | --- | --- |
| Starts | Technical design for a change, new or continued | Implementation planning for a change, new or continued |
| Reads | The change's `idea.md` and deltas; the affected living specifications; the code; project knowledge such as guides, architecture and conventions; the design of changes it depends on; its session log | `idea.md`, deltas, `design.md` if there is one; the current code; the project's testing and verification conventions; the state of changes it depends on; its session log |
| Produces | `design.md`: the technical decisions with their rationale, and `Open Questions` | `tasks.md`: the implementation tasks and verification activities, each task stating how it is verified, and `Open Questions` |
| Finished when | The final review is done and `Open Questions` in `design.md` says `None` | All necessary tasks and verification activities are defined, the final review is done and no planning question remains open |

Both need settled behavior: an open behavioral question in `idea.md` blocks them (D8).

**Responsibility boundaries**

- `hive:design` owns the technical decisions needed to implement the agreed business behavior.
- `hive:plan` translates the agreed behavior and the applicable technical decisions into concrete, actionable tasks. It never silently becomes another technical design or product definition.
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
- `hive:design` may conclude that the change warrants no `design.md`.
- `hive:plan` works without a `design.md` when no unresolved technical decision requires one.
- **What belongs to design is said in the skill (2026-12-11).** `hive:plan` looks for a missing technical decision before it writes tasks, also when a question about behavior is open at the same time. It keeps four things apart: what is established and only has to be carried out; what follows necessarily from that; ordinary details and the division of the work, which planning settles; and a significant decision nobody has made, which belongs to `hive:design`. The criterion for "significant" had stood only in `hive:design`; since D66 it is defined once, in `plugin/docs/artifacts.md`, for every skill. This is no obligation to design first: a change that leaves nothing of the last kind is planned without a design, and none is asked for as a precaution. Found by evaluation (batch 8 in `evals/results.md`).
- A trivial change may proceed without `tasks.md` when implementation and verification can be done directly.

**Sessions.** Both are independently startable and resumable. Each owns its final review and its session log (D8, D9). They may be run one after the other, but never have to share a conversation.

**Clarified when the skills were written (2026-12-09)**

- **Lasting decisions.** `design.md` is deleted with the change. A technical decision becomes a finding for `hive:improve` only when it is meaningful lasting project knowledge that the project's knowledge does not already hold. **Changed by D64 (2026-12-11):** such a decision is no longer a finding and no longer depends on `hive:improve`. It is marked with the decision in `design.md` as lasting knowledge and written into the project's knowledge with the user's approval, at the latest when the change is closed. Decisions are not converted into findings automatically, and existing authoritative knowledge is not duplicated.
- **An artifact started by another activity.** When planning or implementation finds a technical decision that has not been made and the change has no `design.md`, one is created that holds this open question. An artifact created this way is incomplete until the activity that owns it completes it (D8).
- **Behavior that comes up during the design (D54, clarified 2026-12-11).** A wording of the specifications with more than one reading, and the permission or outcome of an operation the design adds, are gaps in the behavior. `hive:design` may discuss and recommend; the answer is decided and recorded in product definition, also when the user gives it during the design or has delegated the technical decisions.
- **Test order in the plan.** Whether tests come before or after the code they cover follows the project's conventions (D40).

**Why:** D8 already lists "continue technical design" and "plan the tasks" as separate next steps with separate artifacts. A combined skill would have two finish lines, would write the task list at the end of a long design discussion, and would leave a small change that needs tasks but no design without a clean entry. Superpowers and Pocock separate the two; Superpowers writes its plan explicitly for someone who has seen neither the code nor the specification.

### D21. Skill `hive:implement`: implementation (2026-12-09)

Implementation is one skill. Testing, debugging and task-level verification are integral parts of it: techniques used to reach the implementation outcome, not activities with commands of their own. This follows directly from D17.

| | `hive:implement` |
| --- | --- |
| Starts | Building a change, new or continued |
| Reads | `tasks.md`, or for a trivial change `idea.md` and the deltas directly; the specifications, `design.md` and project guides the tasks refer to; the code; whether the changes it depends on are built (D4); whether the living specifications moved since the delta was written (D4) |
| Produces | Code and tests; boxes ticked in `tasks.md`, each task verified the way it states; departures and findings noted in `tasks.md` for the closing review, or in `idea.md` when the change has no `tasks.md` (D44, D45) |
| Finished when | Every box is ticked, including the verification tasks, each backed by evidence actually obtained, not by the agent's assertion |

- Open questions in `idea.md`, `design.md` or `tasks.md` block it (D8).
- A gap found while building goes to the responsible artifact as in D20 and is not silently decided in code.
- **Several sessions.** The skill never assumes the implementation happens in one session. It resumes from the existing artifacts, the current code, the completed tasks and the recorded findings, without repeating completed work and without relying on an earlier conversation.
- Working directly or delegating tasks to subagents is an internal execution decision, not a reason for separate skills.
- Reusable testing, debugging and verification procedures may be shared documents where appropriate (D5).
- Running the planned verification during implementation and independently reviewing the resulting implementation are two different responsibilities. Independent review is decided separately.

**Clarified when the skill was written (2026-12-09)**

- **Before building.** The skill checks what is blocked (D52), that every prerequisite change is built and verified (D53), and that what its deltas build on has not moved. The stale check and the renewed validation use the projected state while declared prerequisites are not yet consolidated (D46). A delta that no longer fits is a behavioral question in `idea.md`.
- **Prerequisites.** A prerequisite is not built merely because it is consolidated or every box is ticked. Its completion is determined by the artifact and verification rules, including for a prerequisite without a `tasks.md` and one that needs no implementation work. No completion status is introduced.
- **A missing `design.md`** is treated like a missing `tasks.md`: the skill establishes whether it is absent because none is needed or because significant technical decisions have not been made yet. Implementation never makes decisions that belong to technical design.
- **Open questions and continuation.** The same blocking rule holds at the start, in a continued session and from the moment an artifact is reopened (D52). Implementation is not complete while a question that blocks it is open.
- **Unrelated defects.** An existing defect that has nothing to do with the change is not corrected within it; the scope of an active change is not widened. `hive:fix` is recommended.
- **Test-first (D40).** The project's conventions decide the order. Where the project has none, writing the test before the code is the default where practical. Tests written after the implementation are valid verification evidence too. Showing that a new regression test detects the original defect is preferred where practical, but no artificial failure and no unnecessary change to the code is required to show that a test can fail. The verification requirements stay authoritative.
- **Work the plan does not contain.** A necessary step that needs no new decision is added to `tasks.md` with its `Verify:` line and noted under `Findings` as a departure from the plan. A question of order or prerequisites is an open question in `tasks.md`.
- **Delegation (D42).** A subagent receives the task and what it refers to, not the conversation. Its report is not evidence: the result is inspected and the task's check carried out before the box is ticked.
- `plugin/docs/debugging.md` and `plugin/docs/questioning.md` are loaded only when needed (D48).

**Why:** separate commands would work the same checklist and reload the same context. Superpowers has two skills that execute the same plan and differ only in whether work is delegated. ADEV splits implementing, test writing, debugging, recovery and validation into five commands and measured about 31K tokens of duplication from re-invoking skills within one lifecycle. OpenSpec's apply skill and BMAD's build skill treat this as one activity.

### D22. Skill `hive:review`: independent review (2026-12-09)

Independent review is one skill. Its procedure is the same whatever is reviewed; the criteria, the relevant knowledge and the participating personas differ with the subject.

| | `hive:review` |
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
- There is no mandatory review gate and no second review command. Producing skills and guidance may recommend `hive:review` by name.
- Which personas review what is settled in D34 ([personas.md](personas.md)).

**Clarified when the skill was written (2026-12-09).** This also settles what D34 left open: how several independent reviewers are run and how their findings are consolidated.

- **Running.** Each reviewer is a separate agent with a fresh context, run at the same time where the coding agent allows it. It receives the full text of its persona definition, the subject, the files under review and what they must agree with, the locations of the shared documents it needs, and a fixed set of reviewer instructions that the skill contains. It receives nothing from the conversation and no other reviewer's findings. It changes nothing.
- **A finding** states its kind (defect, open question or suggestion), where it is, what is wrong or missing, what it is measured against, the evidence, and what would settle it. A reviewer's preference is a suggestion, never a defect.
- **Consolidating.** Each finding is checked against the place it names before it is presented; one that cannot be confirmed is presented as unconfirmed, not dropped. Findings that say the same are merged with their authors kept, and real differences between reviewers are kept as they are. The conducting agent adds no findings and leaves none out.
- **No second agent.** A session that did not produce the work reviews in its own context, one reviewer after the other, and says that the reviewers were not independent of each other. A session that produced the work says plainly that a review there would not be independent and recommends a new session (D7).
- **Fresh in fact.** A reviewer must genuinely have an independent context. A subagent that inherits the producing conversation does not establish independence (D7).
- **Dismissal and the state of the work.** Three kinds of finding are kept apart: a finding that is incorrect or cannot be substantiated; an optional suggestion the user rejects; a confirmed defect, contradiction or invalidated evidence that the user chooses not to address now. The first two are dismissed without changing the work. The third is recorded: the invalidation rules apply whenever the evidence shows that an earlier completion claim no longer holds (D49), and a confirmed failed verification is never left recorded as successful. The user decides whether and when the work continues; the artifacts state its condition accurately. This makes the review neither mandatory nor an approval gate.
- **No behavior through a reason (2026-12-10).** A finding is recorded only with the reason it actually rests on: established behavior, a technical decision, a guide or convention, a technical fact. An unestablished rule about behavior does not enter the change as the justification of technical work, because the later activities rightly take such a statement for agreed behavior that the specifications lack. When a rule is established is defined in `questioning.md` and not repeated. A missing rule the change depends on is an open question; one it does not depend on is mentioned to the user and neither recorded nor blocking. Occasion: a review task to return nothing from an operation gave a visibility rule nobody had agreed as its reason, and the product definition was reopened twice for a one-line change ([evals/results.md](../../evals/results.md)).
- **Code work on a change without `tasks.md`.** A trivial correction is recorded as a `Reopened:` line under `Verification` in `idea.md`, also when no entry existed before (D53). No earlier evidence is invented, no artificial open question is created and no task list is required. `hive:implement` treats such a line as outstanding work. Larger work gets a `tasks.md` that holds the tasks and that `hive:plan` completes.
- **Scope of an implementation review.** The change's implementation is told apart from unrelated modifications in the working tree, from the artifacts, the code, the Git history and other project evidence. An uncommitted modification is not attributed to the change automatically. Where the scope cannot be established reliably, that limit is stated with the findings. No Git workflow and no change-tracking infrastructure is introduced.
- **Whole-change review.** It also measures the change against the living specifications and the relevant authoritative project knowledge, not only its artifacts against each other.
- **Checks during a review.** Reviewers may run checks, but leave the work under review unmodified and do not interfere with each other. Where parallel checks would conflict over shared resources, they run one after the other or in an isolated environment the project supports.
- **Announcement (owner, 2026-12-11, D65).** The user is told the subject, the scope and the reviewers before the first reviewer starts, also when nobody is there to answer. It informs and is no gate. The requirement existed, but stood at the end of the section on which code belongs to a change; five of five unattended runs reported the scope only afterwards. It now stands directly before the reviewers are started. Whether its place was the cause is not established. **Not achieved in headless evaluation:** in 14 starts with five wordings no announcement appeared as a message. A task without Hive suggests that the execution environment or the model is the cause, which is not proven, and the interactive interface has not been checked (batch 8 in `evals/results.md`). The requirement stays, in a short form, and nothing is built around the behavior (owner).
- **Presenting findings (owner, 2026-12-11, D65).** Ordered by consequence, not by kind: an undecided behavior can weigh more than a small defect. Each says what it is, what it means in practice and what shows it. Evident, independent corrections may be put together, a substantial decision is discussed on its own (D41), and grouping authorizes nothing.
- **No loop.** There is no automatic second round; reviewing the corrected work again is a new decision of the user.
- **Interrupted settlement.** Findings not yet settled are kept in `hive-review.log.md` until the last one is settled (D37). This is the only log the skill reads.

**Why:** a reviewer who followed the discussion tends to agree with it (D7). Per-subject review skills would repeat the same procedure; BMAD ended up with two review commands for code. ADEV's specification review writes a review file and a status field, which D3 and D8 exclude. Metaswarm's automatic gates make review mandatory at every stage, which the description rejects.

### D23. Skills `hive:improve` and `hive:close`: knowledge consolidation and closing a change (2026-12-09)

Knowledge consolidation and change closure are two skills with independently meaningful outcomes. `hive:close` guards the order between them, because closing deletes the artifacts that record the findings.

| | `hive:improve` | `hive:close` |
| --- | --- | --- |
| Starts | Knowledge consolidation (D11): learning from a change before it is closed, or from a single finding at any time, with or without an active change | Closing a change, with two distinct outcomes: consolidating a built and verified change into the living specifications, or discarding a change that will not be built |
| Reads | The findings: what the user reports, the `Findings` sections of the change's artifacts (D45), review comments, failed checks, optional project memory; the project instructions and knowledge each finding concerns | The whole change; the living specifications its deltas target and their Git history (D4); the `Depends on` sections of other changes; the consolidation rules in the specification format document |
| Produces | Per finding a root cause and, where justified, a concrete proposal; after approval, the applied change, verified where practical. "No improvement justified" is a valid result | Consolidating: living specifications with every delta operation carried out, dependent changes updated, the change folder deleted. Discarding: the folder deleted and dependent changes updated, nothing merged |
| Finished when | Every finding has ended in an applied improvement, a rejected proposal, or no change | The living specifications reflect the change and the folder is gone; or the change is discarded and its consequences are recorded; or nothing was changed because a check failed |

**`hive:improve`**

- It improves project-owned knowledge and mechanisms: project guides, architecture documentation, coding conventions, project instructions, knowledge discovery and references within the project, and project-specific validation and verification mechanisms.
- Every improvement follows the root cause analysis, approval and verification principles of D11.
- It respects the project's existing knowledge organization and introduces no knowledge structure or lesson store of its own.
- **Framework boundary.** In a consuming project it never modifies Hive itself. A cause that lies in Hive is identified and reported to the user (D11). No feedback system, issue tracker integration or findings store is introduced.
- **Specification integrity.** It never modifies living specifications directly. A proposed improvement that changes specified business behavior follows the specification lifecycle. An incorrect implementation is never legitimized by changing the specifications to match it.

**`hive:close`: preserving improvement opportunities**

- Before deleting a change folder, it identifies the relevant recorded findings, departures and unresolved improvement opportunities, in the `Findings` sections of all the change's artifacts (D45).
- If there are any, the user explicitly decides whether to investigate them through `hive:improve` first or to proceed without. Running `hive:improve` stays optional; silently discarding relevant findings does not happen.
- If there are no meaningful findings, no improvement activity is recommended.
- This holds for discarded changes too: unsuccessful or abandoned work may also hold lessons.

**`hive:close`: preserving lasting knowledge (D64, 2026-12-11)**

- Separately from the findings, and whatever the user decides about them, it identifies what the artifacts about to be deleted hold that still applies once the change is gone and that neither the project's knowledge nor the living specifications hold: established constraints, significant technical decisions later work has to know, accepted hypotheses that stay in force.
- Each is put to the user with a proposed place in the project's existing knowledge and written with approval, as one of the closing's modifications. While one is undecided, nothing is closed.
- A constraint that is still binding is not let go by permission to delete the change; it needs a decision that withdraws or changes it. Other knowledge the user may decide not to keep.
- A discarded change promotes nothing that applies only to the abandoned proposal.
- `hive:improve` is unchanged in purpose: causes of problems in the project's knowledge, instructions and checks. It is not a step for carrying ordinary decisions over.
- The rule itself is defined once, under "Lasting knowledge" in `plugin/docs/knowledge-discovery.md`, which `hive:close` reads at every closing. The skill holds only the procedure.
- A finding stays a finding. An entry under `Findings` that reports a gap or an error in the project's knowledge is not lasting knowledge and is never made a condition for closing. Added after an evaluation run announced such an entry as lasting knowledge (2026-12-11).

**`hive:close`: consolidating versus discarding**

- Consolidating requires completed implementation and verification, no open questions, consolidated prerequisites and successful delta validation. A recorded departure that contradicts the deltas blocks it.
- Discarding requires neither completed implementation nor verification.
- Dependent changes are considered in both cases (D4). When a prerequisite is consolidated, the dependency is resolved. When a prerequisite is discarded, the dependency is never simply removed as if it had been fulfilled: the resulting behavioral, technical or planning gaps are recorded in the responsible artifacts of the affected changes.
- If a discarded change is already partly implemented, its code changes are addressed explicitly, neither silently left behind nor silently reverted.

**`hive:close`: safe closure**

- All applicable checks succeed before any consolidation or deletion is performed. A failed validation never leaves partly consolidated specifications or a deleted change folder (D15).
- A failed check sends the problem to the responsible artifact.

No lesson store, closure status, mandatory retrospective gate or separate discard command is introduced.

**Clarified when the skills were written (2026-12-09)**

- **`hive:close`, checks.** The change must be built and verified as D53 defines, with evidence that still holds. At consolidation the deltas are validated against the living specifications only; the projected state is not used (D46).
- **`hive:close`, one operation.** A closing happens completely or not at all, for consolidating and for discarding alike. It covers everything the closing modifies: the living specifications, the dependencies, open questions, tasks and evidence in other changes, and the change folder. The intended modifications are worked out and their applicability is confirmed before any is made; the result is verified before the folder is deleted, which comes last. If any of it fails, only the modifications this closing introduced are put back. Modifications that existed before and unrelated uncommitted work are preserved; no destructive Git operation is used, and no transaction mechanism is introduced. Recording the reason for a failed check in the responsible artifact is permitted and is not a partial consolidation.
- **`hive:close`, other changes.** Dependent changes have their entry removed. A discarded prerequisite's entry is removed only after the dependent change holds a clear record of what is now missing. When a change is consolidated, the skill determines whether assumptions, technical decisions, implementation work or verification evidence of other pending changes have become invalid (D49). This is not limited to changes with a delta for the same capability file, and a delta that still validates does not show that its assumptions hold. The assessment stays proportional; unrelated changes are not reopened speculatively.
- **`hive:close`, code of a discarded change.** Discarding is never a way to introduce business behavior outside the specification lifecycle (D11). Three cases are kept apart: a technical improvement that preserves established behavior, and a partial implementation that changes no behavior, may stay if the user decides so; code that introduces or changes business behavior does not stay once its deltas are deleted. To keep that behavior, the change is kept, or the behavior, its implementation and its outstanding work are transferred into another regular change before the original is discarded. Otherwise the behavioral changes are removed with the user's authorization. Code is never reverted silently, and reporting that retained behavior is now unspecified is not sufficient.
- **`hive:close`, uncommitted work.** Git is the history of a closed change only for what was committed. Where deleting the folder would destroy uncommitted information that is not preserved otherwise, the skill obtains the user's explicit decision; a warning is not enough. The user preserves the information first or authorizes its deletion. Hive commits nothing automatically, imposes no Git workflow and introduces no archive.
- **`hive:close`, session logs.** A log still in the folder shows a possibly unfinished activity. The skill says so before deleting anything, and the user decides (D37).
- **`hive:improve`, findings after consolidation.** There is no lesson store, and no finding status or registry. A finding is removed when its information is no longer needed or has been written into the authoritative artifact for it, not merely because `hive:improve` has looked at it (D45). Implementation departures stay for the closing; what shows outstanding work, invalid evidence or a contradiction is first recorded where it belongs.
- **`hive:improve`, outcomes.** An approved improvement whose verification fails is not completed: it is corrected within the approved scope, proposed again in revised form, or reported as unresolved. A root cause that cannot be established reliably leads neither to an endless investigation nor to a speculative rule; the user may stop, and the result states the remaining uncertainty. When only some findings of a change were looked into, the report keeps processed and outstanding findings apart.
- **`hive:improve`, reproduction.** For a significant or recurring problem the reproduction is, where practical, a fresh agent context given the same task with the project's instructions as they are. It is also the check the improvement has to pass (D11).
- Neither skill has a lead persona (D32). `hive:close` keeps no session log: everything is worked out and checked before the first modification, so there is no intermediate state to resume.

**Why:** closing deletes the material that learning needs, so two unconnected commands lose it when run in the wrong order, while one combined command mixes two unrelated outcomes and cannot serve a single finding outside a closing. OpenSpec spreads closing over three skills and none looks at lessons. Metaswarm keeps reflection separate and fixes its place before the work is handed off. The word "consolidation" names both activities in the description, so neither command uses it.

### D24. Skill `hive:fix`: defect resolution (2026-12-09)

Defect resolution is its own skill. A compact bug-fixing process creates no temporary change artifacts when there is no meaningful product definition, technical design or implementation planning to perform.

| | `hive:fix` |
| --- | --- |
| Starts | Resolving a defect: the software behaves differently from its established expected behavior |
| Reads | The report (description, error output, failing test); the living specifications that cover the behavior; pending changes that touch it; the code; the project's guides and testing conventions |
| Produces | The root cause; the correction; evidence that the defect is corrected. No change folder |
| Finished when | The defect is corrected and this is shown by sufficient evidence, or the defect has been handed over as a regular change |

**Established versus explicitly specified behavior**

- A defect does not have to violate an explicit requirement of a living specification. Technical defects such as null reference exceptions, memory leaks, deadlocks, resource disposal problems or incorrect error handling may have an objectively correct resolution without a new behavioral specification.
- The deciding factor is whether the expected behavior is sufficiently established and whether the correction needs a new behavioral or significant technical decision. The absence of an explicit requirement alone does not force a regular change.
- If the investigation reveals missing or ambiguous business behavior, `hive:fix` never defines that behavior silently in code.

**Escalation to a regular change.** The defect becomes a regular change when:

- the expected business behavior needs clarification or a new decision;
- the correction changes existing specified behavior;
- significant technical decisions need discussion and documentation;
- the complexity, risks or dependencies justify dedicated technical design or implementation planning.

There are no thresholds based on the number of files, lines of code or implementation steps. A regular change that results from a defect investigation needs no delta specifications if it preserves the existing business behavior (D19). When handing over to `hive:specify`, the investigation results, reproduction steps, evidence, identified root cause and remaining questions are preserved so the investigation is not repeated.

**Verification**

- The skill verifies that the defect is corrected without unintended behavioral changes or regressions.
- Where practical, the defect is reproduced with a regression test before the correction, and the test is shown to pass afterwards.
- Where automated reproduction is impractical, other appropriate verification is used and remaining uncertainty is communicated.
- Successful resolution is never claimed without sufficient evidence.

**Pending changes.** Relevant pending changes are considered to identify conflicts or dependencies. A bug fix never implicitly implements proposed behavior from an unconsolidated delta specification.

**Knowledge consolidation.** If the investigation identifies a meaningful improvement opportunity in the project's knowledge, conventions, instructions or verification mechanisms, the skill recommends `hive:improve`.

**Shared techniques.** Debugging and root cause investigation are shared instructions used by both `hive:fix` and `hive:implement` (D5). There is no separate debugging command and no duplicated debugging procedure.

**Small features** get no quick-change skill. The existing activities already support a proportional process with only the artifacts the change warrants (D20).

**Clarified when the skill was written (2026-12-09)**

- **Handing over.** `hive:fix` first checks whether an existing change already covers the defect. Otherwise it creates `changes/<name>/idea.md` itself, with the investigation results and the remaining questions, deletes its log and recommends `hive:specify` (D38). It does not write `None`. Knowledge improvement opportunities go under `Findings` there. Code that was already modified stays explicitly accounted for: nothing is reverted silently and nothing unintended is kept silently.
- **Early handover.** Escalation does not wait for a fully established root cause. When an unresolved behavioral or significant technical decision shows before the cause is determined, the established findings, the available evidence, the remaining uncertainties and the progress of the investigation are handed over. The investigation is not continued indefinitely for the sake of a complete root cause.
- **Scope.** A failure that belongs to a change still being built is handled inside `hive:implement`. An unrelated existing defect that came to light during an implementation may be resolved independently through `hive:fix`.
- **Effects on pending changes.** When a standalone correction affects assumptions, implementation work or verification evidence of pending changes, the dependency and invalidation rules are applied to them (D49). Informing the user is not enough when evidence is demonstrably invalidated. Only the affected artifacts and evidence are reopened.
- **Improvement opportunities.** A standalone correction has no artifact with a `Findings` section, so they are stated in the completion report together with the recommendation of `hive:improve` (D44).

**Why:** with only the change lifecycle, diagnosis has no home: the what-and-why of a change cannot be written before the cause is known, and a fix that restores established behavior would create a change folder only to delete it. OpenSpec treats a bug fix exactly like a feature. ADEV keeps a standalone debugging skill that checks the specifications for the expected behavior first.

### D25. Skill `hive:next`: guidance (2026-12-09)

Guidance is one independent, read-only skill. It helps the user understand the current situation and decide which development activity to perform next. It executes no other activity, modifies no artifact and orchestrates no lifecycle.

| | `hive:next` |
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

**Clarified when the skill was written (2026-12-09)**

- The table of what comes next is part of this skill (D42). It reads `Reopened:` lines and `Verification` sections as well as open questions and task boxes, and rests on D52 and D53 for what is blocked and what is built.
- A change is not forced into one exclusive state. The skill establishes what is settled, what is outstanding or blocked, and which activities are available; several can apply at once, and an open question may leave demonstrably independent work available (D52).
- An empty `Open Questions` section shows an incomplete artifact; `None` is necessary and not sufficient for a complete one (D8). Before the skill names design, planning, implementation or closing for a change, it compares the agreed behavior with the specifications that apply, and the result decides the recommendation (D54, D66). Ticked boxes do not establish that their evidence still holds, an implemented but insufficiently verified change still needs `hive:implement`, a change without `tasks.md` is judged by its own implementation and verification evidence, and a built and verified change with an unconsolidated prerequisite is not ready to close (D53).
- Where the evidence was not examined, the skill reports apparent readiness, not confirmed readiness.
- The skill also holds the table that matches a request without artifacts to a skill.
- It tells resuming an unfinished activity from beginning another one, and a recommendation says why it fits, what has to happen before it and how to start it in a new session. A question about one change gets a short handover, not the state of the project (owner, 2026-12-11, D65).
- It reads `plugin/docs/communication.md`, `plugin/docs/artifacts.md` and `plugin/docs/session-log.md` from the start, and `plugin/docs/specification-format.md` and `plugin/docs/knowledge-discovery.md` only when the scope calls for them. It uses no persona and keeps no log.

**Why:** the name says what the user gets without implying that Hive keeps a project status or controls execution. OpenSpec's router is told to name the next step and not start it until the user says so. ADEV spreads guidance over three skills, and its conductor mode, which drives stage after stage, needs its own limits on re-runs. A conductor would also contradict the description (the methodology is not a single session) and D5 (no skill runs another).

### D26. Skill `hive:bootstrap`: specifications for existing software (2026-12-09)

Bootstrapping behavioral specifications for existing software is its own skill. `hive:specify` defines intended behavior through product decisions; `hive:bootstrap` investigates an existing system to establish and document its intended behavior. It reuses the change lifecycle and introduces no draft format, completion mechanism or artifact structure of its own.

| | `hive:bootstrap` |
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
- `hive:bootstrap` never silently becomes an implementation activity and never modifies the application's behavior. Correcting a defect follows the appropriate development activity.
- If the candidate specifications describe intended behavior that the implementation is known not to satisfy, the discrepancy is addressed before those specifications are consolidated as a verified baseline.

**Proportional lifecycle**

- A bootstrap change that only documents existing behavior needs no artificial implementation work: no `design.md`, no `tasks.md`, no technical design, no implementation planning and no `hive:implement`.
- Verification here means establishing that the candidate specifications accurately represent the intended existing behavior, with evidence from the system, tests, documentation and user knowledge.
- Once the final review is complete and all questions are resolved, the change proceeds directly to `hive:close`. The absence of implementation work does not prevent consolidation.
- Independent review stays optional (D22).

**Scope**

- Comprehensive, selective and incremental bootstrapping are scopes of this one skill.
- A large scope may be divided into several changes when that improves manageability, context usage, independent review or consolidation. Splitting is never mandatory merely because several capabilities are involved; boundaries follow meaningful business areas and dependencies.

**Incremental bootstrapping**

- Another activity that finds relevant existing behavior without a specification may recommend `hive:bootstrap` to establish the baseline.
- A missing living specification does not automatically call for bootstrapping. Genuinely new capabilities and behavior go through regular product definition.
- Bootstrapping is appropriate when existing behavior must be understood and specified before it can reliably be changed.
- Where a pending change depends on that baseline, the relationship is handled by the existing dependency and conflict rules (D4).

**Completion**

- Bootstrapping may be paused and resumed across sessions through the existing artifacts and the session log (D9).
- Completing the investigation and completing the specification are distinct. The investigation may end with questions still open; the specifications are ready for consolidation only when those are resolved and the final completeness and consistency review has succeeded. `None` is written under `Open Questions` only after that review, by `hive:bootstrap` when nothing remains open, otherwise by `hive:specify` continuing the change (D19).
- No unconfirmed draft specification is written directly into `specs/`.
- No bootstrap-specific status fields, draft directories, approval mechanisms or lifecycle infrastructure are introduced.

**Clarified when the skill was written (2026-12-09)**

- The skill reads `plugin/docs/communication.md` (D65), `plugin/docs/artifacts.md`, `plugin/docs/specification-format.md`, `plugin/docs/knowledge-discovery.md`, `plugin/docs/questioning.md`, `plugin/docs/verification.md`, `plugin/docs/session-log.md` and `plugin/docs/personas.md` from the start. It has no scripts, helpers or separate examples.
- **A discrepancy between an established intended behavior and the software.** Until the user decides, it is an open question in `idea.md`. The user either leaves the behavior out of the change (`Exclusions`), or keeps it in: the requirement then states the intended behavior and the discrepancy is recorded as outstanding work under `Verification` (D53), which keeps the change from being closed until the software is corrected and the requirement verified. The correction is never made by `hive:bootstrap`.
- **Excluding must not mislead.** An exclusion never leaves a specification that is misleading or semantically incomplete: excluding a known authorization constraint must not make another requirement imply that the operation is unrestricted. Where the behavior cannot be separated without misrepresenting the established rules, the discrepancy is resolved before the specification concerned can be consolidated.
- **The correction follows the normal prerequisites.** The next activity depends on the work actually required: `hive:design` for significant unresolved technical decisions, `hive:plan` for non-trivial work, `hive:implement` for a trivial correction or one with a valid plan. The bootstrap origin of a change exempts it from none of them.
- **Starting and resuming.** `idea.md` is created only for a new bootstrap change; a continued one reuses its artifacts and session log without recreating or overwriting them. Before a new change is started, an existing pending bootstrap change that already covers the behavior is considered.
- **Coverage of a comprehensive bootstrap** needs no registry and no list of remaining areas. It is assessed against the agreed scope and the existing system; that specifications exist does not establish that a whole business area is documented.
- **A dependency on the baseline** is declared in the dependent change's own `idea.md`, through `hive:specify`. `hive:bootstrap` does not edit another change's product definition.
- Verification evidence is recorded per requirement in proportion to what is at stake, and says what was not verified (D44).

**Why:** writing living specifications directly would need new rules for where doubts live, where drafts wait and how a long bootstrap resumes; the change lifecycle already answers all three. ADEV's extraction mode writes down what the code does and marks doubts inside the specification text. OpenSpec has no bootstrap, so the behavior around a change is never written down and a delta has no baseline to modify.

### D27. Skill `hive:migrate`: specifications from another format or framework (2026-12-09)

Migration is its own skill, distinct from bootstrapping. Bootstrapping establishes intended business behavior from existing software and other evidence. Migration preserves already established business behavior while transforming its representation into Hive's specification format. Authoritative living specifications do not become proposed changes merely because a project adopts Hive.

| | `hive:migrate` |
| --- | --- |
| Starts | Bringing existing authoritative specifications and their pending changes from another format or framework into Hive |
| Reads | The source's specifications and pending changes with their artifacts; the specification format document; Hive specifications and changes that already exist |
| Produces | Living specifications in `specs/` with the same business meaning; pending changes in `changes/` with their artifacts and actual progress; an account of what was migrated, what remains unresolved and what was intentionally excluded |
| Finished when | Every source specification and pending change in scope is migrated and verified, or left unmigrated by the user's explicit decision, including the decision to conclude without an item whose ambiguity could not be resolved |

**Source format independence**

- Migration is not limited to sources with a requirement and scenario structure. OpenSpec specifications, Gherkin specifications, Markdown documents, business rules in prose, user stories with acceptance criteria and other established formats qualify.
- The deciding factor is whether the source represents authoritative, sufficiently established business behavior whose meaning can be preserved, not whether its structure resembles Hive's format.
- A source that merely provides evidence of potentially intended behavior, or whose authority cannot be established, belongs to `hive:bootstrap`.

**Semantic preservation.** Conversion restructures and may reformulate, but never reinterprets.

- The skill may: extract explicitly established requirements from prose; derive scenarios from existing behavioral rules; restructure requirements and capabilities; normalize terminology and formatting where the meaning stays unchanged; translate equivalent operations between specification formats.
- The skill never: introduces new business rules; invents missing behavior; resolves existing behavioral ambiguities on its own; silently removes requirements, scenarios or behavioral constraints; changes the scope or meaning of existing specifications.
- Deriving a scenario from an explicitly established rule is different from inventing one. From "only club owners may archive a club", a scenario for a rejected non-owner may be derived; one for a permitted owner may not, because the statement makes ownership a necessary condition, not a sufficient one (corrected 2026-12-09). An error message, HTTP status code or further authorization condition that the source does not establish would be new behavior and is not permitted.
- A requirement without written scenarios does not by itself make faithful migration impossible.

**Ambiguous or incomplete source content**

- Where the source cannot be converted faithfully without a new behavioral decision, the skill identifies the problem and obtains clarification. It never silently chooses an interpretation to satisfy Hive's format.
- If the ambiguity cannot be resolved, the affected living specification stays unmigrated; unconfirmed behavior never enters `specs/`.
- If resolution requires a genuine change to established behavior, that decision belongs to the regular specification lifecycle.

**Pending changes**

- A pending change is migrated together with its artifacts where they exist: the product definition, delta specifications, technical design decisions, implementation tasks, recorded dependencies, existing implementation progress and relevant verification evidence.
- The actual progress of a change is preserved wherever it can be established reliably. A completed activity does not become unfinished merely because its artifacts were converted.
- Uncertain semantic mappings, missing information, unresolved questions or invalidated verification evidence reopen the responsible activity under the existing rules (D8, D16).
- Example: when a source delta replaces a whole requirement and it is unclear whether an omitted scenario was removed on purpose, the omission is never silently read as a removal. The uncertainty goes into the migrated change's `idea.md` and is resolved through `hive:specify`.
- Dependencies between migrated changes stay intact. Migrated changes reference the migrated living specifications and capability names.

**Existing Hive specifications.** Migration never overwrites or silently merges an existing Hive specification. A collision is reported. The user may leave the affected source unmigrated or resolve the collision through the existing development activities. Migration never bypasses the specification lifecycle to modify existing Hive behavior.

**Source preservation**

- Source artifacts stay unchanged by default and are removed only on the user's explicit decision. Migration and source cleanup are separate concerns within the activity.
- The continued existence of a source artifact is not evidence that it has not been migrated; keeping the original may be intentional.
- No permanent migration registry, draft directory or status mechanism is introduced. Revised by D132 (2026-12-22): a converted specification is staged in a temporary directory and written into `specs/` by the script. There is still no registry and no status.
- Archived changes of the source are not converted. Their history stays in the source or in Git.

**Scope**

- Complete project migration, migration of selected capabilities or areas, incremental migration, and migration of living specifications together with their pending changes are all supported.
- A large migration does not have to happen in one session.
- A migrated specification or group of related artifacts stays internally consistent. A pending change is never treated as ready while its required specification baseline has not been migrated.

**Verification**

- The skill verifies that the resulting artifacts conform to Hive's format and preserve the established meaning of the source, considering behavioral coverage, constraints, delta operations, references, dependencies and anything that could not be represented faithfully.
- The normal Git review is sufficient. There is no additional approval mechanism and no separate migration lifecycle.
- Already authoritative living specifications are created directly in `specs/` after successful migration and verification. This does not violate the specification lifecycle (D11), because migration neither introduces nor changes business behavior.

**Clarified when the skill was written (2026-12-09)**

- The skill reads `plugin/docs/communication.md` (D65), `plugin/docs/artifacts.md`, `plugin/docs/specification-format.md`, `plugin/docs/verification.md`, `plugin/docs/questioning.md` and `plugin/docs/session-log.md` from the start, and `plugin/docs/knowledge-discovery.md` and `plugin/docs/personas.md` when they become relevant. It has no scripts, helpers or separate examples.
- **Mapping and progress** are kept in the session log, since a migration has no artifact of its own and no registry is introduced. The account given at the end is the record (D44).
- **`specs/` holds only complete, verified conversions.** A living specification is written there once its conversion is verified; nothing partial or unverified remains there when a session stops. Specifications that keep their meaning and consistency only together are one migration unit, and a partly converted group is not left in `specs/`.
- **`None` in a migrated change.** `hive:migrate` writes `None` under `Open Questions` of a migrated artifact only when the source activity was demonstrably complete, the conversion preserved all relevant information and its meaning, the converted artifact satisfies Hive's applicable final review criteria (D43), and no unresolved question or invalidated assumption remains. A completion indicator of the source framework is evidence, not proof, and an activity complete under another framework may still need clarification. This neither repeats the original activity nor requires another approval. It is the one case in which a skill other than the artifact's own writes `None` (D8).
- **Deriving scenarios.** A derived scenario preserves the precise logical meaning of the source: conditions, exceptions, normative strength and constraints. A necessary condition is never turned into a sufficient one, and no guarantee is introduced. Where a required scenario cannot be derived without new meaning, clarification is obtained or the specification stays unmigrated.
- **Repeated and incremental migration.** Existing Hive content that can be verified as semantically equivalent to the source is reported as already represented and left unmodified. Content that differs, or whose equivalence cannot be established reliably, is a collision under the existing rules. The same applies to existing pending changes where identity and equivalent content can be established reliably. No migration registry or status is introduced.
- **Pending changes and dependencies.** Mappings and dependencies are determined before related changes are migrated, and prerequisites are migrated before their dependents. A pending change may build on behavior another pending change introduces; its deltas are validated against the projected state of its declared prerequisites (D46). With a missing or unmigrated prerequisite, or a dependency that cannot be preserved or mapped, the change stays unresolved or unmigrated with the reason reported, and is never presented as ready.
- **Removals.** A removal explicitly established by the source is preserved; an uncertain omission is never read as a removal. An unresolved mapping prevents the conversion from being reported as fully verified.
- **Tasks.** A completed checkbox in the source is not verification evidence. Every migrated task, completed or outstanding, needs an appropriate verification method, and a completed one valid evidence. A method that can be established from the source is preserved. Where the method or the previous completion cannot be established reliably, the task or the planning activity is reopened under the existing rules (D49). Historical evidence and checks performed during migration are kept apart, and nothing is invented to make a task appear complete.
- **Source cleanup.** It never removes unmigrated, unresolved or excluded information; authorization to remove migrated artifacts covers nothing else.
- **Unresolved ambiguity.** It is not silently a finished migration item. The user is told what remains unmigrated and decides whether the activity is concluded without it.
- **Normative strength.** The conversion keeps the strength of the source: a recommendation does not become an obligation. Clarified after evaluation (2026-12-10): the format has no SHOULD and gets none, because a living specification holds what implementation, verification, review and consolidation can be held to. A recommendation therefore stays unmigrated and is reported; mandatory behavior that offers a choice is migrated; turning a recommendation into an obligation is a change of behavior and goes through `hive:specify`.
- **Repeated migration.** Clarified after evaluation (2026-12-10): decisions made in an earlier migration are looked up in the specifications, pending changes and other authoritative knowledge before anything is asked again. What cannot be reconstructed is asked; nothing is presumed, and no record of migrations is kept.
- A name already taken in `changes/` is a collision, treated like one in `specs/`.

**Why:** sending an established specification base through `hive:bootstrap` would turn specifications a team already works by into proposals and would block its pending changes until those close. No inspected framework takes over specifications from a different framework; their migration skills only move their own older setups forward.

### D28. The project-facing skill roster (2026-12-09)

These twelve skills are the complete initial roster of project-facing Hive skills. Every in-scope capability of the description (section 18) has an assigned responsibility.

| Skill | Activity | Decision |
| --- | --- | --- |
| `hive:next` | Where things stand and what can be done next | D25 |
| `hive:explore` | Discovery of an idea | D18 |
| `hive:specify` | Product definition and behavioral specification | D19 |
| `hive:design` | Technical design | D20 |
| `hive:plan` | Implementation planning | D20 |
| `hive:implement` | Implementation, including testing, debugging and planned verification | D21 |
| `hive:review` | Independent review of a work product or a whole change | D22 |
| `hive:improve` | Knowledge consolidation | D23 |
| `hive:close` | Consolidating or discarding a change | D23 |
| `hive:fix` | Defect resolution | D24 |
| `hive:bootstrap` | Specifications for existing software | D26 |
| `hive:migrate` | Specifications from another format or framework | D27 |

A later addition to this roster must satisfy D17 and address a demonstrated need. Replicating a capability another framework exposes is not a reason.

**Deliberately not skills**

- Session persistence, knowledge discovery and debugging are shared documents, not commands (D9, D10, D24).
- Standalone research, brainstorming or grilling (D17, D18).
- Separate commands for testing, debugging or verifying (D21).
- A quick-change skill, a take-up command, a discard command (D24, D19, D23).
- A status dashboard or a conductor (D25).
- A standalone validation command. Validation happens inside `hive:specify`, `hive:review` and `hive:close`; D1 leaves room for a small script if practice shows the need.
- An evaluation runner (D12).
- Installation, setup and upstream review tooling, which the description defers or marks optional.

**Project-facing versus internal skills**

- The roster is the project-facing one. It is not necessarily every skill that may exist in the Hive repository.
- Hive may eventually have internal skills for its own development and maintenance, for example skill evaluation and regression testing, framework maintenance, upstream framework research and comparison, or framework-specific quality assurance. These are examples, not requirements for the initial scope.
- Internal skills serve only the development and maintenance of Hive itself. They are never distributed to, installed in or exposed as commands within projects that consume Hive. The same holds for internal development instructions, evaluation fixtures and other resources relevant only to maintaining the framework (D12).
- Consuming projects receive only the project-facing skills and the framework resources needed to execute them.
- `hive:improve` stays a project-facing skill for improving project-owned knowledge. It never becomes a mechanism for maintaining or modifying the installed Hive framework (D11, D23).
- How internal and distributable resources are separated, and how they are installed, is settled in D56 to D59 ([distribution.md](distribution.md)).

## Writing the skills

The numbering continues from [decisions.md](decisions.md), which ends its shared-document decisions with D47. D49 and D50, which the pilot skill made necessary, are recorded there.

### D48. How the skills are written (2026-12-09)

Conventions for writing the twelve skills, confirmed with the pilot `hive:specify` ([plugin/skills/specify/SKILL.md](../../plugin/skills/specify/SKILL.md)). This settles the general part of what D5 and D42 left to the writing of the skills.

**Structure**

- A skill makes clear, where applicable: its purpose, its prerequisites, the resources it requires, its responsibilities, its procedure, its completion criteria and its boundaries.
- The pilot's layout (Read first, Who takes part, Starting, the procedure, Final review, Finishing, Not part of this activity) is a general structure, not a template. A section that has no value for an activity is omitted: `hive:next` has no persona assignments and no session log cleanup. The twelve skills are not forced into an identical document structure for the sake of consistency.
- The `description` says what the skill does and when it is used. It holds no procedural instructions.

**References to shared documents**

- A reference is resolved relative to the location of the skill (`../../docs/artifacts.md`), never relative to the working directory of the consuming project, where `docs/` is the project's own folder.
- That the referenced files exist in the Hive repository establishes repository consistency, not runtime portability. References that leave the skill directory are not assumed to work in every coding agent or installation layout. Their resolution in installed plugins was verified with the distribution (D62, [distribution-verification.md](distribution-verification.md)).

**Loading, applying and reminding**

- Loading a document, applying its instructions, and reminding the agent that they apply at a particular step are three different things.
- `Read first` holds only the documents that are required from the beginning of the activity. A conditionally required document is loaded when its instructions become relevant: `hive:implement` loads the debugging instructions when debugging becomes necessary, not in every implementation session.
- A document whose contents are already available in the session is not read again.
- Required documents are read in full (owner, 2026-12-10). Each is read with a call of its own, in parallel where possible, because several in one output may be cut off; a cut output is read on until the document is complete. This holds for every document a skill names, and for reviewers and delegated agents, whose instructions say so. What happens when one cannot be read is D63. Found by evaluation: in 33 of 45 contexts an output that held several documents was cut off. No document is split for this, and there is no size limit.
- A document's presence in `Read first` does not replace applying it. The procedure states explicitly where each shared procedure is carried out. Knowledge discovery, for example, is a step that is performed before decisions are made or behavior is defined.
- At the step where a document's rules apply, the skill names the document again, as a reminder.

**Supporting resources**

- Whether a skill needs scripts, helpers or examples is decided for that skill. They are introduced only when they add meaningful value to the activity, never to fill the optional directories of the Agent Skills standard.
- `hive:specify` has none.

**Recording as the work goes**

- Findings are recorded when they are established, under the same persistence principle as decisions and open questions (D8, D9). The finishing procedure makes sure they are recorded; it is not the first point at which they are written.

**Next activity**

- A skill that recommends a next activity derives the recommendation from the work that actually remains and the prerequisites that apply, not from a fixed successor. A bootstrap change that only documents verified existing behavior may be ready for `hive:close` (D26).
- The recommendation accounts for later artifacts that exist and are still valid. It distinguishes: technical decisions that still have to be established; implementation planning that is still required; an existing valid plan with outstanding work; trivial implementation that needs no plan; and a change whose implementation and verification are complete. A valid plan never leads to a recommendation to plan again, and a fully implemented and verified change may be ready for `hive:close`, provided its prerequisites are satisfied.
- Independent review stays optional (D22), and no skill starts another (D25).

**Evaluation and order of writing**

- The pilot is corrected and evaluated in fresh agent contexts under D12 before its structure is carried over. The cases are in `evals/specify/`.
- The remaining skills are written in four batches, each followed by the owner's review: `hive:explore`, `hive:design`, `hive:plan`; then `hive:implement`, `hive:fix`, `hive:review`; then `hive:close`, `hive:improve`, `hive:next`; then `hive:bootstrap`, `hive:migrate`. Each batch is checked for consistency between the related skills and the shared documents.

**Why:** a skill that only lists a document under "read" has not been told to do anything with it; the pilot's first version read the discovery instructions and never carried them out. Loading everything at the start repeats the mistake the shared-document research found, where always-loaded text grew until it was cut back, and an identical template makes a read-only skill carry sections that say nothing.

### D206. What a skill needs to teach and how to judge its result (2026-12-26)

The owner confirmed these principles for authoring skills.

- Leave out what the agent or its host already does reliably and what the agent can readily establish from the project. Keep the decisions and safeguards the agent needs to apply that knowledge correctly.
- Cover required behavior and its limits with reusable tests. Do not add a separate review comparing the meaning of the old and new text to every edit. Accounting for rules when moving or shortening them and evaluating behavior changes before and after the change still apply.
- Judge completion by the activity's own responsibilities. For `specify`, settle the foreseeable product decisions within the agreed scope, including effects on existing behavior. The ability to start `design` alone cannot establish completeness. A later discovery can still require a return to an earlier activity.

**Why** Extra instructions cost context. The same tests can catch a lost obligation across many rewrites. A later activity can make progress by silently choosing between different product outcomes. Finding that choice earlier avoids rework without expanding the change to every imaginable case.

## Open

Not decided here:

- Nothing about which shared documents each skill reads is open (D5, D42, D48): all twelve skills are written, and none has scripts, helpers or separate examples. The shared documents themselves and the artifact sections are settled in D35 to D47, D49, D50, D52 to D55, D64 and D65 ([decisions.md](decisions.md)).
- The initial evaluation of the skills and of how they work together (D12) is concluded (owner, 2026-12-10). It led to D54 and its generalization, D55, and clarifications in `hive:migrate`, `plugin/docs/questioning.md` and the loading of documents. Cases exist for all twelve skills and, in `evals/cross-skill/`, for how they work together. What was run, what came of it and what was not exercised is in [evals/results.md](../../evals/results.md). Further evidence is to come from real use.
- What the skills add over the shared documents is not established. The single-turn cases, and one multi-turn review, pass with the shared documents alone. No structural conclusion is drawn from that (owner, 2026-12-10); the comparison continues where a skill provides a procedure the shared documents do not: collaboration over several turns, interruption and continuation, persona contributions, the briefing of independent reviewers, discarding and consolidation, handovers.
