# Rebuild the adopting activities: tasks

## Tasks

- [x] 1. Take the baseline: run the existing cases of `bootstrap` and `migrate` with the plugin as it is before this change
  - Verify: the runs and the plugin copy are in `hive-reliability-evidence/11-adopting-activities/`, and each case has its assertions graded and its consumption recorded
  - Evidence: `hive-reliability-evidence/11-adopting-activities/`: `instruction-variants/base`, runs `b-*`, graded blind (`blind/`, `key.json`), consumption in `report.txt`, read on 2026-12-14
- [x] 2. Rebuild the two skills as `design.md` says
  - Verify: the structural tests pass with both skills in `NEW_SHAPE`; a comparison of each skill with its previous text shows no section, table row or numbered step removed other than "Read first" and what `design.md` names
  - Evidence: `python3 -m unittest discover tests/instructions` on 2026-12-14: OK with all twelve skills in `NEW_SHAPE`; headings, tables and numbered steps compared with the texts at f8162d4 on 2026-12-14: only "Read first", `Who takes part` and `Finishing` replaced
- [x] 3. Run the same cases with the rebuilt skills and grade both sides
  - Verify: blind grades for both arms, per assertion
  - Evidence: blind grader report of 2026-12-14 over 12 runs, per assertion; the runs of `r2` and `r3` checked by the author from the files
- [x] 4. Record both sides in `evals/results.md`, with what did not improve or got worse
  - Verify: a batch in `evals/results.md` with a row per case
  - Evidence: batch 15 in `evals/results.md`, a row per case, written 2026-12-14
- [x] 5. Bring the decision record, the concept, the changelog and the README in line
  - Verify: read each against the delivered skills; the changelog holds no decision number
  - Evidence: D72, concept item 5.4, the changelog and the README read against the two skills on 2026-12-14; `grep -n "D[0-9]" CHANGELOG.md` finds nothing

## Findings

## Open Questions

None
