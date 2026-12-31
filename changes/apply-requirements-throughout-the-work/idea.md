# Apply requirements throughout the work

## What and why

A requirement can bind a change that never names it. Accessibility binds a change about wishlists because the change adds a screen. Data retention binds it if the change stores personal data. A rule on who owns state binds it although every product requirement of the change is met. Today Hive's activities work from the specifications a change targets: `design` and `plan` read the projection of the change, which holds a specification only where a delta of the change touches it, and `implement` builds from the tasks, the specifications and the design of the change. A requirement that applies from elsewhere is found only where the agent happens to look. For technical requirements this decides whether `specs/technical/` is worth having: a rule that leaves the agent instructions is no longer in every session, and has to be found by the activity it binds.

This change makes every activity find the living requirements of both kinds that apply to its work, keep to them and show that its result conforms, also where the change wrote none of them. It makes a departure of the software from a living technical requirement a defect, as a departure from established behavior is.

Third of the changes of the initiative [technical specifications](../../ideas/technical-specifications/idea.md#division-into-changes). It takes the decided part of [Keeping specifications in view throughout the work](../../ideas/specifications-throughout-the-work/idea.md) and leaves large collections, and what passes from one activity to the next, there. It is to show the first and second [intended outcome](../../ideas/technical-specifications/idea.md#what-would-show-an-improvement) of the initiative: relevant technical requirements are reliably found and applied, and context is evaluated as it is actually consumed. The fourth is shown once this change and `technical-requirements-in-design` are both built.

## Scope

Taken up on 2026-12-31. What stands in this section was decided by the owner on 2026-12-30, while exploring technical specifications, and moved here from the two ideas. It holds for product and technical specifications alike. Nothing in it is decided anew. What Hive proposes beyond it stands under [Open Questions](#open-questions) until the owner has confirmed it.

**Which requirements bind the work.**

- **The requirements that are relevant are considered whenever work affects them,** also indirectly, and whether or not the work needs a design activity. This is not a difference between the two kinds: accessibility, data retention, authorization and offline capability are product requirements that can bind a change about wishlists just as a rule on state ownership does.
- **Applying an existing technical requirement does not make `design` mandatory.** `design` is needed when significant technical decisions are required under the existing rules. Constraints that are already established are carried forward without asking the user to decide them again.
- **Also those the change did not write.** Every activity finds the living requirements of both kinds that apply to its work, and applies and verifies them ([division into changes](../../ideas/technical-specifications/idea.md#division-into-changes), row 3).

**How they are found.**

- **Title and `Purpose` are the first level of finding specifications.** The `Purpose` communicates the scope of the specification without duplicating its requirements.
- **A specification is excluded only when it can reasonably be established that it is not relevant.** Uncertainty requires further investigation.
- **No mandatory scope metadata is introduced at this point.** Scope by file paths was not taken up.
- What this asks of technical specifications was written by Hive as following from the decision, and the owner did not object:
  - A technical specification has a title and a `Purpose` that say what it covers and which work it bears on. A goal alone does not do that: "Keep business modules independently maintainable" does not let a reader decide whether a new screen is concerned.
  - Technical and product specifications are found in one pass by the same rule. Technical specifications get no way of being found that is their own.

**What each activity needs.** The owner agreed with this model on 2026-12-30, with the clarification that an activity needs all requirements that apply, not necessarily the whole collection of the kind it decides in. The full table, with what else the distinction does in each activity, stays in the idea [technical specifications](../../ideas/technical-specifications/idea.md#what-the-distinction-does-in-each-activity), because `technical-requirements-in-design` builds on it as well.

- In the kind it decides, an activity has to know every requirement that applies, because it writes there and must not contradict what stands. The other kind it works within: it needs the requirements that bear on its work, and no more.
- **Product intent flows into every later activity. Technical intent flows back into product definition only on a trigger.** `explore` and `specify` can leave the technical collection aside by default. They turn to it when a product decision depends on feasibility or cost, when the user states a technical constraint, or when a product requirement that is changed or removed is one that technical requirements refer to.
- `design` works within the product deltas of the change and the product requirements that hold across subjects and bear on the solution. `plan`, `implement` and `fix` work within both kinds, as far as they apply. `review` goes by the work product: the product definition against product intent, the design against technical intent and the product intent of the change, the implementation against both.
- **No restriction on what is read or taken in.** The kind lets an activity begin with the collection it decides in.

**Verification.**

- **How far a requirement has to be verified follows its scope, whatever its kind.** A product requirement that holds across the product, such as accessibility, is no more shown by one case than a rule on module boundaries is.
- **A requirement whose scope was empty.** The first later change that puts something into the scope of a requirement has to show conformance, by the rule that the requirements that apply are considered whenever work affects them.

**A living requirement that the software does not meet.**

- **It is a defect, unless an authorized decision changes the requirement.** Hive offers appropriate remediation and does not silently expand the current change. `fix` covers a departure from an established technical requirement.
- How this fits the existing rules, proposed on 2026-12-30 and not objected to: where the violation has nothing to do with the work at hand, it is reported at completion with `fix` as the activity that fits, not corrected and not recorded, and the change does not grow. Where the work at hand rests on it, the rules for findings, open questions and evidence apply. What is new is only that a violated technical requirement is a defect as a departure from established behavior is.

**The evaluation.** The detailed design of the evaluation belongs to the changes that build the idea (owner, 2026-12-30). How it is shown that the applicable requirements are found, and what that costs on a small task, is worked out in `design`. That question moved here from [Keeping specifications in view throughout the work](../../ideas/specifications-throughout-the-work/idea.md).

**Confirmed by the owner on 2026-12-31, with the reading of the change.** Hive proposed each point, and the owner agreed with the clarifications given with each.

- **Every activity establishes for itself which requirements apply.** It does so at its start. When it is continued, or when new information emerges, it reassesses applicability, without necessarily repeating the entire discovery (owner's clarification). What it finds late reopens only what no longer holds, as `Only what is invalidated` in [activities](../../specs/product/skills/activities.md) says.
- **An activity holds its own work against the requirements that apply, and not the rest of the software.** It does not go through existing code for departures. Existing code that departs from a requirement is no model for new work: a screen copied from screens that break a rule on who owns state would break it too.
- **Verification covers all effects of the work, including indirect effects on unchanged components** (owner's clarification). Hive had proposed "as far as the work reaches into the scope of a requirement". A check that would fail if the work departed from a requirement that applies is planned by `plan` and carried out by `implement`, and for a change without a plan the evidence stands under `Verification`. The whole scope of a requirement is shown only by the change that brings it.
- **No new kind of evidence.** Where no check can be run, verification by inspection is allowed and is named as one. It must actually establish the property, and it must not replace a required executable check (owner's clarification). Hive requires no automated architecture check. This settles the question, moved from the idea technical specifications, which evidence establishes conformance where no automated check exists.
- **An activity that writes specifications keeps the `Purpose` accurate.** The `Purpose` says what the specification covers and which work it bears on. This holds when a requirement is added and when an existing one is modified (owner's clarification): a requirement the `Purpose` does not cover is written only with a changed `Purpose`, or placed elsewhere. Existing `Purpose` sections are not gone through, as `Requirement that exists already` in [Specifications](../../specs/product/specifications.md) has it for the scope of a requirement.
- **`fix` corrects a departure from a living technical requirement under the conditions that hold for behavior:** here where the requirement establishes what is expected, and handed over as a change where the correction needs a decision or would change the requirement.
- **Applicability is defined by responsibility, and no list of activities says who looks.** Hive had proposed that `next` and `upgrade` look for nothing and that `close` relies on the evidence of the change. The owner did not accept these blanket exemptions:
  - `review` is optional, so nothing may be left to it.
  - `close` establishes that the evidence adequately covers the requirements that apply and still holds, without repeating the entire verification of the implementation.
  - `next` already has responsibilities that require consulting specifications, and the rule holds for them.
  - A purely mechanical conversion of the format, as `upgrade` makes, needs no general discovery of requirements.
- **The [Exclusions](#exclusions)** as they stand below.

**Decided by the owner on 2026-12-31, on further investigation.**

- **The uncertainty can lie in the work or in the specification.** Where the `Purpose` is clear and it is unclear whether the work is concerned, such as whether a change handles personal data, the work and the code are looked at. Where the work cannot say yet, the specification stays in view and is reassessed when new information emerges.
- **Into a specification the investigation goes progressively, and it stops for each requirement as soon as applicability or non-applicability is reasonably established.** After title and `Purpose` come the names of the requirements, then the statements of those that could apply.
- **The statement is no hard stopping point** (owner's adjustment). The rule on scope holds for the requirement as a whole, a scenario can establish an agreed boundary that the statement leaves open, and binding references can matter. Where necessary, scenarios and binding references are consulted before a requirement is excluded or the uncertainty is put to the user.
- **Once a requirement applies, everything needed to apply it correctly is considered.**
- A name excludes a requirement only where it reasonably establishes that. `Footprint` in [activities](../../specs/product/skills/activities.md) does not tell a reader that it limits the size of a skill.
- Not taken up: reading every specification in full that title and `Purpose` do not exclude. Hive had recommended the progressive way with the statement as the last level, and the owner removed that limit. Not offered: asking the user whenever the agent is unsure, which `Investigation before a question` in [activities](../../specs/product/skills/activities.md) rules out.

**Decided by the owner on 2026-12-31, on where the first level comes from.**

- **Hive's script prints the first level:** for every living specification its kind, its path, its title and its `Purpose`. Enumerating specifications completely is deterministic work for the script. Assessing relevance remains the agent's responsibility (owner).
- **The discovery each activity needs is preserved.** In particular `explore` and `specify` can leave the technical collection aside by default, so the view can be had for one collection.
- **It works without an active change, and for a change with its deltas and those of its declared prerequisites carried out.** Where a projection is not available, that is made explicit.
- **A specification without a `Purpose`, or outside both collections, is reported** and not passed over silently. This was part of the option as Hive described it.
- **Where the script cannot be run,** the files are read, as `Script that cannot be run` in [activities](../../specs/product/skills/activities.md) says.
- **A complete output does not establish that the agent considered everything correctly.** That, and the context actually consumed, still have to be evaluated (owner). It belongs to the evaluation that `design` works out.
- Not taken up: each activity reading title and `Purpose` from the files, and doing so for now with script support only if the evaluation shows omissions, as the owner decided on 2026-12-31 for the list of requirements without a scenario. Hive recommended the script, because a requirement that was not found leaves no trace, and the pass is the entry to everything that follows in every activity.

**Confirmed by the owner on 2026-12-31, on the second level and on a thin `Purpose`.** Hive assessed the owner's preference and proposed the three points.

- **The names of the requirements are given on demand, for one or several selected specifications together,** in the same state as the first level. The default first level stays title and `Purpose`. Counted on 2026-12-31 in Hive's collection: the `Purpose` sections have 1,303 words, and the 198 requirement names about 1,150 with their IDs, so names by default would nearly double what every activity reads at every start.
- **The discovery stops at the names. What is read after it uses the same effective state** (owner's clarification): a specification is read as it stands with the change and its declared prerequisites carried out, also where only a prerequisite alters it. The projection prints only the specifications the change itself targets today (`Showing the specification with the change carried out` in [Specification tooling](../../specs/product/tooling/specification-tooling.md)), so the living file can be an outdated version of a specification that a prerequisite modifies. Consistent access to the effective content is part of this change. How it is built is left to `design`.
- **No duty to tell the user of a `Purpose` that says little.** A missing one is reported by the script. One that is present and thin costs deeper reading and is corrected when its specification is next written to. It can be mentioned in the report where it made finding notably harder, and nothing is repaired on the way. This gives up that a user learns why finding is expensive in their project unless the agent says so.

**Decided by the owner on 2026-12-31, on work that cannot keep to a living requirement.** Hive proposed the handling, and the owner agreed with two clarifications.

- **No decision, task or code departs from a living requirement that applies,** also not under a delegation and not by stating the departure openly. `Complete design` in [design](../../specs/product/skills/design.md) lets a decision depart openly from the project's guides and earlier decisions. That stays for those and does not extend to a living requirement.
- **A conforming alternative that requires no significant technical decision may be adopted within the authority of the current activity.** Encountering a constraint alone does not make `design` mandatory (owner's clarification).
- **A genuine conflict becomes an open question, by the kind of the requirement:** in `idea.md` for a product requirement, and in `design.md` for a technical one, created for it if the change has none. Only the work that depends on it waits (owner).
- **`design` resolves it where a conforming solution exists.** Where only a changed requirement resolves it, the user is told exactly that.
- **No interim mechanism for changing technical requirements before `technical-requirements-in-design`** (owner). Until `design` writes technical deltas, no Hive activity changes a living technical requirement.
- **A requirement change the user has already explicitly authorized is preserved** (owner's clarification). What remains open is carrying it through into the specification, and the user does not have to decide it again.
- **Where a product requirement and a technical requirement cannot both hold,** the user decides which one is to change. The product side goes through `specify`, and the technical side waits as above. Neither kind outranks the other (owner, 2026-12-30).
- Not offered: a waiver for one change that leaves the requirement as it is. The owner decided on 2026-12-30 that a violated living requirement is a defect unless an authorized decision changes the requirement.
- What it costs: someone who wrote a technical specification by hand and needs an exception is held up in that change until `technical-requirements-in-design` is built. Hive has no technical specification and none in its evaluation fixtures, so only hand-written ones can be affected until then.

**Decided by the owner on 2026-12-31, on the `Purpose` of Hive's own [Specifications](../../specs/product/specifications.md).**

- **This change corrects it.** Its `Purpose` distinguishes what applies to every activity from what applies specifically to activities that write specifications (owner). Today it limits the specification to the latter, although `Intent and implementation` and the scenario `Material ambiguity met during work` bind every activity.
- **The operation builds on the operation of `scenarios-where-they-capture-something` that alters the same `Purpose`,** and the dependency is declared there. This change can be defined, designed and planned now. Building it waits until that change is built and verified, and closing it waits until that change is closed.
- **Correcting a known issue that is directly relevant to this change is consistent with excluding a systematic review of existing `Purpose` sections** (owner). Hive read all 24 `Purpose` sections and compared only this one with its requirements.
- Not taken up: leaving it as a finding for the last step of the initiative or for specification curation. Not offered: moving the two elements into `Activities`, because Hive's activities do not move existing requirements, and a removal with a new addition would lose their IDs.

## How a requirement comes to apply

Moved from [Keeping specifications in view throughout the work](../../ideas/specifications-throughout-the-work/idea.md) on 2026-12-31. Proposed in the discussion of 2026-12-30, not decided.

| Route | Example | What could find it |
| --- | --- | --- |
| The subject of the change | A change about wishlists and the specification of wishlists | Title and `Purpose` |
| What the change builds or handles | A screen and accessibility, personal data and data retention, a view and a rule on who owns state | Only a pass over the whole collection at some level, with a picture of what the change builds |
| A reference | A requirement that incorporates a shared rule | Following references, which the script can do |
| Something that turns up during the work | The implementation reaches into payments | Looking again at that moment |

- A requirement that was not found leaves no trace. A search by words, or a choice of subjects made by the agent, therefore shows nothing about what it missed.
- A pass over every title and `Purpose` establishes that every specification was considered. It does not establish that each judgment about it was right.
- A requirement that reaches further than the `Purpose` of its specification says is misplaced, or the `Purpose` is wrong.
- What a change builds is often not known at the start, so one pass at the start does not cover the second route.

## Exclusions

Confirmed by the owner on 2026-12-31. The first two were decided with the [division into changes](../../ideas/technical-specifications/idea.md#division-into-changes) on 2026-12-30.

- **Large collections.** What gives an agent the first level without reading every `Purpose` for every change, and whether anything carries a level above the specification, stays with the idea [Keeping specifications in view throughout the work](../../ideas/specifications-throughout-the-work/idea.md).
- **What passes from one activity to the next.** Whether what one activity found to apply reaches the next through the change stays with the same idea.
- **Changing a living technical requirement.** Technical deltas, who makes a decision a lasting requirement, the three ways for a new requirement the code departs from, and what the evidence of a change says that brings a requirement whose scope is still empty stay for `technical-requirements-in-design`.
- **No general rule on unrelated defects.** Only a departure from a living requirement is stated for every activity. An unrelated defect of another sort stays as it is today, and keeping one for later is the idea [Keeping an unrelated defect for later](../../ideas/keeping-unrelated-defects/idea.md).
- **No review of existing specifications.** The `Purpose` sections and requirements that exist, Hive's own included, are not gone through.
- **No upgrade support, and nothing is converted.** No file format changes.

## Findings

Read on 2026-12-31 at `5d3ef61`, with the uncommitted work of `scenarios-where-they-capture-something` in the tree.

- **No living requirement says how an activity finds what applies.** `What an activity builds on` in [activities](../../specs/product/skills/activities.md) has an activity read "the living specifications with the deltas of the change and of its declared prerequisites carried out", and does not say which. The instructions read the projection of the change (`plugin/skills/design/SKILL.md`, step 1; `plugin/skills/plan/SKILL.md:90`), "each relevant living specification in full" (`plugin/skills/specify/SKILL.md:110`) and "the living specifications that cover the behavior" (`plugin/skills/fix/SKILL.md`, step 1).
- **No living requirement says what a `Purpose` has to do.** [Specifications](../../specs/product/specifications.md) asks for "a meaningful title in natural language" (`Titles`). The format describes the `Purpose` as "one or two sentences on what the subject is and what the specification is for" (`plugin/docs/specification-format.md`, "Living specifications").
- **The verification rules name the requirements of the change.** `The plan covers the change` in [plan](../../specs/product/skills/plan.md) covers "every requirement and scenario of the change", and its `Purpose` says the same. `The behavior built is the specified behavior` in [implement](../../specs/product/skills/implement.md) builds "what the specifications state with the change carried out".
- **`fix` speaks of behavior.** `A defect is corrected only against established behavior` in [fix](../../specs/product/skills/fix.md) establishes "what the software is expected to do", and hands a defect over where "the correction would change specified behavior".
- **`design` lets a decision depart openly from what the project established.** `Complete design` in [design](../../specs/product/skills/design.md) accepts a decision that "agrees with the project's guides and earlier decisions or departs from them openly". `Governed by the project` names "a guide, a convention, an earlier decision or an established constraint" and no living technical requirement.
- **Only `implement` has a rule for an unrelated defect** in the living specifications (`Unrelated defect`). The instructions of `specify`, `design` and `plan` say to mention one without recording or correcting it.
- **Two requirements that bind every activity stand in a specification whose `Purpose` limits it to activities that write specifications:** `Intent and implementation` and the scenario `Material ambiguity met during work` in [Specifications](../../specs/product/specifications.md), whose `Purpose` says "It holds for every activity that writes specifications". An activity that finds specifications by their `Purpose` and writes none would have reason to leave it aside. The owner decided on 2026-12-31 that this change corrects it, see [Scope](#scope).
- **Hive has no technical specification.** `specs/technical/` does not exist, and no evaluation fixture holds one (`find evals -path '*specs/technical*'` found nothing). The script's commands are `status`, `assign`, `validate`, `project`, `consolidate`, `related`, `withdraw` and `upgrade`. None of them gives a view of the living collection as a whole. `related <ID>` resolves the references of one element.
- **The size of Hive's collection,** counted on 2026-12-30 and recorded in the idea: 24 specifications and about 67,000 words, of which the `Purpose` sections have about 1,300 and the requirement titles about 1,100.
- **Almost no room in four skills' budgets.** `scenarios-where-they-capture-something` measured the bytes left before the first action on 2026-12-31, before its own edits: `implement` 0, `bootstrap` 5, `migrate` 22, `plan` 44, `specify` 6,546 (its `design.md`, `Findings`). Not measured again here. This change adds to what several skills say.
- **Sentences in the skills that speak of specifications as behavior only** were listed when `distinguish-product-and-technical-specifications` was built, in the idea [technical specifications](../../ideas/technical-specifications/idea.md#what-change-1-left-for-steps-3-to-5), for this change and for `technical-requirements-in-design`. The list stays there, because both changes use it. Its line numbers are those of 2026-12-31 and have moved since.
- **`scenarios-where-they-capture-something` is being built in the same tree.** Its deltas alter [Specifications](../../specs/product/specifications.md), [Evaluation coverage](../../specs/product/tooling/evaluation-coverage.md) and [Specification tooling](../../specs/product/tooling/specification-tooling.md), and its work edits the instructions of `specify`, `plan`, `implement`, `bootstrap` and `migrate`, the format and the script. It says in its `idea.md` that which evidence establishes conformance where no automated check exists "stays an open question" of the idea technical specifications.

## Open Questions

None
