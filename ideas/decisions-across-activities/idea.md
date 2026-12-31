# Carry decisions across activities

## What and why

When a decision made during one activity affects earlier or later work, the owner wants Hive to keep the affected documents in sync without making the user switch skills just to carry the decision over. For example, could `design` do the part of `specify` needed to update a requirement, check its consequences and continue the design in the same conversation?

The owner raised this on 2026-12-22 while working on `identify-specification-elements` and recalled a smoother experience with OpenSpec. Explore this separately after that change. The mechanism and the limits of each activity's authority are open.

## What happened in Hive

During design, the owner agreed that a change touching an incomplete migration unit must wait while independent changes can proceed ([D134](../../docs/design/decisions.md#d134-a-migration-unit-that-stands-only-in-part-holds-up-what-touches-it-and-nothing-else-2026-12-22)). The design discussion had settled that rule. The handover back to `specify` still had to request the corresponding scenarios. A different question was genuinely open at the same handover. What may Hive do with the user's permission to finish or undo a partially written migration?

Today [design](../../specs/product/skills/design.md#requirement-behavior-stays-with-product-definition-req-t22x173vmr6c) can record the user's answer alongside the question in `idea.md`. The [shared rules](../../specs/product/skills/activities.md#requirement-moving-between-activities-req-eszd2a8r177x) allow the user to continue in the same session. The user still has to start the responsible activity to update the deltas and then return to design. The [existing design case](../../evals/design/skill/evals.json) `behavior-arising-in-design` expects that handover even when the user answers immediately.

## What a better workflow must preserve

[D54](../../docs/design/decisions.md#d54-agreed-behavior-is-in-the-specifications-2026-12-10) records cases where agreed rules disappeared at closing because they never reached the specifications. Any shorter route should still put agreed behavior in the change's deltas, check the product definition for completeness and consistency, and leave genuine questions open. Delegating technical decisions gives no authority to choose product behavior.

Follow the effect in both directions. A planning constraint may call an earlier design decision into question. A revised requirement may invalidate a design choice, a task or its verification evidence. Preserve unaffected work as [D49](../../docs/design/decisions.md#d49-a-changed-artifact-and-the-work-built-on-it-2026-12-09) requires. A fresh session should be able to tell what changed, which checks still hold and where to continue.

## Open Questions

- When can the current activity update another activity's documents directly, and when does the user need to involve a different decision-maker or start another activity?
- Could the current activity reuse the relevant parts of the responsible skill, including its checks, without duplicating instructions or requiring a round trip through two commands?
- How should Hive distinguish an unanswered question from an agreed answer that still needs to be written or checked? Who may mark that work complete?
- Using the two migration examples above, can Hive reduce handovers while still catching a missing scenario, an unauthorized decision and evidence invalidated by a later change?
