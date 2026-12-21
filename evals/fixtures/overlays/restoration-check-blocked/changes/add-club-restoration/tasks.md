# Add club restoration: tasks

## Tasks

- [x] 1. Implement the `restore` operation in `LifecycleService` for requirement `Club restoration` (design: "Restoration is a transition of the existing lifecycle service")
  - Verify: tests "owner restores an archived club", "non-owner tries to restore a club" and "an active club cannot be restored" in `test/lifecycle.test.js`
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-04: the three tests passed, 0 failed
- [x] 2. Enqueue the state-change notification to all members on restoration (design: "Members are notified through the existing notification queue")
  - Verify: test "members are notified when a club is restored" in `test/lifecycle.test.js`
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-02: "members are notified when a club is restored" passed, 0 failed
- [ ] 3. Offer restoration through the API: `restoreClub` in `src/api/clubs-api.js` (design: "The API offers restoration like archiving")
  - Verify: test "restoring answers 200 for an owner, 403 for anyone else and 409 for an active club" in `test/api.test.js`
- [ ] 4. Add the text of the mail about a restoration to `src/notifications/mail-texts.js` (scenario `Mail about a restoration`)
  - Verify: `npm run check:mail-texts` finishes without a difference
- [ ] 5. Cover the restoration of a club that does not exist through the API (design: "The API offers restoration like archiving")
  - Verify: test "restoring an unknown club answers 404" in `test/api.test.js`

## Findings

## Open Questions

None
