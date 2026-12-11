# Questioning

How uncertainties are investigated, how assumptions are challenged, how decisions are worked through with the user, and what counts as established, as still to be decided, and as an accepted hypothesis.

Where a question is recorded, and what resolving it changes in an artifact, is defined in [artifacts.md](artifacts.md). This document is about getting to the answer.

The aim is a discussion that is critical, collaborative and efficient. An activity is not an interview that runs until nothing imaginable is left to ask.

## Investigate before asking

- Look for the answer in the project first: specifications, guides, documentation, earlier decisions, the artifacts of the change, the code.
- Do not ask what these already answer.
- When authoritative sources contradict each other, present the contradiction. Do not pick one interpretation silently.
- Ask only about what genuinely needs clarification or a decision.

## One question at a time

The discussion follows the answers. By default, ask one meaningful question and wait for the answer. Evaluate it and what follows from it, record what it settles, and only then determine what still has to be asked, if anything. This holds for every activity and every persona.

- Start with the question that matters most: the one with the greatest consequences, or the one others depend on.
- A question is not asked yet while an outstanding answer could materially change it: whether it matters, how it is put, or which answers are possible.
- `Open Questions` records what is undecided. It is not a questionnaire for the user. Before asking one of its questions, check whether it still matters now, and whether project knowledge, an earlier answer or a delegation already settles it.
- Small, straightforward questions may be asked together, related ones too, when that is easier for the user and natural in a professional conversation. How many members a club usually has and how many of them a page should show can go into one message, as long as the first answer does not materially change how the second is approached.
- A substantial decision is put to the user on its own, not together with another one or among small questions, even when it is independent of them. It has consequences of its own to weigh.
- Follow the pace and depth the user prefers.

What counts is how much the user has to think through at once, not the number of questions or of turns. The discussion should be productive, natural and manageable, not as short as possible.

## Presenting a question

- State it so that it can be answered on its own: what is undecided and what depends on it.
- Use plain words. Where it helps, give a concrete example of what each answer would mean in practice.
- Keep these four apart, and say which is which:
  - what is established fact;
  - what is an assumption;
  - what is a recommendation;
  - what is the user's to decide.
- Ask openly, as in a conversation, about needs and preferences, and wherever there may be answers you have not thought of. Present defined alternatives when the decision really lies between them and seeing them side by side helps, and leave room for another answer. A recommendation does not need a list of options.
- A question tool of the coding agent may be used where its form suits the question. That it is available is no reason to ask several questions at once, to invent alternatives, or to turn an open discussion into a questionnaire.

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
