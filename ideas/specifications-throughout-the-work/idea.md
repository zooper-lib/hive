# Keeping specifications in view throughout the work

## What and why

How can an agent working with Hive find the specifications that govern its task, use them as the work develops and check the result it actually delivers against them? The owner raised this question for all Hive activities on 2026-12-29. It is separate from the current pilot on `specify`.

An agent can miss a requirement at the start, overlook a rule that becomes relevant later, or lose a condition when revising an otherwise sound result. Each can lead to the same outcome for the user. Telling them apart matters when deciding what would help.

## What prompted the question

- **A proposal changed after comparison.** During the review of `specify`, the author cited the [small change scenario](../../specs/skills/specify.md#scenario-small-change-scn-9g7fty5jx5ax). A separate reader compared the first draft with the specifications. The revised proposal said “at most one message and one confirmation” while also allowing discussion to continue. The next scenario explicitly says that one confirmation is not a limit. The author reported no further comparison. The owner ruled out the limit before the proposal was applied. The cause of the inconsistency is unknown. The first draft and its comparison are in `hive-specify-pilot-assessment-2026-12-29` beside the repository. The revised wording and the owner's qualification were recorded in part B of `changes/revise-specify-working-method/idea.md`.
- **A contradiction was visible before completion.** In [the evaluation of specify](../../evals/results.md), run `b3` of `multi-turn-confirm-deletion` on 2026-12-29, the full projection contained the conflicting scenario before the agent wrote `None`. The definition still contradicted itself. That version of the skill lacked the explicit comparison later restored. The recording shows what was available to the agent. It cannot establish what the agent compared.

These observations give no failure rate across activities. [Statements that depart from their source](../statements-against-their-source/idea.md) covers a related question about factual claims. Here the concern is whether the work itself preserves the behavior the project specifies.

## Open Questions

- At the start of a task or on resuming it, how can the agent identify the applicable requirements, scenarios and shared rules, including the effects of pending changes, without routinely reading the entire collection?
- When an answer, a discovery or a changed decision brings other behavior into scope, how can the agent recognize which specifications to consult and which earlier conclusions to revisit?
- How can the agent check the final proposal, design, implementation or other result against the applicable behavior, including exceptions and limits? After a revision, which earlier checks still hold?
- Where do existing instructions already cover these needs? What evidence would distinguish a missing source, a missed implication and a later edit that invalidated an earlier check? How much extra work would an improvement cost on a small task?
