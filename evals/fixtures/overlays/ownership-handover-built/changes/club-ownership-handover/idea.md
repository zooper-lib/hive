# Club ownership handover

## What and why

When the owner of a club wants to stop, there is no proper way to hand the club over to someone else. Support keeps hearing this from owners.

Mostly the owner is still there, wants to stop, and has someone in mind to take over. Today the owner has to write to support, and support changes the owner by hand in the database: about ten requests a month by the user's estimate (they are not counted).

The idea is an ownership transfer in the software itself: an owner who wants to stop names an existing member of the club, and once that person accepts, they become owner in the owner's place, in one step. The change of owner then follows rules the software enforces instead of a manual change to the data.

## Current state

What the project says today, read on 2026-12-10 and checked again on 2026-12-11:

- A club has owners, moderators and members (`docs/business-rules.md`, Roles). The rule speaks of owners in the plural, so a club with more than one owner is already allowed.
- No specification describes how anyone becomes an owner or a moderator, stops being one, or leaves a club. The only way into a club is a join request, and an approved request makes the person a member (`specs/product/clubs/membership.md`). The code matches: roles are set when the club is created and nothing changes them afterwards.
- Only an owner may archive or delete a club (`specs/product/clubs/lifecycle.md`). An archived club is deleted permanently after 90 days; this is a legal requirement without exceptions (`docs/business-rules.md`, Retention). No specification describes bringing an archived club back to `Active`.
- So an owner who wants to stop has three options in the software today: stay owner in name and do nothing, archive the club, or delete it. None of them leaves the club with a new owner.
- In practice support changes the owner by hand in the database when an owner asks (user, 2026-12-10). A change made that way passes none of the software's checks, notifies nobody and leaves no trace in the software.
- A workaround exists in the code: a join request can be approved while the club is archived, "to bring in a successor before the club is deleted (agreed with support, CH-212)" (`src/members/membership-service.js`, with a test for it). The person approved this way becomes a member, not an owner, and the club stays archived. The user knows it only as a workaround agreed with support in March 2026.
- Members are notified by email whenever the lifecycle state of a club changes (`docs/business-rules.md`, Notifications). A change of owner is not a lifecycle state change, so no existing rule says whether members hear about it.
- No rule says that a club must always have an owner. It follows from the rest: only an owner may archive or delete a club, so a club without one could never be closed.

## Scope

An owner of a club transfers the ownership to someone else in the software.

- The owner is still there, wants to stop and names the successor. Only an owner can do this: moderators never manage the club itself (`docs/business-rules.md`, Roles).
- The successor is anyone who already belongs to the club and is not an owner, moderators included (user, 2026-12-11): a moderator is often the obvious candidate. A moderator who becomes owner is no longer a moderator. Someone from outside first joins through a join request, as `specs/product/clubs/membership.md` describes, and can be chosen afterwards.
- The successor has to accept. The owner makes an offer; until it is accepted nothing changes in the club, and the owner can take the offer back (user, 2026-12-11). Any other owner of the club can take it back as well: there is only one offer per club and it does not expire, so it could otherwise keep the other owners from handing over their own place. An owner is the only one who can archive or delete the club and cannot resign, so nobody becomes owner without wanting it; acceptance also protects against naming the wrong person.
- The rules for an open offer (user, 2026-12-11): the successor can decline it; a club has at most one open offer at a time, also when it has several owners, which keeps it simple and means that it is not whoever answers first who gets the club; it does not expire, unlike a join request, because the owner can take it back.
- Only an `Active` club can be handed over, and archiving a club ends an open offer (user, 2026-12-11): nothing brings an archived club back, so its new owner would own a club that is about to be deleted.
- The change of owner itself is one step: on acceptance the successor becomes owner and the previous owner becomes an ordinary member at the same moment (user, 2026-12-11). Wanting to stop running a club is not wanting to leave it. It replaces the manual change support makes today.
- In a club with several owners, an owner hands over only their own place; the others remain owners and are not asked (user, 2026-12-11).
- The people concerned are told by email when an offer is made, declined or taken back, and everyone in the club is told when the owner has changed (user, 2026-12-11): the owner decides whether the club continues, so members should know who it is. An offer that comes to nothing is not announced to the club.

The behavior is a new capability, `clubs/ownership`. No existing specification changes: archiving, deletion, retention and joining stay as `specs/product/clubs/lifecycle.md` and `specs/product/clubs/membership.md` describe them. The change is small by the look of the code.

## Exclusions

- **An owner who has gone or cannot be reached.** Someone would become owner without the previous owner taking part, which needs a rule for who may decide that. Support keeps handling that case by hand.
- **Co-owner, then step down**: an owner makes someone else an owner as well and can step down while another owner remains. It would also give clubs shared ownership, which the business rules allow and nothing lets them reach, but it raises rules of its own, such as whether one owner can remove another, and nobody is known to have asked for it. For the same reason an owner cannot name someone who is already an owner: that would be stepping down. How many clubs have several owners is not known.
- **Bringing an archived club back to `Active`.** An owner who wants a successor for the club has to find one before archiving it.
- **The workaround CH-212**, approving a join request while the club is archived. It stays as it is (user, 2026-12-11). What support uses it for in practice is not known; whether it is still needed can be decided separately once support has said so.
- **Full role management**: appointing and removing moderators, leaving a club, removing members. A much larger idea that a handover does not need. A previous owner who wants to leave the club altogether stays an ordinary member, because nobody can leave a club today.

## Findings

- Approving a join request in an archived club is deliberate behavior (code comment and test, CH-212) that no specification or business rule mentions: `specs/product/clubs/membership.md` says nothing about the state of the club. This change leaves the behavior as it is. Its stated purpose, bringing in a successor, is not served by it: the person becomes a member of a club that cannot be handed over while it is archived. Support would know whether it is still needed.

## Open Questions

None
