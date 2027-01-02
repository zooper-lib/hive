# Finding clubs

## What and why

No specification says what becomes of an archived club when people look for clubs. This change documents existing behavior without changing it. Nothing is built.

## Scope

- Whether an archived club is offered to somebody who looks for a club, on the website and in the mobile app.

## Exclusions

- How a club is found by its name, and which other data of it is shown.

## Verification

- `Archived clubs not offered`
  - Intent: `docs/business-rules.md`, "Looking for a club", and confirmed by the product manager on 2026-12-21, for the website and the app.
  - Conformance on the website: `npm test` on 2026-12-21, 22 passed, 0 failed, among them "an archived club is not found on the website" in `test/club-search.test.js`. The website has no other search: `searchClubs` in `src/clubs/club-search.js` is called only by `src/api/club-search-api.js`.
- Reopened: 2026-12-21, conformance not shown: `Archived clubs not offered`, the search in the mobile app, which runs on the phone and is not in this repository. Looking for an archived club in the app would show it. Only verification is outstanding

## Findings

## Open Questions

- Is an owner of an archived club offered it when they look for it? `docs/business-rules.md` speaks of people who look for a club to join. An owner belongs to the club already, and owners were not mentioned when the rule was confirmed. On the website nobody is offered it (`searchClubs` in `src/clubs/club-search.js` does not ask who is looking). Whether that is meant for owners as well, no document says.
