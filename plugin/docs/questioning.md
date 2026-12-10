# Questioning

How uncertainties are investigated, how assumptions are challenged, and how decisions are worked through with the user.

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
- A rule that is not established is asked about, stays an open question, or is left out when the work does not need it. What was agreed is never left out this way, and neither is an unresolved question that matters for the current scope.

## Keep the artifact current

- Write each answer into the responsible artifact when it is given. Decisions do not pile up in the conversation until the end.
- Remove a question from `Open Questions` only when it is actually resolved: by authoritative evidence, by the user's explicit decision, or by a valid delegation.
