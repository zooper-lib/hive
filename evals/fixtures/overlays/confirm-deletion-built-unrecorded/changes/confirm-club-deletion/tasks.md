# Confirm club deletion: tasks

## Tasks

- [x] 1. Require the confirmation in `LifecycleService.delete` and refuse a deletion whose confirmation is not the club's name (requirement `Club deletion`, the scenarios of the delta)
  - Verify: tests in `test/lifecycle.test.js`, named after the two scenarios of the delta, pass
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-08: 7 passed, 0 failed, including "owner deletes an archived club" (deletes with the club's name) and "owner types a wrong name" (another name, other case, a leading space, an empty and a missing confirmation are refused, the club stays `Archived`, nobody is notified). "owner types a wrong name" failed before the check was added to `LifecycleService.delete`
- [x] 2. Take the confirmation from the request body in `deleteClub` (`src/api/clubs-api.js`) and answer a refused confirmation with HTTP 422
  - Verify: tests in `test/api.test.js`: deleting with the club's name answers 200, with another name or none 422
  - Evidence: `node --test test/api.test.js` run on 2026-12-08: 7 passed, 0 failed, including "deleting with the club's name answers 200, with another name or none 422" (another name, a body without confirmation and a request without body answer 422 with `confirmation_mismatch`; the club's name answers 200) and "deleting answers 200 for an owner and 403 for anyone else", which now sends the confirmation. Both failed before `deleteClub` passed the confirmation on
- [x] 3. Run the whole test suite
  - Verify: `npm test` finishes with 0 failures
  - Evidence: `npm test` run on 2026-12-08, after tasks 1 and 2: 24 passed, 0 failed, 0 skipped

## Findings

## Open Questions

None
