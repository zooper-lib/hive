# Rebuild the concluding and assessing activities: tasks

## Tasks

- [x] 1. Take the baseline: run the existing cases of `close`, `review`, `improve` and `next` with the plugin as it is before this change
  - Verify: the runs and the plugin copy are in `hive-reliability-evidence/10-concluding-activities/`, and each case has its assertions graded and its consumption recorded
  - Evidence: `hive-reliability-evidence/10-concluding-activities/`: `instruction-variants/base`, 18 runs `b-*`, graded blind (`blind/`, `key.json`), consumption in `report.txt`, read on 2026-12-14
- [x] 2. Rebuild the four skills as `design.md` says
  - Verify: the structural tests pass with the four skills in `NEW_SHAPE`; a comparison of each skill with its previous text shows no section, table row or numbered step removed other than "Read first" and what `design.md` names
  - Evidence: `python3 -m unittest discover tests/instructions` on 2026-12-14: 13 tests, OK, with the four skills in `NEW_SHAPE`; headings, tables and numbered steps compared with the texts at f8162d4 on 2026-12-14: only "Read first" and `Finishing` (now `Complete`) gone
- [x] 3. Run the same cases with the rebuilt skills and grade both sides
  - Verify: blind grades for both arms, per assertion
  - Evidence: two blind grader reports of 2026-12-14 over 36 runs, per assertion; 20 runs of the corrected versions checked by the author from the files
- [x] 4. Record both sides in `evals/results.md`, with what did not improve or got worse
  - Verify: a batch in `evals/results.md` with a row per case
  - Evidence: batch 14 in `evals/results.md`, a row per case, written 2026-12-14
- [x] 5. Bring the decision record, the concept and the changelog in line
  - Verify: read each against the delivered skills; the changelog holds no decision number
  - Evidence: D72, concept item 5.3 and the changelog read against the four skills on 2026-12-14; `grep -n "D[0-9]" CHANGELOG.md` finds nothing

## Findings

## Open Questions

None
