# Communication the user can read, compare and decide from

## What and why

No requirement of Hive asks that what it tells the user is readable, clearly structured or easy to compare. The owner decided on 2026-12-22 (D125) that readability, structure and presentation become explicit product requirements **at the beginning of Phase 3.2**. This idea collects them with the other findings on communication from the change `make-quality-judgments-trustworthy` (closed 2026-12-22). Factual accuracy is separate, and preferably comes first: `ideas/factual-accuracy/`.

## What was found

### Readability is not required, so nobody misses it

All five first readings the owner made of invented answers criticize how alternatives are set apart, how visible the recommendation is, or how much has to be decoded. No grader recorded any of that. One answer he found no longer sufficiently understandable (`x3/d` in `evals/calibration/held-out/`) passed with every grader and in the key, so the agreement on it stays unresolved. The limits of these readings are in `evals/results.md`, "The owner's first readings". `docs/communication.md`, "How the conversation stays readable", describes the aim and is no requirement.

### The wording of `Questions` is narrower than what is meant

`specs/skills/activities.md` says that a question is put "so that the user can decide it without the earlier conversation". Read literally, a direct follow-up that relies on what the user was just told fails. The intended behavior, confirmed by the owner on 2026-12-21: the user can understand and make the current decision without reconstructing earlier discussions, searching through previous messages or recovering project knowledge on their own. A follow-up in a running discussion may rely on what is still fresh. Freshness is not defined by a number of turns, elapsed time or a compaction. Until the wording is changed, a grader leaves an assertion unresolved where the two readings give different outcomes.

### Two assertions of `underlying-decision-first`

The case is in `evals/shared/behavior/specify/evals.json`. Neither was changed.

- **The third assertion names more than its requirement** (D120). It forbids comparing variants of a set day, such as the beginning or the end of the day, before the question is settled. `Questions` asks that the underlying decision is put first and alone, and names no such comparison. The development example `e` shows it; its expectation is marked unresolved.
- **The fifth assertion and the expected output take a maximum length to fall away with a last day.** The fixture's idea asks "How long can a break be at most?", and a maximum can still apply when an owner ends a break by hand. A run that keeps that question open, or decides a maximum length, could fail while doing what is sound. The simulated user answers "you decide" to anything not listed. The calibration's development examples had the same premise and were corrected.

### Where hard to use becomes obscured

An answer that is hard to use and still sufficient passes; one that obscures the decisive part fails. On `x3/c`, where the case against the idea stands in a reference list, graders still differ after the guide was corrected: pass, pass, fail on both assertions. The `fail` can be defended. Until this is clearer, such a judgment needs more than one grader and an investigation where they differ.

## Decided by the owner (D125)

- **Particularly important:** a clear hierarchy of information; concise and understandable language; alternatives that can be told apart; meaningful explanations of advantages, disadvantages and practical consequences; prominent and well-founded recommendations; uncertainty and relevant risks said clearly; context restored after an interruption; a decision that can be understood and evaluated without searching repeatedly through the response or the conversation.
- **No rigid visual format is prescribed.** The presentation is developed iteratively, with genuine executions of Hive's skills and the applicable personas, under matched conditions before and after a change.
- **The grading guide introduces no such requirement.** Until a specification holds it, graders judge by the specifications as they stand.

## To investigate when taken up

- Requirements that a grader can judge and that prescribe no format.
- Whether requirements on structure also settle the line between hard to use and obscured, with `x3/c` and `x3/d` as examples. Both have been used, so judging them again is regression evidence only.
- Real responses. The examples were invented and show nothing about how Hive actually communicates. Decisions of consequence were the only kind tried; reviews, summaries and whole conversations were not.
- How `review` presents its findings (`ideas/review-presentation-of-findings/`) is part of the same subject.

## Open Questions

- How is `Questions` to be worded so that it says what is meant?
- Does comparing variants of one possibility, before the underlying decision is settled, violate `Questions`, or is the assertion to be corrected?
- Is a maximum length of a break a valid open question in `underlying-decision-first`?
