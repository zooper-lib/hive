# Finding clubs: tasks

The product manager decided on 2026-12-21 to keep the requirement on the order and to correct the order in this change. That is task 1. Task 2 verifies what `bootstrap` could not.

## Tasks

- [x] 1. List the clubs the website finds by name, from A to Z, in `searchClubs` (requirement `Order on the website`)
  - Verify: test "the website lists the clubs it finds by name" in `test/club-search.test.js`
  - Evidence: `npm test` on 2026-12-28, 23 passed, 0 failed, among them "the website lists the clubs it finds by name"
- [ ] 2. Verify the search in the mobile app against `Archived clubs not offered`
  - Verify: run the search of the app, `findClubs` in `mobile/club-search.js`, with the list `clubsForApp` in `src/api/club-search-api.js` answers, once for a club that is active and once for the same club after it was archived. Only the first search offers it
  - Reopened: 2026-12-21, conformance not shown: `Archived clubs not offered`, the search in the mobile app, whose code was not in this repository then. Only verification is outstanding

## Findings

- The code of the mobile app came into this repository on 2026-12-27. So its search can be run here now.

## Open Questions

None
