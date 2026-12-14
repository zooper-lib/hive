# Rebuild the building activities: tasks

## Tasks

- [x] 1. Take the baseline: run the existing cases of `implement` and `fix` with the plugin as it is before this change, and grade them
  - Verify: the runs and the plugin copy are in `hive-reliability-evidence/9-building-activities/`, each case has its assertions graded and its consumption recorded
  - Evidence: 2026-12-14: 14 baseline runs (`b-*`) in `hive-reliability-evidence/9-building-activities/runs/`, plugin copy `instruction-variants/base`; 12 graded blind, 2 by the author; consumption in `report.txt`
- [x] 2. Add the assertions `design.md` names to `evals/implement/evals.json` and `evals/fix/evals.json`, and rewrite assertions that test a replaced mechanism
  - Verify: both files parse, and each added or rewritten assertion is listed in `evals/results.md`
  - Evidence: 2026-12-14: both files load with `json.load`; the table "Assertions changed" in batch 13 lists the four added assertions; none was rewritten
- [x] 3. Rebuild `plugin/skills/implement/SKILL.md` as `specs/skills/implement.md` and `specs/skills/activities.md` of this change say
  - Verify: the structural tests pass with `implement` in `NEW_SHAPE`; each check of the table in `design.md` is found in the step named there; the cases of `implement` are run and graded
  - Evidence: 2026-12-14: 13 structural tests pass with `implement` at 18,478 bytes; each row of the table in `design.md` read against the skill; 13 runs of the rebuilt skill graded, batch 13
- [x] 4. Rebuild `plugin/skills/fix/SKILL.md` as `specs/skills/fix.md` and `specs/skills/activities.md` of this change say
  - Verify: the structural tests pass with `fix` in `NEW_SHAPE`; each check of the table in `design.md` is found in the step named there; the cases of `fix` are run and graded
  - Evidence: 2026-12-14: 13 structural tests pass with `fix` at 19,667 bytes; each row of the table read against the skill; 5 runs graded, batch 13
- [x] 5. Record both sides in `evals/results.md`: behavior and consumption per case, what did not improve, what got worse
  - Verify: a batch in `evals/results.md` with a row per case and a section "Not improved, or worse"
  - Evidence: 2026-12-14: batch 13 in `evals/results.md`
- [x] 6. Bring the decision record, the concept, the changelog and the README in line
  - Verify: read each against the delivered skills; the changelog holds no decision number
  - Evidence: 2026-12-14: D72, concept item 5.2 and changelog read against the skills; `README.md` needed no change

## Findings

## Open Questions

None
