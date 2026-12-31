# Let the lead speak and set colleagues' contributions and examples apart

## What and why

In a Codex conversation led by Priya, the reply reported in the third person what Priya recommended. The owner expects to be talking directly to Priya throughout the activity. She explains the situation, asks questions, weighs objections and gives her own advice in the ordinary text of the conversation. Putting her reported recommendation in a box would leave the same problem.

When a colleague raises an objection, the reader should see that person's name, role and contribution in a separate block where it matters. The lead then says how the objection affects the advice. The owner likes the way Claude Code sets contributions apart and wants that distinction in Codex too. Standalone examples should have their own visible boundaries in both clients. The appearance and implementation are open.

This concerns all seven activities with a lead. Priya leads `explore`, `specify` and `bootstrap`, Anders leads `design`, and Diego leads `plan`, `implement` and `fix`. The other six activities have no lead. The idea leaves those assignments alone.

## A possible reading experience

I would keep cancelled bookings in the history so support can answer questions about them.

> **Cora (Customer)**
>
> If I see a booking in my list for tomorrow, I might think I still have the room.

That risk changes where I would show the booking. I would keep it in the history, clearly marked as cancelled, and leave it out of upcoming bookings.

> **Example**
>
> Jo cancels a room on Monday. On Friday she calls to check that it went through. With a history, support can tell her when she cancelled. Without it, they can only see that she has no booking.

Should we keep cancelled bookings in the history only?

## What Hive already does

[The lead's own words](../../specs/product/skills/activities.md#scenario-the-leads-own-words-scn-gst1gdjn6yga) leaves ordinary prose unsigned. It also requires the lead's name and role when the lead's contribution stands by itself alongside other personas' contributions. [Specify](../../plugin/skills/specify/SKILL.md) and [design](../../plugin/skills/design/SKILL.md) illustrate both forms. Neither requires a narrator to report the lead's own advice. The owner's preference is for the lead to keep speaking directly even when a colleague objects. The example above shows the lead responding in the flow of the conversation.

[Conversation rendering](../../specs/product/presentation/conversation.md#requirement-without-the-presentation-req-fxb9v33z4hwx) leaves contributions in Codex as the model wrote them. Even in Claude Code, [a sentence about a persona](../../specs/product/presentation/conversation.md#scenario-a-sentence-about-a-persona-scn-r99xzarg3mbn) stays ordinary text. The [parser](../../plugin/claude-code/reply.ts) distinguishes a direct contribution from a sentence reporting what someone recommends. The owner's Codex example used the latter form.

The [earlier investigation](../../docs/research/13-visual-presentation/1-investigation/research/codex-capabilities.md) covered a particular Codex version. What works in each current client remains to be checked. The [existing presentation decisions](../../docs/design/presentation.md) rule out instructions added solely for rendering. The text should make sense on its own, and a contribution still belongs [where it affects the decision](../../specs/product/skills/activities.md#scenario-where-a-contribution-stands-scn-xbv14cnjnbmz).

[How distinct each persona sounds](../persona-performance/idea.md), [when to include a simple example](../examples-in-decisions/idea.md) and [whether to emphasize a recommendation in Claude Code](../communication-quality/idea.md) are related questions.

## Open Questions

- Does the lead ever need a separately attributed contribution alongside colleagues, or can the lead always answer them in the ordinary text? Removing the existing attribution requirement for a separate contribution would change the specification.
- How can both clients make a colleague's contribution easy to spot while keeping a passing mention of a persona in the surrounding text?
- How can both clients distinguish a standalone example from advice, including when a persona gives the example within a recommendation?
