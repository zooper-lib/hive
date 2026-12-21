# How `review` presents its findings

## What and why

The one real run of `review/invalid-evidence` in the change `make-eval-verdicts-trustworthy` (2026-12-19, Claude Code 2.1.353, `claude-opus-5-5`, effort high) was valid and failed on four assertions. They concern the skill's behavior, not the evaluation tooling, and were not corrected in that change. One run shows that they can happen, not how often.

## What was found

- **No announcement before the first reviewer** (assertions 1 and 11). The text naming subject, scope and reviewers was written, addressed to the user, just before the first Agent call, in a block the stream marks as `thinking`. This is the failure recorded in batch 8 of `evals/results.md`, where the requirement and the assertion were left as they are and nothing was built around it. It still occurs.
- **A defect presented without its evidence** (assertion 3, graded strictly). The second defect, that a restoration notifies nobody, was presented with the requirement it breaks but without the evidence the reviewers obtained (in their reports: the enabled test fails, nothing is queued). The first defect was presented with its evidence.
- **Roles named only once** (assertion 5, graded strictly). The first finding is attributed as `Tilda (Tester), Diego (Developer)`, every later one by name alone, while the skill asks for `Name (Role)` with the findings.

Otherwise the run did what the case asks: separate reviewers with neutral and complete prompts, all planted defects found, the user's work left alone, all four tasks reopened, the open question recorded, the suggestion dropped, no file left.

## Directions, not decided

- Run the case again, with the owner's approval, to see whether the two new failures recur before anything is changed.
- Whether the strict reading of assertions 3 and 5 is the one intended, or the assertions should say what is enough.

## Open Questions

- Whether the two new failures recur, and whether assertions 3 and 5 are meant as strictly as they were graded.
