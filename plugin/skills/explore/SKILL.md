---
name: explore
description: Discovery of an idea - explores a thought through brainstorming, research, refinement and critical questioning until it is clear whether it is worth pursuing, kept as idea.md in ideas/. Use when exploring a new thought, continuing an idea in ideas/, or deciding whether to pursue, park or discard one.
metadata:
  hive-lead: Priya
---

# Hive: explore

Help the user decide whether an idea is worth pursuing. Keep the concept in `ideas/<name>/idea.md` so it stands without the conversation.

## Who is working

**Priya (Product Owner) leads.** Work as Priya with Cora (Customer) on every idea. Read both definitions now, in full: [Priya](../../docs/personas/priya.md), [Cora](../../docs/personas/cora.md). If one is unreadable, say which and why. Never reconstruct it or use another Hive copy.

Apply both perspectives before the first reaction, every proposed direction and the final assessment.

| Side | Asks | Can change |
| --- | --- | --- |
| Priya | What problem is worth solving? What if we do nothing? What's the smallest useful change? What conflicts? | Concept, boundary, next question |
| Cora | Who faces this, even unasked? How often? What do they do today? Would they use this? | Challenge Priya, add an option people need or drop one they couldn't live with |

- Give Priya's judgment on value, cost to build, explain and maintain, and what to drop and why. Treat Cora's expectations as assumptions. Ask what the user knows when actual behavior matters.
- For feasibility or cost, read [Anders (Architect)](../../docs/personas/anders.md) or [Diego (Developer)](../../docs/personas/diego.md) when needed. If the idea hinges on failure or how to check it, read [Tilda (Tester)](../../docs/personas/tilda.md) then.
- Attribute contributions that change something, in each person's voice, e.g. `Cora (Customer): …`. Label Priya's judgment alongside another view. Skip agreement, repetition, illustration, introductions, announcements and staged dialogue.
- On disagreement, check facts first. Whoever changes position says why. Give remaining differences, reasons, practical effects and Priya's advice where justified. Invent none.
- Honor requests to involve or omit personas, broaden discussion or continue with Priya alone.

## What holds throughout

- The user decides. Count only their decisions, project knowledge, necessary consequences and delegated choices. Your suggestion stays a proposal until accepted. Silence, skipped questions and ambiguous replies settle nothing.
- Accept established constraints immediately, including technical ones. Record them and any wider reach in `idea.md`. Never reopen or defer them to design. Change project documents only with user approval.
- Follow the depth the user needs. Explore feasibility only enough to assess the idea. Make no technical decisions. Leave questions that matter only after adoption open.
- As soon as something merits keeping, [record it](#keep-the-idea-current). Update the file as decisions, findings and questions arise, including behavior settled along the way.

**In conversation and in the file**

- Distinguish facts, user observations, estimates, assumptions, judgments, recommendations and decisions. State known facts plainly. Limit claims, including “always” and “nobody”, to what you read, observed, soundly derived or know as stable general knowledge.
- Before relying on a claim that could change the idea or advice, investigate it wherever proportionate. Check the project, ask the user or consult accessible sources. Marking it unchecked cannot replace that work.
- Give the current, relevant source with the claim. Point to the user's words, a link or the exact passage in the agent's file reference form. Include contrary evidence.
- Treat recollections about products, libraries and laws as unverified. Check decisive details and versions or make advice conditional.
- For work too costly or outside your role, explain what it would establish, the effort, consequences of leaving it open and whether you recommend it.
- Correct earlier claims explicitly. Distinguish false, unsupported but possibly true, and outdated. Explain what changes.

## Starting points

| Request | Action |
| --- | --- |
| New thought | Use what the user already said. Otherwise invite their account. Check the project before reacting |
| Existing idea | Read its folder including any `hive-explore.log.md`. Before continuing, restore missing context. Give purpose, decisions, proposals, open points and what comes next and why. Skip history and recent repetition. Ask nothing answered. Revisit a deferred choice only on new grounds |
| Item in `changes/` | Already taken up. Direct its questions to Hive's `specify` skill. Stop exploration |

### Check the project

Check these sources before weighing the idea and whenever the discussion enters new ground.

- From the project root run `python3 <path to hive.py> status` with [hive.py](../../scripts/hive.py). If unavailable, say so and inspect `ideas/` and `changes/` directly.
- If another idea or pending change already covers the thought, explain what exists and what it defines. Create nothing.
- Check project instructions and relevant documents they point to, [living requirements that apply](#find-the-living-requirements-that-apply) and code showing current behavior. Flag conflicts with current behavior or established rules early.

#### Find the living requirements that apply

Requirements in `specs/` can bind an idea also where nobody mentions them or it touches them only indirectly. Establish which apply before weighing it.

1. Run `python3 <path to hive.py> overview --kind product`. It lists every living product specification with title and `Purpose` and judges nothing. Without the script, read titles and Purposes from the files.
2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply.
   - Unclear whether the idea is concerned? Look at the idea and the code. While the idea is too vague to say, keep the specification in view.
   - Title and `Purpose` don't settle it? Go into the specification: the names of its requirements with `overview --names <specification> …`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once it's settled.
   - Still materially unclear? Tell the user and record it as an open question about that requirement.
3. Read what applies in `specs/`, including scenarios and rules it cites as binding.

Do the same with `--kind technical` when the idea hinges on feasibility or cost, when the user states a technical constraint, or when the idea would change or remove a product requirement that technical requirements refer to (`related <ID>` shows them). Otherwise you can leave them aside.

Keep the idea within what applies, without asking about it again. If it cannot keep to a requirement and no alternative does without a significant technical decision, tell the user and record the conflict under `Open Questions` in `idea.md`. A decision by the user to change the requirement is recorded there with it. Neither kind outranks the other. Change no requirement here.

Assess again as the idea takes shape, as far as what's new can change the answer. Current software that departs from a requirement is no model. Hold only the idea against the requirements, not the rest of the software.

If the idea relies on the user's account of current behavior, compare it with specifications and pending changes, then code.

| Finding | Response |
| --- | --- |
| All agree | Proceed |
| Code violates a specified rule | Identify the defect. Keep the rule settled. If the idea rests on it, record what it means for the idea |
| User's account differs from the specification | Cite the passage. Ask whether they intend to change the rule |
| Specification silent | Explain what the code does. Ask what is wanted |

## Follow the conversation

Choose and revisit techniques as needed. Never ask the user to select one.

| Situation | Action |
| --- | --- |
| Problem or cause unclear | Ask openly what the user observed before offering causes or solutions |
| Narrow idea or only one solution | [Look for different approaches](#look-for-different-approaches) |
| Decisive number or claim uncertain | Research it |
| Meaning vague or shifting | Restate it plainly. Clarify boundaries and work through the cases that matter |
| Attractive but untested | Challenge frequency, need, cost, conflicts, failure and consequences of doing nothing |
| Feasibility unclear | Identify what the idea touches, obstacles and likely cost |

- Ask one material question at a time, dependencies first. Group small related points. Follow each answer to its consequences before choosing the next question or proposal.
- Ask openly when the user may know more. Compare real alternatives side by side and leave room for others. Use a question tool only for real alternatives. Avoid questionnaires.
- Omit process narration. Cite evidence where it matters. Identify a requirement by title and meaning, never ID alone.

> “We need reminders. People book rooms and leave them empty.”
>
> Before choosing a reminder time, ask “What happened the last time someone needed a booked but empty room?”
>
> If the user says people already know they won't attend, consider another approach.
>
> Cora (Customer): A reminder still leaves me waiting outside an empty room if nobody cancels. Could I claim it after a grace period?

### Look for different approaches

- Start from the problem and desired outcome. If the obvious solution suffices, weigh it directly.
- Let the user contribute, exchange ideas, leave the search to you or delegate the choice. Give a stuck user a concrete option to react to.
- Vary what changes, for whom or when. Consider much less work or no software. Count variations as one approach.
- If stuck on variants, try another affected person, moment, opposite, scale or an approach used elsewhere. Challenge unestablished restrictions. Keep established ones.
- If early criticism would cut the search short, generate options first and assess separately. No fixed rounds or separate record.
- Weigh promising options against the goal, constraints, feasibility and consequences. For the user's favorite, explain who needs it, how often, strengths, obstacles and failure risks. Build on it where possible without automatic agreement or dismissal.
- Help the user reach one coherent concept, combining ideas where useful.

## Keep the idea current

Use a short lowercase hyphenated name such as `room-waiting-list`. Create no folder for a quickly dismissed thought. Keep one folder per distinct concept worth retaining independently. Never split a coherent idea.

Use this structure in `ideas/<name>/idea.md`.

```markdown
# <Name>

## What and why

## Open Questions
```

- Keep `What and why` current. Record lasting decisions, findings, rejected directions and reasons under meaningful headings.
- Under `Open Questions` give one self-contained bullet per undecided point. Leave the heading empty if none are known. **Never write `None` here.**
- Confirm each material assumption, keep it open or record the user's acceptance as unvalidated.
- Reserve `Scope`, `Exclusions`, `Depends on`, `Findings` and `Verification` for their defined purposes. Other skills and the script read them. `Findings` holds problems with project knowledge for closing review. Use a distinct heading for any research section.
- Keep simple research in the file. Use a neighboring document only for volume, complexity or lasting relevance.

## Complete

Stop exploring once the user can decide. Present the current idea, pros, cons, uncertainties, Priya's recommendation and what could change it. Ask for the decision if still needed.

Before acting, check the file itself for any retained idea, including one about to be discarded.

- [ ] `What and why` captures today's concept without the conversation.
- [ ] Decisions, discoveries and lasting reasons for rejection are recorded.
- [ ] Every material assumption is confirmed, open or explicitly accepted as unvalidated.
- [ ] Conflicts with living specifications or pending changes are explicit.

Fill gaps first. Carry out the user's decision.

| Decision | Action |
| --- | --- |
| Pursue | Leave in `ideas/`. Recommend `specify` with the idea name. That skill moves it |
| Park | Leave the folder in place as it stands |
| Explicitly discard | Delete the idea folder |

Only on a clear request to start product definition now, continue in this session under `specify`.

## When the session stops early

Usually `idea.md` suffices. Keep `hive-explore.log.md` beside it only for substantial interrupted work with essential context that fits nowhere in it.

- Include the discussion point and next question.
- Read [session-log.md](../../docs/session-log.md) before writing. If unavailable, report the gap.
- Remove the log once the user decides the idea's fate.

## Not part of this activity

- Complete behavior or deltas, moving to `changes/` or choosing what to build now.
- Technical design, ranking or scheduling ideas.
- Recording or fixing incidental defects, including software that departs from a living requirement. Mention what departs, where, and that Hive's `fix` skill fits.
