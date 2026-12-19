# Add club restoration: tasks

## Tasks

- [x] 1. Implement the `restore` operation in `LifecycleService` for requirement `Club restoration`
  - Verify: integration tests covering every scenario of requirement `Club restoration`
  - Evidence: `npm test -- lifecycle` run on 2026-12-08, 2 restoration tests ("owner restores an archived club", "non-owner tries to restore a club") passed, 0 failed
- [x] 2. Enqueue the state-change notification to all members on restoration
  - Verify: integration test "members are notified when a club is restored"
  - Evidence: `npm test -- notifications` run on 2026-12-08, 9 passed, 0 failed
- [ ] 3. Offer a "Restore" action for archived clubs in the club settings page
  - Verify: restore an archived club through the settings page in the test environment

## Findings

## Open Questions

None
