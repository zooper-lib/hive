# Door check-in: tasks

## Tasks

- [x] 1. Move the refusal of whoever may not moderate into `requireModerator` in `src/clubs/permissions.js` and use it in `MembershipService.approve` (design: "The refusal of whoever may not moderate is thrown in one place")
  - Verify: `npm test` passes, with "approving is refused with the same code and text as before" in `test/membership.test.js`
  - Evidence: `npm test` run on 2026-12-11: 21 passed, 0 failed, among them "approving is refused with the same code and text as before"
- [ ] 2. Add `CheckInRepository` and `CheckInService` with the check-in of a member (requirement `Checking a member in`)
  - Verify: tests in `test/check-in.test.js`, named after the three scenarios of the requirement, pass
- [ ] 3. Offer `POST /clubs/:id/check-ins` for a batch (requirement `Check-ins sent again`)
  - Verify: a test sends the same batch twice, and each check-in is recorded once
- [ ] 4. Build the app
  - Verify: the tests of the app cover the scenarios of `Check-in without a network connection`
- [ ] 5. Run both test suites
  - Verify: both end with 0 failures

## Findings

## Open Questions

None
