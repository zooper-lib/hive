# Optional emphasis of a recommendation in Claude Code

## What and why

This is Phase 5b. A reply that is clear as plain text could be made easier to scan in Claude Code, for example with a bar beside a recommendation like the bars beside persona contributions.

Until 2026-12-25 this idea held all of Phase 5. On that day the owner took up Phase 5a, communication quality in every agent and client, as the change `readable-communication`. That change was closed on 2026-12-26: its requirements are in the [specification of the activities](../../specs/product/skills/activities.md), and what it left open is in [communication-follow-up](../communication-follow-up/idea.md). What concerns only the emphasis in Claude Code stayed here.

## Decided by the owner on 2026-12-25

- **5b stays an idea until actual replies from 5a exist.** It remains part of Phase 5. Its feasibility and scope are assessed from the results of 5a.
- **5a stands on its own.** Communication has to work in every supported agent and client without visual enhancements, and no output convention that exists for rendering influences the product definition of 5a.
- **A visual enhancement consumes reliable information that is already there.** The renderer never infers what a passage means from its wording, and no responsibility of the model and no output convention is introduced solely so that something can be drawn.
- **The visual direction is professional and restrained.**

## Preferred visual direction

For persona contributions, keep the existing individual bar colours, emphasize the name and give the role less visual weight. For a recommendation, the owner prefers one muted green bar with the responsible persona named where applicable. A second bar in the persona's colour would compete with it. Keep both the speaker and the purpose clear without colour, icons or extra decoration.

The muted green bar is a preferred direction. Whether it is feasible and whether a recommendation can be recognized reliably are open.

## Proposed work

The example meant below is the refund example, ["Who receives the refund receipt?"](#the-refund-example), adapted from the [communication guide](../../docs/communication.md#what-an-informed-choice-looks-like). In it Cora's and Tilda's contributions are quoted paragraphs that start with `**Cora (Customer):**` and `**Tilda (Tester):**`, and the recommendation is a quote of two paragraphs under the heading `**Recommendation · Priya (Product Owner)**`: the recommendation, then the condition that remains open.

- **5b. Optional emphasis in Claude Code.** In the example, keep Cora's and Tilda's existing persona bars and try a separate muted green bar spanning Priya's recommendation and its condition. Keep the attribution legible. Compare the result in the terminal, desktop app and VS Code with the plain reply. Check narrow widths, light and dark themes, and what the user sees if rendering fails.

The owner preferred the muted green bar in the example. No output syntax or renderer change was decided. The existing [reply parser](../../plugin/claude-code/reply.ts) and [renderer](../../plugin/claude-code/conversation.tsx) are candidates for reuse. The renderer may use reliable information already available to it. It must never guess from wording or require instructions or markers solely for display. A quoted past recommendation could have exactly the heading shown above. The example gives no reliable recognition rule. Where the distinction is uncertain, leave the reply as it would appear without the new bar.

## The refund example

An illustration kept from the change `readable-communication`. The owner preferred a restrained layout with clear headings, space between alternatives and no decorative icons. It is no skill run and no fixed reply format.

### Who receives the refund receipt?

Support staff can now request refunds for customers. Today the receipt goes to the requester. If Sam in support submits a request for Maya, the email goes to Sam.

> **Cora (Customer):** Imagine you're Maya. Sam has just promised you a refund. You hang up, and there's nothing in your inbox. If you need to call back tomorrow, what can you show the next person you speak to?

Maya needs a record she can keep. Sam needs to know whether the request went through. The support screen may already cover Sam's need.

**A. Only the customer**

Maya gets the receipt. Sam sees the result on the support screen but has to open the request again to answer a later question.

> **Tilda (Tester):** If the call drops before Sam sees the result, Sam needs to find out whether the refund went through before trying again.

> **Recommendation · Priya (Product Owner)**
>
> I would send the receipt only to Maya. She gets a record without another copy of her details going to the support inbox.
>
> **One condition remains open.** As Tilda pointed out, Sam needs to find the request again after a dropped call. We still need to check whether the support screen allows that. If it doesn't, I would reconsider A and look at a separate status message for support.

**B. Both the customer and support**

Maya and Sam each get a receipt. Sam can check the email after a dropped call. The support inbox also holds a copy of Maya's details.

**C. Only support**

The existing rule stays in place. Sam gets the email. Maya has to ask for a record of her refund.

**Who should receive the receipt when support acts for a customer?** This choice covers the recipients only. The email content stays the same.

## How appearance is checked

- **Check appearance separately.** A rendering test can establish that the text survives intact. Inspect the result in the actual clients as proposed in 5b. A visible persona bar alone says nothing about whether the contribution changed the advice.

## What was found

Read on 2026-12-25, in the working tree of that day:

- **The parser recognizes a contribution only where a block starts with `Name (Role):`,** plain or bold, with the name and role of a Hive persona. `Recommendation · Priya (Product Owner)` does not start that way and has no colon after the role, so it is drawn as written.
- **A contribution ends with its block.** A second paragraph, such as the condition of the recommendation, is attributed to nobody and would stand outside a bar.
- **A persona's bar has the persona's colour.** [Conversation rendering](../../specs/product/presentation/conversation.md) specifies it so, and leaves a reply without an attributed contribution, and every summary block, to Claude Code.
- **The earlier presentation work found that nothing in a reply's text marks a decision or a concern** ([findings](../../docs/research/findings/claude-code-presentation.md), "What Hive's replies offer"). Those findings name the versions they were made with and say to check them again before relying on them in another version.

From the replies after 5a, read on 2026-12-25 ([results](../../evals/results.md#after-the-change-2026-12-25-10-runs-13-grading-sessions)):

- **Persona bars appear less often.** The parser needs a contribution at the start of a block. In `specify` and `design` 15 of 25 stood there before 5a and 8 of 30 after it. What a colleague says about one alternative now stands inside the paragraph of that alternative, as `Where a contribution stands` asks. The text loses nothing. Whether such a contribution should be made visible as well, and how without cutting the alternative apart, is for 5b. The renderer was not changed.
- **A recommendation among alternatives mostly has one form.** In the same replies eight of ten are one paragraph that starts with `Priya (Product Owner): I recommend …` or `Anders (Architect): I recommend …`, so the existing bar already covers them. The other two, both of `design` and about behavior, are unsigned. Nothing requires this form.

From the owner's look at three clients on 2026-12-26 ([results](../../evals/results.md#references-in-the-clients-2026-12-26-looked-at-by-the-owner)), one reply each:

- **References:** Codex desktop showed them as links with meaningful words, such as "Club deletion (line 20)", and opened the file beside the conversation. The owner prefers this.
- **Separation of information:** Claude Code put the proposed additions and the upcoming decisions into sections and lists of their own, which was clearer in this example. Codex told three upcoming decisions in one paragraph.

## Open Questions

- Can the renderer identify the full extent of a current recommendation across languages, excluding quotations, examples and earlier advice, using only information already useful to readers?
- How could a single recommendation bar with a named speaker fit [Conversation rendering](../../specs/product/presentation/conversation.md), which currently gives attributed contributions the persona's colour and leaves replies without attributed contributions and summary blocks to Claude Code?
- Which form do actual replies under 5a give a recommendation, and is it stable enough for a renderer to rely on without a convention of its own? To be read from the results of 5a.
