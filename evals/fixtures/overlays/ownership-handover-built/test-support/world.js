import { createClubsApi } from '../src/api/clubs-api.js';
import { fixedClock } from '../src/clock.js';
import { createClub } from '../src/clubs/club.js';
import { ClubRepository } from '../src/clubs/club-repository.js';
import { LifecycleService } from '../src/clubs/lifecycle-service.js';
import { OwnershipOfferRepository } from '../src/clubs/ownership-offer-repository.js';
import { OwnershipService } from '../src/clubs/ownership-service.js';
import { JoinRequestRepository } from '../src/members/join-request-repository.js';
import { MembershipService } from '../src/members/membership-service.js';
import { NotificationQueue } from '../src/notifications/notification-queue.js';

// A fresh system with one club: owner olga, moderator milan, members mia and max.
export function createWorld() {
  const clock = fixedClock('2026-06-01T09:00:00Z');
  const clubs = new ClubRepository();
  const joinRequests = new JoinRequestRepository();
  const ownershipOffers = new OwnershipOfferRepository();
  const notifications = new NotificationQueue();
  const deps = { clubs, joinRequests, ownershipOffers, notifications, clock };
  const lifecycle = new LifecycleService(deps);
  const membership = new MembershipService(deps);
  const ownership = new OwnershipService(deps);
  const api = createClubsApi({ lifecycle, membership, ownership });
  clubs.save(
    createClub({
      id: 'chess',
      name: 'Chess Club',
      ownerIds: ['olga'],
      moderatorIds: ['milan'],
      memberIds: ['mia', 'max'],
    }),
  );
  return { ...deps, lifecycle, membership, ownership, api };
}

export function recipients(notifications, kind) {
  return notifications
    .items()
    .filter((item) => item.kind === kind)
    .map((item) => item.to)
    .sort();
}
