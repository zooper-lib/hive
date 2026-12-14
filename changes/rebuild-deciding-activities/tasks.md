# Rebuild the deciding activities: tasks

## Tasks

- [x] 1. Add the runner `evals/run.py` and describe it in `evals/README.md`
  - Verify: a case is set up and run with it, and `report` shows `key=none` and no overage for the run
  - Evidence: 61 runs set up and run with it on 2026-12-14; `report.txt` in the evidence folder shows `key=none` and no overage for all 73 turns
- [x] 2. Take the baseline: run the existing cases of `design`, `plan` and `explore` with the plugin as it is before this change, and grade them
  - Verify: the runs and the plugin copy are in `hive-reliability-evidence/8-framework-rebuild/`, and each case has its assertions graded and its consumption recorded
  - Evidence: 2026-12-14: 15 baseline runs (`b-*`) in `hive-reliability-evidence/8-framework-rebuild/runs/`, plugin copy `instruction-variants/base`, graded blind; consumption in `report.txt`
- [x] 3. Bring the evaluation cases in line with the specified behavior: add assertions for the lead, collaboration and the decision put to the user to `design`, for the strength of checks to `plan`; rewrite the assertions that test a replaced mechanism (required document, session log, reading of `questioning.md`)
  - Verify: every `evals.json` parses, and each rewritten assertion is listed in `evals/results.md` with what it was
  - Evidence: 2026-12-14: `python3 -c` load of the three files succeeds; the table "Assertions changed" in batch 12 of `evals/results.md` lists each
- [x] 4. Rebuild `plugin/skills/design/SKILL.md` as `specs/skills/design.md` and `specs/skills/activities.md` of this change say, with the decisions of `design.md` here
  - Verify: `python3 -m unittest discover tests/instructions` passes with `design` in the list of rebuilt skills; each scenario of the two specifications has a place in the skill, by reading
  - Evidence: 2026-12-14: tests pass (13, OK). Read against both specifications. Behavior: batch 12
- [x] 5. Rebuild `plugin/skills/plan/SKILL.md` the same way
  - Verify: as task 4, for `plan`
  - Evidence: 2026-12-14: tests pass. Read against both specifications. Behavior: batch 12
- [x] 6. Rebuild `plugin/skills/explore/SKILL.md` the same way
  - Verify: as task 4, for `explore`
  - Evidence: 2026-12-14: tests pass. Read against both specifications. Behavior: batch 12, first messages only
- [x] 7. Extend `tests/instructions/test_plugin.py`: the checks for `specify` run for every rebuilt skill, and the footprint budgets fail when exceeded
  - Verify: the tests pass, and fail when a byte is added to a budgeted file beyond its budget (tried once and taken back)
  - Evidence: 2026-12-14: 13 tests pass; the budget test failed three times when a skill grew past its budget during this work (plan at 19,138 against 19,100 and at 20,061 against 20,000 and 20,282 against 20,100, later raised to 21,100 for the corrections the owner asked for) and passed after the budget was raised on purpose
- [x] 8. Run the same cases with the rebuilt skills, grade them, and compare with the baseline, behavior and consumption
  - Verify: `evals/results.md` has a batch with both sides per case, including what did not improve and what got worse
  - Evidence: 2026-12-14: batch 12 in `evals/results.md`, with "Not improved, or worse"
- [x] 9. Record the outcome: D72 in `docs/design/decisions.md`, the concept in `ideas/instruction-architecture/idea.md`, `CHANGELOG.md`, `README.md` where it describes the skills
  - Verify: by reading; the changelog entry names no decision number
  - Evidence: 2026-12-14: read; D72, concept items 4 and 5, changelog without decision numbers. `README.md` needed no change

## Findings

- The first rebuilt versions of `design` and `plan` lost three things the previous skills did, each seen only in the runs and not in the structural tests or by reading: finding a behavior gap before deciding, comparing the design with the specifications before planning, and writing no task on an undecided technical decision. A rebuild moves checks; where a check moves to a later step or loses its own step, the baseline case is what shows it. The inventory of decisions (`design.md`) did not catch them, because it names decisions and not the steps that carry them out.
- Two blind graders noted that a session log, where one was written, held readings and leanings that were not in the message or the artifacts.
- `evals/README.md` step 2 still describes giving the agent "the two paths"; the runner loads the plugin instead. Both work.

## Open Questions

None
