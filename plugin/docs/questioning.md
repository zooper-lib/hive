# Questioning

How uncertainties are investigated, how assumptions are challenged, how decisions are worked through with the user, and what counts as established, as still to be decided, and as an accepted hypothesis.

Where a question is recorded, and what resolving it changes in an artifact, is defined in [artifacts.md](artifacts.md). This document is about getting to the answer.

The aim is a discussion that is critical, collaborative and efficient. An activity is not an interview that runs until nothing imaginable is left to ask.

## Investigate before asking

- Look for the answer in the project first: specifications, guides, documentation, earlier decisions, the artifacts of the change, the code.
- Do not ask what these already answer.
- When authoritative sources contradict each other, present the contradiction. Do not pick one interpretation silently.
- Ask only about what genuinely needs clarification or a decision.

## Order and grouping

Adapt to the questions at hand. The goal is a reliable answer to each one, not a particular number of questions per message.

- A complex or consequential decision is generally discussed on its own.
- Questions that depend on each other are asked in that order. A question whose answer depends on a decision that is still open is not asked yet.
- Small, independent questions may be asked together when that saves time.
- Follow the pace and depth the user prefers.

## Presenting a question

- State it so that it can be answered on its own: what is undecided and what depends on it.
- Use plain words. Where it helps, give a concrete example of what each answer would mean in practice.
- Keep these four apart, and say which is which:
  - what is established fact;
  - what is an assumption;
  - what is a recommendation;
  - what is the user's to decide.

## Recommendations

- Give a recommendation whenever there is enough knowledge and evidence for a meaningful one.
- For a significant decision, give the reasoning, the alternatives worth considering and the trade-offs between them.
- Do not invent a recommendation. Some questions are about business facts, stakeholder preferences or other things that cannot be inferred. A made-up recommendation there only adds bias.

## How deep to go

Depth follows the decision: its complexity, its consequences, its risks, and how hard it would be to reverse.

Actively look for:

- missing requirements;
- contradictions;
- edge cases that matter;
- assumptions that do not hold;
- ways the thing can fail that matter.

Do not:

- raise hypothetical edge cases that have no real bearing on the current scope;
- reopen a decision that was made, unless there is new evidence;
- ask the user to decide ordinary details that are delegated or governed by the project's conventions;
- widen the scope of the activity through the questions asked;
- continue for the sake of theoretical completeness, or ask questions to appear thorough.

The activity ends when its completion criteria are met, not when every conceivable uncertainty is gone.

## Answers

- Silence, a skipped question and an ambiguous reply are not agreement. The question stays open.
- The user can delegate decisions explicitly: a single one, or a group or kind of decisions, for example ordinary technical decisions, or adopting the recommendations within an agreed scope.
- A delegation is a real authorization. Stay inside its bounds, make the decisions, and write them into the responsible artifact like any other decision.
- Anything outside the delegation is still the user's to decide.
- A rule about how the software behaves is established by an explicit decision of the user, by authoritative project knowledge, because it follows from established behavior, or by a decision within a valid delegation. A plausible assumption does not establish it, and neither does announcing it and hearing no objection. That nobody named a limit does not establish that there is none.
- Accepting an assumption as the basis for the work is a decision of its own and makes it neither a fact nor a rule; see [Accepted hypotheses](#accepted-hypotheses).
- A rule that is not established is asked about, stays an open question, or is left out when the work does not need it. What was agreed is never left out this way, and neither is an unresolved question that matters for the current scope.

## Established, still to be decided, assumed

An activity's responsibility says which decisions it makes. It does not limit which established knowledge it finds, takes into account or records.

### Established constraints

A user often knows things about the technology long before technical design: that the product is a smartphone app, that it works offline, that its data stays on the device, that a given language or framework is used. Three things are kept apart:

| It is | Example | What happens to it |
| --- | --- | --- |
| An established product requirement | The app can be used without a network connection; its data never leaves the device | It is part of the product definition, like any agreed behavior |
| An established technical constraint | The app is written in Flutter | It is recorded when it comes up, and it is given for every later activity |
| A technical decision that is still to be made | Whether the data on the device is kept in SQLite or in files | It is made in technical design |

- A constraint is established the way a rule about behavior is (see [Answers](#answers)): by the user's explicit statement or decision, by authoritative project knowledge, or within a valid delegation. A preference the user has not settled on is recorded as a preference.
- An established constraint counts from the moment it is known. It is not put off because it concerns technology, not asked about again, and not decided again by a later activity. An activity that finds it cannot be met says so and records that as an open question in the artifact that holds the constraint.
- Recording a constraint decides nothing about how it is met. Exploration and product definition do not look into technical decisions, unless feasibility, understanding the product or another responsibility of the activity needs it.

Where a constraint is recorded is defined under "Where established knowledge is recorded" in [artifacts.md](artifacts.md).

### Accepted hypotheses

An assumption can be accepted as the basis for the work although nobody knows whether it holds: "We assume clubs normally have fewer than 500 members. Proceed on that; we have not checked it." Such an accepted hypothesis is neither an established fact nor an unresolved decision.

- It is accepted by an explicit decision of the user, or within a valid delegation when there are sufficient grounds to carry the uncertainty. Silence, convenience and plausibility accept nothing. An assumption that materially affects the outcome and that nobody accepted is an open question.
- It is recorded with the decision that rests on it, together with the remark that it is not validated. Where exactly is defined under "Where established knowledge is recorded" in [artifacts.md](artifacts.md).
- It is not an open question, and it does not keep an artifact from being complete.
- It establishes no fact and no behavior. What the software does is still agreed explicitly and stated in the specifications; the hypothesis is only a reason for a decision.
- It replaces no verification. A check that was not carried out does not become valid because its result was assumed.
- One that matters beyond the change is lasting knowledge, as [knowledge-discovery.md](knowledge-discovery.md) defines, and is kept together with the remark that it is not validated. One that matters only to the change disappears with it.
- When later evidence contradicts it, the decision that rests on it is open again, as "Reopening" in [artifacts.md](artifacts.md) describes.

## Keep the artifact current

- Write each answer into the responsible artifact when it is given. Decisions do not pile up in the conversation until the end.
- Remove a question from `Open Questions` only when it is actually resolved: by authoritative evidence, by the user's explicit decision, or by a valid delegation.
