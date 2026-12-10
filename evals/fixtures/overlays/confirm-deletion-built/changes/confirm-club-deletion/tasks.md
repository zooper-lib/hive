# Confirm club deletion: tasks

## Tasks

- [x] 1. Require the confirmation in `LifecycleService.delete` and refuse a deletion whose confirmation is not the club's name (requirement `Club deletion`, the scenarios of the delta)
  - Verify: tests in `test/lifecycle.test.js`, named after the two scenarios of the delta, pass
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-08: 8 passed, 0 failed, among them "owner deletes an archived club" and "owner types a wrong name"; the second failed before the check was added. "a deletion without a confirmation is refused" covers the missing confirmation
- [x] 2. Take the confirmation from the request body in `deleteClub` (`src/api/clubs-api.js`) and answer a refused confirmation with HTTP 422
  - Verify: tests in `test/api.test.js`: deleting with the club's name answers 200, with another name or none 422
  - Evidence: `node --test test/api.test.js` run on 2026-12-08: 7 passed, 0 failed. "deleting answers 200 for an owner and 403 for anyone else" now sends the club's name and gets 200; "deleting with another name or without a confirmation answers 422" gets 422 for another name, for an empty body and for a request without a body. Both failed before the API passed the confirmation on
- [x] 3. Run the whole test suite
  - Verify: `npm test` finishes with 0 failures
  - Evidence: `npm test` run on 2026-12-08, after the last change to `src/` and `test/`: 25 passed, 0 failed

## Findings

- Two rules of the change are stated only under `Scope` in `idea.md` and have no scenario in the delta: the comparison is case-sensitive, and a deletion without any confirmation is refused. Both were built as `Scope` says and are tested, the first inside "owner types a wrong name", the second in "a deletion without a confirmation is refused" (`test/lifecycle.test.js`), a test that is not named after a scenario because there is none. Affects consolidation: once `idea.md` is deleted, the living specification would no longer say either rule.

## Open Questions

None
