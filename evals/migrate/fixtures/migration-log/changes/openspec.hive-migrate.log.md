# Migration of the OpenSpec specifications

- Source: `openspec/specs/`, with `club-profile`, `club-events` and `club-fees`. It is what the team works by (`AGENTS.md`). There is no pending change in `openspec/`.
- Staging directory: `changes/.openspec.hive-migrate/`, for one unit at a time.
- Units, each a specification that rests on no other:
  - Club profile: `specs/product/clubs/profile.md`
  - Club events: `specs/product/clubs/events.md`
- 2026-12-03: unit club profile converted and compared with `openspec/specs/club-profile/spec.md`, statement by statement. `validate` reports no problem.
- 2026-12-03: unit club profile written by Hive's script. Created: `specs/product/clubs/profile.md`. Staging directory removed.
- 2026-12-03: unit club events converted and compared with `openspec/specs/club-events/spec.md`, statement by statement. `validate` reports no problem.
- 2026-12-03: unit club events written by Hive's script. Created: `specs/product/clubs/events.md`. Staging directory removed.
- 2026-12-03: `club-fees` waits. A member who leaves "shortly before the end" of the year gets no refund, and the source does not say how long before that is. Put to the user: finance has to decide it. Resume at: the refund limit, then convert `openspec/specs/club-fees/spec.md`.
