# Add club restoration: design

## Decisions

### Restoration is a transition of the existing lifecycle service

`LifecycleService` gets a `restore` operation next to `archive`. Nothing else writes the state column (`docs/engineering.md`). The service already records `archivedAt` for the retention job.

### Members are notified through the existing notification queue

Restoration enqueues the same kind of state-change notification that archiving enqueues. No new mail template infrastructure.

## Open Questions

None
