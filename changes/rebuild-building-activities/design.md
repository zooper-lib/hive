# Rebuild the building activities: design

## Decisions

### The shape of D72, two methods

Both skills have the parts of D72 in its order. `implement` is a loop over tasks between an entry check and a check of the whole. `fix` is an investigation in steps, with a gate before anything is corrected. Nothing of `plan` or `design` is copied.

### Who works, and where the sides are applied

| Skill | Lead | Read at the start | Applied in |
| --- | --- | --- | --- |
| `implement` | Diego | Diego alone (D32, D33 kept) | Diego's side on every task before it is ticked. Tilda and Anders have a row that says when they are brought in; their definition is read then |
| `fix` | Diego | Diego and Tilda | the reproduction, the stated cause and the evidence, each before it is relied on; the report says where Tilda's side changed something |

`implement` puts little to the user: its judgment is in what is ticked and in the report. Making Tilda a usual colleague there would change established behavior and is not done.

### What becomes of the decisions the previous texts carried out

| Decision | `implement` | `fix` |
| --- | --- | --- |
| D5, "Read first" | Revised as D69: stated in the skill | Same |
| D63, unreadable document is not reconstructed | Kept, for persona definitions and named documents | Same |
| D32, D33, lead and participants | Kept | Kept |
| D8, D52, open questions block, also while under way | Kept: entry table and "What holds throughout" | n/a: works on no change |
| D54, D66, agreed behavior is in the specifications | Kept: compared per task before building | Kept: never builds what only a delta holds |
| D49, changed artifact and work built on it | Kept: untick with `Reopened:` | Kept: step 5, pending changes |
| D55, unrelated defect | Kept: report only | Kept: the boundary to `implement` |
| D64, accepted hypothesis contradicted | Kept: reopens the decision in `design.md` | n/a |
| D9, D37, session log | Optional (D69, D72) | Kept as the only place for an interrupted investigation; written when the session stops early, deleted at the end or on handover |
| D43, final review | Carried differently: step 3 and `Complete` | Carried differently: step 5 and `Complete` |
| D67, script | `status`, `validate`, `project` | `related` |
| D69, next activity in the same session at the user's word | Applied | Applied |
| Verification rules (`verification.md`) | Stated in "What holds throughout" in short | Same |
| Debugging method (`debugging.md`) | Named for a failure whose cause is not evident, read then | Stated in the skill as steps 2 and 3 |
| Delegating tasks to subagents | Kept, in short | n/a |
| Handover of a defect as a change | n/a | Kept whole, as a section after `Complete` |

Nothing is dropped.

### The checks each previous text performs, and the step that performs them now

Listed because the first family lost four checks that an inventory of decisions did not show (D72).

| Check in the previous `implement` | Was | Now |
| --- | --- | --- |
| Open questions in `idea.md`, `design.md`, `tasks.md`, at every start | Starting 2 | Where it starts |
| Prerequisites built and verified, consolidated or not | Starting 3 | Where it starts |
| `validate` at every start; Git history for a specification that moved | Starting 4 | Where it starts |
| Missing `design.md` or `tasks.md`: not needed or not yet | Starting 5 | Where it starts |
| State from ticks, findings, `Reopened:` lines, the code with uncommitted work; evidence obtained earlier | Starting 6 | Step 1 |
| Project knowledge before code; again for a new part of the system | Building 1 | Step 1, and step 2 per task |
| Task and what it refers to compared with the specifications | Building 2.1 | Step 2, first action for each task |
| Check carried out completely, tick only on success | Building 2.3, 2.4 | Step 2 |
| Cause before correction | On the way | Step 2 |
| Departure, missing work, task that cannot be completed, invalidated earlier work, user correction | On the way | "What comes up", in step 2 |
| Nothing temporary left; every finding recorded | Finishing 1, 2 | Step 3 |
| Work built under a contradicted hypothesis is reopened | `artifacts.md` "Reopening", `questioning.md` | "What holds throughout" |
| Rules that `idea.md` agrees on and the delta lacks | Building 2.1 with `artifacts.md` "Agreed behavior is in the specifications" | Step 1, for `Scope` and the tasks, and step 2 per task |
| Completion: all ticked, evidence holds, no question open | Finishing | `Complete` |

| Check in the previous `fix` | Was | Now |
| --- | --- | --- |
| Log of this defect; failure that belongs to a change being built | Starting | Where it starts |
| What is expected, from specifications, guides, code and tests | Resolving 1 | Step 1 |
| Pending changes that touch the behavior or the code | Resolving 2 | Step 1 |
| Whether it is corrected here, at any point | "When it is not corrected here" | Step 1, as its criterion, and "What holds throughout" for every later point |
| Reproduction that shows this failure | `debugging.md` 2 | Step 2 |
| Evidence, hypotheses one at a time, cause explains the conditions | `debugging.md` 3 to 5 | Step 3 |
| Regression test seen to fail; correction at the cause; same cause elsewhere | Resolving 4 | Step 4 |
| Reproduction no longer fails; surrounding checks run | Resolving 5 | Step 5 |
| Correction followed into pending changes | Resolving 6 | Step 5 |
| Instrumentation removed | `debugging.md` 7 | Step 5 |

### Examples

Room booking, never the evaluation fixtures.

### Footprint and tests

`implement` and `fix` join `NEW_SHAPE` in `tests/instructions/test_plugin.py` with their start personas, step counts and budgets. The line that names the definitions read at the start may say "definition" for one person.

### Evaluation

Baseline with the plugin at the commit before this change; the same cases after. Checks of the table above that have a case are run first after the rebuild: `stale-delta`, the two prerequisite cases, `behavior-only-in-tasks`, `contradicted-hypothesis`, `technical-change-without-delta`, and both cases of `fix`. Assertions added to existing cases: the report of `implement` distinguishes what was verified from what was not and says where it departed; the regression test of `fix` fails with the correction taken out; the tester's contribution in `fix`.

## Findings

- The table of checks was first drawn from the previous skill texts alone. Two checks stood in shared documents the skills only named (`artifacts.md` "Reopening" and "Agreed behavior is in the specifications") and were missing from the first rebuilt `implement`: a ticked task built under a contradicted hypothesis stayed ticked (2 of 2 runs, 0 of 2 before), and the report no longer said what no check exercised. Both were seen in the first runs and corrected. For the next families the table is drawn from the skill and from the sections of the shared documents it names.

## Open Questions

None
