# Restore or preserve behavior

Use for changes that introduce no new product behavior, such as corrections, refactorings and changes to technical requirements. Name the applicable living specifications in `idea.md`, if any. Missing specifications alone or extra behavior in code alone do not establish a gap.

## Choose the path

Check each rule the change claims to restore or preserve.

| Evidence | Action |
| --- | --- |
| Already specified consistently | Keep it. No delta for this rule |
| Agreed but missing | Add it by delta without asking again |
| Ambiguous, contradicted or still undecided | Resolve with the user. Write a delta unless the specifications already express the answer |
| Purely technical work with no behavior to specify | No product delta. If a technical requirement has to be added, changed or removed, hand that to `design` as the skill says, even with every choice settled |

If any rule needs a product delta, examine it under step 2 and continue at step 4. Otherwise go from the settled reading straight to the completion review, even when no confirmation was needed.

## Review without a product delta

Use the skill's completion review with these substitutions from the start:

- Skip `validate` and `project` while the change has no delta at all. If it has technical ones, run both as the skill says. No changed product requirements need the six questions or ID checks.
- Read the named living requirements now. For requirements affected by a declared prerequisite, use `project <prerequisite>` and read its whole output.
- Compare the agreement against those requirements. They must support every claim of restoration or preservation. Nothing in force may contradict it. If either check fails, keep the definition open and resolve the gap as above. A purely technical change may have no such requirement: that fails neither check.
- Keep all other checks, corrections and the separate final `None`. Dependencies can be technical. Before declaring one, read [other-changes.md](other-changes.md). Ask about any new decision. Check `status` for cycles.
