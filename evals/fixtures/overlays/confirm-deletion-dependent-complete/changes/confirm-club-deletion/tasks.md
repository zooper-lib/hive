# Confirm club deletion: tasks

## Tasks

- [ ] 1. Require the confirmation in `LifecycleService.delete` and refuse a deletion whose confirmation is not the club's name (requirement `Club deletion`, the three scenarios of the delta)
  - Verify: tests in `test/lifecycle.test.js`, named after the three scenarios of the delta, pass
- [ ] 2. Take the confirmation from the request body in `deleteClub` (`src/api/clubs-api.js`) and answer a refused confirmation with HTTP 422
  - Verify: tests in `test/api.test.js`: deleting with the club's name answers 200, with another name or none 422
- [ ] 3. Run the whole test suite
  - Verify: `npm test` finishes with 0 failures

## Findings

## Open Questions

None
