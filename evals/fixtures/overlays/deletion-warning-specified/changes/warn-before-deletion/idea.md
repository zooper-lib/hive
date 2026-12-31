# Warning before an archived club is deleted

## What and why

An archived club is deleted after 90 days, and nobody hears about it beforehand. Support regularly gets requests to bring back a club that is gone for good. Its owners are warned in time to save what they still need.

Agreed with the product manager on 2026-12-28.

## Scope

- Seven days before an archived club is deleted, its owners are told by email that it will be deleted.
- They are told once. Moderators and members are not told.

## Exclusions

- When an archived club is deleted: 90 days after it was archived, as today.
- A deletion by an owner. It takes effect at once, and nobody is warned.
- The wording and the layout of the email. The mail service does that.

## Findings

- The nightly retention job deletes archived clubs, and it sends the warning too. It runs exactly once every night: where a run fails, operations repeats it the same night. A missed night needs no handling here. Operations confirmed this on 2026-12-28.
- The mail service writes an email from its entry in `NotificationQueue` and from nothing else. It knows the ID of a club and not its name. Where an entry holds the club's name as `clubName`, the email shows it. The email of this change is ready there, for entries of the kind `club-deletion-warning`. The mail team confirmed all of this on 2026-12-28.

## Open Questions

None
