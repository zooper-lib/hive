# Add club leaving: design

## Decisions

### Membership service owns leaving

Add a self-service action to the existing clubs API that passes the request's `userId` and `params.clubId` to `MembershipService`. Use the existing permission helpers and `DomainError` mapping described in the [engineering guide](../../docs/engineering.md). Check membership and the sole-owner rule before making changes. Determine whether a departing owner has a successor by checking for a different user ID in the owner list. Give the sole-owner refusal a distinct error code so the API can communicate the reason through its existing error response.

Remove the departing ID from all three current role lists. Permissions and lifecycle email recipients already derive from those lists. Approval can continue adding the requester to `memberIds`, including for archived clubs, so a returning member regains ordinary membership and its emails.

### Join request cleanup and owner notifications

Keep the operation synchronous like the current membership and lifecycle methods. Withdraw requests through the join request repository, matching both club and user. Enqueue a departure email for each distinct remaining owner after the role lists and pending requests have been updated. The current in-memory operations run without an asynchronous boundary between validation and mutation.

The [membership scenarios](specs/product/clubs/membership.md) can be verified through the existing service and API test setup. Seed a departure with overlapping roles and multiple pending requests, including requests belonging to another person or club. Verify that the withdrawn requests can no longer be approved and that unrelated requests remain pending. Verify that refusals leave roles, archived membership records, requests and queued messages intact. Check the exact departure recipients for both owner and non-owner departures. Exercise archived approval as both an owner and a moderator, checking membership, the approval email and the archived state. Verify that a returning former member has only ordinary membership and receives the deletion email after rejoining.

### ClubRepository owns archived membership records

Keep a private collection of former member IDs in `ClubRepository`, keyed by club ID. `MembershipService` records a successful departure there when the club is archived, before enqueueing the departure emails. The record represents that the person was a member, so recording the same club and user again is idempotent. Rejoining uses the existing approval path and leaves the record in place. Permissions and lifecycle email recipients continue to use the current role lists. Keeping the collection separate from the club object also keeps it out of the existing API responses that return that object directly.

Clear the collection for a club in `ClubRepository.remove`. Owner deletion and the retention job already reach that method through the same lifecycle removal path. This keeps the history and its cleanup within the repository that owns the club's lifetime and requires no additional repository or cleanup coordination.

Verify record presence through a repository-level query after an archived departure and after rejoining. Exercise owner deletion and the retention job in separate cases and check that the record disappears in each, including that it cannot reappear when the same club ID is saved again. Check that the retention run before the cutoff preserves the record and that owner deletion emails exclude the person while they remain a former member. Check that club responses omit the record.

## Open Questions

None
