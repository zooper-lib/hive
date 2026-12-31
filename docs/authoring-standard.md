# Writing and changing Hive's instructions

Use this standard for new skills and meaningful edits to skills, their references and the documents they read. It covers `skill-authoring`, the standard itself and even a single rule added during other work. It excludes persona definitions and mechanical fixes such as typos.

This page gives the method for ordinary edits. Follow [AGENTS.md](../AGENTS.md) for repository rules and checks. Read [Authoring guidance](authoring-guidance.md) where directed. For a full rework of a skill or document, read all of it.

[Skill structure](#anatomy-of-a-plugin-skill) · [Writing](#when-you-word-it) · [Lists and examples](#which-form) · [References](#where-it-stands) · [Editing rules](#before-you-edit) · [Final checklist](#before-you-finish)

## What makes an edit an improvement

1. **Preserve quality and reliability first.** The activity must meet its own responsibilities. Losing a safeguard or leaving a required decision or investigation to a later activity is a regression, even if that activity can start.
2. **Minimize total effort to a correct result.** Count instructions and other reads, investigation, tool calls, generated output, retries, user questions and corrections, and work that comes back later.

Prefer shorter instructions at equal quality, reliability and effort. Extra text earns its place if it improves the result or saves clearly more work than it costs. Only the maintainer raises a size budget.

## Anatomy of a plugin skill

Write `plugin/skills/<name>/SKILL.md` in English. Before writing, read the relevant [activity requirements](../specs/product/skills/activities.md) and the [skill's own specification](../specs/product/skills/). Keep the installed instructions independent of this repository, the coding agent and the user's technology stack.

| Part, in reading order | What belongs here |
| --- | --- |
| YAML frontmatter | `name` matching the folder. `description` saying what the skill does and when to use it. Keep procedure in the body. Include `metadata.hive-lead` only for a lead and match the name below. |
| `# Hive: <name>` | State the purpose and concrete result in a sentence. |
| `## Who is working` | Say who leads and contributes, or that nobody leads. Give the activity's perspectives as described below. |
| `## What holds throughout` | Put who decides, the limits of the activity, and safeguards shared by its paths here. Include how the agent supports claims and keeps state where applicable. |
| Entry and work | Cover supported starting states, prerequisites, sources, decisions, actions and outputs. Reuse recorded work. Put the required format where the agent writes it. |
| `## Complete` | Give observable completion criteria, how to resolve gaps, what the user learns and what can happen next. |
| `## When the session stops early` | Say what a later session needs, where it survives and when a log is needed or unnecessary. |
| `## Not part of this activity` | Identify boundaries easy to cross and who handles that work. |

Always open with `Who is working` and `What holds throughout` as the first two sections. After compaction the agent may retain only the beginning. Organize the middle around the activity. Number ordered steps and end each with **Done when** and an observable result. Use named sections for independent tasks or alternative paths.

- **With a lead**, name the lead as in `**Priya (Product Owner) leads.**` Instruct the agent to read the lead's and usual colleagues' definitions now, in full. Link them in that instruction. Use one `Side | Asks | Can change` table. Apply those perspectives before presenting a choice.
- **Without a lead**, explicitly say no persona is read at the start. Omit the table.
- **In either case**, read any additional persona only when needed. Keep its definition in one place.

The [shape and budget checks](../tests/instructions/test_plugin.py) give each skill's starting personas, numbered step count and byte budget.

**Shared documents** keep their own purpose. Apply step and path guidance only where relevant. Preserve established formats and their meaning when improving the words or order.

## When you word it

- Write short, direct instructions. Use the imperative for actions. Name the actor if someone else acts.
- Give independent obligations separate bullets under their shared condition. Use fragments only when a heading, header or shared phrase supplies the missing words.
- Use one name per concept. Shorten a term only if it stays unambiguous.
- Prefer literal actions, domain terms and stable names. Replace coined jargon, metaphors, aphorisms, ambiguous pronouns and vague qualifiers with plain words.
- State how conditions combine. Distinguish all, at least one, exactly one, first match and every match.

> **Wordy** — “In the event that one or more files cannot be opened, it is important that the user be informed about which files could not be opened before work on the remaining files continues.”
>
> **Compact** — “Report every unreadable file to the user before continuing with the rest.”

If a passage stays hard to read or its meaning is uncertain, read [Rewording a passage](authoring-guidance.md#rewording-a-passage).

## Which form?

Choose the shortest form that makes the relationship clear. Combine forms as needed.

| Purpose | Preferred form |
| --- | --- |
| One action | Short imperative |
| Independent items | Bullets |
| Order or precedence | Numbered steps |
| One branch | Explicit condition before the action |
| Dependent decision | Nest it under its prerequisite |
| Comparable cases or several facts deciding together | Decision table |
| Nested or prioritized logic | Structured conditions or simple pseudocode |
| Several checks | Checklist at the point of verification |
| Professional judgment | Concise prose with the reason |
| A distinction easy to miss | Small example beside the decision |

If conditions interact or a list or table strains, read [Choosing a form](authoring-guidance.md#choosing-a-form).

### Make examples teach the decision

Show the smallest case where two plausible actions differ. Include the consequence that explains the choice. Use original situations outside the evaluation fixtures. Examples illustrate a rule without limiting it or settling an open decision.

> **Rule** — Record what a reply clearly settles. Ask only about the rest.
>
> **One proposal** — “Send a receipt by email?” → “Yes.” Record email delivery.
>
> **An earlier message mixed a question with an offer** — “Send a receipt by email? I can also save the address.” → “Yes.” Record email delivery. Ask about saving the address before storing it.

### Make completion verifiable

Prefer a short checklist for independent criteria under `Complete`. Name the evidence and what must hold. Keep prerequisites before the action they protect. Where order matters, number the phases around the checklist. A checkmark alone proves nothing.

For example, a report that must cover every requested item could finish like this.

> 1. Compare the request with the finished report.
>    - [ ] Every requested item has a result.
>    - [ ] Each result cites evidence for that item.
> 2. Resolve gaps and repeat the comparison before reporting completion.

## Where it stands

| Needed by | Location |
| --- | --- |
| The usual path | `SKILL.md`, including necessary safeguards, examples and templates. The agent can finish using this file, the starting personas and project files. |
| A distinct path with a recognizable trigger | Consider `references/<topic>.md` beside `SKILL.md`. Move only the procedure specific to that path. |
| Several skills | Keep the common definition once in `plugin/docs/`. State what the usual path needs in each skill's own words. |

- Put every instruction before the action it governs on every applicable path. State a continuing rule once under `What holds throughout`. Show its concrete application where needed. Repeat the rule only to address a real risk.
- Link every local reference directly from `SKILL.md` using a relative path. State the observable trigger, what to read in full, when to read it, what to protect and what to do if the read fails.
- Avoid chains of references. Omit summaries that invite skipping a required read.
- Weigh saved reading against the extra lookup and the risk of missing a condition. Moving text everyone reads adds work.

> **Weak** — “See the recovery guide for details.”
>
> **Specific** — “If a batch stops midway, leave completed items intact. Read `references/recovery.md` in full before retrying. If unavailable, report the gap and pause the retry.”

Before changing what loads on demand, read [Loading on demand](authoring-guidance.md#loading-on-demand). Before changing the opening or resumption, read [Compaction](authoring-guidance.md#compaction).

## Before you edit

Start from the decisions, actions, checks and outcomes the passage must produce. Read the relevant requirements, step criteria, examples and other paths that depend on it.

Specifications, other authoritative sources and established safeguards bind. The remaining means of achieving the result are the **working method**. If sources and instructions appear to disagree, establish why before rewording either.

| Finding | Action |
| --- | --- |
| An instruction departs from established behavior | Use Hive's `fix` skill. A change in `changes/` is needed only if `fix` turns it into one. |
| An instruction goes beyond its specification | Determine whether it is a safeguard, working method or unintended restriction. Silence alone establishes no defect. |
| The specification is silent | Consult project knowledge and what the failure shows. Ask the maintainer only about a remaining product decision. |

## Which edit is it?

Each part follows the row that fits its effect, regardless of size, findings or sessions.

| Effect | Action |
| --- | --- |
| Improves wording, structure, form or placement while keeping the meaning and method | Apply directly, even for a whole skill. |
| Removes a duplicate | Remove only if every affected path still reaches the rule in time and loses no application, local safeguard, independent check or needed context. |
| Clarifies existing guidance, including a reason, example or explicit statement of an existing obligation | Apply under [When you add guidance](#when-you-add-guidance). |
| Changes required actions, checks, investigations, decisions, outputs, records or restrictions, or weakens guidance on the assumption that agents can cope | Treat as a revision of the working method, even if the goal stays the same. |
| Changes agreed behavior | Leave it unchanged. State the product question and agree the behavior through a change starting with Hive's `specify` skill. |

**For a revision of the working method**, leave the passage in place until agreed. Any method, step or check may be questioned. If worth pursuing, propose the alternative separately to the maintainer with its basis, expected benefit, risks and what existing cases could detect. Group proposals that share a decision. Otherwise drop the proposal.

Once agreed, carry out the revision within a change without asking again. It needs no delta while agreed behavior stays the same.

Use an existing change where the work belongs to it. Create one if the maintainer requests it. An evaluation alone does not require a change folder.

## What an edit keeps

Unless an agreed change, agreed method revision or defect correction replaces it, preserve every obligation, safeguard, condition, exception and the working method. Keep the same scope, decision maker and strength. Add no new obligation, restriction or method.

**Compress wording first.** Cut filler, repeated explanations and process narration. Combine items under a shared condition only if it applies to every item. Keep timing, evidence, recovery, reasons that prevent a likely mistake and examples that teach a boundary. Watch words such as `each`, `only`, `before`, `until`, `unless`, `must`, `may` and `enough`.

> “Name and reference are enough” permits an explanation. “Name and reference only” forbids one.

## When you add guidance

Apply these criteria to existing guidance too.

- Identify the benefit. Use the least guidance that reliably achieves it. Extra restrictions can rule out a valid approach.
- Omit what the agent or host reliably provides or the project readily reveals. Keep Hive's definitions, authority, safeguards and necessary distinctions.
- State the outcome and how to recognize it. Prescribe a method, order or exact operation only where necessary. If unsure, read [How much to prescribe](authoring-guidance.md#how-much-to-prescribe).
- Extend an existing instruction when clearer and its scope stays the same. Give a distinct obligation its own sentence or bullet.
- Correct the step and any conflicting example together. Extend the correction to other skills only within scope and for the same established cause. Change shared guidance only with evidence of a shared problem.

## Before you finish

Read the edited passage in place. Use the applicable items below. No separate checklist record is required.

- [ ] The skill still meets its own responsibilities. Each example follows the rule it illustrates.
- [ ] Conditions, exceptions, order, authority and recovery survive the edit. No valid path gained an unnecessary question, stop or restriction.
- [ ] The usual path is self-contained. A reader can recognize each special path and reach its instructions before acting.
- [ ] Completion criteria point to evidence. Required formats, commands, links and passages marked `<!-- same: … -->` still agree.
- [ ] For shortened or moved text, account for each rule and check and where it remains, as [AGENTS.md](../AGENTS.md) requires. Rewording alone needs no account. Ordinary edits need no separate comparison of meaning.
- [ ] Where another skill states the same rule, check for the same problem. Report it if present.
- [ ] The plugin skill fits its budget. When comparing sizes, distinguish the main file, the starting read including personas, and the whole skill folder. Count additional reads on the paths that use them.

## What you may claim

- Distinguish what reading establishes, what you expect and what a run demonstrated. Name checks run and checks omitted.
- A smaller file establishes a size reduction. Claim lower token use or effort only from observed consumption. When evaluating, compare the same cases before and after. Record context and output up to the first message to the user and explain increases. Assess total effort through a comparable correct result.
- A passing case protects only behavior whose loss it could detect. If a claim rests on cases, read [What a case shows](authoring-guidance.md#what-a-case-shows).
