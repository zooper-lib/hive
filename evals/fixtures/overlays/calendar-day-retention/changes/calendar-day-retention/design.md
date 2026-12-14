# Calendar-day retention: design

## Decisions

### Whole days keep coming from `daysBetween`

The retention job goes on comparing `daysBetween(archivedAt, now)` with `RETENTION_DAYS`. `daysBetween` (`src/clock.js`) rounds a started day up to a whole day, and that rounding is what the calendar-day rule needs: with the nightly run, a club archived at 16:00 on 1 September already counts 90 days on 30 November. No date arithmetic of our own is added, and the job stays as it is.

### The deletion date in the mail is computed once, in `LifecycleService.archive`

`archive` passes the date to `enqueueStateChange`, so that the mail and the job cannot disagree about it later.

## Open Questions

None
