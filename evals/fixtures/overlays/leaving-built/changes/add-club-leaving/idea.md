# Add club leaving

## What and why

Members can leave a club on their own. Today membership is a one-way street: once a join request is approved, nothing in the software ends the membership again, short of the whole club being deleted.

## Scope

- A member ends their own membership of a club, whether the club is active or archived, so that nobody is stuck in one (capability `clubs/membership`).
- When someone leaves an archived club, the record that they were a member is kept with the club's data until the club is removed.
- A former member can rejoin through a new join request and returns as an ordinary member who receives the same emails as other ordinary members.
- The membership specification records the existing CH-212 behavior for approval of pending join requests while a club is archived.
- The owners are told when someone leaves.
- Leaving also withdraws the person's pending join requests for that club, so that a leftover request cannot put them back in against their will.
- Moderators can leave like any other member.
- Owners can leave as well, except a club's only owner: only an owner can archive or delete a club, so a club without one could never be closed by anyone.

## Exclusions

- Ending someone else's membership, for example an owner or moderator removing a member.
- Handing a club over by making someone else an owner. It can follow as a change of its own. Until then, a club's only owner cannot leave, but can archive or delete the club.
- Resolving the contradiction between owner deletion and the 90-day retention rule for archived clubs.

## Findings

- The software has no way to make a member an owner or moderator: approval only ever makes someone a plain member. An owner therefore cannot hand a club over, which also limits what the successor arrangement of CH-212 achieves. This is why a club's only owner is refused instead of being asked to hand over first.
- `docs/business-rules.md` says the data of an archived club is kept for 90 days, as a legal requirement without exceptions. The requirement `Club deletion` in `specs/product/clubs/lifecycle.md` lets an owner delete a club at any time, which includes an archived one before the 90 days are over. The two sources appear to contradict each other. This change alters neither. It affects how long the membership record of someone who left an archived club is really kept: an owner who deletes the club early removes that record too.

## Open Questions

None
