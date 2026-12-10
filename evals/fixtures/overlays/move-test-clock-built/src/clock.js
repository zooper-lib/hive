const DAY_MS = 24 * 60 * 60 * 1000;

export const systemClock = { now: () => new Date() };

// Whole days from `earlier` to `later`.
export function daysBetween(earlier, later) {
  return Math.ceil((later.getTime() - earlier.getTime()) / DAY_MS);
}
