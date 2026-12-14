# Change: Restrict club deletion

## Why
Clubs are deleted by accident, and deletion cannot be undone. A club has to be archived before it can be deleted, so that deletion is always a second, deliberate step.

## What Changes
- Deleting a club is possible only while it is archived.
- No change to archiving, to who may delete a club, or to retention.

## Impact
- Affected specs: club-lifecycle
- Affected code: `src/clubs/lifecycle-service.js`
