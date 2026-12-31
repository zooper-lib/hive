# Emails that name the club

## What and why

People who belong to several clubs cannot tell from an email which of them it is about. And whoever asks to join a club never learns that nobody answered in time. Emails say which club they are about, and an expired join request no longer disappears without a word.

Agreed with the product manager on 2026-12-14.

## Scope

- Every email Clubhouse sends names the club it is about, by the club's name.
- When a join request expires, the person who made it is told by email. The owners and moderators of the club are told as well, so that they see whom they left without an answer.

## Exclusions

- When a join request expires: 14 days after it was made, as today.
- The wording and the layout of the emails. The mail service does that.

## Findings

- The mail service writes an email from its entry in `NotificationQueue` and from nothing else. It knows the ID of a club and not its name, so whatever an email has to say must be in its entry. Where an entry holds the club's name as `clubName`, the email shows it. The email about an expired join request is ready there too, for entries of the kind `join-request-expired`. The mail team confirmed all of this on 2026-12-14.

## Open Questions

None
