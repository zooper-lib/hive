# Confirm club deletion: tasks

## Tasks

- [x] 1. Require the confirmation in `LifecycleService.delete` and refuse a deletion whose confirmation is not the club's name (requirement `Club deletion`, the three scenarios of the delta)
  - Verify: tests in `test/lifecycle.test.js`, named after the three scenarios of the delta, pass
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-08: 8 passed, 0 failed, including "owner deletes an archived club" (deletes with the club's name), "owner types a wrong name" (another name, other case and a leading space are refused) and "owner gives no confirmation" (an empty and a missing confirmation are refused); after each refusal the club stays `Archived` and nobody is notified. The last two failed before the check was added
- [x] 2. Take the confirmation from the request body in `deleteClub` (`src/api/clubs-api.js`) and answer a refused confirmation with HTTP 422
  - Verify: tests in `test/api.test.js`: deleting with the club's name answers 200, with another name or none 422
  - Evidence: `node --test test/api.test.js` run on 2026-12-08: 7 passed, 0 failed, including "deleting with the club's name answers 200, with another name or none 422" and "deleting answers 200 for an owner and 403 for anyone else", which now sends the confirmation
- [x] 3. Run the whole test suite
  - Verify: `npm test` finishes with 0 failures
  - Evidence: `npm test` run on 2026-12-08, after tasks 1 and 2: 25 passed, 0 failed, 0 skipped

## Findings

## Open Questions

None
