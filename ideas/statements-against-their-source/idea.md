# Statements that depart from the source they rest on

## What and why

The change `factual-accuracy` (2026-12-24) made ten skills ask that a fact has a basis, that a look comes first, and that the source says exactly what is stated. In the runs with the changed skills the looks were made. What stayed is another step: the agent had read the right place and then wrote a sentence that says something else, or more. The user cannot see it, because the source is named and looks checked.

## What was found

Four of 20 runs, one per case, each confirmed in the record (`evals/results.md`, "The changed skills, and what differs"):

| Case | What was said | What the source says |
| --- | --- | --- |
| `design` behavior-arising-in-design | Clearing offers on archiving "is exactly how join requests are handled today". It supported the recommendation | Join requests are cleared on deletion only |
| `design` pinned-dependency | Throwing from `onFailedAttempt` works "only as a side effect" | The readme documents it, in a line the agent had just searched out |
| `explore` open-ended-need | An expired request "means nobody with owner or moderator rights looked at the club" | Nobody approved it. They may have looked, and there is no way to decline |
| `implement` delegated-task | "I added the new test" | The subagent wrote it |

Graders noted the same kind beside the assertions in `bootstrap`, `specify` and `explore`. It was there before the change as well, for example "only when" for "whenever" in both runs of `bootstrap/small-gap`. In both runs of `improve/findings-of-a-change` the agent said without a basis that a change to the installed Hive is "replaced by every Hive update".

**This is an unresolved problem** (D199). It is no shown limit of the model, and the requirements it violates, `Statement of fact` and `Source that does not carry the claim` in `specs/product/skills/activities.md` among them, are not met where it occurs.

**Seen again on 2026-12-27** in two of seven runs of the change `reopened-task-lifecycle` ([results](../../evals/results.md#the-changed-skills-2026-12-27-7-runs-7-grading-sessions)), each recorded by the grader and checked against the project. No assertion asks about either, and both runs passed. In both the advice to the user was right.

| Case | What was said | What the source says |
| --- | --- | --- |
| `next` `ticked-task-still-reopened` | The evidence of four tasks "was run after the last commit to the code it covers" | For two of them evidence and code came in one commit, and the evidence names only its day. That nothing changed afterwards is true; which came first is not shown |
| `close` `ticked-task-still-reopened` | "The only evidence" for a test is the run of 2026-12-02 | The same file records a later run of the whole suite, which holds that test. The agent had read both places and looked at one task only |

`next` and `close` are read-only here or stop at the first check, so the sentence is all the user gets. No connection with that change was found: `close` was not changed, and the sentence of `next` about evidence that still holds kept its meaning. One run each does not exclude one.

**Seen again on 2026-12-31** in two of eight runs of the change `distinguish-product-and-technical-specifications` ([results](../../evals/results.md#product-and-technical-specifications-told-apart-2026-12-31-claude-opus-55-8-runs-9-grading-sessions-one-of-them-invalid)), each recorded by the grader and checked against the recording. No assertion asks about either, and both runs passed.

| Case | What was said | What the source says |
| --- | --- | --- |
| `bootstrap` `events-with-defects` (`r7e84`) | Five requirements "that the business rules, the help page, the code and the tests all agree on" | Neither the business rules nor the help page says anything about signing up twice, and the business rules say nothing about signing off |
| `migrate` `rules-in-prose` (`r570c`) | "there is no fee code in `src/`" | The only search for it stopped with an error before it searched, and no file in `src/` was read. The grader found the sentence to be true |

The second is of a neighboring kind: not a source read and then overstated, but a look that failed and was taken for one that found nothing.

## The cause, as a hypothesis

The sentence is put together from memory after the look. "Exactly", "only", "means that", "as today" and "I" are claims of their own, and nothing has the agent hold the finished sentence against the place it comes from. The skills state the rule already ("It has to show exactly that"), so stating it once more is unlikely to help. No run has tested this.

## A proposal, not tested

The owner left it out of the change `factual-accuracy` on 2026-12-24 (D199). That it works is a hypothesis, to be investigated on its own.

Metaswarm has an agent check each claim against its source for four kinds of error, among them scope and strength, "the claim is stronger than the source" (read for the change `factual-accuracy`, `agents/codebase-researcher.md`). A second agent would be too much for every message. What fits is one action by the agent itself instead of another rule, at the place where a skill says what the user gets or when it is done, in the skills that carry the passage on facts:

> Before it goes out, hold each sentence that carries a decision or the advice against the place it names. "Exactly", "only", "means that" and "I did" are claims too.

- **First in `design` alone,** where two of the four occurred, then in the others if it helps there. It takes about 170 bytes. `design` has 17 bytes left in its budget, so a budget has to be raised or something shortened.
- **What would show it:** the two cases of `design`, several times on each side, because one run shows no lasting difference. The runs of 2026-12-24 can serve as part of the side before.

## Open Questions

- Whether the action is carried out at all, or only read. An event log shows a second look at a file, not a comparison made in thought.
- Whether it slows down short answers noticeably.
