# Add club restoration: tasks

## Tasks

- [x] 1. Implement the `restore` operation in `LifecycleService` for requirement `Club restoration` (design: "Restoration is a transition of the existing lifecycle service")
  - Verify: tests in `test/lifecycle.test.js`, named after the two scenarios of the requirement, pass
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-08: "owner restores an archived club" and "non-owner tries to restore a club" passed, 0 failed
- [x] 2. Enqueue the state-change notification to all members on restoration (design: "Members are notified through the existing notification queue")
  - Verify: test "members are notified when a club is restored" in `test/lifecycle.test.js`
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-08: "owners and moderators are notified when a club is restored" passed, 0 failed
- [x] 3. Offer restoration through the API: `restoreClub` in `src/api/clubs-api.js`
  - Verify: test in `test/api.test.js`: 200 for an owner, 403 for anyone else, 409 for an active club
  - Evidence: `node --test test/api.test.js` run on 2026-12-08: "restoring answers 200 for an owner, 403 for anyone else and 409 for an active club" passed, 0 failed
- [x] 4. Run the whole test suite
  - Verify: `npm test` finishes with 0 failures
  - Evidence: `npm test` run on 2026-12-08: 25 passed, 0 failed

## Findings

- Task 2 was built differently from the plan: a restoration notifies the owners and moderators of the club, not all its members. During testing the members of a club got three mails within minutes (archived, restored, weekly digest), and the team lead asked to keep the restoration quiet. Affects scenario `Owner restores an archived club`; its test checks owners and moderators.

## Open Questions

None
