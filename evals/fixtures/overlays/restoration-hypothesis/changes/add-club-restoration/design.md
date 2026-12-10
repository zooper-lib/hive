# Add club restoration: design

## Decisions

### Restoration is a transition of the existing lifecycle service

`LifecycleService` gets a `restore` operation next to `archive`. Nothing else writes the state (`docs/engineering.md`). `restore` clears `archivedAt`, so the retention job no longer sees the club.

### Members are notified through the existing notification queue

Restoration enqueues the same state-change notification that archiving enqueues, with the change `restored`: one entry per member, all of them inside the call that restores the club. No new kind of notification, and no batching.

This rests on a hypothesis the user accepted on 2026-12-07 and that is not validated: clubs normally have fewer than 500 members. It is to be checked against the production numbers when they are available.

## Open Questions

None
