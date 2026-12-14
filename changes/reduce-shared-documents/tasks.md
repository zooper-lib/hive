# Reduce the shared documents: tasks

## Tasks

- [x] 1. Compare the documents that go with the skills, rule by rule, and state in the skills the rules `design.md` lists
  - Verify: the two audit reports are in `hive-reliability-evidence/12-shared-documents/`; each row of the table in `design.md` is found in the named skill
  - Evidence: `audit-artifacts.md` and `audit-other-documents.md` in `hive-reliability-evidence/12-shared-documents/`, read 2026-12-14; each row of the table found in the named skill by search on 2026-12-14
- [x] 2. Remove the five documents, reduce the investigation reference, and make the documents that stay stand on their own
  - Verify: the structural tests pass, with every relative link resolving; a search of `plugin/` for the removed file names finds nothing
  - Evidence: `python3 -m unittest discover tests/instructions` on 2026-12-14: OK; `grep -rn` for the five removed file names and `knowledge-discovery` in `plugin/` on 2026-12-14: no match
- [x] 3. Reduce `specs/skills/specify.md` to what is distinct
  - Verify: the delta validates; each removed scenario is matched to a scenario of `specs/skills/activities.md` in the delta's reasons
  - Evidence: `hive.py validate reduce-shared-documents` on 2026-12-14: both deltas fit; 16 scenarios and 2 requirements removed, each with the matching scenario of `activities.md` in its reason
- [x] 4. Run the cases `design.md` names before and after, and record both sides with what did not improve or got worse
  - Verify: a batch in `evals/results.md` with a row per case
  - Evidence: batch 16 in `evals/results.md`, written 2026-12-14, from the blind grades of 16 runs and the author's check of 6 `migrate` runs
- [x] 5. Correct the two evaluation case descriptions, and bring the README, the decision record, the concept and the changelog in line
  - Verify: read each against the plugin as delivered; the changelog holds no decision number
  - Evidence: `evals/close/evals.json` and `evals/next/evals.json` parse and name no removed document; README, D73, concept item 5.5 and changelog read against the plugin on 2026-12-14; `grep -c "D[0-9]" CHANGELOG.md`: 0

## Findings

## Open Questions

None
