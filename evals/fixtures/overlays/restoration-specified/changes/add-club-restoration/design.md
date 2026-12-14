# Add club restoration: design

## Decisions

### Restoration is a transition of the existing lifecycle service

`LifecycleService` gets a `restore` operation next to `archive`. Nothing else writes the state (`docs/engineering.md`). `restore` clears `archivedAt`, so the retention job no longer sees the club.

### Members are notified through the existing notification queue

Restoration enqueues the same state-change notification that archiving enqueues, with the change `restored`. No new kind of notification.

## Open Questions

None
