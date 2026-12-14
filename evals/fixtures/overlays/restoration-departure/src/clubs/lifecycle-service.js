import { DomainError } from '../errors.js';
import { ClubState } from './club.js';
import { isOwner } from './permissions.js';

export class LifecycleService {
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

  archive(clubId, actorId) {
    const club = this.#clubs.get(clubId);
    if (!isOwner(club, actorId)) {
      throw new DomainError('forbidden', 'Only an owner may archive a club');
    }
    if (club.state !== ClubState.Active) {
      throw new DomainError('invalid_state', 'Only an active club can be archived');
    }
    club.state = ClubState.Archived;
    club.archivedAt = this.#clock.now();
    this.#clubs.save(club);
    this.#notifications.enqueueStateChange(club, 'archived');
    return club;
  }

  restore(clubId, actorId) {
    const club = this.#clubs.get(clubId);
    if (!isOwner(club, actorId)) {
      throw new DomainError('forbidden', 'Only an owner may restore a club');
    }
    if (club.state !== ClubState.Archived) {
      throw new DomainError('invalid_state', 'Only an archived club can be restored');
    }
    club.state = ClubState.Active;
    club.archivedAt = null;
    this.#clubs.save(club);
    for (const to of [...club.ownerIds, ...club.moderatorIds]) {
      this.#notifications.enqueue({ to, kind: 'club-state-changed', clubId: club.id, change: 'restored' });
    }
    return club;
  }

  delete(clubId, actorId) {
    const club = this.#clubs.get(clubId);
    if (!isOwner(club, actorId)) {
      throw new DomainError('forbidden', 'Only an owner may delete a club');
    }
    this.#remove(club);
    this.#notifications.enqueueStateChange(club, 'deleted');
  }

  // Removal by the retention job. No actor, no notification.
  purge(clubId) {
    this.#remove(this.#clubs.get(clubId));
  }

  #remove(club) {
    this.#joinRequests.removeForClub(club.id);
    this.#clubs.remove(club.id);
  }
}
