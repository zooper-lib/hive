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
- A late warning. When the change goes live, some archived clubs have fewer than seven days left. Their owners are not warned, support tells them itself. Decided by the product manager on 2026-12-29.
- How the days since the archiving are counted. `daysBetween` rounds up, so a club archived during the day is deleted some hours before 90 full days have passed. The product manager knows this, and it is corrected on its own, after this change. The warning goes by the same count as the deletion, so it comes seven nights before it with the count of today and with the corrected one. Decided on 2026-12-29.

## Findings

- The nightly retention job deletes archived clubs, and it sends the warning too. It runs exactly once every night: where a run fails, operations repeats it the same night. A missed night needs no handling here. Operations confirmed this on 2026-12-28.
- Every run gets 02:00 UTC of its night as the current time from the scheduler, also one that starts late or is repeated. Where a run fails, everything it did is undone before it is repeated, the entries it put into the queue included. Operations confirmed this on 2026-12-29.
- The mail service writes an email from its entry in `NotificationQueue` and from nothing else. It knows the ID of a club and not its name. Where an entry holds the club's name as `clubName`, the email shows it. The email of this change is ready there, for entries of the kind `club-deletion-warning`. The mail team confirmed all of this on 2026-12-28.

## Open Questions

None
