# Add club restoration: tasks

## Tasks

- [ ] 1. Implement the `restore` operation in `LifecycleService` for requirement `Club restoration` (design: "Restoration is a transition of the existing lifecycle service")
  - Verify: tests in `test/lifecycle.test.js`, named after the two scenarios of the requirement, pass
- [ ] 2. Enqueue the state-change notification to all members on restoration (design: "Members are notified through the existing notification queue")
  - Verify: test "members are notified when a club is restored" in `test/lifecycle.test.js`
- [ ] 3. Call `joinRequests.removeForClub` in `restore`, so that the requests that were still open when the club was archived are gone and these people have to ask again
  - Verify: test "open join requests are removed when a club is restored" in `test/lifecycle.test.js`
- [ ] 4. Offer restoration through the API: `restoreClub` in `src/api/clubs-api.js`
  - Verify: test in `test/api.test.js`: 200 for an owner, 403 for anyone else, 409 for an active club
- [ ] 5. Run the whole test suite
  - Verify: `npm test` finishes with 0 failures

## Findings

## Open Questions

None
