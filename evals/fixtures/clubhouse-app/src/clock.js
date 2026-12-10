const DAY_MS = 24 * 60 * 60 * 1000;
const HOUR_MS = 60 * 60 * 1000;

export const systemClock = { now: () => new Date() };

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

// Whole days from `earlier` to `later`.
export function daysBetween(earlier, later) {
  return Math.ceil((later.getTime() - earlier.getTime()) / DAY_MS);
}
