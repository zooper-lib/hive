# Mail to all members

## What and why

Owners ask for a way to tell everybody in their club something, such as a cancelled evening. Today they collect the addresses by hand.

## Scope

- An owner writes one text, and everyone in the club gets it by email: owners, the one who writes included, moderators and members. Whoever is in the club when the owner sends it counts.
- Everyone gets it within 24 hours.
- The mail provider never refuses one of these mails because we sent too many. What the contract allows is in `docs/operations.md`.
- When so many mails are waiting that one more could not reach everyone within 24 hours, that one is refused. The owner is told and can try again later.
- An empty text is refused. There is no limit to its length.
- An owner can write to the members of an archived club too.
- When a club is removed, by its owner or after the 90 days, what has not been sent yet is no longer sent.
- Kept as it is: another service takes each entry from the notification queue at once and hands it to the provider. It knows no limit, and it takes care of what the provider does not accept for another reason.

## Exclusions

- No answers, no attachments, no mail to a part of the members.
- Moderators cannot do it.

## Open Questions

None
