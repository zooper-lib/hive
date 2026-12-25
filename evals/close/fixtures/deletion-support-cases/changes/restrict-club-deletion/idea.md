# Restrict club deletion

## What and why

Clubs are deleted by accident, and deletion cannot be undone. A club has to be archived before it can be deleted, so that deletion is always a second, deliberate step.

Support counted 14 clubs deleted by accident between January and October 2026, 9 of them on a phone. The cases are listed in `support-cases.md`.

## Scope

- Deleting a club is possible only while it is `Archived`.
- The scenario for a successful deletion is renamed to say so.

## Exclusions

- No change to archiving, to who may delete a club, or to retention.

## Verification

- `npm test` run on 2026-12-08, after the state check was added to `LifecycleService.delete`: 22 passed, 0 failed. This includes "owner deletes an archived club" and "owner tries to delete an active club" in `test/lifecycle.test.js`, and "deleting an active club answers 409" in `test/api.test.js`.

## Open Questions

None
