# Add club restoration: tasks

## Tasks

- [x] 1. Implement the `restore` operation in `LifecycleService`, with the notification of all members (design: "Restoration is a transition of the existing lifecycle service" and "Members are notified through the existing notification queue")
  - Verify: the tests in `test/lifecycle.test.js` about restoring pass, among them "owner restores an archived club" and "members are notified when a club is restored"
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-06: 9 passed, 0 failed, among them "owner restores an archived club" and "members are notified when a club is restored"
- [x] 2. Add the text of the mail about a restoration to `src/notifications/mail-texts.js` (scenario `Mail about a restoration`)
  - Verify: test "mail about a restored club" in `test/mail-texts.test.js`
  - Evidence: `node --test test/mail-texts.test.js` run on 2026-12-06: "mail about a restored club" passed, 0 failed
- [ ] 3. Let `restore` in `LifecycleService` keep who restored the club and when (design: "The club says who restored it last")
  - Verify: test "a restored club shows who restored it and when" in `test/lifecycle.test.js`
- [ ] 4. Offer restoration through the API: `restoreClub` in `src/api/clubs-api.js` (design: "The API offers restoration like archiving")
  - Verify: test "restoring answers 200 for an owner, 403 for anyone else and 409 for an active club" in `test/api.test.js`

## Findings

## Open Questions

None
