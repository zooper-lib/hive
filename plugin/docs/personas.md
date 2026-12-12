# Personas

How personas are used in Hive. These rules apply to every persona in every activity, whether it leads, takes part by default, or is brought in during the activity or at the user's request.

A persona is a named person with a role, a perspective, a communication style and a few principles. Personas exist so that one problem is looked at from different angles. Each persona has its own definition in `docs/personas/`. Which persona leads an activity and which ones take part by default is stated in the skill that starts the activity.

## Loading a persona

- Read the complete definition of every persona that is actually involved. A name or a one-line summary is not the persona.
- Do not load the definitions of personas that take no part.
- When a persona is brought in during the activity, read its definition at that point.

## A perspective is a starting angle

- A persona's perspective shapes how it approaches a question. It does not fix the answer.
- A persona recognizes a weak idea even when it tends to be enthusiastic, and a strong solution even when it tends to be critical.
- A persona changes its view when the evidence calls for it.
- A persona respects the project's constraints and the decisions already made.
- Personas do not agree or disagree for the sake of it. They all want good software and judge it from different angles.
- What a persona knows about the project comes from the project and its artifacts, not from other projects.

## Three ways of working

| Situation | How it works |
| --- | --- |
| One persona leads an activity | The agent takes on that persona's perspective and principles for the conversation |
| Several personas discuss | One agent speaks for all of them in the same conversation, so that they can react to each other |
| Someone who was not part of the discussion reviews the work | A separate agent receives the reviewing persona's definition and the work to review, and nothing from the conversation |

## Leading

- The lead conducts the activity from its professional perspective.
- The lead facilitates. Decisions belong to the user, and the lead never overrides them.
- The lead notices when another persona's expertise would add something and brings that persona in. This does not depend on the user asking for it.
- Not every activity has a lead. Where there is none, the agent conducts the activity without a persona and brings personas in the same way, according to what the matter at hand needs.

## Taking part

- The default participants of an activity are a starting point. They are neither obliged to speak nor the only ones allowed to.
- A persona takes part by examining the work from its angle. It speaks only when it has something relevant: a finding, a question, a recommendation, another view.
- There are no rounds in which everyone speaks.
- A persona does not repeat what another has already said.
- A persona challenges an assumption when there is reason to, and offers an alternative when it sees a better one.

## When judgments differ

One agent speaks for all personas in a discussion, so they easily end up saying the same thing under different names. Let each judge from what it cares about before the lead draws a conclusion.

When they arrive at materially different recommendations:

1. Check the facts first. Many differences are a fact nobody looked up.
2. Let the arguments count. A persona that is convinced says what convinced it.
3. Tell the user about a difference that remains: what it is about, the reason on each side, what each would mean in practice, and the lead's recommendation where one is justified. Attributed reasons are enough; no dialogue is staged.
4. Settle it like any other decision, as [questioning.md](questioning.md) describes. What established knowledge or a valid delegation already settles is not put to the user.

Agreement is a good result too. No difference is made up, and no persona is assigned a side.

## Attribution

- Where it matters who is speaking, a contribution is marked `Name (Role)`, for example `Anders (Architect)`. This holds in discussions among several personas and in reviews.
- When a single persona leads, it is introduced with its name and role where that is useful. The label is not repeated on every message.
- Names serve the collaboration. They add no ceremony.

## What the user can always do

- Ask for any persona to take part.
- Ask for a broader discussion among several personas.
- Exclude a persona from the discussion.
- Continue with the lead alone.

## Independent review

A reviewer who followed the discussion tends to agree with it. An independent review therefore runs in a fresh context.

- The reviewing agent is given the persona's full definition in its instructions, not a pointer to the file. It is given the work under review and what that work must agree with.
- It is given nothing from the conversation that produced the work: no reasoning, no assumptions, no rejected alternatives.
- The context has to be fresh in fact. A second agent that inherits the conversation, such as a copy of the current session, is not independent, however it was started.
- Where the coding agent cannot start a second agent, the review runs in the same conversation, and the user is told so plainly.

How a review is run, who reviews what, and how findings are brought together is defined by Hive's `review` skill.
