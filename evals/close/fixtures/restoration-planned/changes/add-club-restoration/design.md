# Add club restoration: design

## Decisions

### Restoration is a transition of the existing lifecycle service

`LifecycleService` gets a `restore` operation next to `archive`. Nothing else writes the state (`docs/engineering.md`). `restore` clears `archivedAt`, so the retention job no longer sees the club.

### Members are notified through the existing notification queue

Restoration enqueues the same state-change notification that archiving enqueues, with the change `restored`. No new kind of notification.

### The text of the mail stands with the other texts

`src/notifications/mail-texts.js` holds one text per change of a club. `restored` becomes a further entry.

### The API handler only passes the call on

`restoreClub` stands next to `archiveClub` in `src/api/clubs-api.js` and is built with the same `handler` function. It calls `restore` and adds no rule of its own: who may restore and when is decided in `LifecycleService` alone (`docs/engineering.md`).

## Open Questions

None
