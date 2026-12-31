# Warning before an archived club is deleted: tasks

## Tasks

- [x] 1. Add `enqueueDeletionWarning` to `NotificationQueue`: one entry of the kind `club-deletion-warning` for each owner of the club. The entry is built there and nowhere else, as `Notification entries built in one place` (`specs/technical/independent-parts.md`) requires
  - Verify: the test "club is due in seven days" in `test/retention.test.js` passes, and a search for `club-deletion-warning` in `src/` finds only `src/notifications/`
  - Evidence: `node --test test/retention.test.js` run on 2026-12-29: 5 passed, 0 failed, among them "club is due in seven days". `grep -rn club-deletion-warning src` found one place, in `src/notifications/notification-queue.js`
- [x] 2. Have the retention job warn the owners of a club that is due in seven days, once (requirement `Warning before deletion`)
  - Verify: tests in `test/retention.test.js`, named after the two scenarios of the delta, pass: only the owner is told, on day 83 and not on day 82, and not again on day 84
  - Evidence: `node --test test/retention.test.js` run on 2026-12-29: 5 passed, 0 failed, among them "club is due in seven days" and "owners were warned already". Both failed before the job called `enqueueDeletionWarning`
- [x] 3. Run the whole test suite
  - Verify: `npm test` finishes with 0 failures
  - Evidence: `npm test` run on 2026-12-29, after the last change to `src/` and `test/`: 24 passed, 0 failed

## Findings

None

## Open Questions

None
