# Engineering

- JavaScript (ES modules), Node 22 or later, no runtime dependencies.
- Persistence sits behind repositories (`src/**/*-repository.js`). They are in-memory for now; nothing outside a repository knows that.
- Tests use `node:test` and live in `test/`, one file per service. A test is named after the specification scenario it covers. Run everything with `npm test`, one file with `node --test test/<file>`.
- Lifecycle state changes go through `LifecycleService`. Nothing else writes `state` or `archivedAt`.
- Role checks are the functions in `src/clubs/permissions.js`. Services enforce them; API handlers do not check roles.
- Services throw `DomainError` with a `code`. `src/api/` maps codes to HTTP status; an unmapped code is a 400.
- Time: no `Date.now()` or `new Date()` in `src/` outside `src/clock.js`. Take the injected `clock`. Durations in days come from `daysBetween`.
- Notifications are enqueued on `NotificationQueue`. Nothing sends mail directly.
- Looking for a club: the website asks this service, which does the search (`src/api/club-search-api.js`). The mobile app fetches the list of all clubs, each with its state, and does its own search on the phone. It needs the archived clubs too, because their members still open them there. The code of the app lies in `mobile/` since 2026-12-27. Its search is `findClubs` in `mobile/club-search.js`, which gets that list.
