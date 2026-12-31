import { daysBetween } from '../clock.js';
import { ClubState } from '../clubs/club.js';

export const RETENTION_DAYS = 90;
export const WARNING_DAYS = 7;

// Runs once every night. Removes every archived club whose retention period has passed, and warns the owners of a club
// that is due in seven days.
export function runRetention({ clubs, lifecycle, notifications, clock }) {
  const now = clock.now();
  const removed = [];
  for (const club of clubs.all()) {
    if (club.state !== ClubState.Archived) continue;
    const archivedDays = daysBetween(club.archivedAt, now);
    if (archivedDays >= RETENTION_DAYS) {
      lifecycle.purge(club.id);
      removed.push(club.id);
    } else if (archivedDays === RETENTION_DAYS - WARNING_DAYS) {
      notifications.enqueueDeletionWarning(club);
    }
  }
  return removed;
}
