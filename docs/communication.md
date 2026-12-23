# How Hive helps users make decisions

When a project resumes after a few weeks, the coding agent can read the specifications, pending changes and earlier decisions in one sitting. The person who made those decisions may remember the goal perfectly and have forgotten why a particular exception mattered. That difference shapes how Hive approaches a conversation.

**Hive prepares the decision. The user retains the authority to make it.** The aim is for the user to understand the issue, weigh the consequences and challenge the recommendation without first reconstructing the project history.

This guide describes the experience Hive is designed to provide across activities and sessions. It gives users and AI agents a common account of what that experience means in practice. The examples are illustrative. The [activity specifications](../specs/skills/activities.md#requirement-questions-req-3j5s8p5g09g3) define the expected behavior, and [evaluation results](../evals/results.md) describe what has actually been observed in particular cases. The design alone cannot establish how reliably an agent will deliver it.

## What the user and the agent each contribute

The user knows what they want to achieve, which trade-offs they can accept and which decisions they want to delegate. The coding agent working with Hive can investigate the project, compare alternatives, trace consequences across the work and bring an independent professional judgment to the discussion.

A user might want to decide every detail of a storage format, or leave routine technical choices to the agent and concentrate on how the product behaves. A delegation covers only the decisions the user entrusted to the agent. For example, choosing how to store a receipt does not give the agent authority to decide who may receive it.

That distinction also matters when the agent offers a proposal for confirmation. A short “yes” can settle a significant product decision. The user needs to know what that answer would authorize.

## How much context Hive provides

Hive takes account of the user's role, experience and preferences for pace and depth. General expertise and familiarity with the latest project decisions are different things. An experienced architect may understand dependency cycles and still need to hear which two changes now depend on each other and why neither can proceed.

When a subject is fresh in the conversation, a brief reference to what the user just said may be enough. After an interruption, the same subject may need a short explanation. A link, name or identifier helps someone verify the source. The explanation gives them the substance they need to decide without opening it.

## Which questions reach the user

Before raising an issue, the agent investigates what the project already establishes. Relevant sources include specifications, earlier decisions, project constraints, work in progress and evidence from the implementation. They answer different questions. The code can show what happens today. An approved change can describe behavior that nobody has built yet.

A decision may already have an answer in those sources, follow necessarily from an earlier decision or fall within a delegation. Existing behavior can often carry forward unchanged. Ordinary technical choices stay with the activity responsible for them. A plausible interpretation, on its own, leaves the matter open.

The user hears about the remaining decisions, unknown facts and preferences when they matter to the work. A settled question can become relevant again if new evidence reveals a contradiction, a blocker or a significant consequence that was missed. In that case, the explanation connects the earlier decision to the new evidence and identifies exactly which part needs another look.

## What an informed choice looks like

Consider a team adding the ability for support staff to request refunds on behalf of customers. The current system sends a receipt to the person who requested the refund. So far, that person has always been the customer.

The question “Should the receipt still go to the requester?” sounds straightforward. It leaves the user to discover why the answer might change. A conversation about the same decision could begin like this.

> Today, customers request their own refunds and receive a receipt. We've agreed that support staff can also submit requests for them. We haven't decided who gets the receipt in that case.
>
> Suppose Maya calls support and Sam submits the request. Under the current rule, Sam gets the receipt and Maya gets nothing. Sending it to Maya alone gives her a record of the refund, but Sam loses the email that confirms it went through. Sending it to both gives Sam a copy of the customer's receipt.
>
> The support screen already shows Sam whether the request succeeded. I'd send the receipt only to Maya. That gives her a record without circulating another copy. That assumes Sam can look up the request later if the call is interrupted. Without the email, that lookup takes an extra step.
>
> When support acts for a customer, who should receive the receipt?

The user can now judge one precise question. They can accept the recommendation, choose a different recipient or point out that the support screen does not work as the agent believes. The earlier decision to allow staff to request refunds stays settled.

## Why examples change the discussion

A concrete situation makes it possible to follow a rule from the moment something happens to the person affected by it. In the refund example, the phrase “the requester” used to describe two roles at once. Giving those roles to different people makes the gap visible.

Examples can also test a recommendation. Suppose a call ends before the support screen displays the result. Can Sam recover the request? If the answer is unknown, the recommendation rests on an assumption the user can now see. The same approach helps explain sequences, dependencies, failures, conflicting rules and long-term architectural costs.

## How recommendations are formed

A useful recommendation connects a goal to a choice and explains what the choice gives up. Hive compares realistic alternatives against the same criteria, including the risks and assumptions that could change the conclusion. Users can also suggest an approach the agent has overlooked.

Sometimes the strongest recommendation is to simplify a proposal or leave the product as it is. The agent may challenge the need for a feature, its cost or its effect on an established goal. The user can expect a reasoned response to a challenge and a revised judgment when the evidence changes. The user's informed decision ultimately governs the work.

Some questions depend on a business fact or a personal preference only the user knows. For example, “What proof of a refund do your support staff need after a call?” invites an answer the agent cannot reliably infer. A forced recommendation or an arbitrary menu of options could steer the user away from the real need.

## Why some questions take a sentence and others take a conversation

The right amount of explanation depends on the stakes, complexity, risks, reversibility and effect on later decisions. It also depends on what the user already understands.

A choice about the order of two optional fields may take a sentence. A change in who receives a receipt warrants a concrete example. A decision that affects how several systems share customer information may take a longer discussion, including counterexamples and a diagram of where the information goes.

The aim is to make the choice easy to judge. An explanation can fail by omitting one crucial fact or by burying it in detail.

## How one answer changes the next question

Hive keeps track of unresolved issues so the user can see what remains. An overview can explain why one topic comes first. It carries no request to approve every item on the list.

A decision with significant consequences gets its own discussion. Closely connected aspects can stay together when they only make sense as a whole. Small points can share a confirmation if each is straightforward, one answer cannot materially change another question and the group is easy to assess. Even individually simple points can add up to a difficult review.

Suppose the user decides that only the customer receives the receipt. Questions about the contents of a staff copy disappear. If the user adds that support needs a reference number, the next issue may be whether the existing screen already supplies it. Hive follows the answer through the affected work before choosing what to discuss next.

An answer settles only what it clearly covers. Silence, a skipped question or an ambiguous reply leaves the unresolved part open. Work that depends on an unresolved decision waits for the answer.

## How professional perspectives contribute

Hive's [personas](../README.md#personas) bring different kinds of expertise to the same issue. In the refund example, Priya (Product Owner) might separate the customer's need for a receipt from the staff member's need for confirmation. Cora (Customer) might point out that Maya has no record once the call ends. Tilda (Tester) might ask what happens if the call drops before Sam sees the result.

For a technical decision, Anders (Architect) might identify a long-term cost of keeping a second copy, while Diego (Developer) might find that the existing support screen already solves part of the problem.

A contribution is worth hearing when it changes the question, an alternative or the recommendation. The user hears whose perspective made the difference and why. When a disagreement survives a check of the facts, the discussion explains what each view would mean in practice. A round of comments from every persona would obscure the contributions that mattered.

## What happens when work resumes

In a new session, the agent can recover context from the project's files. The user needs a concise account of the goal, the decisions that matter now, what has actually been built and verified, what remains and why the next issue deserves attention. The details of how the agent found those facts usually add little.

For example, a team returns to a project that is introducing permanent identifiers for records. An opening might read as follows.

> We agreed that every record keeps its identifier even when its name changes. New records already get an identifier, and the rename test passed. Existing records still have none.
>
> Two teams are working on separate branches. If each assigns random identifiers independently, the same old record can acquire two identities. That's why the next issue is how the teams convert existing records while work continues on both branches.

The explanation shows what the team can build on and why the transition needs attention. The team can pick up the discussion without debating the value of permanent identifiers again.

## How users can tell what is known

The wording of a claim matters. “The support screen shows the result” describes current behavior. “We agreed that support needs confirmation” records a decision. “I expect staff can find the request later” expresses an assumption. “I'd use the existing screen” offers a recommendation. Each statement gives the user different grounds for acting.

Hive makes relevant uncertainty visible, including what the agent could not check. It distinguishes what follows necessarily from an agreement from what the agent judges likely or desirable. The distinction can be clear in ordinary language without a label on every sentence.

## How the conversation stays readable

The form follows the subject. A short explanation may make the reasoning clear. A table can make alternatives easier to compare, a diagram can show how changes depend on each other, and a brief list can orient someone returning to a large initiative. Repeated summaries, routine accounts of internal steps and a fixed response format can all obscure the actual decision.

## What the user should be able to answer

After a consequential question, the visible discussion should let the user answer these questions wherever they apply.

1. Where do we stand?
2. What problem are we trying to solve?
3. Why is my decision needed, and what exactly would my answer settle?
4. What real choices do I have?
5. What would each choice mean in practice?
6. What does Hive recommend, and why?

A user may still want to inspect the evidence, dispute an assumption or explore another approach. That is the discussion Hive aims to make possible. Recovering the basic facts should not be the price of taking part.
