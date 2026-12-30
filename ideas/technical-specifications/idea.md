# Technical specifications

## What and why

Hive manages living technical specifications beside the product specifications. Product intent describes what the product provides, does, guarantees and requires of its surroundings. Technical intent describes how the product is technically realized and which technical properties must be preserved.

A developer or coding agent starting a new change needs to know which technical choices still bind the work, where they apply and why. The code alone cannot settle that. Finding PostgreSQL in use tells a developer little about whether they may replace it, use another database for one module or rely on PostgreSQL-specific features. A change can also satisfy every product requirement and still erode the architecture: a new screen might work perfectly while taking ownership of state that other screens need to reuse. Once the original design and its reasons are gone, reviewers have no reliable basis for recognizing the mistake.

The owner has seen agents disregard technical documentation written for people, and cannot reconstruct for those cases whether the agent had the document in context, missed its relevance or ignored it (owner, 2026-12-29). Compliance is one motivation. Preserving technical intent as a first-class part of intent-driven development is another and stands by itself, and so is giving each activity the context it needs.

The concept as the owner decided it on 2026-12-29 and 2026-12-30, each point with its section below:

- **One model for both kinds.** The requirement is the unit, with the same format, identities, rationale, references and rule for scenarios. Both follow Hive's current lifecycle: deltas in a change, consolidated together at closing.
- **The kind is told by the path:** `specs/product/` and `specs/technical/`, mirrored in a change. References across the kinds lead from technical to product only.
- **Classification by what a requirement defines,** not by who imposed it or who may change it.
- **`specify` owns product deltas and `design` owns technical deltas.** A technical decision becomes a lasting requirement only with an authorization that covers its permanence and its scope.
- **Specifications define intent, and the implementation may depart from it.** A change is not consolidated with known discrepancies within the agreed scope of a requirement it brings. A violated living requirement is a defect.
- **`specs/technical/` is the authoritative home of all binding technical requirements.** Agent instructions govern conduct and give orientation. `migrate` transfers what is written and authoritative, `bootstrap` establishes intent from evidence, and `upgrade` converts Hive's formats.
- **Four intended outcomes** say what the initiative has to show, under [What would show an improvement](#what-would-show-an-improvement).

Nothing of this is built or evaluated. Taking it up changes D64 and sections 11.1 and 11.3 of the framework description.

**The owner decided on 2026-12-30 to pursue the idea.** Product definition divides it into several cohesive changes, and the open questions below are resolved in the change each belongs to. It is not taken up while the change `revise-specify-working-method` is in progress, because that change revises the skill that takes it up.

## What was decided

The owner decided to explore technical specifications separately from the [specification model](../specification-model/idea.md) and [specification curation](../specification-curation/idea.md). The [specification model handover, section 4](../specification-model/handover.md#explicitly-excluded-technical-specifications) leaves room for shared identities and references without designing for hypothetical needs.

That decision covers the separation of the work. The preferences, examples and proposals below come from the owner's discussion and handover of 2026-12-15, unless a date says otherwise.

On 2026-12-29 the owner stated that agent compliance is only one motivation. Preserving technical intent as a first-class part of intent-driven development is a motivation of its own, and would stand if agents followed every existing instruction. The owner asked to compare the approaches by how each keeps a coherent, authoritative account of the currently intended technical state over several years, with hundreds of technical decisions introduced, modified and superseded across changes, before any mechanism is chosen.

**Shared lifecycle (owner, 2026-12-29, corrected 2026-12-30).** Product and technical specifications follow the same lifecycle, and it is Hive's current one ([specifications](../../specs/specifications.md), [close](../../specs/skills/close.md)). A change defines its technical deltas, the work is implemented and verified, and closing consolidates all deltas of the change together, product and technical. Nothing is consolidated during `implement`. A change that is discarded has put nothing into the living specifications. A migration from one technology to another is typically a change of its own.

Incremental consolidation (`consolidate-while-implementing` in the [specification model](../specification-model/idea.md)) is deliberately deferred and stays a separate initiative. Nothing in this idea relies on it, and what it would mean for technical specifications is settled there.

What follows from the decision: Hive manages living technical specifications in a form its tooling can consolidate. Direct editing without deltas, and the project's own resources as the authoritative home (approach C), are no longer pursued. Both kinds use one format (decided on 2026-12-30, see [One format, and where the kinds differ](#one-format-and-where-the-kinds-differ)), and the path says the kind (see [Two collections](#two-collections)). Taking the idea up changes D64 and section 11.1 of the framework description.

How a migration in stages is cut into changes is not fixed (owner, 2026-12-30): a single change may also be implemented incrementally. Its deltas are still consolidated together at closing.

**What the distinction is for (owner, 2026-12-30).** Hive's main purpose is developing and continuously evolving software. A partial or complete reimplementation, possibly with another technology, stays possible and is a secondary capability. A further motivation for telling product and technical specifications apart is the context each activity needs: defining product behavior generally does not need the state management framework, and building needs the applicable product requirements and technical constraints, rarely the whole product collection. Different activities and responsibilities have different needs. This guides how specifications are found, without rigid restrictions on what an activity may read and without overlooking requirements that hold across subjects.

## What Hive does today

Checked at `4081b3e`.

- [Living specifications](../../specs/specifications.md) define product intent. They cover business rules, processes, constraints and qualities such as accessibility or data retention. A product requirement can apply even when a user cannot observe it directly.
- [Design](../../specs/skills/design.md) records significant technical decisions and their reasons for one change in `design.md`. If a design choice would settle product behavior, that part remains a product decision. Authority to make technical decisions does not extend to it.
- [Closing](../../specs/skills/close.md) accounts for lasting knowledge before deleting temporary artifacts. A binding constraint has to be preserved or explicitly withdrawn. The [current instructions](../../plugin/skills/close/SKILL.md#what-both-outcomes-do-first-lasting-knowledge) use the project's own guides, conventions and architecture records. Hive prescribes no common technical format. This is the part of [D64](../../docs/design/decisions.md#d64-what-is-established-what-is-still-to-be-decided-and-what-is-accepted-as-a-hypothesis-2026-12-11) the owner wants to reconsider.
- The [framework description, section 11.1](../../Hive-Framework-Description.md#111-project-owned-knowledge) leaves technical documentation, conventions and architecture decisions to the project and says Hive imposes no format and no mandatory structure for project knowledge. A Hive-managed technical type would change that stated scope, beyond D64, and needs the owner's agreement as a change to the vision. Read on 2026-12-29.
- [Decision authority and evidence](../../specs/skills/activities.md) still apply. A decision needs the user's choice, established project knowledge, a necessary consequence of either or valid delegation. An existing implementation alone establishes no binding technical rule.

## What the owner wants to preserve

This section is the framing of 2026-12-15. Two things changed on 2026-12-30: the rebuilds are a secondary capability beside developing and evolving software, and a requirement is classified by what it defines, not by the reason for it. The sentence below on the reason for a requirement and the PostgreSQL example that follows it are superseded by [Product or technical requirement](#product-or-technical-requirement).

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

The owner tentatively preferred **B** and liked the possibility of stable IDs for technical specifications themselves. A common technical format could make references portable across projects and let tooling consolidate technical changes deterministically. The strongest case made for **C** was the freedom to keep existing architecture records and engineering guides in their own formats.

This was the state of 2026-12-15. Since then C was dropped with the shared lifecycle, and the owner decided for one shared format, which is A, with the kind told by the path of a specification.

## State and transition

From the discussion of 2026-12-29. The owner's question about several years divides in two.

- **The state a reader sees.** It says what holds now and leaves superseded rules to version control. Each rule stands in one place, is recognizable as binding, has a stable identity and is found by subject, not by date or by change. A log of decision records does not give this: what holds now has to be derived from the records and their successors.
- **How a modification reaches that state.** Decided by the shared lifecycle above. A change states what it alters, and the living state keeps the established rule until the change is closed. A discarded change leaves the living state untouched.
- **What the lifecycle does not give.** Rules that contradict each other across subjects, duplicates, rules nobody retires and rules the code never met. Those need the check at design, curation and checks against the code.

**Dropped:** one binding place edited directly within a change, without deltas. It leaves keeping pending changes apart, and taking an abandoned one back, to how the project uses branches, which Hive does not assume ([upgrade](../../specs/skills/upgrade.md), "Identities across branches"). The recommendation that a technical decision should bind from its approval was not taken up. The owner decided that a technical delta takes effect as a product delta does, at closing.

## What a technical requirement is

**What a technical requirement is (owner agreed, 2026-12-30).** A technical specification is a cohesive unit of technical intent, organized around a meaningful technical subject and containing the requirements that define it. A statement is a technical requirement when both hold:

1. **The software can fail to meet it.** Closing could find it unmet, by a check or by reading. This covers every relevant technical aspect: the code, tests, infrastructure, deployment and build configuration.
2. **The project decided that it holds beyond the change that introduced it.** It is not inferred from code that happens to be so, and not every decision a design makes qualifies. This is the test closing applies today when it looks for lasting knowledge ([close](../../plugin/skills/close/SKILL.md#what-both-outcomes-do-first-lasting-knowledge)), stated in the delta instead of found at the end.

- **Rules about conduct stay outside,** such as when to run the checks, when to commit and when to ask. They belong in the project's agent instructions.
- **A description of how the system currently works is not a requirement.** It stays in the documentation, as the owner agreed on 2026-12-30 with the sorting of statements under [Beside the project's own documents and agent instructions](#beside-the-projects-own-documents-and-agent-instructions).
- **Rationale follows the principles of product specifications** ([Rationale of a requirement](../../specs/specifications.md#requirement-rationale-of-a-requirement-req-e034wzatfpmq)): only where an established reason has lasting value for whoever changes the requirement later, as explanation and never as a requirement, and nobody is asked for one merely to fill it in. An earlier proposal to make the reason a fixed part of every technical requirement is dropped.
- **Both criteria hold for product requirements as well** (owner). They say what a requirement is, not what makes one technical. That distinction is discussed below.

The earlier discussion follows.

The discussion stopped at the question of whether lasting descriptive knowledge belongs alongside binding rules. The proposal was a binding core with optional explanation. A useful test would be **Would changing this property require a fresh technical decision?** If so, a later change should preserve it until someone with authority revises it.

- Possible candidates include a modular monolith, event sourcing or CQRS in a particular domain, allowed dependencies, public integration contracts, a persistence technology, containerized deployment, state ownership, error handling and binding engineering conventions such as restrictions on public setters in aggregates.
- A project may depend on a convention as much as on a broad architecture decision. Ignoring either could break a constraint, introduce inconsistencies or cause substantial rework.
- The current number of modules, private helper names, local variables, loop forms and trivial mappers usually describe implementation details. A particular algorithm might matter if the project deliberately requires it.
- “Orders communicates with Inventory through an event bus” is ambiguous. It could describe today's implementation or require every future implementation to keep that boundary. A reader needs to know which meaning applies.

## Product or technical requirement

**Decided by the owner on 2026-12-30.** Requirements are classified by what they define, not by who imposed them or who may change them.

- **Product intent** describes what the product provides, does, guarantees and requires of its surroundings.
- **Technical intent** describes how the product is technically realized and which technical properties must be preserved.
- **Guidance, not an absolute criterion:** a product requirement can be stated without saying how the software is made. A technology can itself be part of a product's external interface.
- **A requirement to build with a named framework is a technical requirement** whether the team or a customer imposed it.
- **The form of delivery** is product intent where it is what the recipient is handed, such as a plugin for a coding agent or a container image for a customer's operators, and technical intent where it is how the team ships on its own infrastructure.
- **No marker for imposed or chosen.** A rebuild that keeps some technical requirements and revises others does so through ordinary deltas. The owner currently sees no need for more.
- **Authority to change is a separate concern, with one principle for both kinds:** a general delegation of decisions operates within the established requirements. Modifying or removing an established requirement needs an authorization that covers that modification.

What this brings along, and one reading of it:

- The principle on delegation is not stated in today's specifications. For product specifications it sharpens "Each activity decides only what is its own" in [activities](../../specs/skills/activities.md#requirement-each-activity-decides-only-what-is-its-own-req-gme1zcj4rab1). It reaches beyond this idea, as a change to the rules all activities share.
- It includes a modification that follows necessarily from something the user decided, provided no additional decision is required (owner, 2026-12-30). `specify` relies on that when it changes a requirement or scenario that the agreed behavior makes untrue.
- Neither kind outranks the other (owner, 2026-12-30). Where a product requirement and a technical requirement cannot both hold, only an authorized modification of one of them resolves it.

**Dropped: classifying by who relies on it.** That test made a technology somebody outside requires a product requirement. It mixes what a requirement is with where it came from and who decides about it. The origin is often unknown and can change, for example when a contract ends, and the same sentence would then have to move from one kind of specification to the other.

**What the existing principles say about the authority to change a requirement.** Read on 2026-12-30.

- An established constraint binds every activity, "and none asks about it or decides it again" ([Each activity decides only what is its own](../../specs/skills/activities.md#requirement-each-activity-decides-only-what-is-its-own-req-gme1zcj4rab1)). A living technical requirement would be project knowledge of that kind.
- Something counts as decided only by the user's decision, the project's knowledge, a necessary consequence or a delegation, and "a delegation of one kind of decision does not cover another kind" (the same requirement).
- A change that conflicts with the rationale of a requirement is made visible, and a rationale does not disappear silently ([Changing a requirement that has a rationale](../../specs/specifications.md#requirement-changing-a-requirement-that-has-a-rationale-req-078tyc1k3g4y)). A rationale such as "required by the customer's contract" would therefore surface when a design proposes another framework.
- Hive knows one authority, the user. It does not model a customer's side and a team's side, and the personas hold no authority.
- Not stated anywhere: whether a delegation of technical decisions for one change covers modifying or removing an established technical requirement, or only deciding within them.

**Against the two rebuilds.**

- Product specifications become independent of technology by rule, so the first rebuild is possible by construction. The freedom the product requirements do not leave is then limited to interfaces and to what the software requires of its surroundings.
- The result of the first rebuild can be one nobody may ship, because an imposed constraint such as a contract's Flutter is not in the product specifications. The first rebuild then says what the product is, not what an acceptable rebuild has to keep.
- A third rebuild lies between the two: keep the product and what was imposed, and decide the project's own technical choices again. The classification does not tell imposed from chosen. Only a rationale does, and a rationale is written only where a reason has lasting value. The owner accepts this.

**Cases at the edge,** as classified in the discussion:

- "Customer data are stored only in the EU" is a guarantee and a product requirement. "Production runs in one named region" is how it is met and a technical requirement, although both concern infrastructure.
- "Stored passwords cannot be recovered" is a product requirement. The hashing algorithm is technical, also where a regulation names it, as with Flutter.
- "Hive's script needs Python 3.8 or later" says what the product requires of its surroundings, and users are told so ([installation](../../docs/installation.md)): a product requirement. "It uses only the standard library" is technical.
- Where the code itself is handed over or published, as with a library, parts of the realization are the product's interface. This is the case the owner's remark on technologies as part of an external interface covers.

## What a requirement applies to

**Decided by the owner on 2026-12-30, for both kinds of specification.** Every requirement makes its scope sufficiently clear. The requirements that are relevant are considered whenever work affects them, also indirectly, and whether or not the work needs a design activity. No mandatory scope metadata is introduced at this point.

This is not a difference between the two kinds. Accessibility, data retention, authorization and offline capability are product requirements that can bind a change about wishlists just as a rule on state ownership does. An earlier proposal that named applicability as a difference in kind is withdrawn. Scope by file paths was not taken up.

## Finding the applicable requirements

A concern both kinds share. The owner decided the direction on 2026-12-30 and placed it, with the mechanism, its scaling and its evaluation, in [Keeping specifications in view throughout the work](../specifications-throughout-the-work/idea.md): title and `Purpose` are the first level of finding specifications, the `Purpose` communicates the scope without duplicating the requirements, and a specification is excluded only when it can reasonably be established that it is not relevant.

What that asks of technical specifications, as it follows from the decision:

- A technical specification has a title and a `Purpose` that say what it covers and which work it bears on. A goal alone does not do that: "Keep business modules independently maintainable", as in the sketch below, does not let a reader decide whether a new screen is concerned.
- Technical and product specifications are found in one pass by the same rule. Technical specifications get no way of being found that is their own, such as scope by file paths.
- Whatever later carries a level above the specification has to cover both kinds.

## Requirement or decision

**Decided by the owner on 2026-12-30.** The requirement is the fundamental unit of both product and technical specifications.

- `design.md` remains the temporary record of technical decision-making: the context, the alternatives and what concerns only this change.
- A technical decision may produce no lasting technical requirement, one, or several.
- A consequence that binds becomes a requirement in its own right.
- An established reason with lasting value is preserved through the existing rationale mechanism. A rejected alternative that is likely to be proposed again can be such a reason.
- The existing safeguards against losing lasting knowledge at closing still apply.

Not taken up: a decision record as the lasting unit, as an ADR is, and a combined unit with fixed parts for consequences and verification. A delta can modify what holds, and cannot sensibly modify the fact that something was decided.

## One format, and where the kinds differ

The format is the one in [specification-format.md](../../plugin/docs/specification-format.md), read on 2026-12-30. **Decided by the owner that day:** both kinds share the format, with common IDs, rationale and references, and how a requirement is verified stays outside the specifications. The scenario was decided the same day, see below, and so were the two collections and the references across the kinds, see [Two collections](#two-collections). What the subjects of technical specifications are was decided the same day, see [What the distinction does in each activity](#what-the-distinction-does-in-each-activity).

| Element | Same for both kinds? |
| --- | --- |
| Specification with a title, a `Purpose` and requirements | Same |
| Requirement with a normative statement using SHALL or MUST | Same. A preference that the software cannot fail to meet is no requirement in either kind |
| `References` and rationale | Same |
| IDs | Same, and the ID does not say the kind, so a requirement that is classified anew keeps its ID |
| Operations of a delta, and what a change starts from | Same |
| Scenarios in GIVEN, WHEN, THEN | Same form and same rule: where they capture something, see below |
| What the subjects are | Differs in one rule. Product specifications do not follow the structure of the implementation. A technical specification may concern any cohesive technical subject, also a component of the system |
| Where a specification lives | Differs: `specs/product/` or `specs/technical/`. A specification is of one kind, and its path alone says which |
| References across the kinds | One direction: a technical specification may refer to a product specification, and not the other way round |

**Verification (owner, 2026-12-30).** How far a requirement has to be verified follows its scope, whatever its kind. A product requirement that holds across the product, such as accessibility, is no more shown by one case than a rule on module boundaries is. An earlier remark that named this as particular to technical requirements is withdrawn.

**Scenarios: a trial on three simple requirements.** The owner asked on 2026-12-30 for useful scenarios that do not repeat the statement, for three requirements, without inventing a further requirement, exception or constraint.

| Requirement | The scenario that was offered | What it is |
| --- | --- | --- |
| "The mobile application SHALL be built using Flutter." | WHEN a screen is added to the mobile application, THEN it is built with Flutter | The statement for one instance |
| "`hive.py` SHALL use only the Python standard library." | WHEN `hive.py` is run where Python is installed and no further package is, THEN every command runs | Offered as following from the statement. It does not: using only the standard library does not guarantee that every command runs (owner) |
| "Domain aggregates SHALL NOT expose public setters." | WHEN code outside an aggregate changes its state, THEN it calls a method of the aggregate | Offered as the prohibition in its positive form. It is not: prohibiting public setters does not require that state is changed through methods of the aggregate (owner) |

- A scenario that stays within the statement repeats it. Two of the three offered went beyond their statement without that being noticed, which shows the risk. Every scenario that would tell a reader something new settles where the rule ends: a device capability Flutter does not provide, third-party code copied into the repository, a persistence framework that needs setters. Each of those is a decision nobody has made here.
- This follows the shape of a requirement and not its kind. A requirement that holds without a condition across its scope has no situations to tell apart. "Customer data are stored only in the EU" is a product requirement of that shape.
- An expectation, not counted: this shape is more common among technical requirements. Most of the owner's candidates above have it.
- The script reports a requirement without a scenario as a problem (`plugin/scripts/hive.py`, "has no scenario"), and the format says that a scenario for every requirement holds in every project.

**Decided by the owner on 2026-12-30, for both kinds.** Examining every requirement for relevant scenarios is mandatory, and having at least one scenario is not. A scenario is included wherever it meaningfully captures an established case, condition, boundary or exception, and nothing is invented to populate one. A requirement without scenarios remains subject to verification. Existing scenarios are not removed automatically. It is recorded, with what it touches in skills, tooling and evaluations, as a change to the shared model in [the specification model](../specification-model/idea.md#scenarios-where-they-capture-something).

## What the distinction does in each activity

The owner agreed with this model on 2026-12-30, with one clarification: an activity needs all requirements that apply, not necessarily the whole collection of the kind it decides in. Which activity writes technical deltas, who makes a decision lasting and what the subjects are were decided the same day and stand further down in this section. Who leads each activity was read from the skills that day.

**The kind says which activity works a change to it out.** Product intent is decided in `specify`, technical intent in `design`. That division exists today, between delta specifications and `design.md`. Technical specifications make the lasting part of what `design` decides as durable as what `specify` decides.

**An activity relates to each kind in one of two ways.** In the kind it decides, it has to know every requirement that applies, because it writes there and must not contradict what stands. That is not the whole collection of that kind. The other kind it works within: it needs the requirements that bear on its work, and no more.

| Activity, lead | Decides in | Works within | When it turns to the other kind |
| --- | --- | --- | --- |
| `explore`, `specify`: Priya | Product | Technical, seldom | A product decision depends on feasibility or cost. The user states a technical constraint. A product requirement that is changed or removed is one that technical requirements refer to |
| `design`: Anders | Technical | Product, always: the change's product deltas and the product requirements that hold across subjects and bear on the solution | Always |
| `plan`, `implement`: Diego | Neither | Both, as far as they apply to the change | Always |
| `review` | Neither | By the work product: the product definition against product intent, the design against technical intent and the product intent of the change, the implementation against both | By the work product |
| `fix`: Diego | Neither | Both. A departure from an established technical requirement would be a defect as a departure from established behavior is | Always |
| `close` | Neither | Both: the deltas of both kinds, their verification, and what else has to last | Always |
| `bootstrap`: Priya; `migrate` | Establish or transfer intent of both kinds | | What existing code shows about technical intent is weaker evidence than what it shows about behavior |

- **Product intent flows into every later activity. Technical intent flows back into product definition only on a trigger.** The gain in context is therefore largest for `explore` and `specify`, which can leave the technical collection aside by default. For the later activities the kind does not reduce what applies. It tells them how to use it: one says what must be true of the result, the other how the result has to be made.
- **For this the kind has to be known before a specification is opened,** at the first level of finding. That needs a specification to be of one kind. How the kind is shown is a detail.
- **No restriction on what is read or taken in.** A user says "it works offline, and it has to be Flutter" in one breath. An activity takes both in, writes what is its own, and passes the other on in `idea.md` for the activity that works it out, as the existing rule for a decision that belongs to another activity has it.
- **Relation to finding specifications.** Title and `Purpose` stay the first level for both kinds, by one rule. The kind lets an activity begin with the collection it decides in. Whether what one activity found to apply reaches the next through the change, so that `implement` does not find it again, is a question for [Keeping specifications in view throughout the work](../specifications-throughout-the-work/idea.md) and recorded there.

**Which activity writes technical deltas (decided by the owner on 2026-12-30).** For regular changes `specify` owns product deltas and `design` owns technical deltas. `bootstrap` and `migrate` are discussed separately.

- **Applying an existing technical requirement does not make `design` mandatory.** `design` is needed when technical deltas have to be created or modified, or when significant technical decisions are required under the existing rules.
- **Constraints that are already established are carried forward** without asking the user to decide them again.
- **Hive's flexible activity model is preserved.** Whether the user has to switch activities by hand stays with [Carry decisions across activities](../decisions-across-activities/idea.md).

The table is the proposal the owner agreed to, read from the specifications of the skills that day. Its third column names what would change and is not worked out.

| Activity | Technical deltas | What carries it today, and what would change |
| --- | --- | --- |
| `explore`, `specify` | None. A technical constraint the user states is recorded in `idea.md` as established | Today's rule for an established constraint. `design` words it as a requirement and does not decide it again |
| `design` | Creates and modifies them, in `specs/technical/` of the change. The part of a decision that holds beyond the change becomes a requirement, and `design.md` keeps the context, the alternatives and what concerns only this change | Replaces "Decision that later work has to know" in [design](../../specs/skills/design.md), which names where in the project's knowledge a lasting decision would belong and writes it there with the user's approval |
| `plan`, `implement` | None. A technical delta that cannot be met or has to change goes back to `design` as a question | Mirrors "Delta that no longer fits" in [implement](../../specs/skills/implement.md), which sends a product delta back to `specify` |
| `review`, `fix` | None. A correction that would change a technical requirement is handed over as a change | `fix`, "Expected behavior unclear, or the correction changes specified behavior" |
| `close` | Consolidates them and adjusts none. A binding technical constraint in `design.md` that no delta holds is a gap that goes back to `design` | Today closing preserves it in the project's own documents. "Behavior outside the specifications" in [close](../../specs/skills/close.md) is the model for a product gap |
| `improve` | None. A finding that calls for a lasting technical rule becomes a change | Today it can improve the project's knowledge directly, with approval. That stays for what is not a technical requirement, such as rules of conduct |
| `bootstrap`, `migrate` | Proposed under [Beside the project's own documents and agent instructions](#beside-the-projects-own-documents-and-agent-instructions) | |
| `upgrade` | Converts the format only | |

- **Why `design` and not the activity in which a rule comes up.** Wording a technical requirement means taking it to the existing code, where discrepancies show ([Intent and implementation](#intent-and-implementation)), checking it against the technical requirements that stand, and stating its scope. That is the working method of `design`.
- **Why not closing.** The deltas have to exist before the change is built, so that it is built and verified against them. Closing adjusts no delta today.
- **What it costs.** A change in which the user states a new technical constraint that is to last needs a technical delta, and so `design`, also when nothing else is to be decided there.

**Who makes a technical decision a lasting requirement (decided by the owner on 2026-12-30).**

- **Permanence and scope are kept apart.** Choosing SQLite for this change, requiring SQLite for offline notes in later changes, and requiring SQLite for all local persistence are three different decisions. A lasting requirement does not necessarily hold across the project.
- **Anders assesses independently** which decisions warrant becoming lasting requirements, and brings only meaningful candidates to the user, with the proposed wording, the scope and, where one applies, the rationale. The user is not asked about every technical decision.
- **A general delegation covers the implementation choices within the change.** Establishing a lasting requirement needs an authorization that covers its permanence and its scope. An appropriate delegation can give that authorization.
- **Existing requirements and necessary consequences of established decisions are not decided again.**
- **A decision that is not made lasting stays in `design.md` and binds no later change.** That the code is so establishes nothing, as today. This was part of the proposal the owner agreed to.

What was given for it:

- It continues today's rule. `design` writes a decision that later work has to know into the project's knowledge "only when the user approves that now" (`plugin/skills/design/SKILL.md`), and names no exception for a delegation, as it was read that day.
- The costs differ. A rule nobody needed binds every later change, and removing it needs an authorization. A rule that is missing can be added by a later change while the code is still as it was.
- It works against freezing ordinary choices, the risk the owner named on 2026-12-15.
- In the frameworks surveyed, rules at the level of the project change by a direct edit or by a command the user starts. None was found whose workflow makes a decision of one change a rule of the project.
- Under a delegation in `specify` the agent does write requirements that last. Behavior has no reach of "this change only", so whoever delegates a behavioral decision delegates a lasting one. A technical choice can have either.

Not taken up: a general delegation that covers permanence as well, with the lasting requirements named at completion; and criteria that decide it without anybody deciding.

**The subjects of technical specifications (decided by the owner on 2026-12-30).**

- A technical specification may concern any cohesive technical subject. A concern that holds across the software, an individual component of the system and the technical realization of an area of the product are examples, not an exhaustive classification.
- The existing principles of organization apply within both collections. The restriction against following the structure of the implementation ("Structure of the implementation" under "Organization that grows" in [specifications](../../specs/specifications.md)) stays specific to product specifications.
- Technical specifications may follow architectural boundaries where that is meaningful. They do not automatically mirror the codebase and do not become descriptive documentation of a module.
- The scope of a requirement stays independent of where its file lies.
- Each rule has exactly one authoritative definition.

Not taken up: concerns only, as with the cross-cutting concepts of arc42, and a prescribed set of subjects.

What else would follow for the activities:

- A change with technical deltas and no product delta, such as a migration, is defined by `specify` only in its scope and in that behavior stays as it is. Not put to the owner.
- `fix` covers a departure from an established technical requirement. The owner stated on 2026-12-30 that a violated living requirement is a defect, see [Intent and implementation](#intent-and-implementation).
- `bootstrap` needs the user's confirmation for technical intent more often than for behavior, see what establishes technical intent for `bootstrap` under [Beside the project's own documents and agent instructions](#beside-the-projects-own-documents-and-agent-instructions).

## Two collections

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
- **Classifying a single requirement anew with its ID needs moving it to another specification.** The delta format has no such operation, as far as it was read on 2026-12-30. Removing it and adding it elsewhere gives it a new ID. Moving belongs to [specification curation](../specification-curation/idea.md).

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

## Intent and implementation

**Stated by the owner on 2026-12-30, for both kinds.** Living specifications define authoritative, established intent. The implementation is the actual state and may contain defects. A discrepancy does not invalidate the specification. An earlier wording, that the living collection says what the software meets, is withdrawn.

This is what the existing rules already hold for behavior, read that day: a defect is corrected against established behavior ([fix](../../specs/skills/fix.md)), what the code does is evidence and not the authority ([bootstrap](../../specs/skills/bootstrap.md)), and where the code departs from a specified rule, that is a defect and the rule is not asked about again (`specify` and `design`). What closing establishes is narrower and concerns the moment of consolidation: the change was built and verified ([close](../../specs/skills/close.md), "A change is consolidated only when every check holds").

**Two situations (owner, 2026-12-30).**

1. **A newly proposed requirement conflicts with the existing implementation.** Hive informs the user, and they discuss whether to address the discrepancies within the current change, to introduce the requirement through a separate migration change, or to establish an explicitly narrower scope first.
2. **An existing living requirement is violated.** This is a defect, unless an authorized decision changes the requirement. Hive offers appropriate remediation and does not silently expand the current change.

Also from the owner that day:

- A requirement whose scope is still empty can be established, provided verification accurately tells an absence of violations from demonstrated conformance of the implementation.
- No status field on a requirement and no baseline of violations, as far as the owner currently sees.

**How this fits the existing mechanisms.** Proposed on 2026-12-30. The owner agreed to the three ways and to the empty scope, and did not object to the rest.

| Situation | Where it comes up | What carries it today | What is new |
| --- | --- | --- | --- |
| A new requirement meets existing code that departs from it | Where the requirement is proposed and taken to the existing code: `design` for a technical one, `specify` for a product one | For behavior that exists, `bootstrap` gives the user the same three ways ("Intended behavior established, software differs", "Defect left out") | One rule for every activity that proposes a requirement, of either kind, in place of a rule that only `bootstrap` has |
| A further discrepancy with the new requirement shows while the change is built | `implement` | It affects the change, so it is not incidental (D55, third point): a finding in the change, and the task stays open | Nothing. The user chooses among the same three ways |
| A living requirement is violated, and the violation has nothing to do with the work at hand | Any activity | D55 and "Unrelated defect" in [implement](../../specs/skills/implement.md): reported at completion with `fix` as the activity that fits, not corrected, not recorded, the change does not grow | That a violated technical requirement is a defect as a departure from established behavior is. `fix` speaks of behavior today |
| A living requirement is violated, and the work at hand rests on it | Any activity | D55, third point: the rules for findings, open questions and evidence apply | Nothing |
| Correcting it needs a decision, or design and planning of its own | `fix` | It hands the defect over as a regular change ("Expected behavior unclear, or the correction changes specified behavior") | Nothing |

- **The three ways of the first situation each leave a record where Hive keeps records:** tasks of the current change, a change or idea of its own, or the scope stated in the requirement.
- **Closing stays as it is.** A change that brings a requirement is consolidated when, within the scope the requirement states, the change was built and verified. That is a condition for establishing a requirement, not a claim that the software meets every living requirement afterwards.

**Decided by the owner on 2026-12-30.**

- A newly introduced requirement that the existing code departs from is handled in one of the three ways above. A change is not consolidated with known discrepancies within the agreed scope of a requirement it brings.
- A way that was considered and is not offered: establish the requirement in its full scope and close with the known discrepancies left for later. `bootstrap` does not offer it for behavior either: there a discrepancy that stays in the requirement blocks closing.
- **Empty scope.** The evidence of a change says what lay within the scope of a requirement and what was examined. Where nothing lay within it, it says so, and reports no conformance. The first later change that puts something into the scope has to show conformance, by the rule that the requirements that apply are considered whenever work affects them. Whether verification in `plan` and `implement` covers living requirements a change did not write is part of [Keeping specifications in view throughout the work](../specifications-throughout-the-work/idea.md).

**Keeping an unrelated defect for later.** The owner's point about D55 was another one than the fourth way: reporting an unrelated defect and letting the user take it up later is not the same as offering to persist it, for example as an idea. It applies beyond technical specifications and is an idea of its own, [Keeping an unrelated defect for later](../keeping-unrelated-defects/idea.md). D55 stays unchanged for now.

## Beside the project's own documents and agent instructions

**Decided by the owner on 2026-12-30.**

- **The intended authoritative home of all binding technical requirements is `specs/technical/`.** They are not left in their original places indefinitely.
- **This holds for Hive itself.** Introducing technical specifications includes bringing Hive's own repository into compliance: the established technical requirements are transferred from `AGENTS.md` and other relevant project resources, redundant definitions are removed, and references are retained where appropriate.
- **Agent instructions primarily govern the conduct of agents and give orientation.** Context that is loaded often stays lean.
- **A project that adopts Hive is supported through `bootstrap` or `migrate`.** An existing Hive project is also supported in identifying and transferring technical requirements during an upgrade.
- **The exemption from backward compatibility** for the transition of the format before the first release, under [Two collections](#two-collections), is a separate matter and stays.

Not taken up: a proposal of the same day that a rule is authoritative where it is defined and nothing has to be transferred. Also considered then: a home the project chooses by configuration.

What Hive does today, read that day:

- A guide, a convention, an earlier decision or an established constraint of the project binds every activity and is not decided again ([activities](../../specs/skills/activities.md), "Established constraint"; [design](../../specs/skills/design.md), "Governed by the project").
- `design` writes a decision that later work has to know into the project's knowledge with the user's approval, and closing makes sure that binding knowledge is written into the project's own resources or explicitly let go ([close](../../specs/skills/close.md), "Findings and lasting knowledge are settled before anything is deleted").
- The framework description, section 11.1, leaves architecture decisions and their organization to the project and says that Hive imposes no mandatory structure for project knowledge. Section 11.3 calls living specifications "authoritative business behavior and business constraints". Both change with the decision above, and so does D64.
- [migrate](../../specs/skills/migrate.md) converts what a team works by, with the same meaning and without a new decision, stages it outside `specs/`, and leaves the source unchanged unless the user decides otherwise. [bootstrap](../../specs/skills/bootstrap.md) establishes behavior from evidence, treats the code as evidence and not as the authority, and writes a change with deltas. [upgrade](../../specs/skills/upgrade.md) changes only living specifications and deltas, only what the present format requires, decides nothing and leaves every document outside them as it is.

**How the three skills share the work (decided by the owner on 2026-12-30).** `upgrade` converts existing Hive formats, `migrate` transfers established, authoritative requirements, and `bootstrap` establishes intent from existing evidence. Each keeps its nature, and the kind of source decides which one applies.

| Where the technical requirement stands today | Skill | Why |
| --- | --- | --- |
| Written down in a source the team works by: agent instructions, an architecture document, a guide, a decision record that is in force | `migrate` | The source is authoritative and the meaning is to be kept. That is what `migrate` does for product specifications. It holds for a project that adopts Hive and for one that already uses it |
| Nowhere as a binding statement: the code, the configuration, a check or a document nobody works by shows it | `bootstrap` | Intent has to be established from evidence, and the user confirms |
| In a Hive file of an earlier format | `upgrade` | Conversion of the format, deciding nothing |

- **`upgrade` offers the continuation, and `migrate` carries it out (owner).** Where an upgrade introduces capabilities that make a migration relevant, `upgrade` proactively offers to continue with `migrate`, and does not merely mention it. The user decides whether to proceed. An unrelated upgrade does not prompt again. The responsibility stays with `migrate`, and `upgrade` gets no migration logic of its own.
- One way the last point could hold, not decided: the offer belongs to the conversion that introduces the capability, so that a later upgrade, which converts something else or nothing, has no occasion for it.
- **Until a rule is transferred it binds as project knowledge,** as today. An activity that works by such a rule says that it belongs in `specs/technical/`.

The owner agreed on 2026-12-30 to what follows on keeping the meaning, on ambiguity, on the passages of the source and on discrepancies during a migration.

**Keeping the meaning.** The rules of `migrate` hold as they are: nothing is introduced, removed or reinterpreted, a recommendation becomes no obligation, and every statement of the source is compared with what is staged before anything is written. What is new is that a source of technical knowledge mixes kinds, so each statement is sorted first:

| The statement is | What happens |
| --- | --- |
| A technical requirement by the agreed definition | Transferred, with the scope the source states and no wider |
| A rule of conduct for agents | Stays in the agent instructions |
| Description or explanation | Stays in the documentation |
| A product requirement, such as what the software requires of its surroundings | Goes to a product specification |
| A recommendation | Stays in the source and is named in the account, as today |
| A reason | Becomes a rationale where the source states it and it has lasting value |
| A decision record that was superseded | Not transferred. What holds now is transferred, not the history |

**Ambiguity.** The existing rule holds: the user is asked, the item stays unmigrated while it is unclear, and the activity is not concluded without the user's decision about it. The ambiguities to expect: whether a sentence binds or describes ("we use X"), whether it still holds, what its scope is where the source names none, whether it is product or technical intent, and two sources that say different things. A scope is not widened to make a sentence fit, by the owner's distinction between permanence and scope.

**No second definition.** Today the source of a migration stays unchanged unless the user decides otherwise, and whole files are removed only when all of their content was migrated. Sources of technical rules are mixed files, so that is not enough. For each transferred rule, what becomes of its passage is prepared with the transfer and approved by the user with it: removed, replaced by a reference, or kept as a record that no longer defines the rule. A transfer is complete only when that is settled. The agent instructions keep a pointer to `specs/technical/` for orientation, not the rules. A source that cannot be edited, such as the read-only records in Hive's `docs/design/`, is the case for the third.

**The software does not meet a transferred rule.** A rule from an authoritative source is not newly introduced. It was binding before, and the transfer changes its home. A discrepancy is a defect and not something that blocks the migration. It is reported, as under [Intent and implementation](#intent-and-implementation). In `bootstrap` the existing rule holds: the user excludes it, or the discrepancy blocks closing.

**What establishes technical intent for `bootstrap`,** proposed and not objected to. That the code is so establishes no rule. A check that enforces the property, such as an architecture test, a lint rule or a build setting, is evidence that somebody decided it, as far as the check reaches. A consistent pattern in the code alone is at most a candidate that Anders assesses and puts to the user where it is meaningful. What the user wants from now on and was not intended before is a new decision for a regular change, not something `bootstrap` establishes.

## Formats and examples discussed

One option records a **decision** and the reasons for it. Another states a **requirement** that can be checked. The combined proposal states a binding decision and can add its rationale, consequences, references and a way to verify it. For example, adopting event sourcing could allow projections to be rebuilt while requiring attention to event schema compatibility and eventual consistency.

The sketches below are examples only, from 2026-12-15. The paths, headings, ID prefixes, wording, technologies and choice of sections carry no decision for Hive or its users. They are older than the decisions above and differ from them: the unit is the requirement and not a decision, the format and the IDs are those of product specifications, the path is `specs/technical/`, and how a requirement is verified stays outside the specification.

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

## How other frameworks hold lasting technical knowledge

A delegated survey of 2026-12-29, read at the sources named. Six of its quotations were checked again against the fetched files; the rest of the report was not. Nothing here is a format or a goal for Hive.

| Source | Where the knowledge lives | Binding | How an agent comes to read it | How it changes | What checks conformance |
| --- | --- | --- | --- | --- | --- |
| spec-kit (`github/spec-kit` at `571736d`) | One `constitution.md` with principles, which may include technology requirements | Yes: "non-negotiable", "Constitution conflicts are automatically CRITICAL" (`analyze.md`) | A step of each workflow loads it | A command rewrites the whole file and raises its version. No deltas, no IDs per principle | An agent-run gate on the plan ("GATE: Must pass before Phase 0 research", `plan-template.md`) and an analysis of specification, plan and tasks. Nothing checks code |
| Kiro (kiro.dev/docs/steering) | Steering files such as `tech.md` and `structure.md` | Guidance: the agent "will prefer your established stack" | Always, by file pattern, by description, or manually | Direct edit | Nothing named |
| BMAD v7.3.0 (`bmad-code-org/BMAD-METHOD` at `2047f07`) | A lean `AGENTS.md` pointing to `ARCHITECTURE.md` and `docs/adr/`, and architecture documents per initiative | Yes: each decision `AD-n` "carries `Binds`, `Prevents`, `Rule`" (`template-arch-spine.md`) | `AGENTS.md` always. An architecture document only where the work links it | IDs stay stable and are amended in place. A changed decision record gets a superseding record | Review by agents. No step was found that consolidates an initiative's architecture into a project-level document |
| OpenSpec v2.5.0 (`Fission-AI/OpenSpec` at `7c853de`) | `context` and `rules` in `openspec/config.yaml`. Technical decisions stay in each change's `design.md` | Context is a required input to the prompt | Injected into every artifact's instructions | Direct edit | Nothing. Archiving merges only delta specifications, and `design.md` goes to the archive |

- OpenSpec keeps "Library or framework choices" out of specifications (`docs/concepts.md`) and dropped its `project.md` because it "was passive—agents might read it, might not" (`docs/migration-guide.md`).
- **Agent instruction conventions** bring a rule into context by directory (`AGENTS.md`, the nearest file wins), or by a pattern over file paths (rules in Claude Code and Cursor). Claude Code's documentation calls all of it "context, not enforced configuration".
- **Closest to this idea:** a community schema for OpenSpec (`intent-driven-dev/openspec-schemas` at `866b163`, `spec-driven-with-adr`) keeps immutable ADRs in the repository and has every design account for those in force. What holds now is derived by following the superseding links. That wording was not checked again.
- **Not found:** a framework that manages technical rules with deltas, identities and a consolidated current state together. Architecture-test tools were not examined.

**Published measurements,** by their abstracts except the first, whose text was read:

- Repository context files did "not generally improve task success rates" and raised cost by over 20 percent, while their instructions were "well followed", measured by tool use on Python issue resolution (arXiv 2602.11988).
- Agents follow guidance in context files "more often than not", split between instructions followed consistently and those never respected (arXiv 2611.13709).
- Of 184 dependency rules in context files, 18 percent were "confirmed broken on the day they were written". Agent-assisted commits broke rules slightly more often than others, on 14 breaks, which the authors call not significant (arXiv 2611.29916).
- None of them tests agents against a maintained set of architecture rules in one repository over time.

## How this could fit Hive

The owner wanted to build on the common specification mechanisms wherever they fit. [Stable identities and references](../../specs/specifications.md#requirement-permanent-identity-req-qd05e3zdk2wd) now exist for product specifications. A technical decision could refer to the specific product requirement it serves. Its own identity could survive renaming, moving and later reorganization.

Candidates for reuse include ID generation, reference resolution, naming and organization by subject, and future curation and refactoring. Deltas, conflict detection and consolidation might also be shared. Content and quality criteria could differ. Any missing capability in the common model would need to be identified before introducing a separate mechanism.

The following division of work was proposed on 2026-12-15. It is kept as the starting point. What was decided since stands under [What the distinction does in each activity](#what-the-distinction-does-in-each-activity) and [Beside the project's own documents and agent instructions](#beside-the-projects-own-documents-and-agent-instructions).

| Activity | Possible responsibility |
| --- | --- |
| `explore` | Recognize technical constraints and implications while understanding the idea. |
| `specify` | Define product intent with existing technical constraints in view. |
| `design` | Establish authorized technical intent and propose lasting changes to it. The Product Owner and Architect would keep their distinct decision responsibilities. |
| `plan`, `implement` | Account for both kinds of intent in the work and its checks. |
| `review`, `fix` | Check product behavior and technical conformance and use both to identify departures. |
| `close` | Consolidate the product and technical deltas of the change together (decided). The original sketch has product deltas come from `specify` and technical deltas from `design`, which was decided so on 2026-12-30. |
| `bootstrap`, `migrate` | Establish intended properties from evidence or transfer authoritative knowledge from another format. |
| Future `curate` | Assess and reorganize both kinds without silently changing their meaning. |

The original sketch assumed consolidation at closing. That now holds by the owner's decision: closing consolidates product and technical deltas together. `design.md` stays the temporary record of technical decision-making (decided, see [Requirement or decision](#requirement-or-decision)).

## What would show an improvement

Four problems can look like the same failure. An agent might never find a rule, find it but miss where it applies, read it as optional, or understand it and still violate it. Discovery, scope and references, authority, and verification address different parts of the problem.

The proposed benefit needs evidence from actual development tasks. The state ownership example could expose a change that passes functional tests but violates a technical decision. A useful comparison would also show whether agents leave incidental implementation details free to change. The cost of writing, finding and updating the extra material matters alongside any gain in reliability.

**Intended outcomes (decided by the owner on 2026-12-30).** The detailed design of the evaluation belongs to the changes that build the idea.

1. **Relevant technical requirements are reliably found and applied.** This is a prerequisite for considering the initiative successful. The complete initiative on finding specifications, [Keeping specifications in view throughout the work](../specifications-throughout-the-work/idea.md), is no prerequisite. A regression that is demonstrated is addressed and not merely deferred.
2. **Context is evaluated as it is actually consumed, and for its relevance, across the affected activities.** No arbitrary reduction in tokens is required.
3. **Unnecessary constraints are avoided, meaningful technical intent is preserved, and decision authority is respected.** The number of lasting requirements is no criterion of quality.
4. **Continuous evolution holds across several changes, shown end to end:** a technical requirement is established, later work respects it, it is deliberately replaced, and later changes follow the replacement, while the product intent that is not affected is preserved.

- Structural preservation alone does not demonstrate this behavior (owner).
- **Accepted limit (owner):** work outside Hive's activities has the pointer in the agent instructions and nothing more.

What was said for the first outcome: a rule transferred from the agent instructions was in context in every session, and afterwards it is found when an activity looks for it. Hive's own "Never create `plugin/hooks/`" is such a rule. The survey has the observation behind the worry, that OpenSpec dropped its project file because agents "might read it, might not", and the other side, that instructions in context files were followed at a cost of over 20 percent more. Today each skill looks at the living specifications of what it touches.

## Open Questions

- Which evidence establishes conformance with a technical requirement where no automated check exists? A reading of 2026-12-30, not put to the owner: the existing rules carry it. [plan](../../specs/skills/plan.md) covers every requirement of the change and gives every task a check that would fail if the task were not done, naming one that can be run where one exists, and [implement](../../specs/skills/implement.md) records what was run and what was observed. Hive requires no automated architecture check.
- How does `design` tell a decision that holds beyond the change from one that concerns only this change, when one choice has both parts, so that ordinary choices are not frozen and the implementation is not duplicated?
- Over years, are technical rules revised and superseded often, or mostly added and seldom retired? The owner's scenario assumes the first. If the second holds, retiring and curating matter more for a coherent state than how a modification is carried.
- How does future `curate` preserve meaning when it reorganizes technical specifications, and does it carry the move of a requirement from one kind to the other?
- Does the conversion of Hive's own repository include the three links in the read-only records in `docs/design/`? The owner named "affected references", and `AGENTS.md` forbids editing those records.
