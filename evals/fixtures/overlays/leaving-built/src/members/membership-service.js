import { daysBetween } from '../clock.js';
import { DomainError } from '../errors.js';
import { ClubState } from '../clubs/club.js';
import { canModerate, isMember, isOwner } from '../clubs/permissions.js';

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
    if (!isMember(club, userId)) {
      throw new DomainError('forbidden', 'Only a member can leave this club');
    }
    const remainingOwners = club.ownerIds.filter((id) => id !== userId);
    if (isOwner(club, userId) && remainingOwners.length === 0) {
      throw new DomainError('sole_owner', "The club's only owner cannot leave");
    }

    club.ownerIds = remainingOwners;
    club.moderatorIds = club.moderatorIds.filter((id) => id !== userId);
    club.memberIds = club.memberIds.filter((id) => id !== userId);
    this.#clubs.save(club);
    this.#joinRequests.removeForMember(clubId, userId);
    if (club.state === ClubState.Archived) {
      this.#clubs.recordArchivedDeparture(clubId, userId);
    }

    for (const to of new Set(remainingOwners)) {
      this.#notifications.enqueue({ to, kind: 'member-left', clubId, userId });
    }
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
