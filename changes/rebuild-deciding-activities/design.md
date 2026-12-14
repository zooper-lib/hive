# Rebuild the deciding activities: design

## Decisions

### One shape, three methods

Every rebuilt skill has the same parts in the same order, so that what must survive a compaction stands first and a reader who knows one skill finds his way in the next: what the activity is for; `Who is working`; `What holds throughout`; Hive's script; where it starts; numbered steps that each end on `**Done when**`; `Complete`; `When the session stops early`; `Not part of this activity`.

What stands inside the parts is each activity's own. No passage of `specify` is copied except the two marked templates, and no shared block is introduced: the common behavior is specified once in `specs/skills/activities.md` and worded per skill (settled in the concept: identical wording is not enforced for a shared principle). Holds beyond this change: D72 records it.

### The three sides are the activity's own

D71's method, the personas work on what is put to the user before it is put, is kept. The sides differ per activity and are stated once per skill, as a table in `Who is working`, and applied in the steps that put something to the user:

| Skill | Lead | Usual colleagues, read at the start | Applied in |
| --- | --- | --- | --- |
| `explore` | Priya: what the problem behind the idea is, and whether it is worth solving | Cora: who has it, how often, what they do today | every assessment and every direction put to the user |
| `design` | Anders: what is really being decided, what it costs to reverse, the simplest structure | Diego: how it meets the code as it is. Tilda: how it fails and how it is verified | the overview of what has to be decided (step 2) and every decision (step 3) |
| `plan` | Diego: what the work is, in which order, what is harder than it looks | Tilda: whether each check would fail without its task | the tasks and their `Verify:` lines before they are written (step 3); the report |

`plan` rarely puts a question. Its collaboration is therefore placed where its judgment is: in the checks. The user hears of it in the report, and only where it changed the plan.

### What becomes of the decisions the previous texts carried out

Named before the skills are written, because the rebuild of `specify` dropped two decisions without naming them.

| Decision | `explore` | `design` | `plan` |
| --- | --- | --- | --- |
| D5, "Read first" with shared documents | Revised as for `specify` (D69): stated in the skill, documents read at the step that names them | Same | Same |
| D63, a document that cannot be read is not reconstructed | Kept, for the persona definitions and the references | Same | Same |
| D18 / D20, responsibility, result, boundaries, optional artifact | Kept | Kept | Kept |
| D32, D33, lead and default participants | Kept | Kept | Kept |
| D31, D39, D65, attribution and differing judgments | Kept, carried in `Who is working` | Same | Same |
| D70, D71, lead judges, colleagues work on the matter | Applied | Applied | Applied, in the checks |
| D8, D52, open questions block, also while under way | Not blocked by questions in `idea.md`; never writes `None` | Kept as the entry check | Kept as the entry check |
| D9, D37, session log | Optional, as in `specify` (D69) | Same | Same |
| D43, final review | Carried differently: "before the decision is carried out", checked against the file | Carried differently: step 4 and `Complete` | Carried differently: step 4 and `Complete` |
| D54, D66, agreed behavior is in the specifications | n/a: writes no specification | Kept, with the walk through the decisions | Kept, as part of the entry check and of step 4 |
| D64, established constraints, accepted hypotheses, lasting knowledge | Kept | Kept | Kept for constraints and hypotheses |
| D41, D65, one question at a time, underlying decision first, what an answer establishes | Kept, with the open first question of D65 | Kept; grouped confirmation as D69 for ordinary points | Kept in short: planning asks little |
| D49, a changed artifact and the work built on it | n/a | Kept, stated in the skill in a few lines | Kept: ticked tasks stay |
| D55, unrelated defect | Kept: mentioned in the report | Same | Same |
| D67, script | `status` | `status`, `validate`, `project` | `status`, `validate`, `project` |
| D69, next activity in the same session at the user's word | Applied | Applied, also for the activity a question went back to | Applied |
| D65, brainstorming | Kept whole | n/a | n/a |
| D20 (2026-12-11), four kinds kept apart before tasks are written | n/a | n/a | Kept |

Nothing is dropped. Two things are carried by a different means (final review, session log), as D69 did for `specify`.

### The behavior rule in `design` stays where it is

The passage that sends behavior back to product definition keeps its content and its position as a passage of its own beside the sorting table. It gets no new row, sentence or check. Reason: the reliability investigation tested exactly such additions without benefit (D66, concept "Rejected"), and the problem is documented as open and not part of this work. The completion walk that compares each decision with the specifications is the existing final-review step in another place, not a new mechanism.

### Examples

Room booking, as in `specify`, and never the evaluation fixtures (D69). `design` shows one decision that nothing changed and one that the developer and the tester changed; `plan` shows a weak and a sufficient check. The example is treated as part of the method (D71).

### Footprint budget in the tests

`tests/instructions/test_plugin.py` holds, for every skill in the new shape, the bytes read before the first action (the skill and the persona definitions it names for the start) as a budget. The test fails above the budget; raising a budget is an edit to the test, visible in review. No absolute limit is introduced: the settled decision against a size limit that drives skills back to indirection stands. Targets while writing: each of the three skills below the size of `specify`, and the part up to the end of `What holds throughout` within the first 5,000 tokens that Claude Code documents as kept after a compaction (about 15,000 characters at the measured 3 characters per token).

### The test class for `specify` becomes one for every skill in the new shape

The structural checks (no "Read first", only the named persona definitions linked before the first step, steps end on a criterion, no persona sentence copied, the sides table once, references named) run for each skill listed as rebuilt. A later family adds its skills to the list.

### Evaluation

- Runner: `evals/run.py` (set up a case, run a turn headless on the subscription, report tokens and which Hive files were read). It replaces the hand-written scripts of the earlier investigations.
- Baseline before any skill text changes: the existing cases of the three skills with the current plugin, first turn, and continued turns where the case needs them. After: the same cases with the rebuilt skills.
- Reported per case: assertions passed and failed, context at the first message, output up to it, bytes of Hive instructions read.
- Runs, both plugin versions and grades are kept outside the repository in `hive-reliability-evidence/8-framework-rebuild/`.

## Open Questions

None
