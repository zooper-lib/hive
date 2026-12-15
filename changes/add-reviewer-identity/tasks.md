# Add reviewer identity: tasks

## Tasks

- [ ] 1. `reviewers.tsx`: identification at `agent.spawn` and the stored pairs, registered in `register.tsx` ("Identification at the start of the subagent")
  - Verify: kit tests in `tests/presentation`: a prompt with Tilda's full definition identifies Tilda; one with Diego's and Tilda's identifies nothing; one with Tilda's heading but another role line identifies nothing; a prompt that names Tilda in prose identifies nothing
- [ ] 2. The `AgentRow` drawing and the surface list ("The row keeps Claude Code's own drawing", "Surfaces")
  - Verify: kit tests on each surface: an identified row holds what is beneath (`keepsBeneath` true) and the name; an unidentified row is left to Claude Code; with the persona folder unreadable the row is left to Claude Code
- [ ] 3. Acceptance with a real review, terminal (D79, D81). Run `hive:review` with two reviewers on a small change in a throwaway project, with the usual model; present the plan and expected usage before the run (subscription only)
  - Verify: recorded under `Findings`: each reviewer's prompt (from the session's records) holds its own definition verbatim and no other; each row shows the right persona while running and after completion, with Claude Code's status, duration and tokens; each reviewer's findings are written from its persona's perspective, judged by reading them. One run establishes feasibility, not reliability. If a prompt paraphrases the definition or holds several, stop and bring it back to the owner (D79)
- [ ] 4. Desktop app and VS Code extension: observe an identified row on each (the owner's screen, or computer use with approval), including that the row can still be opened or stopped; add a surface only where that holds
  - Verify: an observation per surface under `Findings`; the surface list matches it
- [ ] 5. `CHANGELOG.md` under Unreleased, for users
  - Verify: read it
- [ ] 6. Whole change
  - Verify: all four suites pass; `claude plugin validate plugin` has no error; `python3 plugin/scripts/hive.py validate add-reviewer-identity` reports that the delta fits

## Findings

## Open Questions

None
