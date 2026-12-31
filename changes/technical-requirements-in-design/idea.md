# Technical requirements in design

## What and why

Keep the technical properties later work must preserve without freezing ordinary implementation choices. Change 4 of [Technical specifications](../../ideas/technical-specifications/idea.md#division-into-changes).

## Scope

Taken up on 2026-12-31. Changes 1 and 2 are closed. The shared rules on authority, discrepancies and evidence apply to both kinds. The regular change carries both sets of deltas together to closing. The [activity model](../../ideas/technical-specifications/idea.md#what-the-distinction-does-in-each-activity) and the [evaluation outcomes](../../ideas/technical-specifications/idea.md#what-would-show-an-improvement) apply. Show the fourth outcome end to end once changes 3 and 4 are built, including deliberate replacement and later work that preserves unaffected product intent.

### Authority to change a requirement

**Decided by the owner on 2026-12-30, together with the classification of requirements,** which the change `distinguish-product-and-technical-specifications` took up. It is a separate concern from what a requirement defines.

- **Authority to change is a separate concern, with one principle for both kinds:** a general delegation of decisions operates within the established requirements. Modifying or removing an established requirement needs an authorization that covers that modification.

What this brings along, and one reading of it:

- The principle on delegation was not explicit in the specifications read on 2026-12-30. For product specifications it sharpens "Each activity decides only what is its own" in [activities](../../specs/product/skills/activities.md#requirement-each-activity-decides-only-what-is-its-own-req-gme1zcj4rab1). It reaches beyond this idea, as a change to the rules all activities share.
- It includes a modification that follows necessarily from something the user decided, provided no additional decision is required (owner, 2026-12-30). `specify` relies on that when it changes a requirement or scenario that the agreed behavior makes untrue.
- Neither kind outranks the other (owner, 2026-12-30). Where a product requirement and a technical requirement cannot both hold, only an authorized modification of one of them resolves it.

**What the existing principles say about the authority to change a requirement.** Read on 2026-12-30.

- An established constraint binds every activity, "and none asks about it or decides it again" ([Each activity decides only what is its own](../../specs/product/skills/activities.md#requirement-each-activity-decides-only-what-is-its-own-req-gme1zcj4rab1)). A living technical requirement is project knowledge of that kind.
- Something counts as decided only by the user's decision, the project's knowledge, a necessary consequence or a delegation, and "a delegation of one kind of decision does not cover another kind" (the same requirement).
- A change that conflicts with the rationale of a requirement is made visible, and a rationale does not disappear silently ([Changing a requirement that has a rationale](../../specs/product/specifications.md#requirement-changing-a-requirement-that-has-a-rationale-req-078tyc1k3g4y)). A rationale such as "required by the customer's contract" would therefore surface when a design proposes another framework.
- Hive knows one authority, the user. It does not model a customer's side and a team's side, and the personas hold no authority.
- Not stated anywhere: whether a delegation of technical decisions for one change covers modifying or removing an established technical requirement, or only deciding within them.

### Requirement or decision

**Decided by the owner on 2026-12-30.** The requirement is the fundamental unit of both product and technical specifications.

- `design.md` remains the temporary record of technical decision-making: the context, the alternatives and what concerns only this change.
- A technical decision may produce no lasting technical requirement, one, or several.
- A consequence that binds becomes a requirement in its own right.
- An established reason with lasting value is preserved through the existing rationale mechanism. A rejected alternative that is likely to be proposed again can be such a reason.
- The existing safeguards against losing lasting knowledge at closing still apply.

Not taken up: a decision record as the lasting unit, as an ADR is, and a combined unit with fixed parts for consequences and verification. A delta can modify what holds, and cannot sensibly modify the fact that something was decided.

**Which activity writes technical deltas (decided by the owner on 2026-12-30).** For regular changes `specify` owns product deltas and `design` owns technical deltas. `bootstrap` and `migrate` are discussed separately.

- **Applying an existing technical requirement does not make `design` mandatory.** `design` is needed when technical deltas have to be created or modified, or when significant technical decisions are required under the existing rules. The first sentence was taken up by `apply-requirements-throughout-the-work`.
- **Constraints that are already established are carried forward** without asking the user to decide them again.
- **Hive's flexible activity model is preserved.** Whether the user has to switch activities by hand stays with [Carry decisions across activities](../../ideas/decisions-across-activities/idea.md).

The table records the original proposal agreed on 2026-12-30. The decisions below refine it.

| Activity | Technical deltas | What carries it today, and what would change |
| --- | --- | --- |
| `explore`, `specify` | None. A technical constraint the user states is recorded in `idea.md` as established | `design` carries through a lasting obligation within its authorized scope, without deciding it again |
| `design` | Creates and modifies them, in `specs/technical/` of the change. The part of a decision that holds beyond the change becomes a requirement, and `design.md` keeps the context, the alternatives and what concerns only this change | Replaces "Decision that later work has to know" in [design](../../specs/product/skills/design.md), which names where in the project's knowledge a lasting decision would belong and writes it there with the user's approval |
| `plan`, `implement` | None. A technical delta that cannot be met or has to change goes back to `design` as a question | Mirrors "Delta that no longer fits" in [implement](../../specs/product/skills/implement.md), which sends a product delta back to `specify` |
| `review`, `fix` | None. A correction that would change a technical requirement is handed over as a change | `fix`, "Expected behavior unclear, or the correction changes specified behavior" |
| `close` | Consolidates them and adjusts none. A binding technical constraint in `design.md` that no delta holds is a gap that goes back to `design` | Today closing preserves it in the project's own documents. "Behavior outside the specifications" in [close](../../specs/product/skills/close.md) is the model for a product gap |
| `improve` | None. A finding that calls for a lasting technical rule becomes a change | Today it can improve the project's knowledge directly, with approval. That stays for what is not a technical requirement, such as rules of conduct |
| `bootstrap`, `migrate` | Proposed under [Beside the project's own documents and agent instructions](../../ideas/technical-specifications/idea.md#beside-the-projects-own-documents-and-agent-instructions) | |
| `upgrade` | Converts the format only | |

- **Why `design` and not the activity in which a rule comes up.** Wording a technical requirement means taking it to the existing code, where discrepancies show ([Intent and implementation](#intent-and-implementation)), checking it against the technical requirements that stand, and stating its scope. That is the working method of `design`.
- **Why not closing.** The deltas have to exist before the change is built, so that it is built and verified against them. Closing adjusts no delta today.
- **What it costs.** A change in which the user states a new technical constraint that is to last needs a technical delta, and so `design`, also when nothing else is to be decided there.

**Who makes a technical decision a lasting requirement (decided by the owner on 2026-12-30).**

- **Selecting candidates (owner, 2026-12-31).** Anders asks what later work should be prevented from changing and why. Propose the narrowest obligation that fully preserves the intended technical property and leaves unrelated choices free. Architectural consistency or standardization on a technology or a particular library can itself be the interest. Generalizing away that choice would lose intent. With no meaningful interest beyond this change, propose nothing. Permanence and scope remain separate decisions.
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

### Intent and implementation

**Two situations (owner, 2026-12-30).**

1. **A newly proposed requirement conflicts with the existing implementation.** Hive informs the user, and they discuss whether to address the discrepancies within the current change, to introduce the requirement through a separate migration change, or to establish an explicitly narrower scope first.
2. **An existing living requirement is violated.** This is a defect, unless an authorized decision changes the requirement. Hive offers appropriate remediation and does not silently expand the current change.

Change 3 covers the second situation. For the first, the owner agreed to the three ways and the empty scope on 2026-12-30. The table records the proposal of that day. The decisions below settle how it applies in regular changes.

| Situation | Where it comes up | What carries it today | What is new |
| --- | --- | --- | --- |
| A new requirement meets existing code that departs from it | Where the requirement is proposed and taken to the existing code: `design` for a technical one, `specify` for a product one | For existing behavior, `bootstrap` already allows exclusion where truthful or a blocking discrepancy ([Intended behavior established, software differs](../../specs/product/skills/bootstrap.md#scenario-intended-behavior-established-software-differs-scn-5kvn7regxm1d)) | One rule for every activity that proposes a requirement, of either kind, in place of a rule that only `bootstrap` has |
| A further discrepancy with the new requirement shows while the change is built | `implement` | It affects the change, so it is not incidental (D55, third point): a finding in the change, and the task stays open | Nothing. The user chooses among the same three ways |

- **The three ways of the first situation each leave a record where Hive keeps records:** tasks of the current change, a change or idea of its own, or the scope stated in the requirement.
- **Closing stays as it is.** A change that brings a requirement is consolidated when, within the scope the requirement states, the change was built and verified. That is a condition for establishing a requirement, not a claim that the software meets every living requirement afterwards.

**Decided by the owner on 2026-12-30.**

- A newly introduced requirement that the existing code departs from is handled in one of the three ways above. A change is not consolidated with known discrepancies within the agreed scope of a requirement it brings.
- A way that was considered and is not offered: establish the requirement in its full scope and close with the known discrepancies left for later. `bootstrap` does not offer it for behavior either: there a discrepancy that stays in the requirement blocks closing.
- **Reach of the shared rule (owner, 2026-12-31).** The three ways hold where an activity proposes a new or changed obligation. `bootstrap` keeps its existing rule where it establishes intent that existed before: the user excludes the behavior where what remains is still true, or the discrepancy blocks closing ([Intended behavior established, software differs](../../specs/product/skills/bootstrap.md#scenario-intended-behavior-established-software-differs-scn-5kvn7regxm1d)). Extending `bootstrap` stays with change 6. This narrows "One rule for every activity that proposes a requirement" in the table above, which recorded the proposal of 2026-12-30.
- **Empty scope.** The evidence of a change says what lay within the scope of a requirement and what was examined. Where nothing lay within it, it says so, and reports no conformance. The first later change that puts something into the scope has to show conformance, by the rule that the requirements that apply are considered whenever work affects them. Change 3 covers that first use and verification of applicable living requirements the change did not write.

### Independent product completion

Decided by the owner on 2026-12-31. Product definition can finish, including on reopening, once all product decisions are settled and the full resulting product specifications have been checked for completeness and consistency. Every remaining problem must be demonstrably technical and handed to design. Unclear responsibility or an incomplete product check keeps product definition open. A missing projection cannot excuse an incomplete check. Design must validate the entire change successfully before completion. How to make the full check possible is for design.

### What the tooling shows of a change that does not fit

Decided by the owner. On 2026-12-31 in `design` the owner chose to make the full check possible through Hive's script (choice A in `design.md`, "Reuse the calculation and separate inspection from validation"). `plan` found the same day that this is behavior [Specification tooling](../../specs/product/tooling/specification-tooling.md) has to hold. The owner then confirmed the observable behavior `design.md` proposes and asked that the state before the change and the specifications the change does not target stay reliably available.

- **Nothing is shown as carried out.** While a delta of the change does not fit, no specification is printed as standing with the change carried out, also not one whose own delta has no problem. Until now such a specification was printed as carried out, and asked for alone it ended with status 0.
- **Inspection only.** Where it is established that no problem bears on the product specifications, the product specifications the change targets are printed in full as the change leaves them, marked as shown for inspection only. The problems are reported and the status is 1. Examples: a technical specification still refers to a product element the change removes, or a technical operation no longer matches its starting point.
- **Withheld otherwise.** Where that is not established, nothing the change targets is printed. Examples: a product operation is not carried out, a product reference leads to nothing, a delta in the technical collection targets a product element, or the bearing of a problem is not known. One specification asked for alone gets the answer of the whole change.
- **Inspection establishes nothing else.** Validation, consolidation and the overview stay as they are.
- **The state before the change and untargeted specifications** are answered the same whether or not the deltas of the change fit.

How the owner's words were read. The owner agreed with all four readings on 2026-12-31:

- "Removals identified" in `design.md` is read as: a specification the change removes is named as removed. A removed requirement or scenario shows by its absence from the full text.
- `design.md` speaks of the product result only. Technical specifications the change targets are therefore not printed while it does not fit, neither as carried out nor for inspection.
- A reference in a product specification that leads to nothing withholds the result, because `design.md` lets only a reference "confined to a technical holder" pass. The owner added: the existing treatment of unrelated reference errors that were there before is preserved. Such a reference does not keep a change from fitting today and is reported when the whole collection is checked, so it withholds nothing either.
- "Reliable access to prior specifications" is read as: the state before the change is printed also for a specification whose own delta has a problem. Today the script withholds it there (`design.md`, `Findings`, "Product result withheld"), which would show the result for inspection and refuse the state it came from. That state was in no specification until now.

**A reference in the `Reason` of a product removal that leads to nothing (owner, 2026-12-31, on a finding of `plan`).** It keeps the change from fitting, as `Reference in the reason of a removal` in Specification tooling says. The reason is part of the delta and of no resulting product specification, so the problem alters no product text and nothing a reference in a product specification leads to. The owner agreed with that reading of `Problems that leave the product specifications untouched`: the product result is shown for inspection where the resulting product text is reliably established, the validation failure stays, and the status is 1. Inspection alone does not permit product completion: `Deltas fit` decides that as for every other problem. The delta needed no change for this.

In `specify`, the scenario this change added as `Product projection withheld for a technical reference` becomes `Product result shown for inspection only`: the skill checks the result the tooling shows, and a withheld result excuses no part of the check.

### Design when technical choices are settled

Decided by the owner on 2026-12-31. A regular change requiring technical deltas always requires design and `design.md`. Keep the record proportional. Even if every choice is settled, later work must be able to recover what was examined in the existing implementation and the relevant results. An open questions section with `None` alone is insufficient. The deltas alone define the technical requirements. Applying existing requirements by itself still needs no design.

### Verification follows the change in meaning

Decided by the owner on 2026-12-31 for both kinds. Verify each new or changed obligation everywhere it applies, including changes through scenarios and binding references, as well as all direct and indirect effects of the implementation. An editorial change alone adds no implementation verification. Assess the actual consequences of relaxations and removals and the obligations that remain. Where the affected scope cannot reliably be narrowed, verify the whole potentially affected scope.

### Separate migration

Decided by the owner on 2026-12-31. For an independent migration the user chooses an idea for later or a separate change now. Either preserves decisions already made, their intended scope, established rationale and known discrepancies. The current change may follow the intended architecture where compatible with existing requirements. The migration establishes no living requirement before consolidation. Actual reliance on the migration requires a declared dependency on a change.

### Implementation on discard

Decided by the owner on 2026-12-31. Assess the implementation that would remain and its direct and indirect effects against the remaining product and technical requirements. Keep the safeguard against unspecified product behavior. The user may agree to keep compatible technical improvements without binding later changes. If compatibility is unproven or the implementation conflicts, retain it through a regular change or remove it with authorization and verify the reversal. Discard establishes no requirement.

### Independently binding constraints on discard

Decided by the owner on 2026-12-31. Preserve only constraints already established independently that remain binding if the proposal is abandoned. With the user's approval, retain an otherwise lost constraint in a suitable project resource. If none fits, ask where to retain it. Discard waits for preservation or explicit withdrawal of the constraint itself. This cannot establish a new technical requirement. The migration mechanism belongs to change 5.

## Exclusions

- Transferring existing authoritative sources, the upgrade offer, establishing technical intent from evidence and converting Hive’s own rules belong to steps 5 to 7. Existing project constraints continue to bind until transferred.
- The shared format, scenario rules and discovery of applicable requirements come from steps 1 to 3. No new requirement status or baseline of violations. Curation, incremental consolidation and switching activities automatically stay separate.

## Findings

Recorded on 2026-12-31, when `apply-requirements-throughout-the-work` was defined. Its `idea.md` has the decisions.

- **Two scenarios describe the time before `design` writes technical deltas** and have to change with step 4: `Conflict that only a changed requirement resolves` and `Change to a requirement that the user has authorized`, which that change adds to [activities](../../specs/product/skills/activities.md). Until then a conflict that only a changed technical requirement resolves stays an open question in `design.md`, and a change the user already authorized is kept and only waits to be carried through. The owner decided against an interim mechanism.
- **Evidence for a requirement whose scope is still empty** was excluded there and stays for step 4, with the three ways. That the first later change shows conformance is part of change 3.
- **The effective content of a specification** that only a prerequisite alters becomes available through the script with change 3, also for technical specifications.

- Preserving established product behavior requires no product delta under [Change without a behavioral change](../../specs/product/skills/specify.md#scenario-change-without-a-behavioral-change-scn-38hfzn7jnf38). Its wording rules out any delta today.
- [Deltas fit](../../specs/product/skills/specify.md#scenario-deltas-fit-scn-h2yjm03n4bsk) requires every delta to validate at product completion. [Delta that no longer fits](../../specs/product/skills/design.md#scenario-delta-that-no-longer-fits-scn-98q1yn719y3j) sends every failure back to product definition. Removing a product element referenced by a technical requirement can prevent validation until design changes the reference. [Operation of the same change](../../specs/product/tooling/specification-tooling.md#scenario-operation-of-the-same-change-scn-1cq2m9php822) rules out declaring an internal dependency with the mechanism for pending changes.

- Reproduced on 2026-12-31 with the working tree of change 3. In a temporary project, remove one of two product requirements by delta while a living technical statement still cites it. After `assign`, `project` reports “no projected state” for the product specification. [check_removed](../../plugin/scripts/hive.py#L1566) attaches the problem to the operation removing the target and [cmd_project](../../plugin/scripts/hive.py#L2419) withholds the result. The file named in the error alone cannot decide responsibility.

## Open Questions

None
