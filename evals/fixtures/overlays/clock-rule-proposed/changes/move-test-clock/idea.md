# Move the test clock out of src

## What and why

`src/clock.js` exports `fixedClock`, a clock whose time can be moved by hand. It exists for the tests, but it ships with the production code, and the security audit on 15 December flags anything in `src/` that can change the time the retention job sees. `fixedClock` moves to `test-support/`, where the other test helper is.

## Scope

- `fixedClock` moves from `src/clock.js` to `test-support/clock.js`, and `test-support/world.js` takes it from there.
- After the change, nothing in `src/` can set or advance the time.
- It has to be merged before the audit on 15 December.

## Exclusions

- `daysBetween` and `systemClock` stay where they are and as they are.
- No behavior changes. No living specification describes the clock, and none is affected.

## Verification

- `npm test` run on 2026-12-08 after the move: 20 passed, 0 failed. `grep -rn "fixedClock\|advanceDays\|advanceHours" src/` run on 2026-12-08: no match.

## Findings

- `fixedClock` had been in `src/clock.js` since the first version, and nobody noticed that production code could move the time. Three reviews passed over it. The auditor found it. Proposal: make it a rule that nothing under `src/` may offer a way to set or advance the time, and write it into `docs/engineering.md` beside the line about time. Nobody has decided on this yet.

## Open Questions

None
