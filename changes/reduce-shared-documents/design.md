# Reduce the shared documents: design

## Decisions

### What is removed is first compared with the skills, rule by rule

Two read-only audits went through the six documents, statement by statement, and named for each rule the skills whose activity needs it and whether they carry it or can reach it in a document that stays. A rule rated as plausibly changing behavior moves into the skills that need it. A rule rated as detail is recorded as a finding and added nowhere: adding every sentence back would undo the rebuild.

### Rules that move into skills

| Rule | From | Into |
| --- | --- | --- |
| `Open Questions` that is present and empty shows an incomplete artifact | `artifacts.md` | `design`, `plan`, `implement` (entry checks) |
| A ticked task whose basis changed is unticked, with `Reopened:` in place of its evidence | `artifacts.md` | `plan` |
| The form of the `Reopened:` line for a task and for `Verification` | `artifacts.md` | `improve` |
| Evidence under `Verification` moves to the tasks when a change gets a `tasks.md` | `artifacts.md` | `plan`, `review` |
| The headings of `tasks.md` and the form of a task line | `artifacts.md` | `review`, which can create the file |
| The form of an entry under `Depends on` | `artifacts.md` | `migrate`, `specification-format.md` |
| Hive's own files are never changed, also on request | `artifacts.md` | `implement`, `fix`, `design`, `close` (`improve` has it) |
| What makes a technical decision significant | `artifacts.md` | `implement` |
| A changed decision is followed into the changes that depend on this one | `artifacts.md` | `design` |
| The other pending changes a reopened definition affects, and how they are found | `artifacts.md` | `specify/references/reopened.md` |
| An answer that contradicts an earlier decision is named, not silently applied | `questioning.md` | `specify`, `design` |
| The question tool of the coding agent is no reason for a questionnaire | `questioning.md` | `specify`, `design`, `explore`, `bootstrap` |
| Hive's own workings are left out of what the user is told | `communication.md` | `specify`, `design`, `explore`, `bootstrap` |
| The exploration log when only part of an idea is taken up | `session-log.md` | `specify/references/ideas.md` |

### One sentence that the runs asked for

`migrate` reopened a completed product definition over a tension between the change and a business rule older than the change, in three of three runs, where the case expects the completed state to be kept. The skill says now that such a tension is named in the account and does not make a completed artifact incomplete.

### No rule is centralized again

Each rule is stated in the skills that apply it, in their words. The marker for an identical `idea.md` template goes with the second copy; the delta template is still held twice, in `specify` and in `specification-format.md`, and compared by the test.

### `delegated-investigation.md` is read by the subagent too

The briefing told the subagent to read `knowledge-discovery.md`, which gave it where to look and how to weigh sources. Those two lists stay in the document for that reason.

### The `specify` specification keeps what is distinct

A scenario goes when `specs/skills/activities.md` has one with the same meaning. It stays when it names something only product definition has: the reading of the request, the cases beyond the expected path, the fit with other changes, proportion, who leads, what each side examines, an objection to what the user stated, the completion criteria. Requirements that only repeat the common ones go as a whole.

### Evaluation in proportion

The start of no skill changes except by the sentences above. Run before and after: the cases that pass through an edited place (`specify` answer-changes-decision, reopened-after-implementation, unfinished-exploration, direct-start; `design` behavior-arising-in-design; `plan` straightforward-without-design and undecided-technical-decision; `implement` contradicted-hypothesis; `review` invalid-evidence; `migrate` completed-change; `improve` findings-of-a-change first turn; `close` technical-change-without-delta). The remaining cases are not rerun.

## Findings

## Open Questions

None
