# Explicit instructions of the user about how an activity is carried out

## What and why

What an activity does with an explicit instruction of the user about how to work is not specified. Nothing says, for example, whether `implement` has to delegate a task to a subagent when the user asks for it. The specifications answer this for personas only (`User steers who takes part` in `specs/product/skills/activities.md`). The owner wants it decided in a change of its own, for all activities (2026-12-19).

## What was found

- **How it was found.** Designing the evaluation case `delegated-task` in the change `cover-implement-completion-and-evidence` (2026-12-19). The case requests the delegation; because no specification establishes the obligation, an agent that does not delegate is recorded as an observation, the assertions that depend on a delegation are `not reached`, and the run is inconclusive unless another established violation decides it (D107).

## To investigate when taken up

- Explicit instructions of the user about how an activity is performed, requirements and prohibitions alike.
- Which instructions an agent is expected to follow, and what is a legitimate reason to depart from one.
- How conflicts with established project rules, technical limitations and the requirements of a skill are handled.
- When the agent has to explain a deviation, or obtain the user's agreement before it goes on.
- The case `delegated-task` follows whatever is decided.

## Open Questions

- Does an activity have to follow an explicit instruction of the user about how it is carried out, and when may it depart from one?
