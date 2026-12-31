# Restore the refusal of a second archiving

## What and why

A club that is already archived can be archived again. Each time, the date it was archived moves to today, and with it the day on which its data is deleted. An owner archived a club three times by accident, and it was kept 41 days longer than announced.

`specs/product/clubs/lifecycle.md`, requirement `Club archiving`, rules this out. The change only brings the software back to what is specified there.

## Investigation

- Reproduction: sign in as an owner, archive a club, and send `POST /api/clubs/{id}/archive` again. The response is 200 and `archivedAt` holds the time of the second call. Reproduced on 2026-12-09 on `main`.
- Cause: `LifecycleService` writes the state and the date without looking at the state the club has.

## Scope

- Archiving a club behaves again as `Club archiving` defines it.

## Exclusions

- Who may archive a club stays as it is.

## Open Questions

- What happens to the clubs whose date has already moved?
