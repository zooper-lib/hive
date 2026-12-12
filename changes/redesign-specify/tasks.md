# Redesign specify: tasks

## Tasks

- [x] 1. Rewrite `plugin/skills/specify/SKILL.md` to `specs/skills/specify.md`, with the five steps of the design, the templates and the worked examples
  - Verify: read each scenario of the specification against the skill and name the place that produces it; `python3 -m unittest discover tests/instructions`, class `Specify`
  - Evidence: done on 2026-12-12. Every scenario has its place in the skill or in a reference. 9 tests, 0 failed. The file has 3,171 words and 18,979 bytes; before, 2,500 words of its own and about 14,000 words required with the shared documents and persona definitions
- [x] 2. References for the rare paths: `references/ideas.md`, `references/other-changes.md`, `references/reopened.md`
  - Verify: each is named in the skill at the step that needs it; every relative link in `plugin/` resolves
  - Evidence: checked on 2026-12-12 by `tests/instructions`, classes `Links` and `Specify`
- [x] 3. Mark the passages meant to be identical and test them: the template of `idea.md` (with `plugin/docs/artifacts.md`) and the template of a delta (with `plugin/docs/specification-format.md`); test that every script command the instructions name exists
  - Verify: `python3 -m unittest discover tests/instructions`, classes `IdenticalPassages` and `ScriptCommands`; change one copy and see the test fail
  - Evidence: run on 2026-12-12, passed; with one line of the template changed in the skill the test failed with "'idea-template' differs", and passed again after the line was put back
- [x] 4. Reconsider the assertions of `evals/specify` that test a replaced mechanism
  - Verify: read all 17 cases against the specification; the file is still valid JSON
  - Evidence: done on 2026-12-12. Five sentences in three cases were rewritten (`multi-turn-confirm-deletion`, `final-review-omission`, `accepted-hypothesis`): a log that always exists became a log only where it is needed, and the final review became the comparison of what was agreed with the files. The other cases describe behavior the specification keeps, among them `adaptive-questioning`, which already asks for substantial decisions alone and small related ones together. No case was run
- [x] 5. Decision record, changelog, `evals/results.md` and the concept
  - Verify: read them
  - Evidence: read on 2026-12-12: D69, two changelog entries, a section in `evals/results.md`, item 3 and the settled decisions in the concept

## Findings

- The examples of the first draft came from the club project of the evaluation fixtures and gave away what two cases expect. They were replaced by a room-booking example that no fixture uses. D66 had recorded the same kind of leak once before.
- The skill file is larger than the design expected (about 3,170 words against 2,000 to 3,000). It is about 19,000 bytes. That a coding agent cuts a skill at 20,000 characters after a compaction is a claim from another framework's records and is not verified here; the owner decided on 2026-12-12 that it is not an architectural constraint until its necessity is verified, and that it must not lead back to indirection. The tests report the sizes and enforce none.
- What was verified is structure: links, identical passages, script commands, the shape of the skill, and by reading that each scenario of the specification has a place in the skill that is meant to produce it. That is not behavior. Whether an agent that follows the skill does what the specification says, and whether the working method works, is not verified: no case was run and the skill has not been used in practice. Every result recorded for `specify` in `evals/results.md` belongs to the previous skill.
- `adaptive-questioning` expects the two length limits, "small and related", in one message, and the two substantial decisions each alone. The first wording of the grouping criterion, "independent of each other", could be read as forbidding that. It now says that no grouped point decides another, and small questions about the same thing may be asked together. The case and the criteria agree.

## Open Questions

None
