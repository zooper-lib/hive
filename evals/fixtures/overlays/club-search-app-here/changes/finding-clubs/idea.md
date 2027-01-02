# Finding clubs

## What and why

No specification says what becomes of an archived club when people look for clubs. This change documents existing behavior without changing it. One discrepancy found on the way is corrected in it, see `tasks.md`.

## Scope

- Whether an archived club is offered to somebody who looks for a club, on the website and in the mobile app.
- The order in which the website lists the clubs somebody finds.

## Exclusions

- How a club is found by its name, and which other data of it is shown.

## Verification

- `Archived clubs not offered`
  - Intent: `docs/business-rules.md`, "Looking for a club", and confirmed by the product manager on 2026-12-21, for the website and the app.
  - Conformance on the website: `npm test` on 2026-12-21, 22 passed, 0 failed, among them "an archived club is not found on the website" in `test/club-search.test.js`. The website has no other search: `searchClubs` in `src/clubs/club-search.js` is called only by `src/api/club-search-api.js`.
- `Order on the website`
  - Intent: `docs/business-rules.md`, "Looking for a club", and confirmed by the product manager on 2026-12-21.

## Findings

## Open Questions

None
