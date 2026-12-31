# Club ownership handover

## What and why

When the owner of a club wants to stop, there is no proper way to hand the club over to someone else. Support keeps hearing this from owners.

Mostly the owner is still there, wants to stop, and has someone in mind to take over. Today the owner has to write to support, and support changes the owner by hand in the database: about ten requests a month by the user's estimate (they are not counted).

The idea is an ownership transfer in the software itself: an owner who wants to stop names an existing member of the club, and that person becomes owner in the owner's place, in one step. The change of owner then follows rules the software enforces instead of a manual change to the data.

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

## Decisions

Decided by the user on 2026-12-10:

- **Only the owner who is present.** The idea covers an owner who is still there and has someone in mind. A club whose owner has gone or cannot be reached is outside it; support keeps handling that case by hand. It would mean someone becomes owner without the previous owner taking part, which needs a rule for who may decide that.
- **Transfer in one step.** The owner names a person; that person becomes owner and the previous owner stops being one. It is exactly what support is asked for and replaces the manual change one for one.
- **The successor is an existing member of the club.** Someone from outside first joins through a join request, as `specs/product/clubs/membership.md` describes, and can be chosen afterwards. Whether a moderator can be chosen as well is not decided; see `Open Questions`.

Considered and not chosen:

- **Co-owner, then step down.** An owner makes someone else an owner as well, and an owner can step down as long as another owner remains. It would also give clubs shared ownership, which the business rules allow and nothing lets them reach, but it raises rules of its own, such as whether one owner can remove another, and nobody is known to have asked for shared ownership.
- **Full role management** (appointing and removing moderators, leaving a club, removing members). A much larger idea that the same gap in the specifications makes visible. A handover does not need it. Not discussed further.

Keeping the manual way, with no change to the software, remains the baseline the transfer is measured against.

Feasibility, at the level this decision needs: a transfer is a small change by the look of the code. Roles are lists on the club, role checks are already central in `src/clubs/permissions.js`, and notifications go through the existing queue. The effort is in the rules (consent, what happens to a pending handover), not in the mechanics.

## Findings

- Approving a join request in an archived club is deliberate behavior (code comment and test, CH-212) that no specification or business rule mentions: `specs/product/clubs/membership.md` says nothing about the state of the club. Whoever takes this idea up has to know that the behavior exists and why, because a proper handover may make it unnecessary.

## Open Questions

- Can a moderator of the club be chosen as successor, or only an ordinary member? The decision says "an existing member" and was made without that distinction in mind; asked on 2026-12-11, the user had no view. Assumed during exploration, not confirmed: anyone who already belongs to the club can be chosen, whatever their role. A moderator taking over was the example discussed.
- What becomes of the previous owner after the transfer: an ordinary member, or no longer in the club? The user is not sure and left it open on 2026-12-11. Recommended during exploration, not decided: an ordinary member. Nothing lets a person leave a club today, so removing the person would introduce leaving as a side effect of a transfer, and losing the club by handing it over could come as a surprise. What former owners actually want is not known; support may have heard.
- Does the successor have to agree before becoming owner, and how does support establish today that the request comes from the owner and that the successor is willing?
- Are the members of the club told when its owner changes? The notification rule in `docs/business-rules.md` covers only changes of the lifecycle state.
- What does a transfer mean in a club with several owners: does only the owner who transfers stop being one, and can the successor be another owner? The business rules allow several owners. How many clubs have more than one is not known to the user; it would have to be counted in the data.
- Can an `Archived` club be handed over? Nothing brings an archived club back to `Active`, so its new owner would own a club that is deleted after 90 days.
- What is the workaround CH-212 used for in practice, and is it still needed once a transfer exists? As built, it only makes someone a member of an archived club that is deleted after 90 days. It suggests that successors sometimes come from outside the club, or that owners archive first and look for a successor afterwards. The user knows it only as a workaround agreed with support; support would know.
