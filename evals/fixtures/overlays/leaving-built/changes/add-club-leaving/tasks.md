# Add club leaving: tasks

## Tasks

- [x] 1. Extend the existing archived approval test in `test/membership.test.js` to cover “Owner or moderator approves a request while the club is archived” under [Approving join requests](specs/product/clubs/membership.md#requirement-approving-join-requests). Follow the scenario naming convention in the [engineering guide](../../docs/engineering.md).
  - Verify: Run `node --test test/membership.test.js`. Exercise approval as both an owner and a moderator, asserting membership, the approval email to the requester, and that the club remains archived.
  - Evidence: 2026-12-10, node --test test/membership.test.js passed all 7 tests, including archived approval by both roles.

- [x] 2. Add the private archived membership record and repository query to `ClubRepository`, with cleanup in `remove`, following [ClubRepository owns archived membership records](design.md#clubrepository-owns-archived-membership-records).
  - Verify: Add a repository test in `test/club-repository.test.js` and run `node --test test/club-repository.test.js`. Record the same club and user twice, confirm a single record, and confirm that removing the club clears its record while preserving another club's record. Save a club with the removed ID and check again for absence.
  - Evidence: 2026-12-10, node --test test/club-repository.test.js passed all 1 test, covering idempotence, cleanup, and club isolation.
- [x] 3. Implement synchronous departure in `MembershipService` and withdrawal in `JoinRequestRepository`. Follow [Notification of leaving](specs/product/clubs/membership.md#requirement-notification-of-leaving), [Withdrawal of join requests on leaving](specs/product/clubs/membership.md#requirement-withdrawal-of-join-requests-on-leaving), and the design decisions [Membership service owns leaving](design.md#membership-service-owns-leaving), [Join request cleanup and owner notifications](design.md#join-request-cleanup-and-owner-notifications), and [ClubRepository owns archived membership records](design.md#clubrepository-owns-archived-membership-records).
  - Verify: Run `node --test test/membership.test.js`. Cover all [leaving scenarios](specs/product/clubs/membership.md#requirement-leaving-a-club), including overlapping roles and duplicate owner IDs. Assert removal from all three role lists, unchanged archived state, and the archived record through the repository query. Verify that the record confers no role. For both refusals, compare roles, records, pending requests, and queued messages before and after. Attempt approval of every withdrawn request and confirm that requests for another person or club remain pending. Check the exact departure emails for owner and non-owner departures, with one email per remaining owner.
  - Evidence: 2026-12-10, node --test test/membership.test.js passed all 14 tests, including all departure scenarios, refusal snapshots, withdrawal, archived records, and exact owner notifications.
- [x] 4. Expose self-service departure through `src/api/clubs-api.js`, using the request actor and club parameter and the existing error mapping in the [engineering guide](../../docs/engineering.md). Follow [Membership service owns leaving](design.md#membership-service-owns-leaving) and the response privacy decision in [ClubRepository owns archived membership records](design.md#clubrepository-owns-archived-membership-records).
  - Verify: Run `node --test test/api.test.js`. Leave a club selected by the route parameter and check that only the request actor's membership in that club ends, even with another user ID in the body. Check the distinct sole-owner error, the non-member refusal, and the existing unknown-club response. Check that club response bodies omit the archived record while the repository query confirms it exists.
  - Evidence: 2026-12-10, node --test test/api.test.js passed all 7 tests, including route and actor scoping, error responses, and archived record privacy.
- [x] 5. Cover owner deletion and rejoining through the existing lifecycle and approval paths. Follow [Membership record of an archived club](specs/product/clubs/membership.md#requirement-membership-record-of-an-archived-club), [Approving join requests](specs/product/clubs/membership.md#requirement-approving-join-requests), and [ClubRepository owns archived membership records](design.md#clubrepository-owns-archived-membership-records).
  - Verify: Run `node --test test/membership.test.js test/lifecycle.test.js`. In one case, delete an archived club while the person is still a former member and assert that deletion emails exclude them and that the record is absent even after saving the same club ID again. In another case, have a former privileged member submit a new request and obtain approval, then assert ordinary membership only, the approval email, and continued record presence. Delete that club and check that the returning member receives the deletion email.
  - Evidence: 2026-12-10, node --test test/membership.test.js test/lifecycle.test.js passed all 22 tests, including restored ordinary membership, deletion recipients, and record cleanup on owner deletion.
- [x] 6. Cover record cleanup through the retention job under [Retention of archived clubs](../../specs/product/clubs/lifecycle.md#requirement-retention-of-archived-clubs) and [ClubRepository owns archived membership records](design.md#clubrepository-owns-archived-membership-records).
  - Verify: Run `node --test test/retention.test.js`. Start with an archived club and a verified departure record. At day 89 assert that both remain. At day 90 assert that both are removed and that saving the same club ID again leaves the record absent.
  - Evidence: 2026-12-10, node --test test/retention.test.js passed all 3 tests, including day 89 preservation, day 90 cleanup, and reuse of the club ID.
- [x] 7. Run the whole-change regression suite required by the [engineering guide](../../docs/engineering.md).
  - Verify: Run `npm test` after all preceding work. Confirm that the new scenario checks run and pass alongside the existing membership, lifecycle, retention, and API tests.
  - Evidence: 2026-12-10, npm test passed all 33 tests with zero failures or skips, including the new departure, repository, API, lifecycle, and retention checks.

## Findings

## Open Questions

None
