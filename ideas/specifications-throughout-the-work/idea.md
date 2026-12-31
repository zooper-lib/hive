# Keeping specifications in view throughout the work

## What and why

How can an agent working with Hive find the specifications that govern its task, use them as the work develops and check the result it actually delivers against them? The owner raised this question for all Hive activities on 2026-12-29. It is separate from the current pilot on `specify`.

An agent can miss a requirement at the start, overlook a rule that becomes relevant later, or lose a condition when revising an otherwise sound result. Each can lead to the same outcome for the user. Telling them apart matters when deciding what would help.

## What prompted the question

- **A proposal changed after comparison.** During the review of `specify`, the author cited the [small change scenario](../../specs/product/skills/specify.md#scenario-small-change-scn-9g7fty5jx5ax). A separate reader compared the first draft with the specifications. The revised proposal said “at most one message and one confirmation” while also allowing discussion to continue. The next scenario explicitly says that one confirmation is not a limit. The author reported no further comparison. The owner ruled out the limit before the proposal was applied. The cause of the inconsistency is unknown. The first draft and its comparison are in `hive-specify-pilot-assessment-2026-12-29` beside the repository. The revised wording and the owner's qualification were recorded in the change `revise-specify-working-method`, closed on 2026-12-30: part B of "Proposed texts" in `git show 611007a:changes/revise-specify-working-method/idea.md`.
- **A contradiction was visible before completion.** In [the evaluation of specify](../../evals/results.md), run `b3` of `multi-turn-confirm-deletion` on 2026-12-29, the full projection contained the conflicting scenario before the agent wrote `None`. The definition still contradicted itself. That version of the skill lacked the explicit comparison later restored. The recording shows what was available to the agent. It cannot establish what the agent compared.

These observations give no failure rate across activities. [Statements that depart from their source](../statements-against-their-source/idea.md) covers a related question about factual claims. Here the concern is whether the work itself preserves the behavior the project specifies.

## What was decided

Decided by the owner on 2026-12-30, while exploring [technical specifications](../technical-specifications/idea.md). It holds for product specifications and, should Hive introduce them, for technical specifications alike.

- **Every requirement makes its scope sufficiently clear.** The requirements that are relevant are considered whenever work affects them, also indirectly, and whether or not the work needs a design activity.
- **Title and `Purpose` are the first level of finding specifications.** The `Purpose` communicates the scope of the specification without duplicating its requirements.
- **A specification is excluded only when it can reasonably be established that it is not relevant.** Uncertainty requires further investigation.
- **No mandatory scope metadata is introduced at this point.**

The detailed mechanism, how it scales and how it is evaluated are left to this initiative. The owner's concern about scale: reading the `Purpose` sections of a large collection again and again is already considerable.

## What Hive does today

Read on 2026-12-30.

- `specify` looks at "the living specifications of the behavior concerned" and reads each of those files whole ([specify](../../plugin/skills/specify/SKILL.md), step 1). How it tells which are concerned is left to the agent.
- `design` is told to read `idea.md` and the projected specifications of the change. Only that line of its instructions was read.
- The script follows the references of an ID and names the places in other pending changes that touch what a change alters. It gives no view of the living collection as a whole.
- Hive's own collection, counted with a script on 2026-12-30: 24 specifications, 193 requirements, 1,086 scenarios, about 67,000 words. The `Purpose` sections together have about 1,300 words, 2 percent of it, and the requirement titles about 1,100.
- In that collection the specifications that hold across others say so in their `Purpose`: "whatever its activity", "for every activity that writes specifications", "whoever does it". This is one reading of one collection.
- The specifications name "being found" among what decides how behavior is divided ([Cohesive unit of product intent](../../specs/product/specifications.md#requirement-cohesive-unit-of-product-intent-req-3m3xnb62eesp), "Size").

## How a requirement comes to apply

Proposed in the same discussion, not decided.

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
- An estimate from Hive's own averages, which need not be typical: 300 specifications would have `Purpose` sections of about 16,000 words together.
- In a project with ten specifications the first level costs ten paragraphs. Whatever is added for large collections should cost a small one nothing.

## Open Questions

- What gives an agent the first level for a large collection without reading every `Purpose` for every change? Whether directories, an overview the script derives, or something else can carry a level above the specification is open.
- What does further investigation consist of when relevance is uncertain, and how far does it go?
- How would it be shown that agents find the applicable requirements more reliably this way, and what it costs on a small task?
- Different activities need different parts of the collection (owner, 2026-12-30, in [technical specifications](../technical-specifications/idea.md#what-the-distinction-does-in-each-activity)): defining behavior seldom needs technical intent, and building needs the applicable requirements of both kinds, rarely the whole product collection. Should what one activity found to apply reach the next through the change, so that it is not found again? Today `design` reads the projected specifications of the change, which hold a requirement that applies across subjects only where a delta touches it.


- At the start of a task or on resuming it, how can the agent identify the applicable requirements, scenarios and shared rules, including the effects of pending changes, without routinely reading the entire collection?
- When an answer, a discovery or a changed decision brings other behavior into scope, how can the agent recognize which specifications to consult and which earlier conclusions to revisit?
- How can the agent check the final proposal, design, implementation or other result against the applicable behavior, including exceptions and limits? After a revision, which earlier checks still hold?
- Where do existing instructions already cover these needs? What evidence would distinguish a missing source, a missed implication and a later edit that invalidated an earlier check? How much extra work would an improvement cost on a small task?
