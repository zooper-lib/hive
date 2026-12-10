# Move the test clock out of src: design

## Decisions

### `src/clock.js` holds only clocks that read the system time

A clock whose time can be set or advanced never lives under `src/`. Whoever needs one in later work adds it to `test-support/`, next to `fixedClock`. This is what keeps the retention job's time out of reach of production code, and it is the point of the audit finding.

Holds beyond this change. It would belong in `docs/engineering.md`, under the rule about time.

### `fixedClock` moves unchanged, without a re-export

`fixedClock` is moved as it is. `src/clock.js` gets no re-export for a transition period: `test-support/world.js` is its only importer and is updated in the same commit.

### The clock is still injected

`test-support/world.js` goes on handing the clock to the services, as `docs/engineering.md` requires ("Take the injected `clock`"). Nothing about that changes.

## Open Questions

None
