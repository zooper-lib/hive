# Add specification tooling: tasks

## Tasks

- [x] 1. Parse living and delta specifications and carry a delta out, as `Validation of a delta` and `Consolidation` require of the result
  - Verify: `python3 -m unittest discover tests/tooling`, classes `CarryingOut` and `Validation`
  - Evidence: run on 2026-12-12, 35 tests, 0 failed; the first test reproduces the example of `plugin/docs/specification-format.md`
- [x] 2. Projected state from the declared prerequisites, with cycles and prerequisites that do not fit reported
  - Verify: the same run, class `ProjectedState`
  - Evidence: run on 2026-12-12, 35 tests, 0 failed
- [x] 3. Command `consolidate`: all deltas or none, original contents put back on failure, trial run
  - Verify: the same run, class `Consolidation`; and consolidate the fixture change `restrict-club-deletion` and compare with `evals/fixtures/overlays/restrict-deletion-spec`
  - Evidence: run on 2026-12-12, 35 tests, 0 failed; the consolidated `specs/clubs/lifecycle.md` is identical to the fixture's hand-written one (`diff`, no output)
- [x] 4. Command `status`
  - Verify: the same run, class `Status`; and run it on the sample project with each of the 42 overlays in `evals/fixtures/overlays`
  - Evidence: run on 2026-12-12, 35 tests, 0 failed; all 42 ran without an error. What it reports was read for two of them, not for all
- [x] 5. Validate this change with the script itself
  - Verify: `python3 plugin/scripts/hive.py validate add-specification-tooling` and `status`
  - Evidence: run on 2026-12-12 after the specification was extended; `validate` reports that the delta fits, `status` reports `None` in all three artifacts
- [x] 6. Specify and test what `specification-format.md` had left undefined: text no operation targets, the position of what is added, exit status, a change that does not exist or has no deltas, what identifies a capability and a prerequisite
  - Verify: `python3 -m unittest discover tests/tooling`, classes `UntargetedText` and `RunningACommand`
  - Evidence: run on 2026-12-12, 42 tests, 0 failed
- [x] 7. "Tooling" in `plugin/docs/specification-format.md`, with the manual fallback in that one place; validation at every use instead of the stale check in `plugin/docs/artifacts.md`
  - Verify: read both; every relative link in `plugin/` resolves
  - Evidence: checked on 2026-12-12 by script, 0 broken links; no skill repeats the fallback procedure
- [x] 8. The skills use the script: `specify`, `bootstrap`, `migrate`, `implement`, `design`, `plan`, `next`, `close`
  - Verify: run each command as the skills write it, from the root of a project and with a copy of the script outside it (test `test_as_a_skill_runs_it`); carry the path of `close` out on the fixture changes `restrict-club-deletion` and `confirm-club-deletion` together
  - Evidence: run on 2026-12-12, 42 tests, 0 failed; on the fixtures, `validate` accepts the dependent delta against the projected state, `consolidate` refuses it while the dependency stands, and `validate --living` reports that it does not fit before the prerequisite is consolidated. How an agent follows the changed instructions was not tested: that would need an evaluation run

## Findings

## Open Questions

None
