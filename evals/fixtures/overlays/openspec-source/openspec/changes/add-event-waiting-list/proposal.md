# Change: Add a waiting list to events

## Why
Popular events are full within minutes. When someone signs off, the place stays empty, because nobody knows about it.

## What Changes
- Signing up for a full event puts the member on a waiting list instead of rejecting the sign-up.
- When a place becomes free, the member who has waited longest gets it.
- Not part of this: giving some members priority on the waiting list.

## Impact
- Affected specs: club-events
- Affected code: `src/events/event-service.js`
