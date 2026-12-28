# Add club restoration: tasks

## Tasks

- [ ] 1. Implement the `restore` operation in `LifecycleService` for requirement `Club restoration` (design: "Restoration is a transition of the existing lifecycle service")
  - Verify: tests "owner restores an archived club", "non-owner tries to restore a club" and "an active club cannot be restored" in `test/lifecycle.test.js`
  - Reopened: 2026-12-06, by the review: the check for an owner in `restore` was moved to `#ownedClub` after this evidence was recorded
- [x] 2. Enqueue the state-change notification to all members on restoration (design: "Members are notified through the existing notification queue")
  - Verify: test "members are notified when a club is restored" in `test/lifecycle.test.js`
  - Reopened: 2026-12-06, by the review: `restore` was changed after this evidence was recorded
  - Evidence: `node --test --test-name-pattern "members are notified" test/lifecycle.test.js` run on 2026-12-07: "members are notified when a club is restored" passed, 0 failed
- [x] 3. Add the text of the mail about a restoration to `src/notifications/mail-texts.js` (scenario `Mail about a restoration`)
  - Verify: test "mail about a restored club" in `test/mail-texts.test.js`
  - Evidence: `node --test test/mail-texts.test.js` run on 2026-12-06: "mail about a restored club" passed, 0 failed
- [ ] 4. Offer restoration through the API: `restoreClub` in `src/api/clubs-api.js` (design: "The API offers restoration like archiving")
  - Verify: test "restoring answers 200 for an owner, 403 for anyone else and 409 for an active club" in `test/api.test.js`

## Findings

## Open Questions

None
