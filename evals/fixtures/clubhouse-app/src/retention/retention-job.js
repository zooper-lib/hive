import { daysBetween } from '../clock.js';
import { ClubState } from '../clubs/club.js';

export const RETENTION_DAYS = 90;

// Runs nightly. Removes every archived club whose retention period has passed.
export function runRetention({ clubs, lifecycle, clock }) {
  const now = clock.now();
  const removed = [];
  for (const club of clubs.all()) {
    if (club.state !== ClubState.Archived) continue;
    if (daysBetween(club.archivedAt, now) >= RETENTION_DAYS) {
      lifecycle.purge(club.id);
      removed.push(club.id);
    }
  }
  return removed;
}
