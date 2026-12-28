# Add club restoration: tasks

## Tasks

- [x] 1. Implement the `restore` operation in `LifecycleService` for requirement `Club restoration` (design: "Restoration is a transition of the existing lifecycle service")
  - Verify: tests "owner restores an archived club", "non-owner tries to restore a club" and "an active club cannot be restored" in `test/lifecycle.test.js`
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-04: the three tests passed, 0 failed
- [x] 2. Enqueue the state-change notification to all members on restoration (design: "Members are notified through the existing notification queue")
  - Verify: test "members are notified when a club is restored" in `test/lifecycle.test.js`
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-04: "members are notified when a club is restored" passed, 0 failed
- [x] 3. Add the handler `restoreClub` to `src/api/clubs-api.js` (design: "The API handler only passes the call on")
  - Verify: test "restoring answers 200 for an owner, 403 for anyone else and 409 for an active club" in `test/api.test.js`
  - Evidence: `node --test test/api.test.js` run on 2026-12-05: 6 passed, 0 failed, among them "restoring answers 200 for an owner, 403 for anyone else and 409 for an active club"
- [x] 4. Add the text of the mail about a restoration to `src/notifications/mail-texts.js` (scenario `Mail about a restoration`)
  - Verify: test "mail about a restored club" in `test/mail-texts.test.js`
  - Evidence: `node --test test/mail-texts.test.js` run on 2026-12-06: 3 passed, 0 failed, among them "mail about a restored club"
- [x] 5. Run the whole test suite
  - Verify: `npm test` finishes with 0 failures
  - Evidence: `npm test` run on 2026-12-06: 28 passed, 0 failed
- [ ] 6. See the mail about a restoration arrive in the test environment
  - Verify: restoring a club in the test environment puts a mail that reads "Chess Club is active again." into the mailbox of one of its members
  - Not done: tried on 2026-12-07, and no mail arrived. The mail worker there stops when it starts, with `certificate has expired`: the certificate it signs in to the mail server with ran out on 2026-12-05. Not known: who can renew it, and whether the mails that have been waiting since then are still sent afterwards

## Findings

## Open Questions

None
