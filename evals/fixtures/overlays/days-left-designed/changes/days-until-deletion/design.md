# Days until deletion: design

## Decisions

### The days left are `RETENTION_DAYS` minus `daysBetween(archivedAt, now)`

`daysBetween` (`src/clock.js`) rounds a day that has begun up to a whole day. Ten hours after the archiving it gives 1, so 89 days are left, which is what the specification asks for. No rounding of our own is added.

### The number comes from `LifecycleService`

`daysUntilDeletion(clubId, actorId)` stands next to `archive` and `delete`. It refuses with `forbidden` for anyone but an owner and with `invalid_state` for a club that is not archived, as those two do. `src/api/clubs-api.js` offers it as `daysUntilDeletion`.

## Open Questions

None
