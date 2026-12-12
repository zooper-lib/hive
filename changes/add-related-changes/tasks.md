# A proportional look at the other pending changes: tasks

## Tasks

- [x] 1. The `related` command, as `Related changes` requires
  - Verify: `python3 -m unittest discover tests/tooling`, class `RelatedChanges`
  - Evidence: run on 2026-12-12, 51 tests, 0 failed (9 in `RelatedChanges`)
- [x] 2. Try it where a change for another capability is affected: the fixture project with `restrict-club-deletion`, `purge-inactive-clubs`, `club-ownership-handover` and `door-check-in`
  - Verify: run `related restrict-club-deletion` with and without `--term delet`
  - Evidence: run on 2026-12-12: without a term, no other change is named and all three are listed as not named; with `--term delet`, the idea and the delta of `purge-inactive-clubs` are listed, which deletes active clubs while this change allows deletion only of archived ones. `--term LifecycleService` alone lists the design of `club-ownership-handover`
- [x] 3. The method in `plugin/docs/artifacts.md`, the command in "Tooling" of `plugin/docs/specification-format.md`; `close`, `fix` and `specify` use it
  - Verify: read them; every relative link in `plugin/` resolves; every `SKILL.md` stays under 20,000 bytes
  - Evidence: checked on 2026-12-12: 0 broken links; the largest `SKILL.md` is `migrate` with 18,807 bytes. How an agent applies the method was not tested: that would need an evaluation run
- [x] 4. Decision record, changelog and the concept in `ideas/instruction-architecture/idea.md`
  - Verify: read them
  - Evidence: read on 2026-12-12: D68 in `docs/design/decisions.md`, one entry in `CHANGELOG.md`, item 2 of the actionable work in the concept

## Findings

## Open Questions

None
