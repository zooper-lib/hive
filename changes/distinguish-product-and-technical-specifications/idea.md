# Distinguish product and technical specifications

## What and why

Hive's specifications state product intent only. Technical intent, such as a commitment to a framework or a rule on which part of the software owns a state, has no place in them: it lives in the project's own documents and agent instructions, in whatever form each project has, without identities, deltas or a consolidated state. The idea [technical specifications](../../ideas/technical-specifications/idea.md) says why that is not enough for developing and evolving software over years.

This change gives Hive the model for the second kind. It says what product intent and technical intent are and what makes a statement a requirement, gives each kind its own collection under `specs/`, keeps one format for both, and lets references lead from technical to product specifications only. Hive's script learns the two collections, and Hive's own repository is brought into the new structure.

First of six changes from that idea, in the order its section [Division into changes](../../ideas/technical-specifications/idea.md#division-into-changes) records. After this change the format and the script know both kinds. Which activity writes technical requirements, how the requirements that apply are found, and how existing projects bring their technical rules in come with the later changes.

## Scope

Decided by the owner on 2026-12-30 during exploration. The sections carried over below hold each decision with its reasons and what was not taken up.

- **Two kinds of intent.** Product intent describes what the product provides, does, guarantees and requires of its surroundings. Technical intent describes how the product is technically realized and which technical properties must be preserved. A requirement is classified by what it defines, not by who imposed it or who may change it.
- **What a requirement is, in both kinds.** The software can fail to meet it, and the project decided that it holds beyond the change that introduced it. A rule about conduct belongs in the project's agent instructions, and a description of how the system currently works in its documentation.
- **Two collections.** `specs/product/` and `specs/technical/` are reserved by the format, and the same two stand in the `specs/` of a change. A specification belongs to exactly one kind, and its path alone says which. Nothing else stands directly under `specs/`. Each directory is created only when it is needed, and a project's convention can neither rename nor drop them.
- **One format.** Title, `Purpose`, requirements with SHALL or MUST, references, rationale, IDs, the operations of a delta and what a change starts from are the same for both kinds. An ID does not say the kind.
- **Subjects.** The principles of organization hold within each collection. One rule differs: product specifications do not follow the structure of the implementation, and a technical specification may concern any cohesive technical subject, also a component of the system.
- **One authoritative definition** of each rule, in either kind.
- **References across the kinds lead from technical to product only,** binding and informative alike. References within a kind stay as they are.
- **Scope of a requirement.** Every requirement makes its scope sufficiently clear. No mandatory scope metadata is introduced, and the scope does not depend on where the file lies ([idea](../../ideas/technical-specifications/idea.md#what-a-requirement-applies-to)).
- **Intent, not a description of the software.** A living specification defines authoritative, established intent. The implementation is the actual state and may depart from it, and a discrepancy does not invalidate the specification ([idea](../../ideas/technical-specifications/idea.md#intent-and-implementation)).
- **Hive's own repository is converted once:** its specifications, evaluation fixtures, tests, documentation and the references that are affected. The move of existing specifications is the owner's explicit decision for this conversion. The rule that no activity moves, splits or merges existing specifications stays.
- **No upgrade support and no backward compatibility** for this transition, by the owner's explicit exemption from the rule in `AGENTS.md`.

Decided by the owner on 2026-12-30 at the start of product definition:

- **Which kind each of Hive's own specifications is, is decided in this change.** That a specification concerns tooling of the repository and not the distributed plugin does not by itself determine the kind of intent.
- **What the classification means for the transition is considered here.** If any of Hive's specifications hold technical intent, living technical specifications exist in Hive's repository from this change on, before `apply-requirements-throughout-the-work` and `technical-requirements-in-design` are built.

Confirmed by the owner on 2026-12-30, with the reading, the scope and the exclusions of this change:

- **Only the first part of a path below `specs/` says the kind.** A directory named `product` or `technical` further down is an ordinary directory.
- **A specification outside both collections** is reported by Hive's script as one without a kind, and a delta that would create one there does not fit. The script moves nothing, and holds up no change that does not concern that specification.
- **A reference from a product specification to a technical one** is reported by Hive's script, in the check of the whole collection and where a delta would introduce it. The reason of a removal is exempt from this restriction of direction, and from nothing else: an ID it names is checked for whether it exists and for the dependency it brings, as today.
- **Scope clarity applies to every requirement,** also to those that exist already. No retrospective audit is required. A material ambiguity in the scope of a requirement that work comes across is still addressed.
- **The framework description is checked as a whole** against the agreed concept, the development lifecycle included, and brought into line in this change. The proposed wording is put to the owner before it is applied.
- **Hive's own requirements are assessed singly.** A requirement or one of its scenarios can mix product intent, technical intent and rules of conduct, and the assessment looks for that. Existing references do not determine the classification: a reference that the classification makes impermissible is settled afterwards.

Decided by the owner on 2026-12-30, on the question of what the definitions mean by "the product":

- **A repository can hold several products or capabilities that are specified independently,** internal tooling included. Each can have product requirements and technical requirements, and a requirement is classified with regard to the one it specifies. What counts as a passed evaluation is product intent of the evaluation tooling. That the tooling uses only the Python standard library is technical intent.
- **What is being specified and which kind of intent a requirement expresses are two questions.** Neither the wording of a requirement nor whether the project's users receive the thing decides the kind.
- **Whether something is specified in its own right is the project's decision.** Guidance, not a criterion: does the project have an independent interest in defining and preserving what this capability provides, beyond its role as a means of realizing another product?
- **A capability can have its own product intent while also serving as part of another product's technical realization.**
- **Something not specified in its own right** is technical intent only where the project established it as a lasting technical requirement. Otherwise it may simply be an implementation detail. A deployment pipeline can be a technical means of delivering a product, and a deployment tool developed as a capability in its own right has product behavior of its own.
- **No metadata for the product and no new mechanism of organization.**
- **The classification of Hive's 24 specifications stays provisional** until the mixed requirements and the rules of conduct are resolved.
- Hive first recommended that the product is what the project's users are handed, and withdrew it: it let what is specified decide the kind, and would have made the meaning of an evaluation verdict a matter of technical design. The assessment is under "Several things that are specified" in the findings.

Decided by the owner on 2026-12-30, on requirements that address a person or an agent:

- **Instructions can be the implementation of a capability that the project specifies in its own right.** Requirements can define what that capability must achieve, whether a person or an agent carries it out. It is not established that all instructions are software.
- **Ordinary rules governing how people or agents work on a project remain rules of conduct.**
- **The distinction depends on what is being specified,** not on whether the executing party is human or an agent, and not on whether verification can be automated.
- **Not concluded: that `specs/skills/authoring.md`, `specs/tooling/evaluation-judgments.md` and `specs/tooling/evaluation-coverage.md` stay unchanged.** Their requirements and scenarios are assessed singly against this distinction together with the mixed requirements. Their intended obligations are preserved and not weakened through rewording.
- **Confirmed:** a requirement that another product is realized with a capability is technical intent of that other product.
- Not taken up: that only what a program or an artifact does is a requirement. It would leave skills as the only instructions with specifications.

Decided by the owner on 2026-12-30, after the single assessment of the three specifications:

- **Hive specifies skill authoring, grading and the assessment of coverage each in its own right.** `specs/skills/authoring.md`, `specs/tooling/evaluation-judgments.md` and `specs/tooling/evaluation-coverage.md` are product specifications and keep their existing wording, subject to any necessary adjustment of references.
- **For the whole initiative (owner):** the goal is to get technical specifications implemented and ready for use in a real project as efficiently as possible. Every consequential decision is discussed with the owner. The scope is not expanded and settled questions are not revisited without a concrete reason.

Decided by the owner on 2026-12-30, on the mixed requirements:

- **All 24 of Hive's specifications stand under `specs/product/` for now,** as whole files with their wording kept.
- **The mixed requirements and the classification questions that remain are recorded in the idea [technical specifications](../../ideas/technical-specifications/idea.md#what-step-7-has-to-resolve-in-hives-own-specifications),** for its step 7. Resolving them is an explicitly deferred part of the one-time conversion of Hive's repository, and the initiative is not complete until it is done.
- **Timing is not responsibility.** `migrate` does not modify or merge existing Hive specifications, and this decision neither extends its general responsibilities nor introduces specification curation. The procedure is settled when step 7 is reached, preserving the existing identities and obligations.
- Not taken up: splitting them in this change, into a first technical specification of Hive.

Decided by the owner on 2026-12-30, on a delta and the kind of its target:

- **The ID determines identity, the path determines the kind of intent, and both must be consistent.**
- **A specification moved within the same collection** is handled as today: the delta is validated against it, and the different path is mentioned.
- **A delta does not fit** when it stands in a different collection from its target, when it stands outside both collections, or when it targets a specification outside both collections.
- **A delta does not silently acquire a different kind because its target was moved.** A change of kind also affects the responsibilities of `specify` and `design`.
- **The existing IDs are preserved.** The inconsistency is reported, and its resolution is left to the user.
- **Hive's one-time conversion is a concern of the technical design,** this change's own deltas included, and does not weaken the permanent rules of the format.
- Not taken up: Hive's recommendation to keep today's rule across the collections, with the delta taking the kind of its target.

Confirmed by the owner on 2026-12-30, at the end of product definition:

- **A delta that would introduce a reference from a product specification to a technical one does not fit.**
- **A material ambiguity in the scope of a requirement** that work comes across is told to the user and settled as an open point about that requirement, and is not read one way silently.
- **Where it is not evident which kind a requirement is,** both stay justified and the choice makes a material difference, it is discussed with the user.
- **This change gives no activity a new responsibility for technical specifications.** `specify` goes on writing product deltas only, and who writes a technical delta comes with `technical-requirements-in-design`. Hive's repository holds no technical specification until then.
- **The three links in `docs/design/presentation.md` stay as they are** and will lead to the earlier paths.
- **Scope metadata:** none is mandatory. The delta does not say that no metadata states a scope, which would be stronger than the decision, and introduces no mechanism for such metadata (owner's correction).
- **The framework description** is changed as [framework-description.md](framework-description.md) says. The owner agreed to that wording, with its four choices: living technical specifications in the initial scope (section 18), the design records giving way to a later decision (section 20), continuous evolution as the first purpose and producing an implementation again as secondary (section 21), and no directory names in the description.
- **Three refinements by the owner, which that file holds.** Verification stays required before consolidation, acceptance alone does not take its place, and a change is not consolidated with known discrepancies within the agreed scope of a requirement it introduces (8.6, 8.7). The two conditions for a statement to be a requirement hold for both kinds (9.3). Technical specifications remain project-owned knowledge: Hive prescribes their authoritative location, format and lifecycle, and ownership and the authority to decide remain with the project (4.3, 11.1, 19, 20).

Established constraints:

- `docs/design/` is read only (`AGENTS.md`).
- The main session does not open the held-out calibration material under `evals/calibration/held-out/` (owner's standing instruction). Two of the fixture directories that hold specifications lie there.

## Exclusions

- **Which activity writes technical deltas,** what makes a technical decision a lasting requirement, the authorization to establish, modify or remove a requirement, and a new requirement the code departs from: `technical-requirements-in-design`.
- **Finding, applying and verifying the requirements that apply,** and a violated technical requirement as a defect: `apply-requirements-throughout-the-work`.
- **The rule for scenarios:** `scenarios-where-they-capture-something`. Until then every requirement of either kind needs a scenario, as today.
- **Transferring or establishing technical requirements of an existing project:** `migrate-technical-requirements` and `bootstrap-technical-intent`. The technical rules in Hive's `AGENTS.md` and other resources stay where they are until `migrate` is run on this repository.
- **Moving a single requirement from one kind to the other as an operation of a delta.** It stays with the idea [specification curation](../../ideas/specification-curation/idea.md).
- **Consolidation during implementation.** Both kinds are consolidated together at closing.

## Findings

**Assessment of Hive's own specifications, 2026-12-30.** Four subagents that only read went through all 24 specifications by the definitions carried over below: 193 requirements and 1,086 scenarios, each requirement and each scenario for itself. References, the place of a file, and whether something belongs to the distributed plugin were not used as criteria. The main session read `specs/specifications.md`, `specs/skills/activities.md`, `specs/skills/design.md` and `specs/skills/close.md` in full and the statement of every requirement. The single places named in other files are as the subagents reported them. The main session also read the statement of every requirement of the five specifications named under "What users do not install" below, and counted the references between the files with a script.

- **Most requirements are product intent on one reading:** a skill is software, and what an agent does when it carries the skill out is the skill's behavior. Their subjects are "the skill", "an activity", "the tooling", "the system", "the capability" and "the evaluation tooling". No requirement names a language, a library or the internal structure of the script.
- **How a skill's text is built.** Whole requirements: "Skills in the new shape" and "Carried out from the skill" in `specs/skills/activities.md`, "Formats in the skill" in `specs/skills/specify.md`. Single lines inside product scenarios: `specs/skills/activities.md:17` and `:69`, `specs/skills/review.md:13` and `:17`. Whether a property of the instructions a user is handed is product or technical intent is not settled.
- **"Footprint" in `specs/skills/activities.md` mixes kinds within itself:** a quality of the instructions (what they cost), a property of the tests (a test fails over the budget), conduct (the cost is measured and recorded, a budget is raised only on purpose), a preference (a smaller start is wanted), and one scenario about the finished rebuild of the skills.
- **Which part of Hive does a step,** stated inside a requirement about an outcome: only the script writes into `specs/` and assigns IDs. In `specs/skills/close.md:68`, the statement at `specs/skills/migrate.md:43`, `specs/skills/upgrade.md:9`, `:140` and `:148`, and `specs/specifications.md:156`, `:174` and `:236`. It is a guarantee to the user or a division of work inside Hive.
- **A guarantee stated through its mechanism,** in `specs/tooling/specification-tooling.md`: a secure random source (`:339`), verifying before writing (`:666`, `:695`), temporary files (`:154`), comparing byte for byte in the same run (`:561`).
- **Conduct of a person or an agent, not of software.** Eight of the nine requirements of `specs/skills/authoring.md` address "an author", defined there as "the person or agent who makes the edit". `specs/tooling/evaluation-judgments.md` addresses "a grader", "a person or a model". No requirement of `specs/tooling/evaluation-coverage.md` names software: it holds definitions of what a claim about coverage means, what an assessment has to state, and rules of process. Whether instructions for an author or a grader count as software, as a skill does, decides whether these are requirements at all.
- **Explanation inside scenarios,** which software cannot fail to meet: what a check does not establish, what is not claimed after a killed process, reasons after "because". Reported in `specs/tooling/specification-tooling.md`, `specs/tooling/evaluation-verdicts.md`, `specs/skills/migrate.md` and `specs/skills/upgrade.md`.
- **Requirements about a transition that is over:** "Skill that is not rebuilt yet" and "Smaller than before" in `specs/skills/activities.md`. The idea `specification-curation` found the same on 2026-12-16.

**What follows from it.** Kinds are mixed within single requirements, scenarios and sentences. Classifying Hive's collection cleanly therefore means rewording existing requirements, not only moving files or whole requirements.

**What users do not install.** Five specifications concern something that is not part of `plugin/`: `specs/tooling/evaluation-verdicts.md`, `specs/tooling/evaluation-coverage.md` and `specs/tooling/evaluation-judgments.md` (the evaluation tooling and the grading in `evals/`), `specs/tooling/skill-improvement.md` (the `skill-authoring` skill in `.agents/skills/`) and `specs/skills/authoring.md` (the authoring standard in `docs/`). Together 58 requirements and 400 scenarios. The other 19 specifications concern the skills, the specification format, the script and the display in Claude Code, which users install.

- References from these five into the other 19: eleven, into `specs/skills/activities.md`, `specs/skills/fix.md` and `specs/skills/specify.md`.
- References from the other 19 into these five: one. "Footprint" (`specs/skills/activities.md:335`) names "What counts as an improvement" in `specs/skills/authoring.md`.
- One scenario of the five says something about what users are handed: "Installed Hive" (`specs/tooling/skill-improvement.md:23`), by which the capability is not among what is installed.

**Several things that are specified (alternative C), assessed on 2026-12-30.** Read for it: the decisions carried over below, D91 and D94 in `docs/design/decisions.md`, and a search of `ideas/`, `docs/design/`, `docs/research/`, the framework description, `specs/` and `plugin/` for an earlier treatment of several products in one repository, which found none besides D94.

- **D94 (2026-12-17) is the precedent.** The owner decided that what a verdict on an evaluation run means is a living specification, because "specifications are the authoritative rules of every project, and that includes this one's own tooling", and accepted that `specs/` then describes something users do not install. It treats the tooling as something specified for its own sake, and the rules were defined through `specify`. It predates the two kinds and says nothing of them.
- **The definitions need no change, only a reading.** "The product" is whatever a specification specifies. The decided case of the script already has this pattern: it needs Python 3.8 (product intent), it uses only the standard library (technical intent). C applies the same to the evaluation tooling, which A would treat differently only because it is not installed.
- **The decided case of delivery stays.** How a team ships on its own infrastructure is technical intent of the product that is shipped. It becomes product intent only where the project specifies the tool in its own right.
- **Responsibilities.** Product deltas belong to `specify` and technical deltas to `design` (decided). Under C the meaning of a verdict is defined in product definition and the realization of the tooling in technical design, as for the plugin. Under A both would be technical design.
- **The path still says the kind, and nothing says the product.** Which thing a specification belongs to is read from its subject and its `Purpose`, as today. Directories inside a collection can group the specifications of one thing and have no meaning.
- **What it changes for a reader.** `specs/product/` holds what each specified thing provides, and no longer only what the project's customers get. A rebuild from the product specifications gives every specified thing, the internal ones included.
- **What needed a rule, and has one now (Scope): when something is specified in its own right.** Without one, the behavior of every module could be called the product intent of that module, and the technical collection would keep only pure constraints of realization. The decided subjects of technical specifications include "an individual component of the system", so a component can be either: a technical subject of the product it is part of, or a thing with product intent of its own.
- **One decided rule meets a case its reasons did not consider.** References across the kinds lead from technical to product only. A tool that works on technical properties of another product may have to name them: in Hive, "What counts as an improvement" (`specs/skills/authoring.md`) and "Approved evaluation" (`specs/tooling/skill-improvement.md`) refer to "Footprint", which holds technical intent of the skills. Whether that becomes a reference from product to technical depends on what becomes of "Footprint".
- **In Hive,** all 24 specifications would stand in `specs/product/` as whole files, and `specs/technical/` would hold only what is taken out of mixed requirements, until `migrate` is run on this repository.

**The three specifications that address a person or an agent, assessed singly on 2026-12-30.** The main session read `specs/skills/authoring.md`, `specs/tooling/evaluation-judgments.md` and `specs/tooling/evaluation-coverage.md` in full, every requirement and scenario, against the distinction under Scope: a requirement on what a capability specified in its own right has to achieve, or an ordinary rule on how people or agents work on the project.

- **What is specified in each.** Skill authoring: what an edit to Hive's instructions starts from, preserves and may claim, carried out by the authoring standard in `docs/` and the section on instructions in `AGENTS.md`. Grading: when a judgment about what Hive tells the user counts, carried out by the grading guide `evals/grading.md`. Assessment of coverage: which claim about coverage may be made, carried out by the method in `docs/testing.md` and recorded in `TESTING-ROADMAP.md`.
- **No requirement was found that is an ordinary rule of conduct,** on the reading that Hive specifies each of the three in its own right. That reading rests on their history: each was defined through a change, the verdicts and coverage by decisions of the owner (D94, D103, D114 in `docs/design/decisions.md`). It is the project's decision and is put to the owner.
- **Closest to rules of conduct** are three requirements of the authoring specification that say when a change is needed and whose agreement: "Behavior as the basis", "Revision of the working method" and "When an edit needs a change". `AGENTS.md` states the last one in short as well. The specifications of the activity skills hold statements of the same form, such as who decides and when work goes back, as what the skill achieves. `specs/tooling/skill-improvement.md` refers to eight of the nine authoring requirements, fourteen times.
- **Single statements that bind nothing by themselves,** inside scenarios that do: two about the specification itself (`specs/skills/authoring.md:249` and `:253`), one on the maintainer's authority (`specs/tooling/evaluation-judgments.md:18`), and what a result does not establish (`specs/tooling/evaluation-coverage.md:75`, `specs/tooling/evaluation-judgments.md:172`).
- **Statements of process inside the assessment of coverage:** the cause is investigated when a situation is repeatedly not reached (`specs/tooling/evaluation-coverage.md:98`), a changed skill still needs its regression testing (`:172`), and work can be completed with gaps that are documented (`:183`). Each limits what may be claimed or when the work may end.
- **Conclusion, confirmed by the owner (Scope):** nothing in the three has to be reworded for the classification. Rewording the single statements would risk the obligations they stand with.

**Paths named in the text of the specifications.** 19 places in 15 living specifications name another specification by its path in inline code, most of them in a `Purpose`, such as `specs/skills/activities.md`. Every one of these paths changes with the move.

**The framework description, read in full on 2026-12-30.** Passages that state the earlier concept, with the wording agreed for each in [framework-description.md](framework-description.md): 4.2 and 4.3; the entry for the specification engine in section 5; 8.2 to 8.7, the lifecycle, which knows behavioral specifications only; 9.1 to 9.4; 11.1 and 11.3; 12.1, 12.3 and 12.4; the example of the engineering lesson in 13; 15.2 and 15.3; the scope table in 18; the non-goal on the organization of architecture records in 19; the established decisions in 20; and section 21. Section 9.2 calls living and delta specifications "two kinds", which now names product and technical. Section 20 calls the records in `docs/design/` authoritative where they are more specific, and D64 there is revised by this concept.

**For the technical design of the conversion.** 19 places in 15 living specifications name another specification by its path, see above, and change with the move. This change's own deltas stand at today's paths and have to agree with the kind of their targets once the format holds. Three links in the read-only `docs/design/presentation.md` lead into `specs/presentation/`; they have no anchor, and no test checks them (`tests/instructions/test_plugin.py`, read on 2026-12-30).

## Carried over from the idea `technical-specifications`

Moved from the idea on 2026-12-30, unchanged except for links and for pointers to what stayed there.

### What a technical requirement is

**What a technical requirement is (owner agreed, 2026-12-30).** A technical specification is a cohesive unit of technical intent, organized around a meaningful technical subject and containing the requirements that define it. A statement is a technical requirement when both hold:

1. **The software can fail to meet it.** Closing could find it unmet, by a check or by reading. This covers every relevant technical aspect: the code, tests, infrastructure, deployment and build configuration.
2. **The project decided that it holds beyond the change that introduced it.** It is not inferred from code that happens to be so, and not every decision a design makes qualifies. This is the test closing applies today when it looks for lasting knowledge ([close](../../plugin/skills/close/SKILL.md#what-both-outcomes-do-first-lasting-knowledge)), stated in the delta instead of found at the end.

- **Rules about conduct stay outside,** such as when to run the checks, when to commit and when to ask. They belong in the project's agent instructions.
- **A description of how the system currently works is not a requirement.** It stays in the documentation, as the owner agreed on 2026-12-30 with the sorting of statements under [Beside the project's own documents and agent instructions](../../ideas/technical-specifications/idea.md#beside-the-projects-own-documents-and-agent-instructions).
- **Rationale follows the principles of product specifications** ([Rationale of a requirement](../../specs/product/specifications.md#requirement-rationale-of-a-requirement-req-e034wzatfpmq)): only where an established reason has lasting value for whoever changes the requirement later, as explanation and never as a requirement, and nobody is asked for one merely to fill it in. An earlier proposal to make the reason a fixed part of every technical requirement is dropped.
- **Both criteria hold for product requirements as well** (owner). They say what a requirement is, not what makes one technical. That distinction is discussed below.

The earlier discussion follows.

The discussion stopped at the question of whether lasting descriptive knowledge belongs alongside binding rules. The proposal was a binding core with optional explanation. A useful test would be **Would changing this property require a fresh technical decision?** If so, a later change should preserve it until someone with authority revises it.

- Possible candidates include a modular monolith, event sourcing or CQRS in a particular domain, allowed dependencies, public integration contracts, a persistence technology, containerized deployment, state ownership, error handling and binding engineering conventions such as restrictions on public setters in aggregates.
- A project may depend on a convention as much as on a broad architecture decision. Ignoring either could break a constraint, introduce inconsistencies or cause substantial rework.
- The current number of modules, private helper names, local variables, loop forms and trivial mappers usually describe implementation details. A particular algorithm might matter if the project deliberately requires it.
- “Orders communicates with Inventory through an event bus” is ambiguous. It could describe today's implementation or require every future implementation to keep that boundary. A reader needs to know which meaning applies.

### Product or technical requirement

**Decided by the owner on 2026-12-30.** Requirements are classified by what they define, not by who imposed them or who may change them.

- **Product intent** describes what the product provides, does, guarantees and requires of its surroundings.
- **Technical intent** describes how the product is technically realized and which technical properties must be preserved.
- **Guidance, not an absolute criterion:** a product requirement can be stated without saying how the software is made. A technology can itself be part of a product's external interface.
- **A requirement to build with a named framework is a technical requirement** whether the team or a customer imposed it.
- **The form of delivery** is product intent where it is what the recipient is handed, such as a plugin for a coding agent or a container image for a customer's operators, and technical intent where it is how the team ships on its own infrastructure.
- **No marker for imposed or chosen.** A rebuild that keeps some technical requirements and revises others does so through ordinary deltas. The owner currently sees no need for more.

**Dropped: classifying by who relies on it.** That test made a technology somebody outside requires a product requirement. It mixes what a requirement is with where it came from and who decides about it. The origin is often unknown and can change, for example when a contract ends, and the same sentence would then have to move from one kind of specification to the other.

**Against the two rebuilds.**

- Product specifications become independent of technology by rule, so the first rebuild is possible by construction. The freedom the product requirements do not leave is then limited to interfaces and to what the software requires of its surroundings.
- The result of the first rebuild can be one nobody may ship, because an imposed constraint such as a contract's Flutter is not in the product specifications. The first rebuild then says what the product is, not what an acceptable rebuild has to keep.
- A third rebuild lies between the two: keep the product and what was imposed, and decide the project's own technical choices again. The classification does not tell imposed from chosen. Only a rationale does, and a rationale is written only where a reason has lasting value. The owner accepts this.

**Cases at the edge,** as classified in the discussion:

- "Customer data are stored only in the EU" is a guarantee and a product requirement. "Production runs in one named region" is how it is met and a technical requirement, although both concern infrastructure.
- "Stored passwords cannot be recovered" is a product requirement. The hashing algorithm is technical, also where a regulation names it, as with Flutter.
- "Hive's script needs Python 3.8 or later" says what the product requires of its surroundings, and users are told so ([installation](../../docs/installation.md)): a product requirement. "It uses only the standard library" is technical.
- Where the code itself is handed over or published, as with a library, parts of the realization are the product's interface. This is the case the owner's remark on technologies as part of an external interface covers.

### One format, and where the kinds differ

The format is the one in [specification-format.md](../../plugin/docs/specification-format.md), read on 2026-12-30. **Decided by the owner that day:** both kinds share the format, with common IDs, rationale and references, and how a requirement is verified stays outside the specifications. The rule for scenarios was decided the same day and belongs to the change `scenarios-where-they-capture-something`. So were the two collections and the references across the kinds, see [Two collections](#two-collections), and the subjects of technical specifications, see [The subjects of technical specifications](#the-subjects-of-technical-specifications).

| Element | Same for both kinds? |
| --- | --- |
| Specification with a title, a `Purpose` and requirements | Same |
| Requirement with a normative statement using SHALL or MUST | Same. A preference that the software cannot fail to meet is no requirement in either kind |
| `References` and rationale | Same |
| IDs | Same, and the ID does not say the kind, so a requirement that is classified anew keeps its ID |
| Operations of a delta, and what a change starts from | Same |
| Scenarios in GIVEN, WHEN, THEN | Same form and same rule: where they capture something, which the change `scenarios-where-they-capture-something` brings |
| What the subjects are | Differs in one rule. Product specifications do not follow the structure of the implementation. A technical specification may concern any cohesive technical subject, also a component of the system |
| Where a specification lives | Differs: `specs/product/` or `specs/technical/`. A specification is of one kind, and its path alone says which |
| References across the kinds | One direction: a technical specification may refer to a product specification, and not the other way round |

### The subjects of technical specifications

**Decided by the owner on 2026-12-30.**

- A technical specification may concern any cohesive technical subject. A concern that holds across the software, an individual component of the system and the technical realization of an area of the product are examples, not an exhaustive classification.
- The existing principles of organization apply within both collections. The restriction against following the structure of the implementation ("Structure of the implementation" under "Organization that grows" in [specifications](../../specs/product/specifications.md)) stays specific to product specifications.
- Technical specifications may follow architectural boundaries where that is meaningful. They do not automatically mirror the codebase and do not become descriptive documentation of a module.
- The scope of a requirement stays independent of where its file lies.
- Each rule has exactly one authoritative definition.

Not taken up: concerns only, as with the cross-cutting concepts of arc42, and a prescribed set of subjects.

### Two collections

**Decided by the owner on 2026-12-30.**

```text
specs/
  product/
  technical/
```

- One root for specifications with two reserved subdirectories. The same structure holds for the deltas within a change.
- Each specification belongs to exactly one kind, and its path alone determines which.
- IDs stay independent of the kind.
- Each directory is created only when it is needed, and the existing principles of organization apply within each.

An earlier proposal kept product specifications in `specs/` and gave technical ones a root beside it, to spare existing projects the move. It is withdrawn. One root gives one tree to find specifications in, one mirrored tree in a change, and the kind as the first part of a path.

What comes with the structure:

- **The two directories belong to the format, not to a project's conventions.** A project cannot rename or drop them, and they are the exception to the rule that a directory has no meaning of its own. Nothing else stands directly under `specs/`: a specification outside both has no kind.
- **Classifying a single requirement anew with its ID needs moving it to another specification.** The delta format has no such operation, as far as it was read on 2026-12-30. Removing it and adding it elsewhere gives it a new ID. Moving belongs to [specification curation](../../ideas/specification-curation/idea.md).

**No upgrade support for this transition (owner, 2026-12-30).** Hive has not been released and no other project has adopted it (owner). The repository has no release tag, and the changelog holds only `[Unreleased]`, checked that day. The owner explicitly exempts this change of format from the rule in `AGENTS.md` that an incompatible change of a project file format includes upgrade support. No backward compatibility and no further function of the upgrade is needed.

What is needed is one conversion of Hive's own repository: its specifications, evaluation fixtures, tests, documentation and the references that are affected. What was counted on 2026-12-30:

- 24 living specifications, all written as product intent under today's rule. Hive's own technical rules, such as the script using only the standard library, stand in `AGENTS.md` and not in `specs/`.
- 74 directories of evaluation fixtures that hold specifications.
- Three links from the read-only records in `docs/design/` into `specs/presentation/`.

**References across the kinds (decided by the owner on 2026-12-30).** They lead in one direction, binding and informative alike.

- A technical specification may refer to a product specification. A technical requirement can incorporate a product requirement, or name it as what it serves.
- A product specification does not refer to a technical one, in either form.
- References within each kind stay as they are.
- Traceability stays possible in both directions, by finding the references that lead to an ID. The script already lists them (`related`).

The reasons given in the proposal the owner agreed to:

- Whoever defines behavior can understand every product requirement without opening a technical specification.
- A change that only alters technology does not have to touch a product specification to settle references.
- A product requirement that would have to incorporate a technical rule shows a wrong classification: what the product needs in order to say what it provides is product intent.
- A change that removes or alters a product requirement has to settle the technical references to it, by the existing rule that no reference leads to nothing. A technical requirement that has lost what it served comes up there.

## Open Questions

None
