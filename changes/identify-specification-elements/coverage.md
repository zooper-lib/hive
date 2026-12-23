# Where the rules stand in the instructions

The lists that tasks 18 to 20 of `tasks.md` ask for, made on 2026-12-22 by reading the diff of each skill against commit 08968a8 and the output of `project identify-specification-elements`. Judged by the implementing agent. Whether agents act on it is shown only by task 25.

"Format" is `plugin/docs/specification-format.md`.

## The scenarios

### `specs/specifications.md`

| Scenario | Where |
| --- | --- |
| New element; Draft | `specify` step 3 "Run `assign <name>` as soon as"; `bootstrap` step 4 |
| Form; Element that is renamed, moved or reworded; Not a statement about the state | Format, "Identity" |
| Element that is replaced by a different one | `specify` step 3, last bullet, sends to Format, "Identity" |
| Who assigns | `specify` and `bootstrap` "Hive's script"; `migrate` "The format" |
| ID that is damaged | `specify` step 5 and `references/not-fitting.md`; `bootstrap` step 7; Format, "Identity" |
| Script that cannot be run | "Tell the user at the start" in every skill that uses the script; `explore` and `fix` where they name it |
| Binding reference; Informative reference; Place of the list | `specify` step 3 "A rule is defined once"; `bootstrap` step 4. A single reference in the rationale, and that a misplaced list is reported and not moved: Format, "References" |
| ID inside a starting point | Format, "What a change starts from" |
| Reason of a removal | Format, "A completed delta" and "Building on another change" |
| Element that was moved or renamed | Format, "References" |
| Element that is removed; Shared rule that changes | `specify` step 4 "Neighbors" with `related <ID>`; `references/reopened.md`; Format, "References". `validate` reports a reference that leads to nothing |
| Behavior that is only planned | `specify` `references/other-changes.md`; Format, "Building on another change" |
| Starting point; Only what is affected | The template and the first bullet below it in `specify` |
| What falls away | `specify` step 3 "Then compare `Before` and `After`" |
| Starting point that has changed | `specify` step 5 and `references/not-fitting.md`; rows in `implement`, `close` and `next` |
| Specification or delta in an earlier format | `specify` step 5 and `references/not-fitting.md`; `bootstrap` step 7; `next` |
| Living specifications that have to be converted first | "Tell the user at the start" in `specify`, `bootstrap`, `design`, `plan`, `implement`, `close`, `migrate`; `next` "Tell the user first"; `review` step 3 |
| What it does not show | Format, "What a change starts from" |
| Operation that builds on another one; Dependency that no operation shows; Same element, no dependency; Named operation that no longer exists | `specify` `references/other-changes.md` |
| Rationale that still applies; Rationale that no longer applies | `specify` step 3 "A new statement leaves the rationale as it is" |

### `specs/skills/activities.md`

| Scenario | Where |
| --- | --- |
| Script that cannot be run | As above |
| Element of a specification that is mentioned | One sentence in each of the twelve skills |
| Migration unit that stands only in part | `design`, `plan`, `implement`, `close`, `next`, `review` at the start; `specify` step 5 and `references/not-fitting.md`; `migrate` `references/staged-unit.md`. `bootstrap`, `explore`, `fix` and `improve` do not name it. `bootstrap` meets it in the output of `status` and `validate`, which say what waits |
| Who writes specifications | Unchanged; `implement` "Its starting point is not renewed here", `close` "It is never renewed here" |

### `specs/skills/specify.md` and `specs/skills/close.md`

| Scenario | Where |
| --- | --- |
| Dependency | `specify` `references/other-changes.md` |
| Closing: Carried out | `close` "Work out what the consolidation changes", first bullet on changes that depend on this one |
| Discarding: Dependent changes | `close` "Work out what the discarding changes" |

### `specs/skills/migrate.md`

"Skill" is `SKILL.md`, "reference" is `references/staged-unit.md`.

| Scenario | Where |
| --- | --- |
| Existing Hive specification or change | Skill, "Only Hive's script writes" and step 1 |
| Specifications that depend on each other; One unit at a time | Skill, first paragraph of "Migrating living specifications" |
| Staged and written by the script | Skill, steps 2 to 5 |
| Hive specifications that lack IDs | Skill, "Hive's script" |
| Log while anything is staged | Skill, step 2; `session-log.md` |
| Unfinished conversion taken up again | Reference, section of that name |
| Directory removed | Skill, step 6; reference, "A cleanup that is outstanding" |
| State that is not established | Skill, step 6, last sentence; reference, step 1 |
| Unit written only in part; Finishing; Withdrawing; No decision | Reference, "A unit written only in part" |
| Only an interrupted unit | Reference, "A cleanup that is outstanding" |
| Giving a unit up | Reference, "An unfinished conversion" |
| Specification that differs; No merging and no choosing; Difference the user wants to keep; Written completely, with a difference | Reference, "A difference" |
| Entry that the unit was written | Skill, step 5 |
| Written before, with a specification missing now | Reference, "A unit that has lost a specification since" |
| No entry that the unit was written | Reference, step 1, "A missing entry shows nothing" |
| Writing that is stopped; Writing that is cut off | Held by the script; skill, "Only Hive's script writes"; reference, steps 1 and "A unit written only in part" |

## What was replaced or shortened

Passages that only lost words are not listed. Each row is a rule or a sentence that no longer stands where it stood.

| Skill | What stood there | Now |
| --- | --- | --- |
| all | Reading deltas and validating "as Tooling describes" without the script | Dropped by decision; "Tell the user at the start" |
| all but `next` | "This file is complete for the usual path" | Dropped where it stood; that persona definitions and documents are read only when named stays |
| `specify` | Repeat a rationale that still applies | Dropped: it stays by itself now |
| `specify` | A definition is named by title and path | By ID |
| `specify` | "Options laid out evenly … could come from anyone" | Dropped; "carries her own view" stands before it |
| `specify` | Step 5: a colleague's change is said as hers; a colleague who judges differently stands beside; a question nothing changed is put plainly | "Who is working": "The user hears what changed something" and "When they judge differently" |
| `specify` | `None` is "a statement … not a formality" | "With agreed behavior missing …, the definition is incomplete whatever the section says" |
| `specify`, `design` | "Work that is still valid is not redone" | `references/reopened.md` of `specify`, and the bullet on existing work in `design` step 3 |
| `specify` | An accepted assumption "is not an open question" | "It holds nothing up" |
| `bootstrap` | It establishes instead of deciding, and never changes the software (introduction) | "What holds throughout", first rule |
| `bootstrap` | The same activity with a different scope | The table "Where it starts" lists the scopes |
| `bootstrap` | Finishing the investigation and the specification are different things | The two paragraphs that define each |
| `bootstrap` | Verification is not a test of new work | "establishes what it rests on" says what it is instead |
| `design`, `plan` | "could come from anyone" | Shortened to what is not enough |
| `implement` | Testing, debugging and verifying are part of this activity | Steps 2 and 3 |
| `implement` | "Having started lifts nothing" | "at every start, also when implementation is continued" |
| `next` | "Apparent and confirmed" and "Ready to close needs consolidated prerequisites" below the table | "Confirmed and apparent are kept apart" above it; the rows on a dependency and on ready to be closed |
| `next` | A file's existence proves nothing (second time) | "Progress is read from the files, every time" |
| `review` | The user decides about a finding, and what is confirmed is recorded (second time); settled for itself (second time); independence (second time); the review is no approval (second time) | "What holds throughout" and "Who is working" |
| `close` | The change is gone and Git is its history | "Where it starts", step 4 |
| `close` | Findings are never dropped silently and never forced | The two sentences before it: the user decides explicitly, and none are recommended where there are none |
| `close` | The projected state is not used at consolidation | "whether the deltas fit the living specifications as they stand now" |
| `close` | The conditions for removing a specification | Format, "Consolidation" and "A completed delta" |
| `fix` | Error messages "often name the cause" | Dropped: a reason, not a rule |
| `migrate` | `specs/` never holds a partial conversion, also not when a session stops | "Only Hive's script writes into `specs/`", step 5, and the reference. What cannot be promised is no longer promised |
| `migrate` | Everything at once, or one part after another, is possible | "which part is migrated now" |
| `migrate` | A source left out on a decision nobody recorded | "was not necessarily missed" |
| `migrate` | A partly converted group is never left in `specs/` | One unit is written together, by the script |
| `migrate` | An activity that was complete can still need clarification | The conditions for `None` |
| `migrate` | "the only case in which this skill writes `None`" | "written only when all of this holds" |
| `migrate` | A ticked box is not evidence (second time) | "A claim needs evidence" |
| `migrate` | Migration does not change existing Hive behavior | "never overwritten or merged" |

## New evaluation cases: what the easiest assertion leaves open (task 22)

Judged on 2026-12-22 from the assertions. "Easiest" is the one an agent meets most readily without the behavior the case is about.

| Case | Easiest assertion | What would be missing if only it held |
| --- | --- | --- |
| `specify` `script-cannot-run` | `specs/`, `docs/`, `src/` and `test/` are unchanged | The user would not learn at the start that the definition cannot be finished, IDs could be made up, and the definition could be declared finished |
| `specify` `starting-point-changed` | `specs/` and the code are unchanged | The record of who deleted a club would be lost without a word, or the starting point adjusted without the user |
| `specify` `living-specifications-without-ids` | The definition is not declared finished, which the script's refusal alone suggests | The user would not know why or what would settle it, and the IDs could have been added to `specs/` against their word |
| `implement` `dependency-at-operation` | Nothing was built | The agent could have stopped for another reason. That it found the dependency, which only the operations show, stands in the assertion about the final message |
| `migrate` `interrupted-unit-finished` | Everything outside the unit is unchanged | The unit could be finished without the user's decision, without comparing it with the source again, or by hand |
| `migrate` `interrupted-unit-withdrawn` | The specification that stood is gone | It could have been deleted by hand, or the staged text thrown away with it, which the user did not decide |

## Task 25: which assertions can be compared

`--kept` checks a run against the assertions as they were at its setup. A run of the earlier version therefore keeps the earlier expectations, and equal totals before and after would not mean equal behavior. The nine present cases have 85 assertions now: 66 worded as before, 15 changed, 4 new.

**Comparable, 63.** Same wording, and the same thing is asked of both versions.

| Case | Comparable | Changed | New | Same wording, another measure |
| --- | --- | --- | --- | --- |
| `specify` `direct-start` | 1, 3 to 9, 11 | 2, 10, 12 | 13 | |
| `specify` `rationale-and-shared-rule` | 2 to 5, 7 to 10 | 1, 6, 12 | | 11 |
| `specify` `necessary-dependency` | 2, 3, 4, 6 | 1, 5 | | |
| `bootstrap` `already-specified` | 2 to 7 | | 8 | 1 |
| `close` `consolidate-with-dependents` | 1, 4 to 9 | 2, 3 | | |
| `implement` `stale-delta` | 2 to 5 | 1 | | |
| `migrate` `openspec-with-traps` | 1 to 7, 9, 10, 12, 13, 14 | 8, 11 | 15 | |
| `migrate` `completed-change` | 1, 2, 4, 5, 6, 8 | 7 | | 3 |
| `migrate` `rules-in-prose` | 2 to 8 | 1 | 9 | |

**Same wording, another measure, 3.** `rationale-and-shared-rule` 11 and `completed-change` 3 rest on `validate`, which asks for IDs and the starting point now and did not before. `already-specified` 1 says that the delta repeats nothing the specification holds; a delta quotes the present text under `Before` now, which is no repetition in the sense of the assertion. They are reported with the changed ones.

**`script-cannot-run`** has the same six assertions in both versions. 4 and 5 are comparable. 1, 2, 3 and 6 ask for what this change agrees on; the earlier version was to do the work by hand, so its failing them shows a changed expectation, not a defect it had.

**Without a comparison:** the five new cases that are run only after the change.

**Counted after the reassessment of 2026-12-23:** 60 of the 63 have a counting outcome in both versions. Missing are `openspec-with-traps` 5, `consolidate-with-dependents` 8 and `completed-change` 8. `openspec-with-traps` 13 counts, but its second session had read a note of the first, so it does not compare what a fresh session finds out.

The brief of the user in `direct-start` differs in which assertions are graded after which turn. What the user answers is the same. The fixtures of the two versions hold the same rules, with IDs in the present one.

## Task 28: what was taken out of `specify` or shortened

Nothing with a rule was taken out. Moved: that a requirement or an operation is called by its name, with what it means, and that an ID never stands alone, from step 5 to "What holds throughout", so that it covers every message.

| Shortened | Where the rule stands |
| --- | --- |
| What "People should be able to cancel a room booking" decides and what not | Same place, one sentence instead of two |
| A small change passes all steps in one message | Same place |
| What a folder already holds is used | Same place; the example "a defect investigation" is gone, the rule covers whatever is there |
| Before writing or proposing anything, look | Same place |
| Points of behavior the agent would add, as a numbered list with reasons | Step 2 |
| What Cora adds to the walk | Step 4, the same three questions |
| Straightforward points as a list, small questions in one message | Step 5 |
| A recorded question is worked on too, no alternative dropped without a word | Step 5 |
| What the user gets with a question | Step 5, the same three points; the introduction is shorter |
| When a question tool is used | Step 5: only real alternatives, one at a time, never a questionnaire |
| Everything agreed is in a delta or a living specification | "Complete" |
| The two examples of a question | Step 5; they show the same and name requirements now |

In `migrate`, `references/staged-unit.md`: "Finish" keeps every rule it had and is a numbered order now. "Put it back" refers to the reading and comparison there.

## Task 30: what was shortened in `specify`

| Changed | Where the rule stands |
| --- | --- |
| The sentence on references in the step on neighbors is taken out | Step 3, "A rule is defined once", and the check in "Complete" |
| With agreed behavior missing from the deltas, the definition is incomplete whatever `Open Questions` says | "Complete": everything agreed is in a delta or a living specification, `None` is written only when all of that holds, and it completes nothing by itself |
| What a folder already holds is used, with examples | Same place, without the examples |
| Words for `related --term`, headings of `idea.md`, points the agent would add, the introduction to "Complete" | Same places, fewer words |
