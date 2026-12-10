# Club ownership handover: design

## Decisions

### The pending offer has its own repository, keyed by club

A new `OwnershipOfferRepository` in `src/clubs/` holds the pending offers, at most one per club id: who made the offer and whom it was made to. Only pending offers are kept; an offer that is accepted, declined or withdrawn is removed. No date is stored, because an offer does not expire.

- Keying by club means a club cannot have two offers, whichever owner made them.
- The offer is not a field on the club, although that would be less code and a single write on acceptance. `LifecycleService.archive` and `MembershipService.approve` return the whole club and the API passes it on as the response body, so a moderator approving a join request would see the offer.
- Existing clubs need no migration.

### `LifecycleService` ends the offer when a club is archived or deleted

It is given the offer repository and removes the club's offer in `archive`, and in its common removal step, next to the join requests. It enqueues nothing about the offer. It depends on the repository only, not on `OwnershipService`.

If one of these removals were forgotten, an offer would survive its club's archiving or deletion. The scenarios "Club is archived while an offer is pending" and "Club is deleted while an offer is pending" have to be checked against the repository and the queue, not only by a refused acceptance.

### A new `OwnershipService` is responsible for the handover

`OwnershipService` in `src/clubs/` offers, accepts, withdraws and declines. After a club has been created, nothing else writes `ownerIds`. A change of owner is not a lifecycle change, so it does not belong in `LifecycleService` (`docs/engineering.md`). Role checks use the existing functions in `src/clubs/permissions.js`.

### Acceptance checks first, then removes the offer, then changes the roles in one save

- All checks come before the first write, so a refused acceptance changes nothing.
- The offer is removed before the club is saved. Should the second write ever fail, the roles are unchanged and an owner can offer again; the other way round, an offer that was already carried out would stay pending.
- Both role changes are in the same save of the club, so there is never a moment with both as owner or with neither.
- The new owner is removed from the moderators and members completely, every entry and not only the first, and the previous owner ends up as a member exactly once. A person can be in `memberIds` twice, when two of their join requests were approved.
- When the person who made the offer is no longer an owner, acceptance is refused with `invalid_state`, and the offer stays until an owner withdraws it. The software itself cannot produce this case, but support still changes owners by hand when an owner cannot be reached. There is then no place to take over, and carrying on could remove the wrong owner or add one. The test sets the owners directly to produce the case.

### Requests name the offer by its club

The API gets four requests: offer, accept, withdraw and decline. Each names the club; offering also names the successor in the request body. There is no offer id: a club has at most one offer, and since nothing in the API reads an offer, another owner could not learn the id needed to withdraw it.

Accepted consequence: in a club with several owners, when one owner's offer is withdrawn and another owner then makes one to the same person, an answer to the first mail applies to the second offer.

### A refusal does not tell an uninvolved person that an offer is pending

| Request | Refused because | Code | HTTP status |
| --- | --- | --- | --- |
| Offer, withdraw | The person is not an owner | `forbidden` | 403 |
| Offer | The club is not `Active` | `invalid_state` | 409 |
| Offer | The successor does not belong to the club or is already an owner | `invalid_successor` | 400 |
| Offer | An offer is already pending | `offer_pending` | 409 |
| Withdraw | No offer is pending | `offer_not_found` | 404 |
| Accept, decline | No offer to this person is pending | `offer_not_found` | 404 |
| Accept | The person who made the offer is no longer an owner | `invalid_state` | 409 |

- Accepting and declining answer the same whether there is no offer or one to somebody else. With `forbidden` in the second case, any member could find out whether an offer is pending. The test compares the two answers.
- Ownership is checked before anything else for offering and withdrawing, for the same reason.

### Four new notification kinds, each naming the people involved

They are enqueued on `NotificationQueue` once the change has been saved. `fromId` is the owner who made the offer, `toId` the person it was made to.

| Kind | Goes to | Carries, besides `to`, `kind` and `clubId` |
| --- | --- | --- |
| `ownership-offered` | The person it was made to | `fromId`, `toId` |
| `ownership-offer-declined` | The owner who made it | `fromId`, `toId` |
| `ownership-offer-withdrawn` | The person it was made to, and the owner who made it when another owner withdrew it | `fromId`, `toId`, `withdrawnBy` |
| `club-owner-changed` | Everyone in the club (`everyoneIn`), one mail each | `fromId`, `toId` |

Without the ids a mail could not say who is handing over to whom, which matters most in a club with several owners. `club-state-changed` is not reused, because the lifecycle state does not change.

The code that turns queue entries into mails is not in this repository. Until it knows the four kinds, nobody receives these mails, and the tests here, which look at the queue, do not show that.

## Findings

- New rule for later work: after a club has been created, only `OwnershipService` writes `ownerIds`. It belongs in `docs/engineering.md`, beside the rule that only `LifecycleService` writes `state` and `archivedAt`.
- `docs/engineering.md` says that notifications are enqueued on `NotificationQueue`, but not which code outside this repository sends them, or that it has to be extended for every new kind. Whoever adds a kind has to know both.

## Open Questions

None
