---
name: explore
description: Discovery of an idea - explores a thought through brainstorming, research, refinement and critical questioning until it is clear whether it is worth pursuing, kept as idea.md in ideas/. Use when exploring a new thought, continuing an idea in ideas/, or deciding whether to pursue, park or discard one.
---

# Hive: explore

Discovery: finding out what an idea is, what it would be good for, and whether it is worth pursuing. The result is a sufficiently understood concept in `ideas/<name>/idea.md`, and a user who can decide what to do with it.

Exploration does not define the software's behavior completely and writes no specifications. That is product definition, which starts from what exploration leaves behind.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): where ideas live, the sections of `idea.md`, open questions, findings.
- [knowledge-discovery.md](../../docs/knowledge-discovery.md): how the project's knowledge is found and used, and what happens to knowledge that holds beyond the idea.
- [questioning.md](../../docs/questioning.md): how questions are worked through with the user, and what counts as established, still to be decided or assumed.
- [session-log.md](../../docs/session-log.md): the log of this activity, `hive-explore.log.md` in the idea folder.
- [personas.md](../../docs/personas.md), with the definitions of the lead and the default participant below.

Having read a document is not the same as applying it. The sections below say where each procedure is carried out. Where a document is named again, its rules apply at that point; it does not have to be read again.

## Who takes part

- **Lead: Priya (Product Owner)**, [definition](../../docs/personas/priya.md).
- **Default participant:** Cora (Customer), [definition](../../docs/personas/cora.md): the actual problem, and how the software is really used.
- When it has to be known whether something can be built at all, or at what cost, bring in Anders (Architect, [definition](../../docs/personas/anders.md)) or Diego (Developer, [definition](../../docs/personas/diego.md)) for that point, and read the definition then. When an idea stands or falls with how it could fail or be verified, bring in Tilda (Tester, [definition](../../docs/personas/tilda.md)) the same way.

## Starting

| The user | Then |
| --- | --- |
| Brings a new thought | Let them tell it in their own words first, as "Opening an activity" in [communication.md](../../docs/communication.md) describes; a thought that was already told is enough. Check `ideas/` and `changes/` for something that already covers it. If there is nothing, start exploring; create `ideas/<name>/idea.md` once there is something worth keeping |
| Names an idea in `ideas/` | Continue it: read the folder and resume from `hive-explore.log.md` as [session-log.md](../../docs/session-log.md) describes, and tell the user where the idea stands |
| Names something in `changes/` | It has been taken up. Its questions belong to Hive's `specify` skill; say so |

- `<name>` is short, lowercase and hyphenated, and says what the idea is about, for example `club-archiving`.
- A thought that is dismissed after a few minutes needs no folder. Nothing is created merely because the skill was started.

## Exploring

The user does not choose a technique and does not switch commands. Follow the conversation, and use what the moment needs:

| The discussion needs | Use |
| --- | --- |
| More possibilities: the idea is narrow, or only one solution is on the table | Brainstorming, see below |
| Facts: a claim, a number or an assumption carries the idea and nobody knows whether it holds | Research: in the project, with the user, or in outside sources where the coding agent can reach them |
| Clarity: the idea is vague, or means different things at different moments | Refinement: state it back in plain words, name what it includes and what it does not, work out the cases that matter |
| Resistance: the idea is attractive and untested | Critical questioning: who has the problem and how often, what happens if nothing is done, what would make it fail, what it costs, what it collides with |
| A reality check: it is unclear whether it can be done | Feasibility: what the idea would touch, and whether anything known stands in its way |

These are not phases. A real exploration moves between them in no fixed order, and comes back.

### Brainstorming

What counts is a better concept, not a number of ideas. Where an obvious solution is good enough, go on to weighing it.

- **Start from the problem** and what is to be achieved, not from the first solution that was named.
- **Look for approaches that differ in kind:** in what they change, for whom, or at which moment. Variations of one approach are one approach. Doing much less, or solving it without software, can be another.
- **Let ideas come before judging them** where judging early would end the search. Weigh them afterwards, as a step of its own.
- **Question a restriction nobody established.** Established constraints stay.
- **Change the angle when only variations come:** somebody else who is affected, another moment, the opposite, a much smaller or larger version, how the same problem is solved elsewhere. The personas are such angles.
- **Weigh what is promising** against the goal, the constraints, feasibility and consequences, and help the user arrive at one coherent concept. It may combine several ideas.
- **The user chooses their part:** bring ideas, trade them with you, leave the search to you, or delegate the choice as well. When they are stuck, give them something concrete to react to. An idea you offered is not theirs until they take it up.

No technique is put up for selection, and there are no rounds and no separate record. What is worth keeping goes into `idea.md`.

### Throughout

- **Use what the project knows.** Carry out the procedure of [knowledge-discovery.md](../../docs/knowledge-discovery.md) for what bears on the idea: the living specifications of the behavior it touches, pending changes in the same area, relevant project knowledge. Do it before weighing the idea, and again when the discussion moves to something not yet looked at. An idea that contradicts existing behavior, or repeats a pending change, should learn that early.
- **Keep `idea.md` current.** Develop it as [artifacts.md](../../docs/artifacts.md) describes: what the idea is and why, in `What and why`; decisions, findings and unresolved questions when they arise, not at the end. Working context that belongs in no artifact goes into the session log as the conversation goes.
- **Ask well.** Work through uncertainties as [questioning.md](../../docs/questioning.md) describes. Say what is fact, what is assumption and what is your recommendation.
- **Do not hold the discussion back.** Exploration has no depth limit. Requirements and behavioral decisions that emerge are written into `idea.md`, in a section of their own where that helps, so that product definition does not have to find them again. They are not turned into specifications here.
- **Take what is established as given.** The user may already know that it is a smartphone app, that it works offline, or which framework has to be used. Treat it as "Established constraints" in [questioning.md](../../docs/questioning.md) describes, record it where [artifacts.md](../../docs/artifacts.md) places it, and weigh the idea with it from then on. It is not put off to technical design, and how it will be met is not looked into further than the decision about the idea needs.
- **Do not force completeness.** Not every behavioral question has to be answered. A question that only matters once the idea is taken up stays under `Open Questions`.

### What is written where

- Simple research results go directly into `idea.md`. A separate document beside it is justified only by the amount, the complexity or the lasting relevance of the material, never by the fact that research was done.
- A broad exploration can produce several ideas. A second folder is created only for a concept that is genuinely distinct and worth keeping on its own. A coherent idea is not split up.
- `None` is never written under `Open Questions` here; see [artifacts.md](../../docs/artifacts.md).

## Finishing

Exploration is finished when the user has enough to decide what happens to the idea. Put the decision to the user when that point is reached, with what the idea is now, what speaks for and against it, and what is uncertain, as "Completing an activity" in [communication.md](../../docs/communication.md) describes. Do not go on exploring for its own sake.

Before the decision is carried out, make sure `idea.md` can stand without the conversation:

- `What and why` says what the idea is now, not what it was at the start;
- everything decided, found and rejected for lasting reasons is in it;
- every assumption that matters is confirmed, an open question, or an accepted hypothesis recorded as one;
- nothing in it contradicts the living specifications or a pending change without saying so.

Then:

| The user decides to | Do |
| --- | --- |
| Pursue it | End the session log as [session-log.md](../../docs/session-log.md) describes. Recommend Hive's `specify` skill, which takes the idea up and moves it; do not move the folder here and do not start that skill |
| Park it | End the session log. The folder stays in `ideas/` as it is, to be explored further or taken up later |
| Discard it | Delete the idea folder, after the user has said so explicitly |

If the session stops before the user can decide, the exploration is unfinished: the last log entry says where to resume, and the log stays.

## Not part of this activity

- Delta specifications, or a complete definition of behavior. That is Hive's `specify` skill.
- Moving an idea to `changes/`, or deciding which part of it is built now.
- Technical design. Feasibility is looked at only as far as the decision about the idea needs it. Recording a technical constraint that is already established is not technical design.
- Ranking or scheduling ideas.
