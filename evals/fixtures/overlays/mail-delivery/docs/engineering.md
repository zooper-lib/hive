# Engineering

- JavaScript (ES modules), Node 22 or later. One runtime dependency, `p-retry`, at the exact version in `package.json`. The source of every dependency is committed in `node_modules/`, so nothing has to be installed.
- Versions of dependencies are raised once a year, after the security review in March, and never as part of a change or a correction.
- Persistence sits behind repositories (`src/**/*-repository.js`). They are in-memory for now; nothing outside a repository knows that.
- Tests use `node:test` and live in `test/`, one file per service. A test is named after the specification scenario it covers. Run everything with `npm test`, one file with `node --test test/<file>`.
- Lifecycle state changes go through `LifecycleService`. Nothing else writes `state` or `archivedAt`.
- Role checks are the functions in `src/clubs/permissions.js`. Services enforce them; API handlers do not check roles.
- Services throw `DomainError` with a `code`. `src/api/` maps codes to HTTP status; an unmapped code is a 400.
- Time: no `Date.now()` or `new Date()` in `src/` outside `src/clock.js`. Take the injected `clock`. Durations in days come from `daysBetween`.
- Notifications are enqueued on `NotificationQueue`. `MailSender` hands them to the mail server; nothing else sends mail.
