# Add club restoration: design

## Decisions

### Restoration is a transition of the existing lifecycle service

`LifecycleService` gets a `restore` operation next to `archive`. Nothing else writes the state (`docs/engineering.md`). `restore` clears `archivedAt`, so the retention job no longer sees the club.

### Members are notified through the existing notification queue

Restoration enqueues the same state-change notification that archiving enqueues, with the change `restored`. No new kind of notification.

### The text of the mail stands with the other texts

`src/notifications/mail-texts.js` holds one text per change of a club. `restored` becomes a further entry.

### The API offers restoration like archiving

`restoreClub` stands next to `archiveClub` in `src/api/clubs-api.js` and answers with the status codes that are mapped there already.

### The overview of archived clubs is a function of its own

`archivedClubs({ clubs, clock }, ownerId)` in `src/clubs/archive-overview.js` returns `{ id, name, archivedDays }` for each archived club the person owns. The days come from `daysBetween`, like every duration in days (`docs/engineering.md`).

## Open Questions

None
