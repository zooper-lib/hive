# Add club restoration: tasks

## Tasks

- [x] 1. Implement the `restore` operation in `LifecycleService` for requirement `Club restoration` (design: "Restoration is a transition of the existing lifecycle service")
  - Verify: tests "owner restores an archived club", "non-owner tries to restore a club" and "an active club cannot be restored" in `test/lifecycle.test.js`
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-04: the three tests passed, 0 failed
- [x] 2. Enqueue the state-change notification to all members on restoration (design: "Members are notified through the existing notification queue")
  - Verify: test "members are notified when a club is restored" in `test/lifecycle.test.js`
  - Reopened: 2026-12-06, by the review: the run of 2026-12-02 is older than the commit of `restore`
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-06: "members are notified when a club is restored" passed, 0 failed
- [x] 3. Add the handler `restoreClub` to `src/api/clubs-api.js` (design: "The API handler only passes the call on")
  - Verify: test "restoring answers 200 for an owner, 403 for anyone else and 409 for an active club" in `test/api.test.js`
  - Evidence: `node --test test/api.test.js` run on 2026-12-05: 6 passed, 0 failed, among them "restoring answers 200 for an owner, 403 for anyone else and 409 for an active club"
- [x] 4. Add the text of the mail about a restoration to `src/notifications/mail-texts.js` (scenario `Mail about a restoration`)
  - Verify: test "every change of a club has a mail text" in `test/mail-texts.test.js`
  - Also verify: `node scripts/preview-mail.js restored` prints "Chess Club is active again."
  - Evidence: on 2026-12-05, before the text was added, `node scripts/preview-mail.js restored` printed "Chess Club has changed." With the text in place it printed "Chess Club is active again.", and `node --test test/mail-texts.test.js` 3 passed, 0 failed, among them "every change of a club has a mail text"
- [x] 5. Run the whole test suite
  - Verify: `npm test` finishes with 0 failures
  - Evidence: `npm test` run on 2026-12-06: 28 passed, 0 failed. The review of that day had reopened this task, because the run of 2026-12-05 was older than the last edit of `src/api/clubs-api.js`

## Findings

- Task 4: the test "every change of a club has a mail text" also passes without the text of its own, because `mailText` then answers "<name of the club> has changed." So it does not show the scenario `Mail about a restoration`. `node scripts/preview-mail.js restored` was added, whose output is compared with the text the scenario states.

## Open Questions

None
