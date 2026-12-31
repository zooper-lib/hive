# Club ownership handover: tasks

## Tasks

Scenarios are those of `specs/product/clubs/ownership.md` in this change, decisions those of `design.md`. Every task follows `docs/engineering.md` and includes its tests: those of `OwnershipService` in `test/ownership.test.js`, each named after its scenario. `createWorld` has a club with one owner; a scenario with several owners saves a second club built with `createClub`.

The plan ends at the notification queue and the API in this repository. The code that turns queue entries into mails and the code that creates the services for the running application belong to another team; the user informs them, outside this change (user, 2026-12-12).

- [x] 1. Offer the ownership: add `OwnershipOfferRepository` and `OwnershipService` with offering, and wire both into `createWorld` (requirement `Offering ownership`; decisions "The pending offer has its own repository, keyed by club" and "A new `OwnershipService` is responsible for the handover"; refusals and mail as in the design's two tables)
  - Verify: `node --test test/ownership.test.js` passes with a test for each of the six scenarios of the requirement. "Owner offers the ownership" runs for a moderator and for a member and checks the repository, unchanged roles, and that exactly one mail with the designed contents is queued. Every refusal checks its code, that the pending offer, or its absence, is as before, and that nothing was queued. "Club already has a pending offer" runs for the owner who made the offer and for another one. A non-owner gets `forbidden` with and without a pending offer.
  - Evidence: `node --test test/ownership.test.js` on 2026-12-12, 6 passed, 0 failed: one test per scenario of the requirement, with the checks listed above; all 6 failed before the code existed
- [x] 2. End a pending offer in `LifecycleService` when the club is archived or deleted (scenarios "Club is archived while an offer is pending" and "Club is deleted while an offer is pending"; decision "`LifecycleService` ends the offer when a club is archived or deleted")
  - Verify: `node --test test/lifecycle.test.js` passes with both scenarios, each checking that the repository no longer holds an offer for the club and that the queue gained only the `club-state-changed` mails. A further test shows that a refused archiving and a refused deletion leave the offer pending. The existing tests in the file pass unchanged.
  - Evidence: `node --test test/lifecycle.test.js` on 2026-12-12, 8 passed, 0 failed, the 5 existing tests unchanged; both scenario tests failed before `LifecycleService` removed the offer
- [x] 3. Accept an offer (requirement `Accepting an ownership offer`; scenario "Offer remains unanswered for a long time"; decision "Acceptance checks first, then removes the offer, then changes the roles in one save")
  - Verify: `node --test test/ownership.test.js` passes with
    - the four scenarios of the requirement, comparing the complete owner, moderator and member lists, and one `club-owner-changed` mail with the designed contents for each person in the club. "Someone else tries to accept" includes the owner who made the offer;
    - a successor who is in `memberIds` twice and a previous owner who is already in `memberIds`: afterwards the new owner is in no other list and the previous owner is in `memberIds` once;
    - an offer whose maker is no longer an owner, produced by setting the owners directly: `invalid_state`, roles unchanged, offer still pending, nothing queued;
    - the order of the writes: the club is saved exactly once, with both role changes in it, and the offer is already gone at that moment; when that save throws, nothing is queued;
    - accepting after the club was archived, and after it was deleted: refused with `offer_not_found` and `club_not_found`, nothing queued, and the roles in the archived club unchanged. This completes the two scenarios of task 2;
    - "Offer remains unanswered for a long time": the clock advanced by a year and both `expireJoinRequests` and `runRetention` run before the acceptance.
  - Evidence: `node --test test/ownership.test.js` on 2026-12-13, 17 passed, 0 failed, 11 of them for this task; code and tests came from an earlier session and were compared with every point above before the run
- [x] 4. Withdraw an offer (requirement `Withdrawing an ownership offer`; withdrawal rows of the design's two tables)
  - Verify: `node --test test/ownership.test.js` passes with the four scenarios of the requirement, comparing the exact recipients and contents of the queued mails. Further tests: withdrawing without a pending offer is refused with `offer_not_found`; a non-owner gets `forbidden` with and without a pending offer; an offer whose maker is no longer an owner can be withdrawn by a current owner.
  - Evidence: `node --test test/ownership.test.js` on 2026-12-13, 23 passed, 0 failed, 6 of them for this task: the four scenarios and the further tests listed above; all 6 failed before the code existed
- [x] 5. Decline an offer (requirement `Declining an ownership offer`; decline rows of the design's two tables)
  - Verify: `node --test test/ownership.test.js` passes with both scenarios of the requirement, including that only the owner who made the offer is mailed and that a new offer succeeds after the decline. "Someone else tries to decline" includes the owner who made the offer and checks that the offer stays pending and nothing is queued.
  - Evidence: `node --test test/ownership.test.js` on 2026-12-13, 25 passed, 0 failed, 2 of them for this task: both scenarios with the checks listed above; both failed before the code existed
- [x] 6. Add the four requests to `src/api/clubs-api.js` and map the new codes to their HTTP status (decisions "Requests name the offer by its club" and "A refusal does not tell an uninvolved person that an offer is pending")
  - Verify: `node --test test/api.test.js` passes with
    - offer, accept, withdraw and decline each answering 200 and having taken effect;
    - every row of the refusal table, checking status and code, and 404 for an unknown club on all four requests;
    - an offer without a successor in the body answering 400 `invalid_successor`;
    - accepting and declining by a person the offer was not made to: the complete answer is the same as when no offer is pending;
    - archiving a club, and approving a join request in it, while an offer is pending: the response body has only the fields `createClub` gives a club.
  - Evidence: `node --test test/api.test.js` on 2026-12-13, 15 passed, 0 failed: the 5 existing tests and 10 new ones covering the points above; all 10 failed before the code existed
- [x] 7. Verify the change as a whole in this repository
  - Verify:
    - `npm test` passes completely, with the 20 tests that existed before the change still present and not weakened (`git diff` of `test/` against the commit before implementation);
    - every scenario of `specs/product/clubs/ownership.md` has a test of its name, compared one by one;
    - a search for `ownerIds` in `src/` shows that only `createClub` and `OwnershipService` write it;
    - a search for `Date.now(` and `new Date(` in `src/` finds them only in `src/clock.js`, and `package.json` has no dependencies.
  - Evidence: on 2026-12-13: `npm test` 58 passed, 0 failed; the 20 earlier tests are all present and `git diff 5543e09 -- test` removes no line; all 19 scenarios have a test of their name; `ownerIds` is written only in `createClub` and `OwnershipService`; `new Date(` occurs only in `src/clock.js`, `Date.now(` nowhere; no dependencies in `package.json`

## Findings

- The tasks show that the notifications are queued and that the API functions answer, not that a mail arrives or that the requests can be reached in the running application. That depends on the other team's code: the mail code has to know the four new kinds, and the code that creates the services has to create `OwnershipOfferRepository` and `OwnershipService`, give `LifecycleService` the same repository, pass the `OwnershipService` to `createClubsApi` as `ownership`, and expose the four requests: `offerOwnership` (the successor's id is `successorId` in the body), `acceptOwnershipOffer`, `withdrawOwnershipOffer` and `declineOwnershipOffer`. If `LifecycleService` is created without the repository, archiving and deleting can fail for every club.
- `design.md` names only the mail code as lying outside this repository, and neither `AGENTS.md` nor `docs/engineering.md` mentions the code that creates the services: only `test-support/world.js` does it here. Whoever gives a service a new dependency has to know that another team's code has to change with it.

## Open Questions

None
