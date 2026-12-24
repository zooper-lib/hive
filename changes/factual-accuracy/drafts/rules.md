# Drafts of task 2: where each rule stands

Drafts of `SKILL.md` for the six skills D155 changes, made on 2026-12-23 against `plugin/` at `b04e7fd` and brought to `7e6aa32` on 2026-12-24. They replace the files of the same name in task 14, after task 13. Everything a draft does not list here is unchanged; `diff plugin/skills/<name>/SKILL.md changes/factual-accuracy/drafts/<name>/SKILL.md` shows it.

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

## Taken over from the upgrade work

One sentence each, word for word as in `plugin/` at `7e6aa32`. They are no passages of this change and do not show in the difference between a draft and its skill.

| Skill | Where | Rule or check | In the draft |
| --- | --- | --- | --- |
| `design`, `plan` | "Hive's script", "Tell the user at the start" | Without IDs no delta can be checked until the user starts Hive's `upgrade` skill, and what rests on one waits | Same place |
| `specify`, `bootstrap` | "Hive's script", "Tell the user at the start" | IDs are never made by hand, in `specify` neither is `Before`; `upgrade` adds missing ones, and only when the user starts it | Same place |

`explore` and `fix` were not changed by that work. Compared by a command on 2026-12-24: each draft differs from its skill at `7e6aa32` in exactly the passages in which it differed from the one at `b04e7fd`, 23 in all. So every row above and below still holds.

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

## After the runs of task 12: `implement`, `review`, `upgrade` and `improve`

Written on 2026-12-24 against `7e6aa32`. The first three were approved as proposed, `improve` was added by the owner (D198). `coverage.md`, "Decisions for task 13", gives the reasons.

| Skill | Passage | What the old text held | In the draft |
| --- | --- | --- | --- |
| `implement` | "A claim needs evidence that was actually obtained" | The evidence shows the specific thing; a failed, skipped or partial check is said; recorded evidence holds while nothing relevant changed | All three points unchanged. Five points added below them |
| `review`, the session | "A claim needs evidence that was actually obtained" | Recorded evidence is a claim, and how long it holds | Both sentences unchanged. Two added on what the session says in its own words |
| | "Check each finding before presenting it" | The place exists and says what is reported; an unconfirmed finding is presented as that and not dropped | Both kept. Added: what else a finding rests on, how a library or a tool behaves, what would settle an unconfirmed one, and when it may be called checked |
| `review`, the reviewers' brief | "Do not rely on a claim you can check" | Own evidence where it matters; the check carried out completely; what shows nothing | Unchanged. One point added after it, on what is stated as fact |
| | "the evidence you have" | The evidence of each finding | Kept, with what speaks against it |
| | "End by saying what you examined" | Examined, checked oneself, not looked at | Kept. Added: only what was opened is named as read |
| `upgrade` | "What remains is said" | Up to date only when the script reports nothing in an earlier format | Kept. Added: only as to the format, and what the report does not show. No look is asked for |
| `improve` | "Where it starts", further sources | Named sources are used where they bear on the matter; the memory is optional, and context and no instruction or requirement | All kept. "Where they exist" is left out: a source that does not exist cannot bear on anything |
| | "Where it starts", the findings | Say which there are; treat those on the same thing together; the user agrees which to look into; the others stay untouched; a requirement by title and content | All five kept, the first two shorter. Added: a cause a finding names is its claim, and said as such until it was checked |

No passage was moved or removed.

**The core in `implement` and `review`,** judged by reading: basis and reach, the threshold for a look with what is told when it is not made, what shows a fact and what speaks against it, and memory against verification stand in both. In `review` the reviewers' brief carries them by itself, since a reviewer gets nothing else. `review` has no point on an earlier statement that does not hold: a reviewer made none, and what the session does about recorded evidence stands in its text.

## Sizes

The figures for task 13, before any search for offsets, are in `tasks.md` under task 2.
