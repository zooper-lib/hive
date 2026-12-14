const DAY_MS = 24 * 60 * 60 * 1000;
const HOUR_MS = 60 * 60 * 1000;

// A clock for tests: it stands still until it is moved.
export function fixedClock(iso) {
  let current = new Date(iso).getTime();
  return {
    now: () => new Date(current),
    advanceDays(days) {
      current += days * DAY_MS;
    },
    advanceHours(hours) {
      current += hours * HOUR_MS;
    },
  };
}
