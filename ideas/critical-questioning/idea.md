# Critical questioning in Hive

## What and why

The owner wants Hive to help users sharpen their thinking by challenging the reasoning behind consequential decisions. In the owner's experience, Hive can feel like working through a list of questions. What made Matt Pocock's `grilling` skill useful was the follow-up that made the owner stop and think about something they had taken for granted.

Keep critical questioning within the activities, as [Hive's original design](../../docs/design/skills.md) intended. Wherever the product is up for discussion, examine whether the user's reasoning supports the outcome they want. Technical choices, planning and the way a defect is corrected can deserve the same scrutiny. The owner explicitly includes planning and expects a lighter touch during implementation. The user keeps the final say.

The proposed test for following up is whether the answer leaves a premise that could change the decision or its consequences. Check what the project can settle first. Bring the strongest remaining doubt back to the user in a concrete situation. Let their answer change the recommendation, including when it shows that Hive's objection was wrong. Once the user understands and accepts a trade-off, further pressure needs a new reason.

## What a useful follow-up can uncover

Suppose a user wants a deadline on every task because deadlines make people more productive. Asked what leads them to believe this, they say they work faster when they have a deadline. That explains why they value deadlines. It leaves open what people will enter for work that has no due date.

If the user expects people to pick arbitrary dates, the next question could be “How would someone looking at tomorrow's tasks tell which ones really have to be done tomorrow?” The answer might change the rule or reveal that the real problem is forgotten work. Asking whether subtasks also need deadlines would miss that opportunity.

The same applies to a plan. A user wants to remove an old import format as soon as the new exporter ships because both tools ship together. Even if that is true, customers may still have files from last week. If the project cannot settle this, ask “What happens when a customer needs to restore a file exported before the update?” The answer could change the order of work or expose a missing product decision about compatibility.

## Where critical questioning helps

This assessment covers the thirteen current skills. The depth depends on what is at stake in the particular conversation. The examples illustrate when a follow-up would help. They are not a checklist to put to the user.

| Activity | When to pursue the reasoning | Where to stop |
| --- | --- | --- |
| [explore](../../specs/product/skills/explore.md) | Probe the need, who experiences it and why the preferred solution would help. What observation would change the user's mind? | When the user can judge whether to pursue the idea. |
| [specify](../../specs/product/skills/specify.md) | Test a proposed rule against its purpose and the people who bear its costs. Follow an answer into cases where the rule defeats that purpose. | Respect an informed choice. The current limit on pressing an objection needs a decision below. |
| [design](../../specs/product/skills/design.md) | Challenge the assumptions that favor a technical choice. Would the choice still work if a dependency failed halfway through or a change had to be reversed? | Leave routine details to engineering judgment. Send questions about intended behavior to product definition. |
| [plan](../../specs/product/skills/plan.md) | Challenge prerequisites, ordering, unsafe intermediate states and whether the proposed checks could miss the failure that matters. Follow the consequences through dependent tasks. | Resolve ordinary task breakdown directly. Surface missing product or design decisions where they belong. |
| [fix](../../specs/product/skills/fix.md) | Test a proposed cause and remedy against all reported conditions. Would suppressing a duplicate notification leave two bookings in storage? Ask about missing observations when they distinguish explanations. | Investigate what can be reproduced. Hand over when a correction needs new behavior or a significant design decision. |
| [review](../../specs/product/skills/review.md) | When settling a finding, examine the reason for dismissing or deferring it. If the user says the case cannot occur, compare that claim with how the case can arise. | Withdraw an objection disproved by evidence. Respect the user's timing while keeping confirmed gaps visible. |
| [improve](../../specs/product/skills/improve.md) | Challenge whether a proposed lasting rule would prevent a repeat. Would clearer guidance help if the existing guidance was never found? | Stop when the cause and a proportionate response are clear, including when no change is warranted. |
| [implement](../../specs/product/skills/implement.md) | Follow up selectively when code, tests or an observation undermine an agreed premise, or a requested shortcut would leave a result unverified. | Continue independent work. Return unresolved decisions to the responsible activity and leave settled work alone. |
| [bootstrap](../../specs/product/skills/bootstrap.md) | When evidence conflicts, test whether the behavior people describe is intended, a workaround or a defect. | Establish existing intent. A new product choice belongs in product definition. |
| [close](../../specs/product/skills/close.md) | Probe a consequential misunderstanding about what would be kept or lost, such as discarding a change while retaining its new behavior. | Apply the closing checks directly. An informed choice does not need another debate. |
| [migrate](../../specs/product/skills/migrate.md) | Clarify conflicting authority or a reading that would silently drop an exception. | Preserve the source's meaning. A routine conversion needs no product discussion. |
| [upgrade](../../specs/product/skills/upgrade.md) | Clarify a genuinely ambiguous reference if the proposed target would point readers to a different rule. | Preserve meaning. A clear format conversion or its approval is no occasion to debate the rule itself. |
| [next](../../specs/product/skills/next.md) | Usually no sustained questioning. Clarify intent when it changes the route, such as restoring existing behavior versus requesting new behavior. | Once the right activity is clear, leave the substantive discussion there. |

The [boundaries between activities](../../specs/product/skills/activities.md) still matter. A skill can expose a decision without taking it over. When the user answers on the spot, the responsible activity still has to carry the answer through.

## Where Hive stands

- [Explore](../../specs/product/skills/explore.md) already calls for examining a favored approach and what could make it fail. The [shared rules for questions](../../specs/product/skills/activities.md) require following each answer through to its consequences. Neither requirement by itself shows how far an agent will pursue a weak premise in a reply.
- [Specify](../../specs/product/skills/specify.md) explicitly limits one kind of objection. When reading back a request, a colleague who sees a problem for the people affected explains it without pressing it. A change to that boundary needs a product decision. The change `revise-specify-working-method`, closed on 2026-12-30, kept the agreed behavior.

## What would show an improvement

In [open-ended-need](../../evals/explore/skill/evals.json), the user accepts the first objection to an automatic handover. In [Batch 8](../../evals/results.md#batch-8-interaction-quality-d65-2026-12-11-claude-opus-55), the agent pointed out that the app cannot tell when a club organizer is tired of the role. The case leaves persistence untested.

Try a conversation where the user defends a preferred solution with a plausible but weak reason. Look for a follow-up that uses the answer to expose a consequence the user has yet to consider. Repeating the objection or moving straight to details would miss it. Compare with a user who supplies convincing evidence or knowingly accepts the trade-off. Continuing to argue then would waste their time. A better decision can still be the original one.

Test the differences between activities too. For example, let the same compatibility assumption surface during planning and later through a failing import in implementation. Check whether the agent challenges the plan, follows the new evidence during implementation and leaves the product choice with the user. Include a straightforward upgrade where extra questioning would be a regression.

## Open Questions

- What makes a premise important enough to pursue after the first answer, and how can Hive tell when the user has considered the consequence and wants to move on?
- In `specify`, when would a follow-up clarify the basis of an explicit decision, and when would it press an objection the user has already heard?
- Which parts of the proposed approach belong in the shared rules for questions, and where does an activity need guidance of its own?
