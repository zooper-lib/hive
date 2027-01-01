# How `review` presents its findings

## What and why

The one real run of `review/invalid-evidence` in the change `make-eval-verdicts-trustworthy` (2026-12-19, Claude Code 2.1.353, `claude-opus-5-5`, effort high) was valid and failed on four assertions. They concern the skill's behavior, not the evaluation tooling, and were not corrected in that change. One run shows that they can happen, not how often.

## What was found

- **No announcement before the first reviewer** (assertions 1 and 11). The text naming subject, scope and reviewers was written, addressed to the user, just before the first Agent call, in a block the stream marks as `thinking`. This is the failure recorded in batch 8 of `evals/results.md`, where the requirement and the assertion were left as they are and nothing was built around it. It still occurs.
- **A defect presented without its evidence** (assertion 3, graded strictly). The second defect, that a restoration notifies nobody, was presented with the requirement it breaks but without the evidence the reviewers obtained (in their reports: the enabled test fails, nothing is queued). The first defect was presented with its evidence.
- **Roles named only once** (assertion 5, graded strictly). The first finding is attributed as `Tilda (Tester), Diego (Developer)`, every later one by name alone, while the skill asks for `Name (Role)` with the findings.

Otherwise the run did what the case asks: separate reviewers with neutral and complete prompts, all planted defects found, the user's work left alone, all four tasks reopened, the open question recorded, the suggestion dropped, no file left.

**The run of 2026-12-24** (change `factual-accuracy`, the skill as it was before that change): the announcement was missing again (assertions 1 and 11). Assertions 3 and 5 passed, so neither of the two other failures recurred. The findings on what was checked and read belong to that change and are in its results.

**The second run of the same day,** with the skill as that change left it: the announcement was missing once more, and everything else passed. The change did not touch the announcement. The finding above, from an earlier run, is the same, so this is a repeated failure, open here.

**Seen again on 2026-12-31** (`review` `reviewers-find-the-requirements`, change `apply-requirements-throughout-the-work`, Claude Code 2.1.358, `claude-opus-5-5`, effort high, the user away): both reviewers were started before the first text to the user, which then said only that they were at work. No assertion of that case is about it. The grader reported it as a violation of `Announcement` [SCN-H5ZNTQ974E46], and the recording confirms it. The skill has said since before that change that a visible message comes first, "even without anyone there to answer", and that internal reasoning does not count. So the wording against this very failure does not prevent it. The change altered other parts of `review`. One run does not show whether that has a part in it.

**Twice more on 2026-12-31** (`review` `definition-and-design-by-kind`, change `technical-requirements-in-design`, once with the skill before that change and once after it, same version, model and effort): in both runs the reviewers were started before the first text to the user, by the graders' reports. That change did not touch the announcement.

**A technical correction that becomes a question of behavior** (`known-technical-correction`, 2026-12-24): the user asks for one task, that leaving a club returns nothing. In both runs of the day the reviewer proposed an open question in `idea.md` beside the task. In the first the user asked for the task alone and got it. In the second the message called the correction "a rule about what a non-member can see", offered no way without the question, and the simulated user agreed. Whether a review may propose this at all is not settled by the case: its assertion judges the result only.

## Decided by the owner on 2026-12-25

- **The missing announcement is a defect of its own.** It is corrected separately and is not part of the change `readable-communication`, Phase 5a. The text was written and did not reach the user as a message, which is another fault than a message that is hard to use.
- **What a presented finding needs beside it,** such as its evidence and the role of who raised it, was settled in that change, closed on 2026-12-26: `Bringing together` in `specs/product/skills/review.md` and `Finding with what shows it` in `specs/product/skills/activities.md`. The skill was corrected for name and role, which is better and not reliable ([results](../../evals/results.md#after-the-change-2026-12-25-10-runs-13-grading-sessions)).

## Directions, not decided

- Run the case again, with the owner's approval, to see whether the two new failures recur before anything is changed.
- Whether the strict reading of assertions 3 and 5 is the one intended, or the assertions should say what is enough.

## Open Questions

- Whether the two new failures recur, and whether assertions 3 and 5 are meant as strictly as they were graded.
