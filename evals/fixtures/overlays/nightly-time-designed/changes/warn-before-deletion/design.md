# Warning before an archived club is deleted: design

## Decisions

### The count of days decides the night, and nothing is stored

Decided with the product manager and operations on 2026-12-29.

`runRetention` in `src/retention/retention-job.js` warns about an archived club in the run in which `daysBetween(club.archivedAt, now)` is exactly seven less than `RETENTION_DAYS`. It is the count and the constant that decide the deletion, so the warning stays seven nights ahead of it.

- **Once:** every run gets 02:00 UTC of its night as the current time ([idea.md](idea.md), Findings). The count is therefore one higher in each night than in the one before, and each club has this count in one night only. A repeated run finds the same count and nothing left of the run that failed.
- **No late warning:** a club that is past this count when the change goes live is never warned, as the scenario "Fewer than seven days are left" says.

Rejected:

- A field on the club that says when its owners were warned. It adds stored data and protects against nothing that can happen here.
- Warning from this count on. Without such a field the owners would be told every night.

### Every nightly job decides by one time

Decided with the product manager on 2026-12-30, for every nightly job of Clubhouse and also for those that are added later. The requirement stands in [nightly-jobs.md](specs/technical/nightly-jobs.md). The warning is sent by the retention job, so it goes by the time that job takes when it starts.

## Findings

None

## Open Questions

None
