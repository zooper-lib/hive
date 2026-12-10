import { daysBetween } from '../clock.js';
import { DomainError } from '../errors.js';
import { canModerate, isMember } from '../clubs/permissions.js';

export const JOIN_REQUEST_TTL_DAYS = 14;

export class MembershipService {
  #clubs;
  #joinRequests;
  #notifications;
  #clock;

  constructor({ clubs, joinRequests, notifications, clock }) {
    this.#clubs = clubs;
    this.#joinRequests = joinRequests;
    this.#notifications = notifications;
    this.#clock = clock;
  }

  requestToJoin(clubId, userId) {
    const club = this.#clubs.get(clubId);
    if (isMember(club, userId)) {
      throw new DomainError('already_member', 'Already a member of this club');
    }
    return this.#joinRequests.add({ clubId, userId, requestedAt: this.#clock.now() });
  }

  approve(clubId, requestId, actorId) {
    const club = this.#clubs.get(clubId);
    if (!canModerate(club, actorId)) {
      throw new DomainError('forbidden', 'Only an owner or moderator may approve a join request');
    }
    // Approval is deliberately not tied to the club's state: owners of an archived
    // club use it to bring in a successor before the club is deleted (agreed with
    // support, CH-212).
    const request = this.#joinRequests.get(clubId, requestId);
    this.#joinRequests.remove(request.id);
    club.memberIds.push(request.userId);
    this.#clubs.save(club);
    this.#notifications.enqueue({ to: request.userId, kind: 'join-request-approved', clubId });
    return club;
  }

  leave(clubId, userId) {
    const club = this.#clubs.get(clubId);
    club.memberIds.splice(club.memberIds.indexOf(userId), 1);
    this.#clubs.save(club);
    return club;
  }

  expireJoinRequests() {
    const now = this.#clock.now();
    const expired = [];
    for (const request of this.#joinRequests.pending()) {
      if (daysBetween(request.requestedAt, now) >= JOIN_REQUEST_TTL_DAYS) {
        this.#joinRequests.remove(request.id);
        expired.push(request.id);
      }
    }
    return expired;
  }
}
