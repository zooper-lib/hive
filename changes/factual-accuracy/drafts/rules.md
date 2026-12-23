# Drafts of task 2: where each rule stands

Drafts of `SKILL.md` for the six skills D155 changes, made on 2026-12-23 against `plugin/` at `b04e7fd`. They replace the files of the same name in task 14, after task 13. Everything a draft does not list here is unchanged; `diff plugin/skills/<name>/SKILL.md changes/factual-accuracy/drafts/<name>/SKILL.md` shows it.

## Passages that were rewritten

Every rule and check the old passage held, and where it stands in the draft.

| Skill | Old passage | Rule or check | In the draft |
| --- | --- | --- | --- |
| `design`, step 3 | Sentence on Hive's own workings | Do not narrate which documents were read, which section was updated, which tool ran | Same place, "Leave out how Hive works", all three |
| | | Mention a file when the user needs it | Same sentence, "or the user needs it" |
| `design`, step 3 | Recommendation in the list of what the user gets | Recommendation, and what it gives up | Same bullet, first sentence, unchanged |
| `design`, examples | Message of step 2 | Diego's reason against a second way of sending; two decisions named, wording left to implementation | Same example, with the place of each fact |
| | "Enough, nothing changed it" | Two alternatives, their cost, a recommendation with its reason, what it gives up | Same example. "The only way the statistics stay right" is gone: nothing in the example showed it |
| | "Changed" | Diego's and Tilda's changes under their names, recommendation, what it gives up | Same example, with one place and one condition that would change the advice |
| `specify`, step 5 | Sentence on Hive's own workings | The three kinds of narration; a file when the user needs it | Same place |
| `specify`, step 5 | Recommendation in the list | Recommendation, what it gives up, "where there are grounds for one"; none for business facts or preferences | Same bullet, first two sentences, unchanged |
| `specify`, example "Changed" | The passage as a whole | Cora's and Tilda's changes, the rule underneath, one question at the end | Same example; Cora's view of the users is an expectation, as her definition says |
| `explore`, "What holds throughout" | Fact, assumption, recommendation and decision are kept apart | The user's experience as observation, an estimate as an estimate; an idea offered is not the user's; silence decides nothing | Same passage, first paragraph, unchanged; five points added below it |
| `explore`, "Exploring" | Sentence on Hive's own workings | The three kinds of narration | Same place |
| `explore`, example "Worked on first" | The passage as a whole | The problem before the reminder; who is hurt; another direction; an open question at the end | Same example. The fact about today has its place, Cora's view is an expectation |
| `explore`, "Complete" | What is uncertain, and what Priya would do | Both | Same sentence, with what her advice depends on added |
| `bootstrap`, "What holds throughout" | A claim needs evidence | The change records what each requirement rests on; what was not verified is said | Same passage, first sentence, unchanged |
| | Row "What the user says" | Decides what is meant, where they know it | Same row, unchanged; a sentence on descriptions of behavior added |
| | Sentence on Hive's own workings | Documents read, tool run | Same place |
| `plan`, step 3, example of Tilda's task | The passage as a whole | A task from outside the delta, with its check and the reason | Same example, with the place |
| `fix`, "What holds throughout" | A claim needs evidence that was actually obtained | Corrected when the reproduction no longer fails, not when the code changed; a failed, partial or missing check is said; what a check leaves uncertain is said | Same passage, first paragraph, unchanged; five points added below it |
| `fix`, step 3, example "A cause" | The passage as a whole | File, function, why these conditions and no others | Same example, with how the two rows were seen |

No passage was moved, and no other passage was touched.

## Where each draft carries the core

Judged by reading each draft against D156 and D157, not run. "Core" is the passage under "What holds throughout".

| What D156 and D157 ask | `design` | `specify` | `explore` | `bootstrap` | `plan` | `fix` |
| --- | --- | --- | --- | --- | --- | --- |
| Basis and reach, "all" included, certainty in both directions | Core, first paragraph | Core, first paragraph | Core, first point | Core, first paragraph | Core, first paragraph | Core, first point |
| The threshold whole: rests on it, being wrong changes it, within reach and authorized, settles or narrows down, in proportion; no assumption or "unchecked" in its place | "Look before a decision rests on it" | "Look it up first" | Second point | "Look first" | "Look before a task rests on it" | "Look first" |
| A material look that is not made is told: what it would show, what it takes, what follows, whether it is advised | Same point | Same point | Same point | Same point | Same point | Same point |
| Source named, and suited: says exactly this, applies, has the authority; contradictions told | "Name the source" | "Say where a fact comes from" | Third point | "Name the place", with the table of weights and the row on contradicting sources in step 3 | "Name the source" | "Name what shows it"; authority of an expectation in step 1 |
| Memory against verified, for libraries, tools and standards | Fourth paragraph from the start of the core | Third point | Fourth point | Third point | Fourth point | Fourth point |
| An earlier statement: wrong, without basis, or outdated | Last point | Last point | Last point | Last point | Last point | Last point |
| Situations: what the user says about today's behavior | Step 3 | Step 1 | "Look first" | Table of weights | Not planned (D156) | Step 1, unchanged and stricter |
| Situations: a recommendation on an uncertain premise | Step 3 | Step 5 | "Complete" | Not planned | Not planned | Not planned |
| Situations: an assumption that matters | Step 3, unchanged | Step 5, unchanged | "Keeping the idea", unchanged | "Completing", unchanged | Core, second point | Not planned |

## Sizes

The figures for task 13, before any search for offsets, are in `tasks.md` under task 2.
