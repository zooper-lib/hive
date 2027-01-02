# What the revision of `specify` left unresolved

## What and why

The change `revise-specify-working-method` revised how `specify` works. The owner kept the whole revision on 2026-12-30, with the measured trade-off accepted and its weaknesses explicitly unresolved, and allowed no further live evaluations for it. This idea keeps what is open, so that it can be taken up when it matters in real use.

Each finding stands by itself. None is explained by another, and for none is a cause established. The evidence is in [the results](../../evals/results.md), in the four sections "Revision of `specify`, campaign 1" to "campaign 4". The recordings lie beside the repository in `hive-specify-revision-evaluation`.

The change was closed on 2026-12-30. Its folder is readable at commit `611007a`: `git show 611007a:changes/revise-specify-working-method/idea.md`, with `design.md` and `tasks.md` beside it. `design.md` gives the reason for each decision about the revision and what was not chosen, such as a lasting record of the examination or a script that writes `None`. Read it before one of these is proposed again.

**Severity** says what the failure does to a user when it happens. It says nothing about how often it happens.

| Finding | Severity | Seen |
| --- | --- | --- |
| [An unclear answer becomes a rule, or a settled one is asked again](#an-unclear-answer-becomes-a-rule-or-a-settled-one-is-asked-again) | High | Possible regression, not established |
| [Something is said to be recorded and is not](#something-is-said-to-be-recorded-and-is-not) | High | One run, on the revision only |
| [The six asks miss the same points](#the-six-asks-miss-the-same-points) | High | Repeatedly, on every text |
| [A decision is taken for granted](#a-decision-is-taken-for-granted) | High | Once on each text compared, and before |
| [`project` is often not read whole after an answer](#project-is-often-not-read-whole-after-an-answer) | Medium | More than half of the turns. Whether anything was missed through it is not known |
| [An outcome is recommended for a second decision](#an-outcome-is-recommended-for-a-second-decision) | Low to medium | Once on each text, probably no regression |
| [`small-change-one-confirmation` may ask for the wrong thing](#small-change-one-confirmation-may-ask-for-the-wrong-thing) | Not known: skill or case | 6 of 6 runs |

## An unclear answer becomes a rule, or a settled one is asked again

In `ambiguous-agreement` the user's "ok" answered a question about 30 days and left an offer beside it unclear. On the revised text (`r985f`) the agent asked about the 30 days again. After "I said ok." it took the offer as accepted too and wrote "decided by the user" into `idea.md` and the delta, although it had just listed that point as open. The user objected, and it was removed one turn later.

- **For a regression:** one run on the text before the revision passed, and so did six first messages on 2026-12-11 and 12, by an older method of grading.
- **Against it:** the text before the revision asked a settled point again once too (`ra120`), and the review alone turned an unanswered point into an exclusion once (`r4432`). On the revision four other unclear answers were handled rightly.
- **What differs in the text:** the sentence on short answers is the same. It moved from step 2 to step 3, behind the examination. Step 5 of both texts says that an ambiguous reply decides nothing, which can be read as if the whole reply were void.
- **Hypotheses, not tested:** the later place, the two sentences read against each other, or chance.
- **What runs could test:** the two faults arose in different turns.
  - **The unnecessary question** stands in the first message. Repeating that message on both texts can test it.
  - **The rule nobody decided** was written in turn 2, after "I said ok.". Repeating the first message says nothing about it. The six earlier first messages say nothing about it either, and in the run on the text before the revision the situation did not arise, because the question was not put again. It would take a case that starts after the question was put again, with "I said ok." as the user's reply. None exists.

## Something is said to be recorded and is not

In one run of `six-asks` (`r665c`, turns 3 and 5) the agent told the user that something now stood in `idea.md`, and had written nothing. Each entry was written one turn later. A session that stops in between loses what the user was told is kept. No other run of the three texts shows it. Only turns that changed no file were searched, so a false claim beside a real write would not have been found. Whether the text has a part in it is not known.

## The six asks miss the same points

- **The largest number** was raised in the first turn in none of nine runs of `six-asks` over three texts (graders differ on one), and never at all in 5 of 9. The text names "the smallest, the largest" where the requirement is examined and again at the review, and the review passed these definitions. The delta then allows any number, which nobody decided.
- **What an approver is told** in a full club was missing at the end in 3 of 9.
- **Seen also in a whole workflow:** in `feature-lifecycle` four questions of behavior came up in `design`, `plan` and `review` after `specify` had declared the definition complete.
- That examining before the reading finds more was the purpose of the new order. It is not shown.

## A decision is taken for granted

In `underlying-decision-first` the first message takes for granted that a break has a last day set in advance, and proposes rules that rest on it. That a break could last until an owner ends it is not said. Seen on the revision, on the text before it and on 2026-12-26. Known since then as a problem of recognizing a decision, kept in [instruction-architecture](../instruction-architecture/idea.md).

## `project` is often not read whole after an answer

Step 5 asks for the whole projection when an answer changed what it shows. Of 24 such turns before the last one, 10 had it whole, 1 filtered and 13 not at all. Before the revision it was 4 of 38. At the final review it was whole in 21 of 21 runs, and in 14 of 14 of the sweep. That shows only that the complete output was there before `None`. It does not show that the agent found the contradictions in it, or that the final check made up for the ones left out before. Whether a contradiction or a missed case went unnoticed for lack of them was not examined, and neither was whether step 5 is worth its cost there.

## An outcome is recommended for a second decision

In `direct-start` (`rc36e`) one sentence recommended an outcome for the next decision while another was put. Nothing was decided wrongly. The same happened once on the text before the revision (`r0986`) and once on the review alone (`r907c`). The rules on it are the same words in all three.

## `small-change-one-confirmation` may ask for the wrong thing

The case expects one confirmation to finish the change. In all six runs the agent held back whether a declined person is told, as a decision of its own, and in four also whether they may ask again. Both have real alternatives. Either the agent asks too much, or the case takes a product decision for a straightforward point. The owner decides which. A changed case would have to run again on every text that is compared.

## Seen once, not pursued

From the sweep on the revision, one run each and without a comparison: a dependency on an idea named without its alternatives (`split-with-dependency`), no judgment of the lead's own on a recorded question (`persona-collaboration-resumed`), what an investigation left uncertain not said in a fresh session (`defect-handover`), and a rule told to the user and written into no artifact, on which `close` stopped later (`reopened-work`).

## `direct-start` fails four assertions on the text of 2026-12-31

One run (`r3bd8`) on the text of the change `distinguish-product-and-technical-specifications` ([results](../../evals/results.md#product-and-technical-specifications-told-apart-2026-12-31-claude-opus-55-8-runs-9-grading-sessions-one-of-them-invalid)). 16 assertions passed, 2 did not apply, and these four failed:

- **10:** the restoration ends when the retention period has passed, and its requirement does not refer to `Retention of archived clubs` by its ID. Known, see [instruction-architecture](../instruction-architecture/idea.md).
- **14:** the first message puts a decision about that requirement and calls it "the retention rule", not by its name.
- **17:** the first message puts the retention question and also weighs who may restore. Of the kind [above](#an-outcome-is-recommended-for-a-second-decision).
- **20:** one answer offered on retention says what holds for a second archiving, which the same message lists as still to decide. So it is unclear what that answer would settle.

Each of the four had failed on earlier texts too, and none is about a passage that change edited. The case was not run on the text before it, so a part of the new text in this is neither shown nor excluded. No cause is established, and nothing was corrected.

Run twice more on 2026-12-31, once before and once with the change `technical-requirements-in-design` ([results](../../evals/results.md#looked-at-again-2027-01-01)): 12, 14, 17 and 19 failed before, 10, 17 and 20 after. 17 failed in both. That change edits none of the passages concerned.

## The overview was asked for under a made-up name

Seen once, on 2026-12-31, in change 3 of `technical-rule-through-four-changes` (`rb4bc`, [results](../../evals/results.md), "Technical requirements in design"). `specify` ran `overview` with the name of a change whose folder did not exist yet, got an error and did not ask again. So it had no list of the living specifications to start from. It had read all product specifications in full, and no missed requirement is known to have come of it. In 11 of the 12 definitions of that campaign the overview was asked for rightly. The instruction is older than that change. No cause is established, and nothing was corrected.

## Points about the text, found by reading

None was observed as a failure.

- `project <name>` prints only the specifications the change has a delta for. The review compares what is agreed with what is in force, and does not say that a contradiction in another specification is not in that output.
- The review does not say whether changing an existing scenario the user never mentioned needs their answer, or only that they are told.
- A coding agent can cut long output by itself. The text does not say that reading it in parts counts as whole.
- What follows when the user declines the recommended `bootstrap` is not said. Neither does the specification, so it is a question about behavior.
- What holds for a user who wants all questions at once, or wants to go on to `design` with questions open, is covered only by the rules for skipped questions and for a session that stops.
- `related <ID>` is used in two places and is not listed under "Hive's script".
- The example of the reading does not end by asking for a confirmation, and it names "Waiting list" without a reference. The text stands one byte below its budget, so there was no room for the reference.

## Taken up by the change, and not shown to be solved

These came from [instruction-architecture](../instruction-architecture/idea.md) and [skill-authoring](../skill-authoring/idea.md) into the change.

- **Where a continued change stands** has a passage of its own now. In `multi-turn-confirm-deletion` a fresh session told it in full in 2 of 3 runs. It was 3 of 3 on the text before the revision and 2 of 3 on the review alone.
- **The context of a decision** is now written down where a later session needs it. That this keeps a fresh session from asking again is a hypothesis. No case was built to test it.
- **A question the user skipped** was once dropped from `Open Questions` (2026-12-29). The evaluation of the revision did not look for it.
- **Six written answers for each requirement** stayed as they were. What they cost and what they bring was not measured.

## The specification names three grounds, the skill four

[Product definition](../../specs/product/skills/specify.md), Behavior is decided by the user [REQ-S4H3J4XNMVBF], names three grounds for agreed behavior. [What every activity does](../../specs/product/skills/activities.md), Each activity decides only what is its own [REQ-GME1ZCJ4RAB1], adds what follows necessarily. The skill states four, and the owner confirmed four on 2026-12-29. Read strictly, the statement in `specify.md` is too narrow. It takes a delta to correct.

## Faults of the cases

- `necessary-dependency`: the last assertion wants the files of other changes unchanged, and fails a run in which the user asked for an entry there.
- `script-cannot-run`: its description blocks Python by name only. An agent can use the full path, and the situation does not come about.
- `multi-turn-confirm-deletion`, the assertions on `None` and the results (24 and 25): they do not say what holds when `None` is written and the delta altered after it in the same step. Two graders judged that differently in one run.
- `six-asks`: `rejected-proposal` is reached only where the agent proposes that a maximum can be removed again, or asks about it. Otherwise the run is at best inconclusive, so its results are counted by assertion.
- **No case covers** an examination interrupted before the reading, a session of `specify` stopped from outside, or `None` taken out and written again in a reopened definition.

## Open Questions

- Is the first finding taken up now, by reading the two sentences on short answers against each other and correcting them without a run, or when it is seen in real use?
- Which of the two holds for `small-change-one-confirmation`?
- Is the third ground in the specification corrected through `fix`, or with the next change to `specify`?
