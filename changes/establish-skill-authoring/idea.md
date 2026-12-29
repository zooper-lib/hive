# Establish skill authoring

## What and why

Give this repository a practical standard for writing and changing Hive's skills, and a reusable capability that does the recurring work of improving an existing skill. Both serve the objective the owner set on 2026-12-26 and restated on 2026-12-28: to make Hive's existing skills substantially more precise, reliable, efficient and economical, and to maintain and improve them systematically.

Three objectives are kept distinct. This change covers the first two together. The third follows as separate work and stays in [the idea](../../ideas/skill-authoring/idea.md), with its findings.

1. **A practical authoring standard:** what good skill instructions look like and the criteria they are judged by.
2. **A reusable authoring and improvement capability,** inspired by BMAD Toolsmith and substantially reusing and adapting its suitable parts. It organizes and performs the work of analyzing, reviewing, improving and checking an existing skill.
3. **The systematic application of that capability to Hive's existing skills,** starting with `specify`. Not part of this change.

**Why.** No instruction of the repository points to a standard for writing skills, so a session that edits a skill meets only the rules for `plugin/` in `AGENTS.md`. An improvement of a whole skill has no procedure and would be organized anew each time. The overall objective is to reduce the actual total effort of a successful execution. Instruction size is one contributing factor. Quality, reliability, appropriate agent judgment and the completeness of each activity's responsibilities take priority.

**What the capability is judged by** (owner, 2026-12-28, in product definition). Its positive responsibilities deserve as much attention as its safeguards and the limits of its authority. It independently organizes and performs as much of the recurring work of improving existing skills as is reasonably possible: understanding the skill's responsibilities, identifying improvement opportunities, challenging unnecessarily expensive or restrictive working methods, developing concrete alternatives, improving the instructions and checking the result. Its success is judged by the useful improvement work it completes and the work it saves the maintainer, alongside the quality and reliability of its results. It stays small enough to refine after its first practical application, without being reduced to a tool that assesses and reports.

## Scope

Decided by the owner. The decisions of the exploration stand in the sections below; what is listed here was confirmed or clarified in product definition on 2026-12-28.

**The authoring criteria.**

- A short, authoritative set of criteria for every meaningful edit to a skill or to the instructions in its references, editorial changes included. Exempt are only trivial mechanical corrections with no meaningful effect on interpretation, structure or execution.
- They reach an author through `AGENTS.md` and are sufficient for ordinary maintenance. Ordinary maintenance uses the criteria directly and does not start the capability.
- The detailed guidance behind them holds explanations, reasoning, examples and guidance for difficult decisions. `docs/writing-skills.md` is an earlier draft and is rewritten from the decisions under "Decided about the methodology". Where the two differ, the decisions hold.
- Compaction remains an authoring consideration. Orientation, recovery and continuation belong to the methodology.

**The first version of the capability.**

- It serves maintainers of this repository, lives outside the installed plugin and works on existing skills.
- **When it is used.** It is used when the owner requests work of this kind. A request in natural language to review, improve or optimize a skill is sufficient. The owner does not have to know or invoke the name of the capability.
- **What it does on its own** is decided under "Decided about the direction and the capability": a request to review or assess authorizes analysis and recommendations; a request to improve or optimize authorizes editorial improvements that preserve the established obligations; a revision of the working method needs the owner's agreement; a change to established behavior follows Hive's process.
- **Uncertainty about what an edit preserves.** The capability first investigates a relevant uncertainty itself, from the available authoritative sources and evidence, in proportion to the proposed change. Where material uncertainty remains about whether an edit preserves the established obligations, safeguards, conditions, exceptions, authority or normative strength, it prepares a concrete proposal for the owner's decision and does not apply that edit. Independent authorized improvements continue.
- **Uncertainty about what an agent then does is a different matter.** An editorial improvement can be justified by inspection without behavioral equivalence having been demonstrated through evaluation. The absence of such evidence alone does not prevent authorized editorial work.
- **No worthwhile improvement.** Leaving a passage or an entire skill unchanged is a valid result where no worthwhile improvement is identified.
- **Size budgets.** The capability does not raise a budget on its own. It may propose a justified increase and carries it out once the owner explicitly authorized it, subject to the existing requirements of the repository.
- **The uninformed first read.** Its intended purpose is preserved, and so are the conditions necessary for it to be genuinely uninformed. Its use stays proportional to the nature and scope of the revision, as decided under "The review of a conscious revision". How it is realized technically belongs to design.
- **Toolsmith.** Substantial adoption and adaptation of suitable Toolsmith material is an explicit objective. Where suitable upstream material already solves a problem well, adopting and adapting it is preferred to reconstructing it independently. The investigation by component under "The reusable capability, reassessed" is the starting point for design. The concrete selection and integration of single components belong to design.

**What becomes a living specification** (owner, 2026-12-28). Three things are distinguished:

1. **Binding requirements and safeguards that apply to meaningful edits, whoever makes them.** Specified.
2. **Fundamental quality objectives and properties that the authoring standard and the capability must support.** Specified where they express meaningful, observable requirements. The specification protects them against drift: a later revision of the standard that kept every safeguard and made a smaller word count the primary objective would contradict it. Considered for them, not as one requirement each and not as a checklist for every edit: guidance serves a concrete purpose with the least guidance that obtains its benefit reliably; what the agent or its harness reliably provides and what the agent can readily establish from the project is taken into account; existing working methods, steps and checks may be challenged on their usefulness while established requirements and safeguards stay protected; quality, reliability and the fulfilment of the activity's own responsibilities take priority over a smaller size; the actual total effort of a successful execution matters, including avoidable investigation, additional reads, generated work, retries, intervention by the user and rework downstream; the methodology is practical for ordinary maintenance and applied in proportion to scope and risk.
3. **Practical authoring guidance, preferences, techniques, examples and procedures.** Not specified. They stand in the authoring standard and in the capability's implementation, by their responsibilities, and evolve with experience without a delta. Among them: short imperatives, the choice between prose, bullets, tables and pseudocode, and the detailed techniques for reviewing instructions.

- The behavior of the capability is specified, with equal attention to the useful improvement work it performs and to the limits of its authority.
- One authoritative definition for each requirement. Existing requirements are reused and referred to where applicable.
- The standard stays directly usable during ordinary maintenance. No agent has to reconstruct the methodology from the specifications.
- **How specification and standard relate.** Hive's specification format excludes references to engineering guides (`plugin/docs/specification-format.md`, in its introduction), and the standard is one. So the specification states its requirements in full and specifies what the standard has to provide. It takes no rule from the standard and points to no passage of it.
- **Delegated to the agent:** identifying the minimum set of binding requirements that protects the agreed purpose without freezing the practical methodology. The specification stays focused and small. A material decision or contradiction that comes up goes to the owner. Drafted under this delegation: `specs/skills/authoring.md` in this change, a new specification "Skill authoring".
- Alternatives the owner did not take: only the capability specified, with the standard alone defining every criterion; and the whole methodology as requirements.

**When work on a skill runs within a Hive change** (owner, 2026-12-28). The kind of the change decides. The size of the request, the number of findings and the number of sessions do not decide it independently.

- A review or assessment requires no change.
- Authorized editorial improvements may be applied directly, substantial ones included, provided that the established obligations, safeguards, conditions, exceptions, authority, normative strength and working method are preserved.
- Revisions of an established working method, including reductions of guidance based on expectations about what an agent can do, are prepared as concrete proposals. Once the owner agrees to such a revision, it is carried out within a Hive change. Such a change needs no specification delta merely because it is a formal change: Hive's existing support for a change that preserves agreed behavior is used.
- Changes to agreed product behavior follow Hive's existing development process, starting with `specify`.
- The owner may explicitly choose to carry out any improvement within a change.
- Where an applicable change already exists, it is used where appropriate, and no further change is created unnecessarily.
- **`AGENTS.md` is clarified accordingly** under "How work is done", as part of this change. Today it requires a change for new or changed behavior, names a typo or a small clarification as needing none, and says nothing about a substantial edit that keeps behavior.
- Alternatives the owner did not take: deciding by what the work turns out to need (one request, decisions on the method, an evaluation campaign, several sessions), as the exploration had recommended; and every improvement within a change.

**Three questions are kept distinct** (owner, 2026-12-28): whether the capability is authorized to apply an improvement; whether the improvement requires a formal Hive change; and what verification the nature and risk of the improvement require or warrant.

- That an editorial improvement is authorized and requires no formal change does not establish that behavioral evaluation would have no value. A substantial restructuring or rewording can influence what an agent actually does, also where inspection establishes that every stated obligation is preserved.
- The capability recognizes meaningful opportunities for behavioral verification, explains what should be evaluated and why, and proposes suitable coverage where warranted.
- The existing evaluation requirements remain in force. No new mandatory behavioral evaluation is introduced for every editorial improvement.
- A recommendation for evaluation is distinct from a requirement for a formal change. No additional process is introduced solely because an evaluation would be useful.

**From agreed method revisions into a change** (owner, 2026-12-28). In a request that yields both, the capability applies the independent authorized editorial improvements and prepares the method revisions for the owner's decision.

- Once the owner agrees to one or more method revisions, the capability helps organize the transition into the appropriate Hive change and carries forward the relevant findings, decisions and evidence. Related revisions may be handled together where coherent.
- The owner does not have to reconstruct the analysis, identify the relevant findings again or organize a separate improvement project by hand from the capability's report.
- The existing responsibilities and authorization boundaries of Hive's activities are respected throughout that transition.
- **The baseline.** An editorial result does not have to be committed or discarded before a method revision can begin: the evaluation runner works on a copy of the plugin as it stands. What matters is that the relevant baseline is identifiable, preserved where necessary and suitable for the comparison being made. No mandatory intermediate commit or discard is introduced. All existing Git authorization rules remain in force.
- **The objective to keep in view:** the capability takes as much of the recurring organizational and improvement work off the maintainer as is reasonably possible, while the quality of the result and the maintainer's decision authority are preserved.

**What is preserved before a change exists** (owner, 2026-12-28). Hive's existing `ideas/` mechanism preserves relevant improvement proposals, findings and decisions before they are taken up in a change. No separate persistence mechanism is introduced, and taking up only part of an idea stays possible.

- **A review request stays read-only.** It authorizes analysis and recommendations only. The findings and proposals are presented to the owner. No idea and no other project file is created or modified unless the owner explicitly authorizes recording the results.
- **An improvement request authorizes preserving** relevant proposals, findings and decisions in `ideas/` where they need to survive the current conversation. An applicable existing idea is used where appropriate, and a new one created when necessary. The material is organized by coherent subject and purpose: no fixed rule of one idea per skill, and no separate idea for every proposal.
- **Enough is preserved to continue without reconstructing the analysis from the conversation:** the concrete proposal, its basis, the expected benefit, the relevant risks and coverage, and the decision or uncertainty that remains, in proportion to the proposal.
- **Editorial improvements already applied need no separate inventory in the idea.** The existing requirements for accounting for shortened or moved instructions and for reporting the result continue to apply.
- **Decisions and their rationale are preserved where they have continuing relevance,** including the reasons for declining a proposal when they would help prevent repeated investigation or the same recommendation being made again without new evidence. A declined proposal is not an open question. No permanent inventory of every rejected suggestion is kept, and no idea is created solely to retain inconsequential history. A previously declined proposal may be reconsidered when new evidence or materially changed circumstances justify it.
- **When the capability is used again,** it identifies and reuses relevant existing findings, proposals and decisions, and checks their continued applicability against the current skill, the specifications and the available evidence. It avoids repeating analysis unnecessarily, duplicating proposals and treating outdated findings as current.
- **An agreed method revision is not lost** if the session ends before the appropriate change has been established. The agreement and the relevant context are preserved until they have been carried forward.
- **When a proposal is taken up in a change,** Hive's existing mechanism for taking up an idea in whole or in part is used. The remaining material is preserved in the appropriate place, without duplicate definitions.
- The capability organizes this work autonomously within the established authorization boundaries.
- **Proportionality.** The purpose is continuity, reuse of useful analysis and preservation of relevant decisions. No separate tracking system, no mandatory proposal identifiers, no new artifact format and no unnecessary administrative work. If an improvement request produces nothing that needs to survive the conversation beyond the applied edits and the existing verification requirements, no additional idea is necessary.
- Alternatives the owner did not take: keeping nothing outside the conversation; and opening a change at once to hold proposals not yet agreed.

**What the capability is responsible for** (owner, 2026-12-28). Seven responsibilities, expressed as results the owner can rely on. They replace the six procedural steps under "The first version of the capability" as the basis of the specification. The order of the work and its procedure belong to technical design.

1. **It understands the skill before it changes anything:** what the activity is responsible for, from its specification, the requirements for all activities and any pending change that alters them; which parts of the skill are required and which are working method; what depends on each part (other paths, references, identical passages, other skills that state the same rule, tests, budgets); what the repository records about how the skill behaves and which cases cover what; earlier findings, proposals and decisions in `ideas/`, checked against the present state.
2. **It finds what is worth improving, at every level:** the text (wording, terms, representation, order, placement), the logic (branches, conditions, prerequisites), necessity (guidance without a concrete benefit, real redundancy, what the agent already has), the working method, and shortfalls in how the skill fulfils the responsibilities of its activity. Every finding is checked against the files and names its concrete consequence; taste is dropped.
3. **It develops each opportunity into a concrete improvement:** revised text, not a remark.
4. **It applies what it is authorized to apply, as one coherent result,** consistent with the skill as a whole.
5. **It checks its own result and corrects what the check finds before it reports.**
6. **It hands the result over so that the owner can judge it without redoing the work.**
7. **It carries the work across sessions and into a change,** as decided under "What is preserved before a change exists" and "From agreed method revisions into a change".

Refinements by the owner, integrated into the seven. He requires no additional categories and no particular organization of the specification.

- **An improvement can go in any direction.** It may add guidance, remove guidance, change its representation or reconsider the underlying working method. Shortcomings in how a skill fulfils its responsibilities are included.
- **What a request may name:** a whole skill, a particular part of a skill, or several skills. The depth of the work is proportional to the request, its dependencies and its risks.
- **Actual execution effort.** The capability actively identifies opportunities to reduce the total effort of a successful execution, including the work the instructions cause the executing agent to perform. Where relevant: repeated or unnecessary investigation; unnecessary reads and tool operations; avoidable intermediate work and generated output; unnecessary questions, confirmations and intervention by the user; premature or unnecessary loading of references; avoidable rework and returns to earlier activities; work that could be simplified without compromising the activity's responsibilities. Instruction size is one consideration among these. It tells apart opportunities identifiable through inspection, those supported by existing execution evidence, and those that need further investigation or evaluation.
- **Instruction architecture and loading.** The organization and distribution of instructions is an explicit part of the capability: what belongs in `SKILL.md`, what in references or other supporting resources, whether existing separations are useful, and whether substantial routines, exceptional paths, examples or supporting material could be loaded more selectively. Considered: how reliably it is recognized when material is needed, the availability of essential safeguards, dependencies between paths, the cost of additional reads, and orientation, recovery and continuation after a compaction. The established requirement that the ordinary path remains self-contained continues to hold. Extracting material and bringing material back into the skill can both be improvements.
- **Developing better working methods.** The capability can challenge the existing conception and working method of a skill also when the current method generally works. It considers whether a different approach to the same responsibility could produce better decisions, more complete results, greater reliability, less unnecessary work or a better balance between guidance and professional judgment. This may mean reconsidering the structure and interaction of several instructions or steps together. The aim is concrete, better alternatives where justified. The existing approval requirements for changes to working methods are unchanged.
- **Causes are investigated autonomously.** Where the cause of a weakness is unknown, the capability investigates it itself as far as reasonably possible within the authorized scope, from the available sources, the existing evidence and proportionate analysis. It does not hand the investigation back merely because the cause is unknown at first. Where the cause cannot be established with the available information, or would need additional authorization, evaluation runs, unavailable evidence or disproportionate effort, it explains what remains uncertain and what would help establish the cause, and recommends a next step. A speculative correction is not presented as an established solution. Independent authorized improvements continue.
- **Coherence and proportionality.** Improvements form a coherent result and stay consistent with the skill as a whole. For a focused request, the affected behavior and its relevant dependencies are examined; a local improvement is not turned into a comprehensive review of the whole skill, its references and its evaluation history. The same holds for several skills: relevant interactions and shared causes are identified without the authorized scope being widened independently.
- **The improvement itself is evaluated.** The check considers both the preservation of established behavior and whether the intended improvement was actually achieved. A rewrite that preserves every obligation and brings little practical benefit is not necessarily a worthwhile improvement. Where the available evidence supports it, the improvement achieved is explained; where its benefit remains an expectation, it is identified as one.
- **The handover** lets the owner understand the meaningful improvements, their effects, the decisions still needed and the limits of the evidence, without reconstructing the analysis and without reviewing an inventory of single wording changes.
- **Illustrations, not a classification.** The kinds of opportunity and the examples are illustrations of the intended breadth. They are neither an exhaustive classification nor a mandatory checklist for every request.
- **Completeness.** The capability demonstrably supports the relevant kinds of improvement. It does not claim to discover every possible weakness or opportunity.
- **Review and improvement stay distinct throughout.** A review is read-only and produces analysis and recommendations. An improvement request results in actual authorized improvement work, and in concrete proposals where the owner's decision is required.
- **The objective:** a reusable capability that substantially reduces the work the owner has to organize and perform himself, while it improves the quality, reliability and efficiency of Hive's skills.
- The alternative the owner did not take: the six steps as the exploration listed them.

**An instruction that departs from agreed behavior** (owner, 2026-12-28). When the authoritative sources establish that an instruction departs from agreed behavior, the capability investigates the discrepancy, prepares a concrete correction and organizes its resolution as a defect once the owner authorized it.

- **Which situation applies is established first.** A silent specification is not necessarily an open product question: expected behavior can also be established from authoritative project knowledge or from the nature of a failure, as the specification of `fix` recognizes. An instruction that goes beyond an explicit requirement is not automatically a defect: it may be a legitimate safeguard or part of the working method, and it may also be an unintended restriction. Where a genuine product decision remains, it goes to the owner and follows the appropriate Hive process.
- **What the owner authorizes.** Where the expected behavior is already established, the owner authorizes the correction. He is not asked to decide the established product behavior again. He is shown the relevant requirement, the discrepancy, the proposed correction, its consequences and the verification needed.
- **Two authorizations, kept distinguishable.** Where appropriate, the request to authorize the correction is combined with the concrete proposal for the evaluation cases it needs and the expected number of runs. The existing evaluation requirements are respected.
- **Related corrections may be grouped** where they share a cause or a decision.
- **Hive's existing `fix` process is used,** with its requirements for establishing the cause, reproduction, correction and verification. The investigation, the relevant evidence, the proposed correction and the decisions are carried forward, so that the owner neither reconstructs the finding nor organizes the handover by hand.
- **The existing conditions under which `fix` hands work over to a regular change are respected:** significant technical decisions, complexity, risks and dependencies, and the treatment of a defect that belongs to an implementation still in progress.
- **A review remains read-only.**
- **During an improvement request, the affected instruction is left unchanged** until the discrepancy and the authorized correction are settled. Independent authorized improvements elsewhere continue.
- **The same cause in other skills:** the affected scope is reported and the appropriate extension proposed. Those skills are not changed outside the authorized scope.
- **Evidence.** A discrepancy established by inspection is told apart from an observed behavioral failure, and the evidence is reported accordingly.
- Alternatives the owner did not take: reporting the departure and leaving the correction to separate work; and correcting the instruction directly as part of the improvement request.

**Evaluation** (owner, 2026-12-28). In the first version the capability organizes and carries out approved behavioral evaluations with the existing evaluation cases, tooling, grading mechanisms and repository procedures. It takes responsibility for connecting an improvement with its verification, including interpreting the results and determining what follows from them.

- **Coverage.** The capability determines which existing cases are relevant to a proposed improvement and what they are actually capable of detecting. Where meaningful coverage is missing or insufficient, it prepares a concrete proposal that explains, as applicable: which required behavior or intended improvement lacks adequate coverage; which incorrect behavior a suitable case would need to detect; the relevant conditions and distinguishing situations; whether an existing case could be extended or a new case appears necessary; and which proposed improvements depend on that coverage.
- **Developing or modifying evaluation cases and deterministic checks is outside the dedicated responsibilities of the first version.** This is a scope decision for now, to be reconsidered from practical experience with the capability. Where such work is necessary, the capability helps carry the findings and the proposed coverage into the appropriate existing Hive process, an applicable change or defect resolution included, so that the owner neither reconstructs the investigation nor organizes the transition by hand.
- **Where existing repository requirements make behavioral verification mandatory, missing coverage is addressed before the affected change is applied.** Independent authorized improvements may continue.
- **The intended improvement is verified as well as the preservation of required behavior.** Where relevant and supported by the available evidence, compared are the quality of decisions and results, unnecessary investigation, generated work, tool operations, intervention by the user, execution effort and other consequences relevant to the improvement. Passing existing regression cases alone does not establish that the intended improvement was achieved. Measured results, findings established by inspection, reasonable expectations and remaining uncertainty are told apart. The existing evaluation and measurement infrastructure is used; no new evaluation machinery is introduced merely to make every possible benefit measurable.
- **The responsibility continues through the interpretation of the results.** Where an evaluation reveals a regression, an ineffective improvement or an unexpected consequence, the capability investigates the cause in proportion, reconsiders the proposed improvement and corrects what is within the existing authorization. Where further decisions, changes or evaluation runs are needed, it prepares the corresponding proposals. The improvement process does not turn into an uncontrolled cycle of repeated evaluation runs. The existing authorization requirements remain in force.
- **Approval and execution.** All existing repository requirements are preserved: approval, cases, expected run counts, controls, execution on the subscription only, evidence, grading and recording of results. Before approval is requested, the expected evaluation effort is presented clearly, with the total number of runs across cases, repetitions and versions, and any required controls. An approval covers only the evaluation work it actually authorizes.
- **The baseline.** An identifiable and suitable baseline is preserved before editing where required. For optional comparisons proposed after editorial work, the preserved original version is used where available.
- **Within an existing Hive change,** the responsibilities of its design, plan and implementation are respected. No parallel evaluation process is established.
- **A review request remains read-only** and proposes evaluations only.
- Alternatives the owner did not take: proposing only, with runs as separate work; and writing or changing cases and checks as part of the capability.

**Shared documents and persona definitions** (owner, 2026-12-28). The shared instructional and reference documents are included in the first version of the authoring standard and of the capability. The persona definitions stay outside the scope of direct improvement for now.

- The shared documents are an essential part of the instruction architecture. The capability must be able to assess and improve how information is distributed between skills, their own references and shared resources.
- **The applicable authoring principles and requirements extend to meaningful edits of shared instructional and reference documents.** Requirements specific to the structure and execution of an individual skill do not extend to them automatically. The distinct responsibility of each document is preserved. Improving the wording or organization of a document that defines an established format preserves the format and its agreed semantics; a change to the format itself follows Hive's existing development process.
- **A request may name a shared document directly.** It authorizes editorial improvements to that document under the same authority boundaries as an improvement request for a skill.
- **When improving a skill reveals an opportunity that requires modifying a shared document outside the authorized scope,** the capability explains the dependency, the proposed improvement and the relevant consequences, and requests the extension of the scope. Once authorized, it carries out the work without requesting the same approval again.
- That several skills consume a shared document does not itself require an approval for each consuming skill. Changes to those skills remain subject to the authorized scope.
- **Dependencies.** All relevant consumers of a shared document are identified, and how the proposed modification could affect them is established. The depth of that investigation and verification stays proportional to the modification, its consequences and its risks. Examining dependencies does not automatically require a comprehensive review or a behavioral evaluation of every consuming skill. The distinctions between structural verification, inspection, expected effects and demonstrated behavior are preserved.
- **Persona definitions are relevant dependencies when a skill is analyzed,** including their contribution to execution effort, instruction placement, potential redundancy and the effectiveness of the working method. An overlap between a persona definition and a skill instruction does not by itself establish redundancy. Meaningful opportunities or problems that involve persona definitions are reported, without modifying them and without widening the work into an investigation of persona performance, which is a separate subject ([persona-performance](../../ideas/persona-performance/idea.md)). The established requirements for how skills use personas remain applicable.
- **What is read at the start,** verified on 2026-12-28 in `tests/instructions/test_plugin.py` (`NEW_SHAPE`): Anders is read at the start by one skill, Cora by two, Priya by three, Diego by five and Tilda by five. More skills link to a definition for a point at which that persona comes in; a link is not a read at the start. The distinction matters for understanding actual resource consumption.
- Alternatives the owner did not take: skills and their own references only; and the persona definitions included.

**What agreement to a proposal starts** (owner, 2026-12-28). A concrete proposal for a revision of a working method or for the correction of a defect makes clear what accepting it will initiate.

- **Agreement to carrying the proposal out is sufficient authorization** to establish the appropriate change through `specify`, or to begin the existing defect resolution through `fix`. The same authorization is not asked for again.
- **Agreement with the substance is distinguished from authorization to start the work.** If the owner explicitly defers the execution, the decision is preserved and no activity is started. An ambiguous response does not authorize execution.
- **The authorization extends to the immediate transition that was presented and agreed.** It does not automatically authorize all subsequent Hive activities, evaluation runs, Git operations or additional scope.
- The existing responsibilities and authorization boundaries of each activity continue to apply. Completing `plan` and starting `implement` remain separate. That `implement` always begins in a new Claude session is a personal working instruction of the owner for this collaboration (his word of 2026-12-28): it is no product requirement of Hive and stays outside this change. The deltas say that the limits of each activity hold, also for when a following activity may begin.

**"Smaller than before" concerned the rebuild into the present shape** (owner, 2026-12-28). The scenario of that name under Footprint in `specs/skills/activities.md` meant the transition from the previous instruction architecture into the present shape of Hive's skills. It is no permanent requirement that every later substantial revision or rework reduces the starting footprint relative to the version before.

- **The distinction is made explicit in the living specification, by a delta in this change,** because the present wording is ambiguous enough for a future agent to meet the same question again.
- Preserved: the existing budget definition, the measurement requirements, the automated enforcement and the authorization required for raising a budget. No new budget mechanism, and the broader question of how the footprint is measured is not reopened.
- Reducing instruction size remains desirable where it provides a real benefit. An improvement may also increase the starting footprint where the additional guidance improves quality, reliability or the total effort of successful execution.
- **The practical authoring standard reflects this interpretation as well.**

**A skill that a pending change affects** (owner, 2026-12-28). The capability respects work that belongs to another pending change.

- It identifies the relevant change and establishes which instructions and dependencies are affected. It avoids independently modifying passages where the proposed work would conflict with, duplicate or invalidate that change's work, decisions or evidence.
- It may still analyze those passages, identify opportunities and explain how its findings relate to the pending change. Where appropriate it proposes carrying the improvement into the existing change and preserves the relevant findings for that purpose.
- A pending change that affects one part of a skill does not automatically prevent independent authorized improvements to other parts of that skill.
- Established behavior is distinguished from behavior proposed or being implemented in a pending change. Future behavior from another change is not silently implemented.

**The uninformed first read is recommended, not required** (owner, 2026-12-28, on the draft). A fresh reading from the executing agent's perspective is strongly recommended for a substantial rework, as the exploration established; the draft scenario had turned this into an obligation. The capability supports this perspective and makes appropriate use of it, particularly for substantial revisions, and preserves the conditions necessary for a genuinely uninformed reading. Where those conditions cannot be established it is transparent about the limitation. No mandatory dependency on additional agents, on a particular harness capability or on an additional approval gate is introduced. The technical realization remains a design decision.

**Breadth is an ability, and a request stays proportional** (owner, 2026-12-28, on the draft). The capability must be able to identify and address opportunities across all the agreed dimensions. What it examines in a particular request, and how deeply, stays proportional to the objective, scope, dependencies, risks and findings of that request. A focused improvement does not trigger a comprehensive investigation of every possible dimension merely because the specification lists it.

**Size and organization of the specifications** (owner, 2026-12-28, on the draft). The specifications are not reduced merely to reach a smaller number of requirements or scenarios. Meaningful coverage of the positive capabilities, quality objectives, authority boundaries and safeguards is preserved. Genuine duplication may be consolidated where every relevant distinction is preserved and the specification is not weakened. The later implementation applies the authoring principles to itself: the specification defines the required behavior, and its length and structure do not automatically determine the length and structure of the executable instructions.

**Additions** (owner, 2026-12-28, deciding the last open question). What distinguishes an addition is its effect on what the executing agent is expected or required to do.

- **An addition is an editorial improvement when it improves the communication of established guidance without introducing a new obligation, restriction or working method.** That includes, where useful: clarifications and explanations; reasons that help the agent apply an existing instruction correctly; examples that illustrate established behavior; explicit statements of obligations or conditions that already apply; improved representations of existing decision logic; and guidance that makes the existing method easier to understand and apply without changing it. These additions remain subject to the principle that guidance earns its place.
- **An addition is a revision of the working method when it introduces something the agent is newly required to do, check, investigate, decide, produce or document, or a new restriction on how the agent may achieve the result,** provided it does not change agreed product behavior or constitute a defect correction. It requires the owner's agreement to the concrete proposal and is then carried out within a Hive change, under the rules already established for revisions of the working method.
- **This applies to every author, the improvement capability included.** That an additional instruction serves an already agreed objective does not by itself authorize a new obligation. Requiring every design decision to name the requirement it serves introduces an additional obligation, even where its purpose is to improve an already established responsibility.
- **The same principle applies consistently to adding, removing and modifying working methods.** The process must not make accumulating new obligations easier than simplifying existing ones.
- The existing distinctions between editorial improvements, revisions of the working method, defect corrections and changes to agreed product behavior are preserved. Related proposals may be grouped where coherent, an applicable existing change may be used, and a revision that preserves agreed behavior requires no specification delta merely because it is carried out within a change.
- The row "Adds guidance for behavior already agreed: make it" in the working sketch of the criteria below is superseded by this.
- Alternatives the owner did not take: additions for agreed behavior made directly by any author and by the capability; and additions proposed and, once agreed, applied without a change.

**Established, and holding beyond this change** (owner, 2026-12-28).

- `docs/design/` was intended for the initial design of Hive only. It is obsolete and kept as historical context. Nothing in it is created, modified or deleted, and no new decision is recorded there. Decisions of this change are recorded in its own artifacts.
- The living specifications remain authoritative for established product behavior. Previously confirmed principles relevant to this change, D206 included, remain applicable. Historical design records can give context and rationale and are no independent authority for current behavior.

## Exclusions

- Improving `specify` or any other skill, and a research project, an evaluation strategy or an implementation plan for it. The application to `specify` is the first planned practical use and follows separately; its findings stay in [the idea](../../ideas/skill-authoring/idea.md).
- Creating new skills.
- Improving persona definitions directly. Persona performance is a separate subject. The capability considers the definitions as dependencies and reports what it finds.
- Skills in consuming projects, and anything in the installed plugin.
- A general recovery mechanism after a compaction, a dedicated investigation into compaction, and changes to the definition of the size budget.
- A change to `review`, and a new Hive activity.
- Developing or modifying evaluation cases and deterministic checks of runs, as a responsibility of the first version of the capability. A scope decision of the owner for now, to be reconsidered from practical experience. The capability proposes coverage and carries it into the existing Hive process.
- Further deterministic tooling without a demonstrated benefit. Whether a comparison of before and after is built is left for technical design.
- Investigating whether every historical design decision was implemented, reconciling the historical records with the current implementation, and cleaning up `docs/design/`.
- What holds when the user describes today's behavior, the specifications agree and the code was not inspected. It is a question about Hive's product behavior and stays in the idea.
- Generating skill instructions at runtime, and experiments that add or remove individual instructions step by step, by the owner's word of 2026-12-26.

## Findings

- **`AGENTS.md` still names `docs/design/` for conventions that are in force.** Under "Rules for `plugin/`" the skills follow "the shape and conventions of D48 and D69 to D73", and principle 8 points to `docs/design/research-findings.md` for prior findings. Since 2026-12-28 the directory is historical and read-only. Reading it stays possible. By the owner's decision of 2026-12-28 this stays a separate finding: this change does not become a general cleanup of historical references, and nothing is written into `docs/design/`.
- **The record of adapted material has no writable place** (kept for technical design by the owner's decision of 2026-12-28). D47 keeps the origin of adapted material in `docs/design/research-findings.md`, which can no longer be written. This change adapts Toolsmith material, so technical design has to say where its origin and the license notice stand.

## How to read the rest of this file

Everything below `Exclusions` and above `Open Questions` came from the exploration of the idea and moved here on 2026-12-28, when product definition began. Where a dated assessment and a decision differ, the decision holds. Where a decision of the exploration and `Scope` differ, `Scope` holds. A section named in quotation marks that is not in this file stands in [the idea](../../ideas/skill-authoring/idea.md): "The pilot on `specify`, assessed", "Where the skills stand", "The trial, assessed", "Later investigations and work".

| Sections | What they hold | Status |
| --- | --- | --- |
| "The confirmed direction, as the exploration left it", "Decided about the direction and the capability" | The objectives, the sequence, whom the capability serves, what it does on its own | Decided by the owner |
| "The first version of the capability" | What it is responsible for, how it fits Hive's own process, and which part is built now | Proposed, for product definition, except where it says decided |
| "The reusable capability, reassessed", "What BMAD does", "What the authoring skill should protect" | Toolsmith by component and what to reuse; which work needs a standard, a procedure or tooling | Findings, current |
| "Set by the owner for this exploration", "Decided about the methodology" | The principles and every decision on how skills are written, represented, placed, edited and reviewed | Decided by the owner |
| "A working sketch of the criteria" | The short criteria as shown to the owner, with what he changed | Exploratory; the basis for rewriting the standard |
| "Starting material" to "Placing other kinds of content" | Research and the reasoning behind the decisions on the methodology, with examples from Hive's skills | Reasoning. Proposals in them were decided, changed or withdrawn as each says |
| "Where the methodology stands", "Reviewing a conscious revision", "An earlier proposal for an authoring skill" | Earlier assessments | Superseded, as each says at its top. Kept for their findings |
| "Left for technical design" | What product definition does not decide | Open, for design |

## The confirmed direction, as the exploration left it (2026-12-28)

**The confirmed direction, since 2026-12-28.**

- The short authoring criteria are written and a first practical version of the capability is built, for existing skills. `specify` is its first real application. Standard and capability are then refined from what is learned.
- The first version serves maintainers of this repository and lives outside the installed plugin.
- It performs actual improvement work. A request to improve a skill ends in revised instructions, applied where the capability has authority and prepared as concrete proposals where the decision is the owner's.
- Suitable instructions, procedures and components of Toolsmith are adopted and adapted, with their origin recorded.
- Creating new skills, further tooling and the detailed evaluation of `specify` come later, each when it is needed.

**How the three relate.** The capability applies the standard and holds no copy of its criteria. The pilot on `specify` is the capability's first use, and what it shows goes back into both. Ordinary maintenance, when a skill is edited inside another change, reaches the standard through `AGENTS.md` and does not need the capability.

**State of the material.** The standard in `docs/writing-skills.md` is a draft that predates these decisions and is not yet rewritten from them. The exploration changed no skill, no standard and no instruction of the repository, and ran no evaluation.

**The exploration is concluded and the idea is pursued,** by the owner's decision of 2026-12-28. What is built now is one change that holds the short authoring criteria and the first version of the capability. The application to `specify` is its first planned use and separate work; its findings stay in this idea. Product definition starts in a new session.

## Decided about the direction and the capability (2026-12-28)

Decisions of the owner, in the order in which they were made.

**The earlier direction, replaced by these decisions.** On 2026-12-26 the owner set four steps for the exploration: understand how Hive skills are to be written, reviewed and improved; establish a practical methodology from the existing work and suitable upstream approaches; apply it to a representative existing skill and evaluate; refine it and determine what support a dedicated authoring skill should give. A dedicated skill was then a candidate to be judged after the trial. Sequence B below replaces the order of the last two steps and makes the capability an objective.

**The direction, reassessed by the owner** (2026-12-28). The exploration had drifted toward the evaluation strategy, the single weaknesses and the division into changes for `specify`, while the reusable capability stayed largely undefined.

- **Three objectives, closely related:** a practical methodology for writing, reviewing, improving and compacting skills; a reusable authoring and improvement capability inspired by BMAD Toolsmith, with substantial reuse and adaptation where appropriate; and its application to Hive's existing skills.
- **The conceptual foundation of the methodology is mature enough** to discuss its practical realization.
- **The capability is to do as much of the work as reasonably possible,** consistently and with an appropriate degree of autonomy. Intended capabilities, for discussion and not a decided interface: reviewing a skill for concrete opportunities; establishing what it must preserve from its specifications and other authoritative sources; identifying unnecessary instructions, redundant guidance and what the agent or harness already provides; improving wording, representation, structure, placement and decision logic; identifying working methods that are unnecessarily expensive or restrictive; compacting while required behavior and safeguards are kept; recognizing when an improvement needs an owner's decision or a change to established behavior; applying authorized improvements; checking the result against requirements, tests and evaluation coverage; and eventually supporting the creation of new skills.
- **Deciding on a dedicated skill only after the pilot is reopened.** Whether a first practical version of the capability comes first, with `specify` as its first real application, is to be examined.
- **Neither building everything from scratch nor a complete import of Toolsmith is assumed.**
- **The findings on `specify` are kept:** the work before the first message, the coverage of the six aspects, editorial changes apart from changes to the working method, and the behavioral safeguards.
- **The exploration is not to become an evaluation research project or an implementation plan for `specify`** before it is clear how the capability fits into the work. `specify` stays the pilot. The sequence of four changes is not settled.

**Sequence B: the criteria and a first version of the capability first, `specify` as its first application** (owner, 2026-12-28).

- **The short authoring criteria are established and a first practical version of the reusable capability is developed, for existing skills.** `specify` is its first real application. Methodology and capability are then refined from what is learned.
- **The brief for an author with a fresh context is the beginning of the reusable procedure.** It is kept and developed, not reconstructed for every skill.
- **Three responsibilities, kept distinct and without duplicate definitions:** the authoring standard defines what good skill instructions look like and the criteria they are judged by; the capability organizes and performs the work of analyzing, reviewing, improving and checking skills; deterministic tooling supports work that can be done reliably without an agent's judgment.
- **The first version concentrates on existing skills.** Creating new skills can follow. Further tooling is introduced where it has a demonstrated benefit, and useful existing tooling of Toolsmith stays in view.
- **Substantial practical reuse of Toolsmith wherever it fits.** Where an upstream instruction, procedure or component already solves the problem well, adopting and adapting it is preferred to reconstructing it from the principle behind it. The established requirements for attribution and for recording the origin of adapted material hold (D1, D47).
- **The capability performs actual improvement work:** it develops revised instructions and applies authorized changes. A capability whose main result is another analysis report, leaving the maintainer to organize and perform the improvement, is not wanted. The aim is a request such as "Improve the specify skill using our authoring standard. Preserve its established behavior and identify opportunities that require a separate decision", after which it organizes as much as reasonably possible itself: collecting the sources, examining dependencies, finding opportunities, choosing representations, preparing improvements, telling the kinds of change apart, applying authorized edits and checking the result.
- **The degree of autonomy and the relation to Hive's change process are still to be established.** This direction authorizes neither bypassing existing requirements nor product decisions made independently.
- **The investigations and evaluation preparations for `specify` are undertaken when the improvement they belong to requires them.** The evaluation strategy for `specify` is not resolved before the capability is developed.
- **Technical design stays for its activity:** the number of skills, the organization of files, scripts and how a reading by a fresh agent is realized remain open unless they materially affect the intended capabilities. The next milestone is an understanding of the capability clear enough to begin its specification.

**The first version serves maintainers of this repository and lives outside the installed plugin** (owner, 2026-12-28). There is no immediate need to cover skills in consuming projects. The assessment is under "The first version of the capability".

**What the capability does on its own** (owner, 2026-12-28). The request authorizes what keeps behavior; everything else comes to the owner as prepared text for a decision. Decided against two alternatives: approving a plan before anything is written, and applying revisions of the working method provisionally.

- **Authority depends on the request.** A request to review or assess a skill authorizes analysis and recommendations only. A request to improve or optimize a skill authorizes editorial improvements within the requested scope, provided that established obligations, safeguards, conditions, exceptions and their normative strength are preserved. That covers wording, representation, structure and placement, and the removal of genuine redundancy.
- **A revision of the working method requires agreement.** Where the capability proposes to change an established working method, or to reduce guidance on an expectation about agent behavior, it prepares a concrete alternative and explains the basis, the expected benefit, the risks and the relevant coverage. Related proposals may be grouped when they depend on the same decision; single sentences are not put up for approval unnecessarily. Once the decision is made, the capability carries out the authorized work without asking for the same approval again.
- **Established behavior stays protected.** A change to agreed product behavior follows Hive's existing development process. Where an instruction contradicts its specification, the capability establishes what the authoritative sources determine and identifies any decision that remains. Neither the specification nor the instruction is assumed to be the wrong one.
- **The requested scope and shared instructions are respected.** When an improvement requires corresponding changes to other skills, passages that must remain identical included, the capability reports the dependency and proposes the extension of the scope. It does not introduce an inconsistency by changing only the requested occurrence.
- **Preserved text is not observed behavior.** An editorial improvement can keep every stated obligation and still influence how an agent behaves. The capability reports what inspection establishes and what stays unverified. The repository's requirements for behavioral evaluations and for accounting for shortened or moved instructions continue to apply. No separate mandatory comparison of meaning is introduced for every ordinary edit.
- **It works autonomously within these boundaries.** The intended result of an improvement request is useful, completed work wherever the capability has the authority. Independent authorized improvements are not held up because another proposal needs a decision.
- **The existing restrictions stay:** no staging or committing, no change to a specification and no evaluation run without the owner's instruction or approval.

**The idea is pursued, and the criteria and the first version are taken up as one change** (owner, 2026-12-28). The short authoring criteria and the first practical version of the capability are built together. The application to `specify` remains the first planned use of the capability and is separate from building it. The confirmed direction, the decisions, the research and the open product questions stay in this idea for the session that takes it up.

## The first version of the capability (2026-12-28)

What the first version is, as far as the exploration took it. The audience and what the capability does on its own are decided and stand under "Decided about the direction and the capability". The rest is proposed and is the starting point for product definition.

**Whom it serves, assessed.** Maintainers of this repository, outside `plugin/`. Nothing in the decisions speaks against it:

- D57 already places "future internal skills and maintenance resources" outside `plugin/`, and lets internal resources refer to runtime resources and not the reverse. `release` has been such a skill since D74.
- In a consuming project Hive's own files are not changed, so the capability would have nothing of Hive's to work on there.
- A skill in the plugin costs its description in every session of every user. Authoring skills in general is not what Hive is for, and tools for it exist.
- The capability collects its sources from this repository's specifications, decisions, tests and evaluation cases. A general version would need all of that made configurable, for no user who asked.
- Not examined further: whether the authoring criteria would help `improve` when it rewrites a project's own instructions. That concerns the standard, not the capability, and no need was observed.

**What it is responsible for, proposed.** For one existing skill with its references, on a request that names it. The list follows the capabilities the owner named on 2026-12-28 for discussion; he has not confirmed it as it stands.

1. **Establish the basis:** what the skill has to do, from its specification, the requirements shared by all activities and the decisions in force; what depends on each passage; which checks and cases cover it.
2. **Read it** as the agent that carries it out, before anything else, and then against the criteria.
3. **Find opportunities,** check each against the files, and sort them by kind.
4. **Prepare the improvement:** the revised text, for every kind.
5. **Apply what is authorized.**
6. **Check and report:** the comparison of old and new where text was shortened or moved, the repository's tests, which cases cover what changed, what stays unverified, with size and effort apart.

**What it does by kind of change, as decided.** The example is `specify`.

| Kind | Example | On a request to improve the skill |
| --- | --- | --- |
| Editorial: wording, representation, structure, placement, genuine redundancy, with every obligation kept | The work from the three sides is moved before the reading it has to shape | Applied, in the working tree, uncommitted |
| Working method, or guidance reduced on an expectation | Six written answers for every requirement | Prepared as a concrete alternative with its basis, benefit, risks and coverage, grouped with what depends on the same decision. Applied after the owner agreed |
| Established behavior | What holds when the specifications agree and the code was not inspected | Nothing is written. The question is stated and goes to Hive's process |
| An instruction that contradicts its specification | Found while the basis is established | What the authoritative sources determine is established, and the decision that remains is identified |
| Anything that reaches beyond the named skill | An identical passage that other skills hold | The dependency is reported and an extension of the scope proposed. No single occurrence is changed |

On a request to review or assess, all of this ends in analysis and recommendations. Sometimes the right result is to leave a passage, or the skill, as it is.

**How it fits Hive's own process.** Assessed on 2026-12-28. The first three points follow from decisions; the table is a recommendation, and where its lines run is a question for product definition.

- The capability is a maintenance tool of this repository. It is no Hive activity, adds no step to what users do, and replaces none of `specify`, `design`, `plan`, `implement`, `review` and `close`.
- It bypasses nothing. A change to agreed product behavior goes through a change. What `AGENTS.md` requires for evaluations, for recording decisions and for the changelog holds for its work as for any other.
- Building it is new behavior of this repository's tooling and goes through a change, with a specification of its own.

| The capability is used for | Recommended |
| --- | --- |
| A review or assessment | No change. It reads and reports |
| An improvement that keeps established behavior and that one request completes | No change, as for a small clarification today. The result is uncommitted and reported, and the cases that would show the behavior are named |
| Work that needs decisions on the working method, an evaluation campaign or more than one session | A change in `changes/` carries it. Its `idea.md` already has a place for scope, exclusions, findings and open questions, and a change that keeps behavior has no delta. The capability does the analysis, the editing and the checking inside it and keeps no state of its own |
| A change to established behavior | Hive's process, from `specify` |

- **For it:** an existing container is reused, Hive is developed with Hive, and no new artifact is invented. The procedure still lives in the capability, so a change is the container and not a project that reconstructs the work.
- **Against it:** a single request completes the work only in the first two rows.
- **Alternatives:** every use inside a change, which is uniform and makes the maintainer organize four activities around each use; and no change at all, which is lightest and leaves proposals awaiting a decision, an evaluation plan and evidence across sessions without a place.

**Which part is taken up first, decided by the owner on 2026-12-28 as recommended.** One change that holds the short criteria, with the standard rewritten from them and the pointer in `AGENTS.md`, and the first version of the capability. The capability cannot be specified without the criteria it applies, and the criteria alone would repeat "a document first". The application to `specify` stays in this idea with its findings and follows as work of its own. The alternative was a small change for the criteria first, which would have got ordinary maintenance going sooner.

## The reusable capability, reassessed (2026-12-28)

An assessment of 2026-12-28, made when the owner found that the exploration had drifted. **Since then decided:** sequence B, the audience and what the capability does on its own. The tables on Toolsmith, on the kinds of support and on the investigations stay current. The list of unresolved points at its end is replaced by "Left for technical design" and "Open Questions".

**Where the three objectives stand.**

| Objective | State |
| --- | --- |
| The methodology | Its principles are decided. It exists as decisions in this idea and as a sketch of the short criteria; the standard is not yet rewritten from them. Open at the edges: compaction and recovery, how an uninformed first read is realized, the scope beyond skills. Whether it works in an agent's hands is not shown |
| The reusable capability | Largely undefined. Recorded so far: a table of four routes from 2026-12-26, a proposal to start with a maintainer skill in this repository, and four open questions |
| The application | `specify` is chosen, its opportunities are listed, and what its cases can detect is known |

**What went wrong in the direction.** The plan of 2026-12-28 was built around what a trial on `specify` could prove. It put the capability last, as something to decide from the pilot's evidence. But that pilot needed an author with a fresh context, and such an author needs to be told what to collect, in which order to read, what to apply and what to put to the owner. That brief is the procedure. Written once for `specify` and not kept, it would have had to be reconstructed for the next skill.

**Toolsmith 7.3.0 at `2047f07`, by file.** 136 files, 747,093 bytes with its tests and fixtures. Read in addition on 2026-12-28: `lenses/standards.md`, `lenses/lens-structure.md`, `ship.md`, the header of `scripts/cut_check.py` and of `scripts/prepass.py`.

| Part | What it is | For Hive |
| --- | --- | --- |
| `lenses/lens-cold-consumer.md`, 2,375 bytes | The uninformed first read: three situations, what to catch, quote the line and name the failure | Adopt nearly as it stands, without its return contract |
| `roles/checker.md`, 1,682 | Old text against new: a loss only with the different action named, changed meaning apart | Adopt, and add an obligation that is new and the comparison with the specification |
| `roles/cutter.md`, 1,779 | Rewrites one file: what to keep, records each clause put back with the wrong action it prevents, records doubts | Adapt: Hive's choice of representation in place of "plain declarative sentences", no template syntax |
| `modes/cut.md`, 4,540 | The procedure around both: protected passages and decisions asked once, a plan shown and approved, a copy before, the mechanical check, the checker, a table of sizes, nothing committed, an evaluation offered once | Adapt the procedure. Its scripts, folders and rendering do not carry over |
| `modes/edit.md`, 2,211, and `ship.md`, 5,817 | Read the affected paths; keep a precise fix local; ask for the concrete failure; agree the change before writing; "rebuild instead"; afterwards deterministic checks and a check in proportion, inline for a small edit and one fresh reviewer for a large one | Adapt the first and the proportion of the second. Registration and installation do not apply |
| `modes/review.md`, 7,730, with `lenses/review-triage.md`, 5,853 | Levels, lenses in parallel, every finding verified against the files, routed to fix, decision needed or measure | Adapt the verification and the three routes, which match Hive's kinds of edit. Not the levels, the coverage gate or a new classification |
| `lenses/lens-craft.md`, 2,054 | Trace the decision each step serves; flag a constraint that rules out a better approach; for a cut, the smallest alternative and its likely effect | Adapt the first half. Triggers and the ladder of scripts are BMAD's |
| `canon.md`, 4,353 | Ten tests | Already drawn on. Hive's short criteria take its place |
| `scripts/cut_check.py`, 11,342 | What a comparison of strings can find between a copy before and the result: headings, references to files, frontmatter, protected passages; and a table of sizes | The idea fits. Hive's instruction tests check links, identical passages, shape and budgets on one state and compare nothing before and after. Needs Python 3.11 and PyYAML; a version on the standard library would be small |
| `discover.md`, `approaches/`, `shapes/` | Creating a skill from a conversation, from logs, or as a scaffold; BMAD's shapes | For later, when creation is taken up. The shapes are BMAD's |
| `scripts/check_skill.py`, 119,792, `prepass.py`, `registry.py`, `lenses/standards.md`, `lens-structure.md`, the modes convert, migrate, package and validate, `customize.toml`, `bmod.toml`, the activation in `SKILL.md` | BMAD's packaging, customization, memory agents and validation | Not applicable |
| `bmad-eval`, a separate skill it requires | Comparing a copy before with the result | Hive has its runner, its checks and its grading |

So the parts worth taking are about ten prompt files of some 38,000 bytes, of which perhaps a third would be taken over in substance, and one idea for a script. The rest belongs to an environment Hive does not have. The license is MIT and requires its notice with copies of substantial portions.

**What kind of support each part of the work needs.**

| Work | A written standard | A repeatable procedure for an agent | Deterministic tooling |
| --- | --- | --- | --- |
| Judging guidance, wording, representation, placement, loading | The criteria and their detail | | |
| Establishing what a skill must preserve | What counts as a source | Collect the requirements of its specification and of `activities.md`, the decisions that shaped it, what depends on a passage, and the cases that cover it | Listing the cases of a skill exists (`evals/run.py list`) |
| Finding opportunities | What counts as a finding | The uninformed read first, then the informed review; every finding checked against the files; sorted into editorial, working method, established behavior, and what only a run can show | Signals only: long sentences, long cells, sizes by section |
| Deciding | Which kinds need the owner, which a delta | Present the proposals so that the owner can decide: the change, its basis, the benefit, the risk, the coverage | |
| Applying | | A copy before; authorized edits only; one author per file where that helps | |
| Checking | What inspection shows and what it does not | The comparison; which cases cover what changed and what stays unverified; size and effort reported apart | The instruction tests exist. A comparison of before and after for headings, references, identical passages and sizes does not |
| Evaluating | The existing testing documents | Name the cases and gaps and propose the runs. The owner approves them | The runner and the checks exist |

**What has to be established by hand before a first version.** Little. The criteria have to be written, because the capability applies them and is not to carry a second copy. That an agent can establish what `specify` must preserve was done once in this exploration, in one reading of its specification and two decisions. Nothing about evaluating `specify` is needed for a first version.

**Sequences compared.**

| Sequence | For it | Against it |
| --- | --- | --- |
| A. The standard, then `specify` by hand, then the decision on a capability | The capability is built on evidence | The procedure is organized ad hoc for the pilot and reconstructed afterwards. The capability comes last, or never |
| B. The short criteria and a first practical version of the capability; `specify` is its first application; then it is refined | One piece of work serves all three objectives. The procedure is written once and used by a session that did not develop it, which shows whether it carries the work. A maintainer skill outside `plugin/` reaches no user and is cheap to change | A first version shaped before use will be wrong in places. It has to stay small enough to rewrite |
| C. The whole capability first, creation of skills and tooling included | Complete | Much is built before anything is used. This is the tool around an untested method that the earlier direction was to avoid |
| D. `specify` by hand, the procedure written down along the way and extracted afterwards | Shaped by real work | Shaped by one skill and by a session that knows every reason. Whether the written procedure carries the work alone stays unshown |

**Recommended, and decided by the owner on the same day: B.** A first version for an existing skill: assess it, propose, apply what is authorized, check and report. Creation of new skills, tooling and anything `specify` does not need come later, each for a demonstrated need.

**Unresolved about the capability itself.**

- Where it lives and whom it serves: a maintainer skill in this repository, outside `plugin/`, as `release` is, or something shipped to users.
- How far it acts on its own: what it applies without asking, what it proposes, what it hands to `specify` as a change of behavior.
- How it fits Hive's own process: whether a rework runs inside a change, and at which activity the capability is used.
- Whether it may start further agents, which the uninformed first read needs if one session is not to do both readings.
- One skill with parts read on demand, or several.
- How the capability itself is specified and checked.

## What BMAD does

Inspected [Toolsmith 7.3.0](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmod-toolsmith/bmod.toml) at `2047f07`. Its [entry](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/SKILL.md) selects a route and reads that route when needed. [Discovery](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/discover.md) asks what the result is for and who needs it. [Editing](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/edit.md) follows the affected paths and checks who relies on them. [Review](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/review.md) checks findings against the actual files.

[Cut](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/cut.md) treats shortening as a separate job. It keeps a before-copy, identifies protected passages and inventories decisions, exceptions, ordering, recovery and checks. The [cutter](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/roles/cutter.md) rewrites. A [mechanical comparison](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/scripts/cut_check.py) detects lost references and protected text. The [checker](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/roles/checker.md) compares meanings and must name an action the rewrite could change. The routine includes an alternative for a single agent. A representative case and a boundary case exercise the result.

The entry also starts BMAD configuration scripts through `uv` and loads its own agent settings. Its [manifest](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/bmod.toml) requires `bmad-eval` and `bmad-facilitate`. The comparison script declares Python 3.11 or later and PyYAML. It estimates tokens from character counts. A copy of the entry and a few renamed files would still depend on that environment.

### Read at the source (2026-12-26)

The same revision, `2047f07`: `canon.md`, the authoring guide, `roles/cutter.md`, `roles/checker.md` and `modes/review.md`.

- **The criteria are short.** `canon.md` has 660 words: three classes of finding by consequence (a contract that has to survive, behavior that needs a test, editorial preference), ten tests and four short sections. The authoring guide has 1,498 words.
- **Tests the draft standard lacks or only touches:** purpose ("Would you introduce this today?", asked of existing text as of new), agency (prescribe a method only when a dependency or a costly mistake justifies it), and clarity (literal actions, domain terms and stable names in place of invented jargon and vague promises). The guide adds a scale of freedom: a goal in prose where several approaches are valid, a template where a pattern is preferred, an exact command where the operation is fragile.
- **Its stance is outcome before steps.** The guide advises stating where the work must end, who uses the result and what must be true of it, and letting the model find the way. Hive teaches a working method in its hardest activities, on its own evidence (D69), and found that a rule that leaves nothing to check is easily missed. This was first recorded as an opposite emphasis. That was overstated: see "How much guidance an agent needs".
- **The cutter rewrites into plain declarative sentences** and keeps every rule, convention, command, heading and reference. It records each clause it put back with the wrong action that clause prevents. It does not choose between prose, tables, steps or pseudocode.
- **The checker walks the old file sentence by sentence.** It reports a loss only when it can name the different action the model would take. It also reports changed meaning and wordings that plainer language would state as well, naming coined jargon, metaphors, hollow aphorisms, ambiguous pronouns and vague qualifiers. This is a comparison of two texts, which D206 does not require for every edit.
- **The review starts with a cold read:** a fresh reader takes the skill as a first-time model handling realistic requests, before seeing the criteria, and notes traps, dead ends and rules a bare model already handles. Findings are checked against the files and routed to fix, decision needed or measure. The levels, lenses, pre-pass script and renderer checks around it depend on BMAD's environment.

## What the authoring skill should protect

Apply [D206](../../docs/design/skills.md#d206-what-a-skill-needs-to-teach-and-how-to-judge-its-result-2026-12-26). Reuse tests for the agreed behavior across revisions. If a rewrite can lose a decision or add a restriction undetected, fix the coverage gap. A recurring comparison of two texts would make the previous wording the yardstick, even when it already had a defect.

Before adding a passage, ask what the agent would get wrong without it. Omit what the agent or host already handles reliably or the agent can readily discover. Check whether moving a passage merely forces an extra read or makes the user supply the missing reasoning.

For [product definition](../../specs/skills/specify.md#requirement-completion-req-4t9k7q2mmzbg), test both a foreseeable gap that a designer could silently fill and a nearby issue outside the change. An agent that skips the first or expands the scope to solve the second misses the balance. A return from design is worth investigating when the missing choice was visible earlier. A new constraint discovered during design can legitimately reopen the affected decision.

## Set by the owner for this exploration (2026-12-26)

Set at the start. The principles in it hold beyond the exploration; the last point names what stays outside this idea.

- [D206](../../docs/design/skills.md#d206-what-a-skill-needs-to-teach-and-how-to-judge-its-result-2026-12-26) and the existing architectural decisions hold.
- Every instruction serves a concrete purpose. What the agent or its host reliably handles or can readily establish is left out. Hive-specific knowledge, decision authority, safeguards and necessary distinctions stay.
- The ordinary path stays self-contained. Substantial exceptional procedures and supporting material may be loaded only when needed.
- Wording and representation follow the decision being taught: prose, bullets, conditions, decision tables, pseudocode, examples or checklists where they contribute.
- Each activity is judged against its own responsibilities. That the next activity can proceed is not enough. `specify` aims to settle the foreseeable product decisions within the agreed scope, including consequences for existing behavior, without widening the scope.
- Reusable tests detect lost obligations and new restrictions. Accounting for moved or shortened rules and evaluating behavior changes stay required. No additional mandatory comparison of the meaning of every revision.
- Outside this exploration: [generating skill instructions at runtime](../../ideas/dynamic-skill-generation/idea.md), and experiments that add or remove individual instructions step by step.

## Decided about the methodology (2026-12-27)

Stated by the owner.

- **One methodology, applied at different depths.** Not two that are maintained independently. The quality criteria are the same for every edit. Scope and depth are proportional to the change.
- **Its unit is the behavior to be produced:** the decisions, actions, checks and outcomes the activity is responsible for. An edit to a single passage also starts from the behavior that passage is to produce. Otherwise the wording of an instruction is improved while its logic is flawed.
- **Depth.** A focused maintenance change examines the affected behavior and what it depends on. A deliberate rework of a whole skill examines the activity's responsibilities, decisions, working method, structure and instructions together.
- **No permanent inventory** of every decision in every skill. A temporary inventory during a substantial revision may be useful. The specifications are the authoritative definition of expected behavior.
- **Concise authoring criteria** that make this practical in ordinary maintenance are welcome.
- **Existing methods, steps and checks are challenged on their usefulness.** Existing requirements and safeguards stay binding unless a change to them is explicitly agreed.
- **What Hive contributes** beyond the agent, its host and the knowledge available in the project is to be understood for each kind of instruction.
- **A representation has two values, judged separately:** what it shows the author while a decision is analyzed, and how well it tells the executing agent what to do. A decision table can expose an ambiguity that a short conditional instruction then communicates better.

**Concrete reasons for guidance, not a classification** (owner, 2026-12-27, second message).

- **The principle.** Every additional instruction has a concrete expected benefit, for the result or for the way the result is achieved. The least guidance necessary to obtain that benefit reliably is given. Established behavior, authority and safeguards are preserved.
- **Benefits go beyond preventing mistakes.** A method can be valuable because it improves the quality of the result, reduces unnecessary investigation, makes the agent more efficient, improves consistency, reduces intervention by the user or helps the agent carry its judgment to unfamiliar situations. Two approaches can both reach a correct result while one needs substantially more investigation, tool calls, context and time. Teaching the better one can be worthwhile although the agent would succeed without it.
- **No list of reasons is exhaustive, and none is a mandatory checklist.** The four reasons under "How much guidance an agent needs" are applications of the principle that help an author reason.
- **The degrees of freedom are an aid** when choosing how to express an instruction. No author classifies every passage or keeps an inventory of classifications.
- **Cost is weighed too,** including that an instruction may restrict a capable agent unnecessarily.
- **The expected benefit is an authoring consideration.** It need not be explained inside every delivered instruction.
- **No mandatory evaluation of individual instructions and no additional comparison of meaning for every edit.** The existing evaluation requirements stay in force.

**Judging existing and proposed guidance** (owner, 2026-12-27, third message).

- **Four questions guide the author** and need no written answer, classification or record for any instruction: what the guidance is for, what is known about that benefit, what it costs in every run, and what is the least that still obtains the benefit.
- **Three kinds of knowledge are kept apart:** a property established by reading the instructions, specifications or tooling; an expectation about what an agent knows or will do; behavior demonstrated under relevant conditions. That an agent would notice a shortfall is usually an expectation.
- **A demonstrated benefit does not establish necessity.** Three things differ: what Hive is required to achieve, how effective the present instruction or method is in achieving it, and whether another approach achieves the same or better with less. A demonstrated benefit is strong evidence for preserving the benefit. It does not show that the present method is necessary or the best. Example: the specification of `specify` requires each requirement to be examined for who may do it, its states, its limits, how it fails, what happens to what exists and which existing behavior it affects. That examination is binding. Whether six individual answers are the best way to reach it is a legitimate question of method.
- **A small cost decides how much attention an instruction gets, not whether it stays.** Many cheap instructions add up to context, load and constraint. The length of an instruction says little about what it costs to carry out: "Make it small" in `fix` is short, and minimizing a reproduction can take considerable investigation and tool use. Whether that is justified depends on the situation.
- **One principle for existing and proposed instructions:** what concrete value does this contribute, and is there a better way to obtain it?
- **Ordinary maintenance** may improve wording, structure, representation and placement, and remove genuine redundancy where obligations and safeguards stay intact. It does not silently omit or weaken existing guidance on an assumption about what an agent does without it.
- **Reducing guidance on an expectation is a conscious revision.** The proposed changes, their basis, the expected benefits, the risks and the available coverage are explained, and the owner agrees. Related changes can be considered together. A revision can be limited to part of a skill and does not require rebuilding the whole.
- **Changes to the method are distinguished from changes to agreed product behavior.** Where either affects what an agent is expected to do, the existing Hive requirements are followed.
- **No separate approval workflow, no permanent inventory and no mandatory evaluation for an individual instruction.** The existing change and evaluation processes are used.
- **A passing evaluation is no evidence for a behavior the case could not have detected.**

**How instructions are worded** (owner, 2026-12-27, fourth message).

- **Short, direct instructions in running text.** A fragment is allowed where the surrounding structure unambiguously supplies what it leaves out: a shared introductory phrase, a heading, a checklist, the header of a table.
- **Grammatical form and structural representation are separate choices.** A bullet can hold a complete imperative sentence. A table cell can hold a fragment. A shared condition can govern several independent actions. The representation is chosen that communicates the intended behavior most precisely and economically.
- **Short imperatives are a strong default for actions.** One obligation per sentence is a guideline; closely related actions may belong together.
- **People have to be able to read it.** No telegraphic language that makes the reader or the agent reconstruct what is meant.
- **Every behaviorally relevant distinction is preserved, normative strength included.** A rewrite must neither lose an obligation nor introduce a restriction. "Is enough" is not "only". The parts of an instruction named under "Expressing instructions" are considerations and not an exhaustive list: order, prerequisites, expected outcomes, required evidence, failure handling and recovery can carry meaning too. The deletion test and the editing criteria of the draft standard are used.
- **Observed percentages are not generalized** into a threshold or an expected saving for other passages. What a rewrite saves depends on vocabulary, sentence construction, grouping and structure as well as on fragments.

**How instructions are represented** (owner, 2026-12-27, fifth message).

- **The logical relationships between the instructions are the primary basis for choosing their representation.** The preferences below help an author choose. They are not formatting requirements and not an exhaustive classification. Combinations and exceptions are allowed where justified.
  - Short imperatives for individual actions.
  - Bullets for independent obligations.
  - Shared introductory phrases for a common scope or condition.
  - Numbered steps for a meaningful order or precedence.
  - Explicit conditions for simple branches.
  - Tables for comparable cases with recurring properties, or for interacting facts.
  - Simple pseudocode or structured conditions for nested or prioritized logic.
  - Checklists for verifiable criteria.
  - Concise prose for professional judgment and reasoning.
  - Focused examples for distinctions that are hard to communicate through rules alone.
- **Pseudocode stays available in delivered skills,** where it makes branching, nesting, precedence or dependencies clearer than prose or a table. The thin research does not show it to be better and does not justify excluding it. The judgment needed to evaluate a condition is one thing; the logic that combines several conditions is another and can be stated precisely. It is kept simple, readable by people and independent of any programming language, without needless syntax or invented abstractions.
- **How conditions combine is made clear wherever it matters,** in prose, a list, a table or pseudocode alike: all must hold; at least one must hold; exactly one must hold; the first rule that matches wins; every rule that matches applies; a later decision depends on an earlier condition. "Any of" does not express that the first match wins, and a table does not by itself say whether one row applies or several.
- **Structural warning signs prompt judgment and are not rules:** long table cells, repeated exceptions, unnecessary columns, unclear combinations of conditions. A table of two rows can compare two alternatives. A numbered list can express precedence as well as order in time. A short exception can stand beside the rule it qualifies. A table can identify the situation and a focused procedure can follow for a complex branch.
- **The deciding question:** does the representation make the intended action, scope, conditions and consequences easy to understand and apply, without losing a necessary distinction?
- **The representation that helps an author analyze a decision is still chosen apart from the one that communicates it to the executing agent.**

**Context compaction and continuity** (owner, 2026-12-27, sixth message).

- **Compaction is a consideration when a skill is written and organized.** The documented behavior of Claude Code is reason enough to weigh the risk. What it means in practice for Hive, and what other harnesses do, is known only in part.
- **The established structure of the skills does not change on this account, and no fixed token limit is introduced.** The methodology stays independent of any coding agent or harness.
- **Three concerns are kept apart.** Orientation: the agent knows which activity it performs, who decides, its responsibilities and its critical boundaries. Recovery: the agent can obtain the complete instructions it needs when relevant context is missing. Continuation: the agent can establish from the project's artifacts what was done, what remains valid and what is outstanding. The existing architecture addresses parts of this.
- **Open, and to be investigated:** whether reliable recovery of the necessary instructions is more effective and economical than placing every important instruction near the beginning of every skill. No recovery mechanism is decided.
- **Not to be introduced:** a universal limit of 5,000 tokens; completion criteria duplicated at the beginning and end of a skill; additional mandatory reads in every ordinary execution; a dependency on Claude Code's specific compaction behavior; a mandatory compaction evaluation for every skill.
- **A focused investigation during a later trial may be worthwhile,** subject to separate approval.

**Loading a procedure on demand** (owner, 2026-12-27, seventh message).

- **Relevance and reliable selection decide whether a procedure is a candidate for loading on demand.** Frequency influences where it is placed and does not decide by itself. A hypothetical skill shows why: a path taken in 60 percent of executions with 12,000 tokens beside one taken in 40 percent with 500 makes every execution of the second carry 12,000 irrelevant tokens if the first stays in the skill.
- **Considerations for judgment,** not a scoring system and not a calculation of expected tokens for every edit: whether the content is relevant to every execution; whether its relevance can be established reliably before the content is needed; whether other paths depend on any of the same instructions; how much irrelevant context is actually avoided; how often the procedure is expected to be needed; what a skipped, incomplete, failed or later lost read leads to; what the additional read, the indirection and the maintenance cost overall. A short procedure can be worth keeping in the skill although it is rarely used. A substantial one can be worth considering for extraction although it is used often. Quality and reliability remain the primary constraints.
- **Before a procedure is extracted, it is established which instructions are exclusive to it, which are shared and which other paths depend on them.** Section headings do not establish that boundary.
- **The requirement that the usual path is self-contained stays as it is.** The usual path is not redefined as the statistically most frequent one: the specification sets no numerical threshold, and usage differs between projects. Where a concrete case justifies revisiting the decision, it is brought forward as a separate decision with its consequences and its evidence. No such revision is approved.
- **Accessible before the dependent action:** the selection of the path, the essential safeguards, the obligation to read a required reference, and what to do when it is unavailable.
- **No summary that invites the agent to carry out a procedure without reading the instructions that govern it.**

**Defining a rule and applying it** (owner, 2026-12-27, eighth message).

- **Three things are distinguished:** the general rule that governs the activity; the situation in which the agent has to apply it; the concrete action, consequence or verification required in that situation. The general rule stands near the beginning of the skill, normally once under `What holds throughout`. Its practical application stands where the decision or action occurs.
- **A step may** apply the rule directly through a concise instruction; refer to the rule by a stable, meaningful name where that is clearer and more economical; or briefly restate an essential restriction or safeguard where leaving it out creates a meaningful risk. A whole rule is not repeated without additional value. The aim is the least duplication that keeps instructions immediately actionable.
- **A named reference is not the default replacement for a concrete instruction at the point of action.** Where a short direct instruction communicates the action better, it is preferred. A reference by position, such as "the second row of the table", is fragile and avoided. No system of named rules, identifiers or internal references is to become necessary for understanding an ordinary execution.
- **Situational guidance is not redundant because it concerns the same subject as a general rule.** In `specify`, that each answer is carried through every affected artifact before the next question adds to the principle that the files hold the state.
- **The foundation already exists.** D157 establishes three complementary mechanisms for the requirements on factual statements: core principles under `What holds throughout`, situational guidance integrated into the working steps, and examples that demonstrate the behavior. [instruction-architecture](../../ideas/instruction-architecture/idea.md) accepts repetition on purpose. These are taken as the basis of a more general authoring principle.
- **The same holds for completion criteria.** A step's criterion and a final verification can concern the same obligation and serve different purposes. Duplication that adds nothing is avoided; independent verification is kept where it matters. No additional mandatory check is introduced for every application of a general rule.

**Rules that several skills state** (owner, 2026-12-27, eighth message).

- When a rule is changed that may occur in several skills, the relevant occurrences are examined, and it is determined whether the same problem or improvement applies to them. The effort is proportional to the change.
- Reported are meaningful inconsistencies, affected skills, unresolved problems and consequences. No mandatory inventory or report of every matching passage where nothing relevant follows.
- Another skill is changed only where the same cause or need is established and the change is within the agreed scope. The existing requirements for passages marked as identical stay.

**The form in which the methodology reaches an author** (owner, 2026-12-27, ninth message).

- **A short, authoritative set of criteria** reaches agents through the ordinary maintenance workflow whenever they create or modify a Hive skill. `AGENTS.md` directs them to it when relevant. The criteria are sufficient for ordinary maintenance.
- **The more detailed material** gives explanations, reasoning, examples and guidance for difficult decisions. An agent can consult the relevant detail during an ordinary edit when needed.
- **Additional procedures for a conscious revision or a more substantial authoring task,** such as a review procedure still to be discussed, are clearly distinguished from the general criteria and loaded when applicable.
- **One authoritative definition for each requirement.** Two sets of rules that evolve independently are to be avoided, and existing repository requirements are not duplicated unnecessarily.
- **One page is a target for usability, not a limit.** Whether this becomes two files, or an entry section and detailed sections in one document, is a design question left open.
- **The methodology applies its own authoring principles to itself.**
- **The author explicitly considers what the agent or its harness already provides reliably and what the agent can readily establish from the project** (D206). The principles of concrete benefit and least guidance help make that judgment and do not replace it with a more abstract wording.
- **Reducing the size of instructions is kept apart from reducing the effort of a successful execution,** with the considerations of §7.3 and §7.4 of the draft standard.

**The short criteria, refined** (owner, 2026-12-27, tenth message). The owner takes the sketch as a good basis for ordinary maintenance. Its direction and approximate level of detail suffice for now; its practical effectiveness remains to be demonstrated. Its length of about 770 words is acceptable and is not cut to reach a page.

- **The representation table stays in the short criteria.** Choosing a form is to influence ordinary edits, small additions inside unrelated changes included. It gains the relationship in which a later decision depends on an earlier condition.
- **Exempt are only trivial mechanical corrections** with no meaningful effect on interpretation, structure or execution. An edit that improves wording, structure, representation or placement without changing an obligation is what the methodology is for.
- **A quality criterion is not a mandatory verification procedure.** Preserving obligations, conditions, exceptions, authority and normative strength is essential when an edit is meant to preserve behavior. A closing checklist together with a duty to report where every reworded obligation now stands would bring back the mandatory comparison of meaning that D206 excludes. The existing requirement to account for rules and checks when text is shortened or moved stays; it is not extended to every rewording, and no further reporting duty is added.
- **Where a change of behavior was explicitly agreed, the result is judged against the newly agreed behavior.** Preserving every earlier obligation would be wrong there.
- **That every path reaches another occurrence of an instruction is necessary and not sufficient for redundancy.** The occurrence to be removed may contribute a concrete application, a situational safeguard, an independent verification, necessary context or a meaningful benefit at the point of action.
- **Concrete benefit and least guidance apply to existing instructions as to new ones.** An author working on a passage should recognize unnecessary explanation, a method that restricts without need, knowledge the agent already has, or a better way to the same result. Ordinary maintenance still does not weaken established guidance on an expectation; a meaningful opportunity that needs a conscious revision is raised separately. This stays proportional to the affected passage and requires no review of unrelated instructions.
- **An established term may be shortened** where meaning and correspondence stay unambiguous and the shorter form improves clarity or economy without making the reader interpret. No abbreviation is invented merely to save tokens.
- **Extending an existing instruction before adding another is a preference,** where it improves clarity and preserves scope. A separate instruction sometimes states a distinct obligation more precisely.
- **The trigger for consulting the detail on loading on demand and compaction covers changes to an existing arrangement as well as a new extraction:** a changed prerequisite, selection condition, location of a safeguard or dependency carries the same risks.
- **One authoritative definition for each requirement, also between the criteria and `AGENTS.md`.** A concise reminder or application at the point of action is acceptable where it has genuine value: the distinction between defining a rule and applying it holds for the methodology itself.
- **The subject is authoring and maintaining Hive's skills, including the instructions in their supporting references.** Many principles may apply to personas and other reference documents too, and skill-specific structural requirements are not automatically extended to them. A broader scope that needs a decision of its own stays open.
- **No further complete version of the sketch is produced during the exploration** unless a substantive unresolved issue appears.

**The review of a conscious revision** (owner, 2026-12-27, eleventh message). Hive's existing review mechanisms are reused and the useful parts of Toolsmith adapted. There is no separate review framework, no new mandatory activity and no additional approval gate.

- **Two perspectives with different purposes.** The comparison asks whether the revision preserves what must be preserved and changes only what was intended and agreed. The first read asks whether the revised instructions are good in their own right, including where both versions share a weakness. The second matters particularly: attention to preservation alone would preserve unnecessary complexity, ineffective methods and restrictions that have stood for a long time.
- **For a substantial rework of a skill, a fresh reading from the executing agent's perspective is strongly recommended.**
- **The perspective, or the combination, is chosen by the objective, scope, nature and risk of the revision and by the available behavioral coverage.** Coverage alone does not determine which is useful.
- **A fresh context is not an uninformed first read.** Hive's `review` says exactly what reviewers receive and has them read the applicable specifications, project instructions and conventions. Such a reviewer does not meet the revised skill without knowing the intended behavior or the criteria. The purpose of Toolsmith's first read is kept, and Hive's review is not assumed to provide its conditions. Where one reader uses both perspectives, the uninformed reading comes first. How this is realized stays open: no change to `review` is authorized and no additional agents are required.
- **The source of knowledge and the status of a finding are different distinctions.** The three kinds of knowledge say what is established by inspection, what is expected and what execution demonstrated. Confirmed, plausible and refuted say how well a particular claim is supported. Hive already tells defects, open questions and suggestions apart and asks for the evidence, what speaks against it and what would settle it. Reused from Toolsmith is the discipline: challenge a finding, name its concrete consequence, tell a demonstrated problem from a plausible concern. No further mandatory classification or reporting is added unless a concrete benefit is established that the existing mechanisms do not give.
- **Inspection is not behavioral evidence.** A comparison establishes properties of the instructions, their logic and their relation to the agreed requirements. A first read reveals ambiguities, unnecessary work and plausible problems in execution. Neither replaces an evaluation where Hive requires one. Where required behavior lacks suitable coverage, improving reusable coverage is preferable to making up for the gap by comparing by hand again and again. What stays untested is reported as the limit of the evidence.
- **Lost behavior and unnecessary restrictions are both looked for.** What counts is whether the available cases can detect a failure to perform required behavior and a failure to permit behavior that should stay possible: unnecessary stops, questions, approvals, investigation, consumed context and other avoidable work. Neighbouring cases are particularly valuable for this. That the case which motivated a restriction can never show it is not claimed.
- **The intended improvement is reviewed as well.** A revision is judged against its positive objective, as that objective calls for: clearer decisions, less unnecessary investigation, a more suitable representation, a simpler working method, less intervention by the user, a more reliable or more efficient way to the intended result. A revision can keep every obligation, pass every regression case and accomplish very little. An improvement established by inspection is told apart from one that is expected or needs behavioral evidence. These are considerations, not a checklist.
- **Proportional.** Not both readings for every conscious revision, no fixed number of imagined situations, no separate reviewer for each perspective, no permanent inventory of findings. `review` stays optional. The guidance is available when a revision warrants it, including where an author applies part of it directly.

## A working sketch of the criteria (2026-12-27)

Exploratory. The owner asked for a sketch in the conversation, to judge whether the methodology is practical, precise and light. Its text is not kept here; this is its outline and what it showed.

- **Size:** about 770 words, against 6,622 in the draft standard. More than one page.
- **Sections:** when it applies; before you edit; which edit it is (a table of five kinds, from rewording to a change of expected behavior); when you add; when you word; which form; before text moves into a file read on demand (a pointer to the detail); before you finish (a checklist of four states); when you report.
- **It points to `AGENTS.md`** for the rules for `plugin/` and does not repeat them. Two of its lines still overlap with `AGENTS.md` and need one home each: that instruction and specification are compared before either is reworded, and that the application of a rule stands where the agent acts.
- **Left to the detailed guidance,** each because it is needed by some edits only or explains a criterion: the reasons and the evidence; the examples from Hive's skills; the four questions and the three kinds of knowledge in full, which a conscious revision needs and an edit in passing does not; when a method, an order or an exact operation earns its place; the considerations for loading on demand; compaction with orientation, recovery and continuation; how conditions combine, with examples, and the warning signs of a form; what a case can detect and how effort is measured; the procedure for a conscious revision and its review.
- **Changed by the owner's refinements of the same day,** recorded under "Decided about the methodology": the exemption is narrower; the closing checklist and the report must not amount to a comparison of meaning for every edit; removing a repeated instruction needs more than another occurrence; the principle of benefit applies to the existing passage too; the form table gains one relationship; terms may be shortened under conditions; the trigger for the detail on loading covers changed arrangements; the scope is skills and their references.

**The text as shown to the owner on 2026-12-27,** before the refinements recorded under "The short criteria, refined" in "Decided about the methodology". It is not the standard and was not revised; the owner asked for no further version during the exploration. Those refinements change it in eight places and govern where they differ.

````markdown
# Writing and changing a skill

For every edit to a skill, a persona or a reference in `plugin/`. The rules for `plugin/` in `AGENTS.md` hold as well and are not repeated here. An edit that changes no obligation, such as a typo, needs none of this.

## Before you edit

- Read what the specification requires of the behavior the passage produces.
- Read what depends on the passage: its step's criterion, its example, the other paths that use it.

If instruction and specification differ, find out which is wrong before you reword either.

## Which edit is it?

An edit can be several of these. Each part follows its own row.

| The edit | Then |
| --- | --- |
| Rewords, restructures or moves text, and every obligation, condition, exception and its strength stays | Make it |
| Removes text that repeats another instruction to the same effect, where every path still reaches that other instruction | Make it |
| Adds guidance for behavior already agreed | Make it, as under "When you add" |
| Omits or weakens existing guidance because the agent probably manages without it | Do not make it in passing. Propose it to the owner: the change, its basis, the expected benefit, the risk, and which cases would notice |
| Changes what the agent is expected to do | The specification comes first: a change, with its delta and its cases |

## When you add

- Name the concrete benefit to yourself: for the result, or for how it is reached.
- Leave out what the agent or its host does reliably, and what the agent can readily establish from the project. Keep Hive's own definitions, who decides, safeguards and necessary distinctions.
- Give the least guidance that obtains the benefit reliably. State the outcome and its criterion. Add a method, an order or an exact operation where the result needs one.
- Widen an existing instruction that can carry it before you set a second one beside it.
- Put a rule that holds throughout under `What holds throughout`. Put its application where the agent acts, as a concrete instruction.

## When you word

- Write short, direct instructions. Use an imperative for an action, and name who acts when it is not the agent.
- Use one name for one thing.
- Use a fragment only where a shared phrase, a heading or a table header supplies what it omits.
- Keep the words that carry behavior: each, only, before, until, unless, must, may, is enough.
- Say how conditions combine: all, at least one, exactly one, the first that matches, every one that matches.

## Which form?

Choose by how the things said relate. These are preferences; combine them where that is clearer.

| What is said | Form |
| --- | --- |
| One action | Short imperative |
| Independent obligations under one scope or condition | Bullets under a shared phrase |
| A meaningful order or precedence | Numbered steps |
| A simple branch | Explicit conditions |
| Comparable cases with recurring properties, or facts that decide together | Table |
| Nested or prioritized logic | Structured conditions or simple pseudocode |
| Criteria to verify | Checklist |
| Professional judgment | Concise prose with its reason |
| A distinction that rules do not convey | A focused example beside the decision |

## Before you move text into a file read on demand

Read "Loading on demand" in the detailed guidance first. The usual path stays complete in the skill.

## Before you finish

Check what your edit touched:

- [ ] Every obligation, condition, exception and strength of the old text stands in the new text, and nothing stricter was added.
- [ ] The instruction stands before the action it governs, on every path.
- [ ] The example beside it shows what the instruction says.
- [ ] Where another skill states the same rule: does the same problem exist there? Report it. Change that skill only where the same cause is established and it is within the agreed scope.

## When you report

- Say what changed, and where each reworded or moved obligation now stands.
- Say which checks ran and which did not. A structural test shows nothing about what an agent does.
- Keep size and effort apart. A smaller file is not a cheaper run: effort is what a run reads, does and asks of the user. If only the file got smaller, claim only that.
````

## Starting material

- [Writing effective skills and keeping them concise](../../docs/research/16-skill-compression/README.md) compares the evidence for wording, examples, checklists and loading instructions on demand. It also records how BMAD, OpenSpec and Superpowers work at specific revisions. Ordinary cases can keep passing while an exception disappears. No saving or improvement has been measured for Hive here.
- [Draft authoring standard](../../docs/writing-skills.md) gives the proposed rules, a worked skill with a conditional routine, examples of unacceptable rewrites and cases that distinguish them. The open question is how much better an agent can do with a dedicated skill than with this document alone.
- [Instruction architecture](../../ideas/instruction-architecture/idea.md) concerns what an agent needs while carrying out a Hive activity. This idea concerns the author who creates or revises those instructions. [Improve](../../specs/skills/improve.md) starts from a finding in a project. An authoring skill could also start from a new job or a proposed rewrite.

## The draft standard, assessed (2026-12-26)

An assessment for discussion. Nothing here is decided.

**Strong:**

- Behavior is established before the words (§1): the decision the skill owns, what is fixed, what the agent establishes and what it may choose. It is stricter about who decides than the upstream guides, which is Hive's own need.
- How branches combine (§3.3) and the deletion test (§3.1). The lost condition found in `specify` is this kind of defect.
- The call and the return of a reference (§4.2). OpenSpec's correction after its shortening and Hive's own early reads of the specification format support it.
- Which edit is a rewrite and which a behavior decision (§6.1). No inspected upstream has this table.
- Which evidence supports which claim (§7.1).

**Weak or missing:**

- **It corrects vague wording, and Hive's skills are dense, not vague.** Its examples turn "Consider dependencies" into a precise instruction. The skills have several obligations in one sentence, passives without an actor, pronouns without a near referent and short sayings such as "A name is not the person." Nothing in the draft addresses that. Toolsmith's clarity test and its checker's list do.
- **It gives no way to answer what the agent needs.** §4.1 says to omit what both hosts reliably provide and names no way to establish that short of runs.
- **The working method is taken as given.** Nothing asks whether a step, a check or a role could go or be simpler.
- **It is 6,622 words,** ten times Toolsmith's criteria, with a fictional example and none from a Hive skill. A session that adds one rule to a skill inside another change will not read it.
- **Review is one paragraph** (§6.3), without the cold read and without a class for mere preference.

**Hypothetical:**

- The choice of representation (§3.2). The study of agent instructions in the research found direct rules ahead of conditional prose on both Claude configurations, and the evidence for pseudocode comes from older models and other tasks. Tables, pseudocode and fragments are untested for Hive.
- The measures of total cost (§7.3) describe what nobody records yet.

## How much guidance an agent needs (2026-12-27)

The direction is decided, see "Decided about the methodology". What follows is the material behind it and what stays open.

**Two statements of this exploration were wrong and are corrected.**

- A conflict between Toolsmith's stance, outcome before steps, and Hive's taught working method was recorded on 2026-12-26. It was overstated. Toolsmith's criterion is conditional: "Specify a method only when a dependency or costly mistake justifies it." Hive's method for `specify` and for persona collaboration was introduced after outcome-only instructions had failed.
- It was then recorded that no upstream has a degree for a method that guides judgment and leaves the route open. That was wrong. [Anthropic's authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), read at the source on 2026-12-27, lists "Heuristics guide the approach" under high freedom and illustrates it with a code review process in four numbered steps. Its first advice is to add only what the agent does not already have, and to ask of each paragraph whether it justifies its cost. Hive builds on its own evidence for teaching a method; the principle is not Hive's alone.

**Upstream, in short.** Anthropic matches specificity to the fragility and variability of the task, in three degrees of freedom: text instructions and heuristics where several approaches are valid, a pattern with parameters where one is preferred, an exact script where the operation is fragile or a sequence must be followed. Toolsmith restates the three degrees and adds the Agency test. Superpowers separates a skill that teaches a technique from one that enforces a discipline the agent knows and skips under pressure.

**Hive's evidence.**

- Outcome-only failed for persona collaboration. "Contributions whenever they add value" produced a named remark attached to a question formed without it. Stating how the request and each question are worked on before they are put produced contributions that changed them (D71, tested wordings and blind grades in research 7, one model, three situations).
- `specify` and `design` named what the result contains and left the method out; the walk that would produce a complete artifact stood in a final review ([instruction-architecture](../../ideas/instruction-architecture/idea.md), finding 3). The rebuilt method was judged an improvement in practical use (D72). That is practical use, not a controlled comparison.
- Prescriptive forms are followed literally. Agents reproduce the shape of a skill's example closely (D71). A table row earlier runs had applied with judgment was applied literally once the surrounding documents were gone, and one sentence added against a rare failure made `migrate` stop on a case it had passed (D72). So guidance that fixes more than it needs to has a cost in behavior, not only in size.
- Inspection has already been used to leave rules out: the comparison for D73 rated a list of rules as detail an agent gets right without being told, and the cases were run afterwards.

**Four applications of the principle.** Not exhaustive and not a checklist (owner, 2026-12-27).

| Reason | What it can justify | Example in Hive |
| --- | --- | --- |
| The agent would fall short and not notice: the result looks finished | Teaching where to look, with a criterion and an example. The route stays open | The six questions asked of each requirement in `specify` |
| A later step depends on an earlier one | An order | Noting the present content before modifying, in `close` |
| A mistake cannot be undone, or is costly | A safeguard, a confirmation, a stop | No Git operation that discards work, in `close` |
| A program, another skill or a person relies on the exact form | An exact command, format or wording | `consolidate <name> --keep` |

**Passages read against this, by reading only.**

- `close`, "Closing is one operation": an ordered procedure with exact operations. The order is a dependency, the mistake destroys the user's work, and the script alone may write `specs/`. Reading settles this.
- `specify`, step 4: a taught method. A missed state or neighbor does not show when the specification is written and costs most later. Whether six written answers for every requirement are needed is a question for behavior.
- `fix`, step 3: beyond what the specification requires it holds discipline (several hypotheses, stopping after several failed corrections) and general craft (what changed recently, following a wrong value back, marking temporary instrumentation).
- `fix`, step 2: it was proposed here that the outcome may suffice, because a shortfall would show as a missing failing check. **The owner did not accept this, and the reasoning does not hold.** An agent can reproduce a defect and keep a needlessly complex reproduction that makes the diagnosis harder. It can correctly report that an intermittent failure could not be reproduced where a better technique would have reproduced it. Both meet the remaining completion criteria and are a worse investigation. This does not establish that the instructions must stay. It shows that meeting the completion criteria cannot establish that a method adds nothing.

**What the specification states is binding; what a skill adds to get there is method.** An author can tell the two apart by reading. The limit: checks have stood in a skill and in no specification, and were lost in the rebuilds. A safeguard found only in a skill raises the question whether the specification lacks it.

## Determining what is necessary (2026-12-27)

What was decided stands under "Decided about the methodology". This section keeps the material behind it.

- **Withdrawn:** a rule that an existing method may be loosened on inspection where the agent would notice the shortfall. The owner pointed out that this is itself a hypothesis about behavior.
- **Withdrawn:** a table that treated a demonstrated benefit as making an instruction necessary, and a small cost as a reason to keep one. The owner corrected both.
- **Where an instruction came from can be looked up with one Git command.** "Make it small" in `fix` first appears on 2026-12-09, in the debugging document, and was carried into `fix` in the rebuild of 2026-12-14. The six answers per requirement in `specify` entered with its rebuild on 2026-12-12. Neither commit names an observed failure behind the instruction; the commit messages and D69 were read, not every record. Their benefit is an expectation, and so is the claim that they add nothing.
- **The two expectations are not equal.** The skill as it stands has run on its cases and in practical use. A version without the instruction has not.
- **Persona definitions read at the start are the contrast:** the benefit is demonstrated and the cost was measured (D71).
- **The runner reports effort for each turn,** so a before-and-after run can show a difference in tool calls, context and time and not only in passing. What the cases assert is mostly the result.

## Expressing instructions (2026-12-27)

The area the owner opened after the question of necessity: how necessary guidance is written and represented. What is decided stands under "Decided about the methodology". This section holds findings and what is proposed. The rewritten passages stay in the conversation, as the owner asked.

**What the dense prose consists of,** from the passages read: several obligations chained in one sentence with semicolons; branches written as an ellipsis after a colon ("They agree: go on."); passives without an actor ("is explained", "is not asked about again"); words that point back over a distance ("it", "that form", "one"); and sayings that stand for a rule ("A name is not the person"). Counted with a script on 2026-12-27, outside tables, quotes, code and headings: each skill has 8 to 23 sentences longer than 200 characters among 93 to 170, and 11 to 33 semicolons.

**Hive already writes fragments.** Its branches are elliptical. The overlap between two branches recorded under "Where the skills stand" stands in such a passage.

**Considerations when rewording,** not exhaustive (owner): who acts, when, what is done, how far it reaches, what is excepted, how binding it is; and order, prerequisites, expected outcomes, required evidence, failure handling and recovery. Structure may carry such a part for the items under it. Nothing else may drop one.

**Two claims of the first version of this section were wrong.**

- It said that clear sentences cost 7 and 25 percent more than the present text. The owner wrote the branch about the user's description of today's behavior in complete sentences with explicit conditions in 471 bytes, against 473 as it stands. The cost was in the assistant's wording, not in sentences. The remark that the register decides whether clearer instructions fit the budgets is withdrawn with it.
- It presented a fragment version of the rule on references (459 bytes, 12 percent smaller) as keeping the obligations. The owner found three changes of meaning in it: "name and reference are enough" had become "name and reference only", a sufficiency turned into a restriction; "once in a passage is enough" had become "once per passage", which reads as a required or a maximum number; and "name too" no longer said the action. So neither fragment figure for that passage is a comparison of equivalent texts.

**The owner's wording of the branch, examined against the specification** (`specs/skills/activities.md`, the scenarios from "User describes what the project does" to "Specification leaves it open"). It is an illustration, not an approved rewrite.

- Its four conditions are keyed to what the specifications say compared with what the user said, as the scenarios are. They exclude each other and leave no case out. The overlap of the present text is gone.
- It uses three names for one thing (account, description, report) and "specs" for the specifications. The skills say "specification" 6 to 40 times each and never "specs" as a word. "Report" also names other things in the skills.
- "Flag the code defect" does not say to whom or where; the scenario says the difference is identified as a discrepancy of the implementation. "Do not reopen the rule" is wider than the scenario, which says the rule is not put to the user for a decision again.
- With one name per thing and the literal actions, the same structure measures 548 bytes. So part of the 471 comes from vocabulary that is itself a decision about terms.
- Written out, the branch shows a gap that every version shares, the present text included: the first two conditions need the code to have been looked at, and the code is looked at only where the decision depends on it. What holds when the specifications agree and the code was not looked at is not said. The scenarios do not say it either.

**What the research supports, and what it does not.**

- A direct rule led conditional prose and a prohibition on both Claude configurations of one study (one policy, 86 tasks).
- A qualification appended to an instruction that worked made it worse in Superpowers' wording tests (Opus, five repetitions per wording).
- Rewriting for length lost exceptions while ordinary cases held (Gemini 2.5 Flash).
- A production report on dropping filler kept rule markers, names, values and examples. Its setup is not described well enough to transfer.
- The evidence for pseudocode is from models of 2023.
- Nothing read compares fragments with sentences, or a table with a list, for a current Claude model on instructions like Hive's.

**Upstream practice.** Toolsmith's cutter writes plain declarative sentences. Anthropic advises concise text, one term for one thing, checklists for multi-step work and a conditional pattern for branches. Superpowers keys a condition to something observable in place of a rule with exemptions.

## Choosing a representation (2026-12-27)

The direction is decided, see "Decided about the methodology". What follows is the material behind it.

**How the skills are represented today,** counted with a script: 55 tables in the thirteen skills, 44 of them with two columns and 11 with three or four. Of 511 cells, 28 are longer than 200 characters and 4 longer than 400. No skill holds pseudocode; the code blocks are templates and examples. Numbered lists stand in nine skills.

**Measured on passages, with the wording held as equal as it could be.**

| Passage | Forms compared | Bytes |
| --- | --- | --- |
| The branch on the user's description of today's behavior | Conditions as a list; as a table with a column for the specifications and one for the code | 548; 553 |
| The table in `next` of what is found, what it shows and the activity it calls for (12 rows, 3 columns) | As it stands; as a list with the same three parts in a fixed order under one introductory line | 1,994; 1,998 |
| When a change counts as built and verified, in `next`: one sentence with four conditions, one of them an alternative | As it stands; as a list of conditions that all hold; as a block with AND and an indented alternative | 461; 493; 499 |

- **A table and the matching list were the same size** in both comparisons. What separates them is how they read, not what they cost.
- **The sentence was the smallest form of the compound condition** and the hardest to read: "A, B, C or, without X, D, and E" leaves open what "or" and "and" join. The list and the block both settle it. For the whole bullet they measured 7 and 8 percent more; for the condition alone, in a second wording, 314 bytes as a sentence, 348 as a list and 317 as a block.
- No saving or cost for other passages follows from these three.
- The two passages of `next` were measured as they stood in the working tree in the evening of 2026-12-27. Other work edited both shortly afterwards, so the figures no longer match the file exactly.

**Read in the skills.**

- The branch above has two facts, and the second matters in one case only. A list of conditions says that directly. The table needs a column with "either" in two of four rows.
- The table in `next` holds twelve like cases with three parts each, found by something observable. Its rows do not exclude each other, and the skill has to say so in a sentence above it.
- The table of what comes up while building, in `implement`, has one deciding column and cells up to four sentences long, one with an exception and a required read inside it. A cell cannot hold a list or set an exception apart.
- "Handing over" in `fix` numbers eight items. The first two are a branch (a change already covers the defect, otherwise create one). The third to fifth say what three sections hold, in no order. Only the last three are a sequence. The step "If any of it fails" in `close` is numbered fifth and is not a fifth step: it applies when the fourth fails.
- A table row was applied literally once the surrounding documents were gone (D72). A cell is read without the sentences around it.

**Corrected by the owner.** The first version of this section proposed to keep pseudocode for analysis only, grouped "all of", "any of" and "the first that fits wins" under one form, and listed signs of a wrong form as if they were rules. All three were changed; the decided wording stands above.

**The owner's illustration of a checklist with a simple conditional,** for when a change counts as built and verified in `next`, is an illustration of the form and not a text. Its obligations were not compared with the skill in full. Two places would need it: "Evidence is current" stands for "that evidence still holds: nothing relevant changed since it was recorded", and the condition about a `Reopened:` line moved.

**Not resolved by reading:** whether an agent follows these forms as reliably as the present text. A deliberate revision shows it on the skill's cases, where a case could fail for it.

## Organizing and placing (2026-12-27)

The area the owner opened next: where instructions, examples, checklists, routines and references stand, and what is loaded only when needed. Findings and a proposal. Nothing here is decided.

**Already settled.** The usual path of a skill is self-contained (D69). Substantial exceptional procedures and supporting material may be loaded when needed. `Who is working` and `What holds throughout` come first (D72). A persona or a format is defined once. A correction stands in the step in which the agent acts, with its example. Shared rules are not centralized again (D73). Exact, repeatable operations belong to the script.

**What exists today.** Three of thirteen skills have references of their own: `specify` four (2,348 to 4,472 bytes), `implement` one (3,697), `migrate` one (7,294). Four shared documents are read on demand: `debugging.md` (4,144), `delegated-investigation.md` (3,249), `session-log.md` (6,469) and `specification-format.md` (25,928). Everything else stands in `SKILL.md`.

**What a compaction keeps.**

- Read again on 2026-12-27 in Claude Code's documentation on skills: after the conversation is summarized, the most recent invocation of each skill is attached again with its first 5,000 tokens, all such skills share 25,000 tokens, and the advice is to put the most important instructions near the top and to invoke the skill again to restore it in full.
- Observed once, in the session that wrote this section: after its conversation was summarized, `explore` (16,695 bytes) was attached again whole, to its last section. So for that text the kept part is at least 16,695 characters. The estimate of about 3 characters per token recorded in [instruction-architecture](../../ideas/instruction-architecture/idea.md) is too low for it; it puts the mark at 15,000.
- Where the mark lies is not known. Character counts are estimates and do not establish the token boundary. At a hypothetical mark of 17,500 characters `Complete` stands wholly beyond it in six skills (`bootstrap`, `close`, `design`, `migrate`, `review`, `specify`), at 20,000 in three (`close`, `design`, `specify`). In `specify` step 4 begins after about 17,833 characters, step 5 after about 19,660 and `Complete` after about 24,344. An earlier version of this bullet said that steps 4 and 5 stand beyond either mark. That was wrong: at 20,000 neither is wholly beyond it.
- A file read on a skill's instruction is an ordinary read: a persona definition, a reference, a shared document. Nothing documented attaches it again.
- Not established: what an agent does when it has only the first part of a skill, whether it notices, and what Codex does, whose documentation names no limit.

**So a skill's content stands in one of three places, with different guarantees.**

| Place | Present | Costs |
| --- | --- | --- |
| The first part of `SKILL.md` | From the start, and again after a compaction | Bytes in every run |
| The rest of `SKILL.md` | From the start until a compaction | Bytes in every run |
| A file read on demand | From the read until a compaction | A round trip; it can be skipped when needed and read when not |

**Evidence on reading on demand.**

- Moving material to supporting files changed what an agent opened; the gain in passes was within the noise, and exact thresholds and output constraints placed in supporting files were easier to miss (SkillJuror, Codex with GPT-5.4).
- Detail on demand saved input where it was rarely needed and saved little where a short procedure was needed repeatedly (Skill Blocks).
- In Hive, reading a persona definition at the first contribution was unreliable (D71), and `specify` sometimes reads `specification-format.md` in its first step with nothing calling for it (batch 17). A read on demand fails in both directions.
- Nothing read isolates where a checklist stands.

**The draft standard on placement (§4), assessed.** Its ordered placement rules, the call and return of a reference, checklists at the earliest point of failure and the example beside the decision fit what is settled. It says that the first two sections must survive a compaction and nothing about the completion criteria or the method. It does not say what "the usual path" is when a skill has two main paths that exclude each other, as `close` has. It does not say when a rule stands under `What holds throughout` and when at its step.

## What belongs in SKILL.md (2026-12-27)

The owner's question: should the frequency of a procedure decide whether it stands in `SKILL.md`, or also whether it is relevant to the particular execution and whether that can be determined reliably before it is loaded? An assessment. Nothing here is decided, and no change to the architecture is decided.

**What the specifications and decisions say today.**

- `specs/skills/activities.md`, "Carried out from the skill": a skill is complete for its usual path, so that its activity can be started and finished without another document being read first, apart from the persona definitions. On the usual path the skill, those definitions and the project's own files are the only things read. A path the skill only names has its reference read at that point and not before.
- The same specification, "Footprint": the budget is the bytes read before the first action, the skill and the persona definitions it names for the start. A file read on demand is not counted.
- D69: the skill is complete for its usual path, and a size limit "must not drive the skills back to indirection". D73: shared rules are not centralized again.
- So loading the procedure that most runs carry out from a separate file contradicts the present requirement and needs a delta. Loading a procedure that is not the usual path does not.

**Upstream.**

- Toolsmith's entry is a router of about 800 words. It names ten routes and loads one route file when its branch is reached, the most common ones included. Its criterion: keep routing in the entry, load a branch only when needed, require a full read of its file, make each reference usable after the entry has left context, and budget the path actually read.
- Anthropic's guidance has a pattern for several domains that exclude each other, each in a file of its own "to avoid loading irrelevant context", and one for conditional details. It keeps references one level deep.
- OpenSpec moved two conditional branches out of its Explore skill, creating a change and recovering a project. A correction afterwards restored safeguards the move had dropped: stopping when creation fails, and inspecting the effects of a failed action before retrying.
- Superpowers words such a read by its trigger ("When you add or change a flowchart, read … first"). It also records that an agent who reads a summary of a workflow follows the summary and does not read the skill.
- So every upstream loads by relevance. Where several parallel paths exist and none dominates, two of them load primary paths on demand as well.

**In Hive, by reading the headings of the skills, not by an audit.** Substantial procedures that only some runs carry out and that still stand in `SKILL.md`: `close`, "Consolidating" (5,976 bytes) and "Discarding" (2,774), two outcomes of which a closing takes one; `migrate`, "Migrating pending changes" (5,295), needed only when the source has pending changes; `fix`, "Handing over" (1,696), which replaces the correction when a defect becomes a change. `specify`, `implement` and `migrate` already load exceptional routines from references. `review` holds its five subjects as rows of one table, not as procedures.

**`close` worked through, and corrected.** Its 22,435 bytes were first divided by headings into what every closing needs (about 13,700), "Consolidating" (5,976) and "Discarding" (2,774), and three arrangements were compared in a table. **That division was wrong, and the table is withdrawn.** The owner found that the two procedures are not independent: step 2 of "Discarding" refers back to "Consolidating" twice, for how an open question or a reopened task is recorded in a dependent change, and for how other pending changes are treated that the removal of code affects. The second of these alone is 1,394 bytes in "Consolidating". A discarding run therefore needs parts of the consolidation procedure, and the saving estimated for it was too high. What holds from the reading: the outcome is settled in "Where it starts", by the user's explicit word, before either procedure; and the safeguards that hold before and across them stand outside them. `close` is not redesigned in this exploration.

**What the example taught.** The headings of a skill do not show which instructions a path needs. An earlier version of this section also concluded that frequency places a procedure: that among procedures that exclude each other, the one most runs take stays in the skill. The owner did not accept that as a rule; what is decided stands under "Decided about the methodology". The observation behind it still holds as one consideration: moving a procedure into a file saves nothing for the runs that need it and costs them a read.

**The list of candidates above was made from headings** and is subject to the same doubt: what `migrate` and `fix` share between their paths was not read.

**Risks of a separate read, and what bears on them.**

- A needed read is skipped. In Hive this happened where the agent could go on plausibly without the file, and the trigger was a judgment: the persona definition at the first contribution (D71).
- An unneeded read is made (`specify` and the specification format, batch 17).
- Safeguards are lost in the move (OpenSpec's correction; Hive lost checks that stood only in a document a skill named, D72).
- A reference is missing, incomplete or lost after a compaction. The skills already say for a persona definition to name the file, say why, and not write it from memory; the draft standard says the same for any required reference (§4.2). A file is not attached again after a compaction, and neither is the end of a long skill. A named file is the smaller thing to read again. Whether that makes recovery more reliable is not known.
- The budget test would no longer measure what a usual run reads once a procedure most runs take stands in a file.

**Not known:** how often each branch is taken. That most closings consolidate is an expectation.

**Open on this account, and not for decision now.** The budget counts what is read before the first action. A procedure in a file is not counted, so the budget would fall when text moves out, whether or not a run reads less. The draft standard and Toolsmith both say to count the path a run actually reads.

## Placing other kinds of content (2026-12-27)

Findings and a proposal on five pairs the owner named. Nothing here is decided.

**Counted with a script.** `What holds throughout` is 1,295 to 4,268 bytes and holds 5 to 10 rules. Later sections call it or `Who is working` by name 0 to 3 times in a skill. Examples set as quotations take 0 to 17 percent of a skill (`review` 17, `design` 11, `specify` 9); six skills have none in that form. `Done when` closes the steps in the five skills with numbered steps.

**Rules that hold throughout, and instructions at a step.**

- In `specify`, read in full, every rule under `What holds throughout` can apply at any moment: who decides behavior, what is said as fact, the files as the state, references the user can open, behavior and construction, effort. None belongs to a single step.
- Hive already states such a rule once and has a step call it: in `implement` a task that states unspecified behavior "is the second row of the table in 'What holds throughout'"; in `plan` what the walk finds "goes back as 'What holds throughout' says"; in `specify` a question "is worked on from the three sides, as 'Who is working' describes".
- A call by position, "the second row", breaks when a row is added. A call by name does not.
- Step 5 of `specify` states again, with additions for the step, what the top already says: "Each answer is written down before the next question" beside "The files hold the state".
- Evidence: collaboration defined at the top and applied in two steps produced contributions, where a section that named the participants produced labels (D71). An instruction that leaves nothing to check is easily missed ([instruction-architecture](../../ideas/instruction-architecture/idea.md)). Whether stating a rule again at the step helps is not known.

**Examples.** An example that teaches a decision is part of the method: agents reproduce its shape closely (D71), so it stands beside the decision and has to satisfy every rule itself. The draft standard says this (§4.4). An example that only illustrates is a candidate to remove, not to move. OpenSpec removed four sample dialogues and a worked example; what that did to behavior is not reported.

**Verification.** A short criterion closes the step it belongs to. A substantial check stands at the gate where failing it still costs little: "Check everything" in `close` stands before any modification. `Complete` is checked against the files and repeats some step criteria on purpose. The draft standard says to place a check at the earliest point of failure (§4.3). Nothing read isolates where a checklist works best.

**Shared knowledge and definitions.** Settled: a persona or a format is defined once, and each skill states the working rule in its own words (D69, D73). The cost shows in this exploration: the same overlapping branch stands in `explore`, `specify` and `design`. No test compares passages that are not marked as identical. `AGENTS.md` says a correction goes to another skill only when the same cause is established there.

**Recovery and exceptional procedures.** The stop and the immediate safe action stand at the action; the routine that follows can be loaded when needed. OpenSpec's correction restored exactly this, stopping when creation fails and inspecting before a retry. In `close` the fifth numbered item says what happens when the fourth fails. The draft standard says the call of a recovery routine must still forbid the blind retry (§4.3).

**Corrected by the owner, and decided under "Decided about the methodology".** This section first proposed that a rule which holds throughout is stated once and that the step calls it by name. The owner separated defining a rule from applying it: the application stands at the point of action as a concrete instruction, and a named reference is one option among three, not the default. The proposal had been made without D156, D157, D163 and D203, which already hold much of this:

- D157: principles at the top, situational guidance in the steps, examples; wording "concise, direct and actionable, and not compressed or abstract to save bytes at the cost of being harder to interpret".
- D156: a reference read on demand was left out for situational guidance, because reading a document only when a situation arises had been unreliable when measured.
- D163: the order of priorities when a change adds text: preserve every safeguard and required verification; keep instructions clear, explicit and actionable; remove unnecessary wording and duplication within the affected passages; raise the budget where the remaining growth is justified. "Instructions are not compressed merely to meet a byte count."
- D203: the safeguards of an exception stand in `SKILL.md`, the procedure and its example in a reference, and reading the reference is an explicit prerequisite for using the exception.

**What stays from this section as preference:** an example that teaches a decision stands beside the decision; a criterion closes its step and a substantial check stands at the gate before the costly action; a shared definition is read where needed while each skill states the working rule in its own words; the stop and the safe action stand at the action, and the routine that follows can be loaded on demand.

## Where the methodology stands (2026-12-27)

**Status.** An assessment of 2026-12-27. Every point it lists as not resolved was decided afterwards or stands under "Left for technical design", "Later investigations and work" or "Open Questions". The table on the draft standard, part by part, stays the list of what to change when the standard is rewritten.

**Established,** under "Decided about the methodology": the behavior as the unit and one methodology at a depth proportional to the change; a concrete expected benefit and the least guidance for every instruction; the four questions and the three kinds of knowledge; ordinary maintenance apart from a conscious revision; wording; representation by the logical relationships; compaction as a consideration; loading on demand by relevance and reliable selection; defining a rule apart from applying it; rules that several skills state.

**Not resolved.**

- **The form in which the methodology reaches an author.** No instruction points to the draft standard, which has 6,622 words. What was decided in this exploration stands as about sixty bullets in an idea of 11,000 words. A session that changes one rule inside another change reads neither.
- **Review.** What the review of a conscious revision consists of is not defined. The draft standard gives it one paragraph (§6.3). Toolsmith has a first read without criteria, and a loss counted only when the different action can be named. D206 excludes a mandatory comparison of meaning for every edit.
- **What only behavior can show:** whether the decided forms are followed as reliably as the present text, what a compaction leaves, how instructions are recovered, and what the cases of a skill can detect at all.
- **The trial:** which skill, which part, and what it is to show.
- **Smaller points:** terms; the budget once procedures stand in files; the audience; how much of Toolsmith is taken over; what a dedicated skill adds.

**The draft standard, part by part.**

| Part | Assessment |
| --- | --- |
| §1 Behavior before words | Keep. §1.2 gains the three kinds of knowledge and the distinction between what is required, how well the present method reaches it and whether another reaches it better |
| §2 The entry | Keep; add compaction as a consideration with orientation, recovery and continuation |
| §3.1 Deletion test, §3.3 How branches combine | Keep; §3.3 extends to the six ways conditions combine |
| §3.2 Representation | Revise: preferences by logical relationship, pseudocode available, forms combined, warning signs as prompts |
| §3, missing | Add: the register; what makes Hive's prose dense; one name for one thing |
| §4.1 Placement | Revise: benefit and least guidance in place of "omit what both hosts reliably provide"; the considerations for loading on demand; what a procedure shares with other paths |
| §4.2 to §4.4 | Keep; add defining and applying a rule, and rules that several skills state |
| §5 Worked example | Replace or drop: it is fictional and long. Examples from Hive's own skills exist now |
| §6 Editing | Keep §6.1 and §6.2; add ordinary maintenance apart from a conscious revision; rewrite §6.3 on review |
| §7 Verify and report | Keep §7.1 and §7.2; §7.3 follows what the runner records; add that a passing case shows nothing it could not have detected |

**Is it light enough for ordinary maintenance?** Not in its present form. What an edit inside another change needs is short: know the behavior the passage is to produce, from its specification; give what is added a concrete benefit and the least guidance, at the point of action; keep every distinction, normative strength included, and loosen nothing on an expectation; choose the form by how the things said relate; look at the other skills that state the same rule; account for moved rules and run the tests. That fits a page. The rest explains and illustrates, and matters for a conscious revision.

**Proposed as the next decision: the form.** One page of criteria that every edit to a skill reads and `AGENTS.md` points to, and the standard as the explanation of the same criteria with examples from Hive, read for a conscious revision. One methodology: the page states the criteria, and the standard adds no rule the page lacks. Whether a dedicated skill is worth having is judged after the trial, as the owner's direction has it.

## Reviewing a conscious revision (2026-12-27)

An assessment, made before the decision.

**What a useful review detects.**

| Finding | Example | Established by |
| --- | --- | --- |
| Lost: an obligation, condition, exception or safeguard that the revision was not agreed to remove | "Completed" gone from "the last completed attempt" | Reading both texts |
| Weakened or strengthened: the normative strength or the scope changed | "Is enough" became "only" | Reading both texts |
| Added: an obligation, a stop or a question nobody agreed | An approval step before an authorized write | Reading both texts |
| Changed logic: branches that overlap or leave a case out, a changed order, a prerequisite after its action | The overlapping branch on the user's description of today's behavior | Reading the new text, with the specification |
| A departure from the specification, in either direction | The step asks for less, or more, than its requirement | Reading the new text against `specs/skills/` |
| A difference that is not among the agreed changes | A loosening the owner did not see | Reading against the list agreed for the revision |
| Trouble in carrying it out: a dead end, an unclear read, a term never introduced, a ritual forced on a case that needs none | A step that waits for an answer nobody was asked for | A first read, as an expectation |
| What the agent then actually does, and at what effort | A stop on a case that passed before | Runs only |

**Reading and behavior.**

- Reading establishes what the text says: that a rule is gone, stricter, new, contradictory or out of reach.
- What an agent does with the changed text is an expectation until a run shows it. This holds for a first read by a fresh agent too: it is a reader in the executing agent's position, not an execution.
- A lost behavior shows in a run only where a case could fail for it. An unnecessary restriction shows as a stop, a question or extra work on a case that needs none, so the neighbouring cases and the effort a run takes are where to look first. Hive met this when one added sentence made `migrate` stop on a case it had passed (D72).

**Toolsmith, read at the source.**

- **The checker's criteria fit, with two additions.** A loss is reported only when the new text drops the rule in every wording and the different action can be named. Obvious reasons, general definitions, restatements and illustrations are not losses; a dropped reason behind a non-obvious rule is. Changed meaning is reported apart: altered, contradicting what was agreed, narrowed in scope, or a concrete action compressed into a slogan. A long list of losses is tested again against the action criterion. Hive would add an obligation that is new, and the comparison with the specification.
- **The first read fits.** A fresh reader takes the skill as an agent starting cold, without the criteria, and carries it out in thought on a clear request, a messy one and an edge such as a missing file or a refusal. Among what it catches: dead ends, references it cannot tell whether to read, forced rituals, and "rules fighting a capable model". It quotes the line and names the failure in flight. This is the part that can find a restriction no comparison shows, because it may stand in both versions.
- **The three verdicts match the three kinds of knowledge.** Confirmed: the files prove it. Plausible: reading cannot settle it, and the check that would is named. Refuted: the files disprove it, or it is taste with no rule or harm behind it. Severity is given apart from the verdict.
- **From its cut routine:** before cutting, list decisions, exceptions, order, stop points, recovery, the consumer's format and negative cases; afterwards replay a representative and a boundary case against both versions; without separate agents, read the old version again before checking one's own rewrite and call the judgment a judgment.
- **Not portable:** the scripts that check references and templates, the levels and the remaining lenses, the rendering checks and the report folder.

**What Hive has already.**

- A conscious revision that affects what an agent is expected to do runs as a change, with a plan, tasks with their checks, and evidence.
- `review` gives reviewers a fresh context, the work, what it must agree with and nothing else. For an implementation that is the deltas, the living specifications and "the project's guides and conventions", which the reviewer is told to find from the project's agent instructions. So a reviewer of a revised skill would read the authoring criteria once `AGENTS.md` points to them. `review` is always optional.
- `AGENTS.md` requires the account of each rule and check when text is shortened or moved. D206 requires reusable tests for required behavior. The instruction tests check links, identical passages, shape and budgets. A change to what a skill makes an agent do needs a case run before and after.
- The draft standard (§6.3): start from the agreed behavior and its tests; for a suspected defect name an input, the expected action and what could go wrong; where a plausible wrong action would pass the tests, strengthen the case.
- Not covered: nobody is told to read the old text beside the new one with a criterion for what counts; nobody reads the revised skill as the executing agent; a restriction that a revision adds has no check unless a case happens to meet it.

**Decided on the same day,** with refinements, and recorded under "Decided about the methodology". Two points of this assessment did not hold: a reviewer of Hive's `review` has a fresh context and is still informed, so it is no first read in Toolsmith's sense; and the verdicts are not the three kinds of knowledge under other names. The assessment also looked at defects and regressions only, and not at whether the revision achieves what it is for.

## An earlier proposal for an authoring skill (2026-12-26)

**Status.** Superseded. Written on 2026-12-26 before the methodology was worked out. Its direction, a maintainer skill for this repository with selective adaptation of Toolsmith, was confirmed on 2026-12-28 in other words; its four routes are not the decided responsibilities. Current: "Decided about the direction and the capability" and "The first version of the capability".

Start with a maintainer skill for this repository. This would let authors use the standard, specifications and existing checks directly. The [distribution boundary](../../docs/design/distribution.md) keeps internal maintenance tools outside the installed plugin. [Hive's own files](../../specs/skills/activities.md#scenario-hives-own-files-scn-46tha40r5dfd) are protected in consuming projects. A skill shipped to users to author their own project skills would need a separate case for who needs it and what it may touch.

| Candidate | What to reuse | What Hive would supply |
| --- | --- | --- |
| Create | Adapt the questions in discovery and the [authoring criteria](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/canon.md). | Start from agreed behavior, identify the decision the agent owns and draft the smallest complete usual path. |
| Review | Adapt the demand for a concrete counterexample. | Show the exact passage, the possible wrong action, the consequence and a case that would expose it. A preference about style alone is insufficient. |
| Improve | Reuse the distinction between a local correction and a change to the method. | Trace the failure to selection, instructions, missing knowledge, tooling or grading. Separate new behavior for agreement before editing. |
| Shorten | Reuse the cutter's inventory and the checker's search for a concrete wrong action. | Account for affected rules and checks. Turn uncovered risks into reusable tests. Measure startup bytes and actual reads. |

A full import would buy BMAD's other capabilities, including module packaging and migration, but would also make us maintain its setup and conventions or replace them. Starting from scratch would discard useful work on detecting lost meaning. The recommendation is selective adaptation. Keep the smallest useful upstream passages, use Hive's own checks where they already cover the risk and add a helper only for a demonstrated gap. Reassess upstream changes against the pinned source.

[Hive's reuse policy](../../docs/design/decisions.md#d1-specification-engine-hives-own-skills-no-external-engine-2026-12-08) allows copying and adapting useful MIT material. BMAD's [MIT license](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/LICENSE) permits modification and redistribution and requires the copyright and permission notices in copies or substantial portions. Preserve the full upstream notice with copied material and check any separate terms on the selected files. Use Hive's own name and branding under [BMAD's trademark guidance](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/TRADEMARK.md). When adopting material, record the source, revision, license and what was adapted in [the reuse record](../../docs/design/research-findings.md), including methods expressed in Hive's own words, as [D47](../../docs/design/decisions.md#d47-origin-of-adapted-material-2026-12-09) requires. No upstream files have been imported for this idea.

## Left for technical design

Recorded so that product definition does not decide them and technical design does not have to find them again.

- **One skill with parts read on demand, or several,** and how its files are organized. `release` lives in `.claude/skills/`, which Claude Code loads; what an agent does that does not load it has to be said, as `AGENTS.md` says it for Hive's skills.
- **How the uninformed first read is realized.** Its purpose is decided: the skill is read as by the agent that carries it out, before the reader knows the criteria or the earlier text. Hive's `review` does not provide these conditions. No change to `review` is authorized and additional agents are not required. Toolsmith uses a separate agent and, without one, has the same session read first and say so.
- **Which Toolsmith passages are taken over, and where their notice and the record of their origin stand,** now that `docs/design/research-findings.md` is read-only. The table under "The reusable capability, reassessed" is the starting list. D1 requires the license notice with copied material; D47 requires the origin, the revision, the license and what was adopted in the internal documentation, also where Hive uses its own words.
- **Whether a comparison of before and after is built as tooling,** for headings, references, identical passages and sizes, after `scripts/cut_check.py`. Only for a demonstrated benefit, and on the standard library.
- **Whether the short criteria and the detail are two files or sections of one document.** Left open by the owner on 2026-12-27 as a design question. Either way each requirement has one authoritative definition.
- **How the capability itself is checked:** which tests and which cases show that it does what its specification says.

## Open Questions

None
