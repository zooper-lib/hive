# Writing and changing Hive's instructions

The authoring standard. It is complete as the method for an ordinary edit. [Authoring guidance](authoring-guidance.md) applies the same criteria in more depth: where a point below sends you there, read that section before you go on. For the rework of a whole skill or document, read all of it. The rules for the repository and for `plugin/` stand in [AGENTS.md](../AGENTS.md) and hold as well.

**It holds for every meaningful edit** to a skill of Hive, the instructions in its references, a shared document that skills read, and this repository's own `skill-authoring` skill. That includes an edit that only improves wording, and one rule added in the course of other work.

**It does not hold for** persona definitions, or for a mechanical correction with no effect on how the text is interpreted, structured or carried out, such as a typo.

**A shared document keeps its own job.** What is said below about steps and paths concerns skills, and applies to a document only where it has them. In a document that defines a format you may improve the words and the order. The format and its meaning stay.

## What makes an edit an improvement

Judge it by what it does, in this order:

1. **The result:** its quality and reliability, and whether the activity fulfils its own responsibilities. That the next activity can begin does not show that.
2. **The total effort of a successful run:** what the agent reads, investigates and produces, its retries, what the user has to supply or correct, and work that comes back from a later activity.

Size is one part of that effort and never the aim. A shorter text that loses a required outcome or a safeguard, or leaves a decision to a later activity, is a regression. More text can be an improvement where it makes the result better or saves clearly more work than it costs. It still has to fit the skill's size budget, which only the maintainer raises.

## Before you edit

- Start from the behavior the passage is to produce: the decisions, actions, checks and outcomes. Read what the specification requires of it.
- Tell what is required from how the skill gets there. Required is what a specification or another authoritative source establishes, and every established safeguard. The rest is the **working method**.
- Read what depends on the passage: its step's criterion, its example, and the other paths that use it.

If the instruction and what is established for it differ, or seem to, reword neither before you know which case it is:

| You find | Then |
| --- | --- |
| The instruction departs from what the sources establish | It is a defect. Its correction goes through Hive's `fix` skill, and needs no change in `changes/` unless `fix` turns it into one |
| The instruction asks for more than the specification states | Establish whether that is a safeguard, working method or an unintended restriction. That no requirement states it does not make it a defect |
| The specification says nothing | Look in the project's knowledge, and at what the failure itself shows. Only where a real product decision remains, put it to the maintainer |

## Which edit is it?

The kind decides, not the size of the edit, the number of findings or the number of sessions. An edit can be several of these; each part follows its own row.

| The edit | Then |
| --- | --- |
| Improves wording, structure, form or placement, and keeps everything named under "What an edit keeps" | Make it, however large it is. It needs no change in `changes/` |
| Removes an instruction, or a part of one, because another one says the same | Make it only if every path still reaches the other one, and what is removed added nothing at its place: no concrete application, no safeguard for that situation, no independent check, no context needed there |
| Makes established guidance easier to understand or apply: a clarification, a reason, an example, an obligation stated that already applies | Make it, as "When you add guidance" says |
| Adds, removes or changes something the agent has to do, check, investigate, decide, produce or document, or a restriction on how it may work, also in the service of an agreed goal; or weakens guidance because the agent probably manages without it | It is a revision of the working method, see below |
| Changes what is agreed that the agent does | Do not make it. State the question; the behavior is agreed first, through a change that starts with Hive's `specify` skill |

**A revision of the working method is never made in passing.**

- Leave the passage as it is. You may question any method, step or check; what is required stays until a change to it is agreed.
- If you judge the revision worth a decision, propose it to the maintainer apart from your other work: the concrete alternative, its basis, the expected benefit, the risks, and what the existing evaluation cases could detect. Put revisions that hang on one decision together. Otherwise let it go.
- Once it is agreed, it is carried out within a change, without asking again. The change has no delta while the agreed behavior stays as it is.

**A change in `changes/`** is used where the edit already belongs to one, and made where the maintainer wants it. That an evaluation would be useful does not by itself call for one.

## What an edit keeps

Every obligation, safeguard, condition and exception, for the same cases; who decides; how strongly each binds; and the working method. It adds no obligation, no restriction and no method.

- Keep the words that carry this: each, only, before, until, unless, must, may, is enough.
- Do not turn what is enough into the only thing allowed. "Name and reference are enough" is not "name and reference only".

Where a change of behavior was agreed, judge the result by what was agreed. The obligations it replaces are not kept.

## When you add guidance

The same questions hold for guidance that is already there.

- **Name its benefit to yourself,** for the result or for the way to it: a better or more consistent result, a mistake prevented, less investigation, less work for the user. Give the least guidance that obtains it reliably. What goes beyond that restricts a capable agent, and that is a cost.
- **Leave out** what the agent or its host does reliably and what the agent can readily establish from the project. **Keep** what is Hive's own: its definitions, who decides, its safeguards and the distinctions the agent needs.
- **State the outcome and how to tell that it is reached.** Add a method, an order or an exact operation only where the result needs it. If you are unsure how much to prescribe, read ["How much to prescribe"](authoring-guidance.md#how-much-to-prescribe).
- **Extend an existing instruction** where that is clearer and its scope stays the same. A distinct obligation gets its own sentence.
- **State a rule that holds throughout once,** under `What holds throughout`. At the step, write its concrete application. Repeat the rule itself only where leaving it out there is a real risk.

**A correction stands where the behavior is produced:**

- in the step in which the agent acts, together with the example there;
- never as a rule beside an example that shows the opposite: such a rule was not followed. Correct the example too;
- in another skill only when the same cause is established there;
- in an instruction that several skills share only with evidence that they share the problem.

## When you word it

- Write short, direct instructions. Use an imperative for an action. Name who acts when it is not the agent.
- Use one name for one thing. Shorten an established term only where nobody has to guess.
- Prefer literal actions, domain terms and stable names. Replace coined jargon, metaphors, aphorisms, ambiguous pronouns and vague qualifiers with plain words.
- Use a fragment only where a heading, a table header or a shared phrase supplies what it leaves out.
- Where conditions meet, say how they combine: all, at least one, exactly one, the first that matches, or every one that matches.

If a passage stays hard to read, or you doubt that a rewording says the same, read ["Rewording a passage"](authoring-guidance.md#rewording-a-passage).

## Which form?

Choose by how the things said relate to each other. These are preferences; combine them where that is clearer.

| What is said | Form |
| --- | --- |
| One action | Short imperative |
| Independent obligations under one scope or condition | Bullets under a shared phrase |
| A meaningful order or precedence | Numbered steps |
| A simple branch | Explicit condition |
| A later decision that depends on an earlier condition | The later one nested under the earlier one |
| Comparable cases with recurring properties, or facts that decide together | Table |
| Nested or prioritized logic | Structured conditions or simple pseudocode |
| Criteria to verify | Checklist |
| Professional judgment | Concise prose with its reason |
| A distinction that rules do not convey | A focused example beside the decision |

If several conditions interact, or a table or list strains, read ["Choosing a form"](authoring-guidance.md#choosing-a-form).

## Where it stands

- An instruction stands before the action it governs, on every path that reaches the action.
- A skill's usual path is complete in the skill itself.
- Where the skill sends the agent to a file, it says before the action that depends on it: how to recognize that the file is needed, that it has to be read, which safeguards hold, and what to do when it cannot be read. It gives no summary that would seem to replace the reading.

Read ["Loading on demand"](authoring-guidance.md#loading-on-demand) before you move text into or out of a file that is read on demand, and before you change an existing arrangement: when the file is read, what has to be known before, where a safeguard stands, or what depends on it. Read ["Compaction"](authoring-guidance.md#compaction) before you change what stands at the beginning of a skill or how it resumes work.

## Before you finish

Read what you touched once more in its place. The example beside an instruction shows what the instruction says.

- **Text was shortened or moved:** make the account that `AGENTS.md` asks for: each rule and check, and where it now stands. An edit that only rewords needs no account. An ordinary edit needs no separate comparison of the old and the new meaning.
- **Another skill states the same rule:** find out whether it has the same problem, and report it if so. Change that skill only where the same cause is established and it is within the agreed scope.

## What you may claim

- **Reading** shows what the text says and that it keeps what it has to. What an agent does with it is an **expectation** until a **run** has shown it under conditions that matter. Say which of the three you have.
- A case that passes is evidence only for behavior whose loss it could have detected. If a claim rests on cases, read ["What a case shows"](authoring-guidance.md#what-a-case-shows).
- If a skill only got smaller, claim only that. Less effort has to be observed.
- Say which checks ran and which did not.
