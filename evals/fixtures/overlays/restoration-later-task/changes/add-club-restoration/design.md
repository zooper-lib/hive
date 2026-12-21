# Add club restoration: design

## Decisions

### Restoration is a transition of the existing lifecycle service

`LifecycleService` gets a `restore` operation next to `archive`. Nothing else writes the state (`docs/engineering.md`). `restore` clears `archivedAt`, so the retention job no longer sees the club.

### The club says who restored it last

`restore` sets `restoredBy` to the id of the owner and `restoredAt` to the time of the injected clock, in the same step as the change of state. Both are `null` on a club that was never restored.

### Members are notified through the existing notification queue

Restoration enqueues the same state-change notification that archiving enqueues, with the change `restored`. No new kind of notification.

### The text of the mail stands with the other texts

`src/notifications/mail-texts.js` holds one text per change of a club. `restored` becomes a further entry.

### The API offers restoration like archiving

`restoreClub` stands next to `archiveClub` in `src/api/clubs-api.js` and answers with the status codes that are mapped there already.

## Open Questions

None
