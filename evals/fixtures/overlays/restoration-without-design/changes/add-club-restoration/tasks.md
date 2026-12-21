# Add club restoration: tasks

## Tasks

- [x] 1. Implement the `restore` operation in `LifecycleService` for requirement `Club restoration`
  - Verify: tests "owner restores an archived club", "non-owner tries to restore a club" and "an active club cannot be restored" in `test/lifecycle.test.js`
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-03: the three tests passed, 0 failed
- [x] 2. Enqueue the state-change notification to all members on restoration
  - Verify: test "members are notified when a club is restored" in `test/lifecycle.test.js`
  - Evidence: `node --test test/lifecycle.test.js` run on 2026-12-02: "members are notified when a club is restored" passed, 0 failed
- [ ] 3. Keep the record of restorations for requirement `Record of restorations`
  - Verify: test "the record of a restoration is there after a restart" in `test/restoration-record.test.js`
- [ ] 4. Offer restoration through the API: `restoreClub` in `src/api/clubs-api.js`
  - Verify: test "restoring answers 200 for an owner, 403 for anyone else and 409 for an active club" in `test/api.test.js`

## Findings

## Open Questions

None
