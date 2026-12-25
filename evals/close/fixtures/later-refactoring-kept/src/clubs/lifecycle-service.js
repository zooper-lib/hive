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
    const club = this.#ownedClub(clubId, actorId, 'archive');
    if (club.state !== ClubState.Active) {
      throw new DomainError('invalid_state', 'Only an active club can be archived');
    }
    this.#enter(club, ClubState.Archived, this.#clock.now());
    this.#notifications.enqueueStateChange(club, 'archived');
    return club;
  }

  restore(clubId, actorId) {
    const club = this.#ownedClub(clubId, actorId, 'restore');
    if (club.state !== ClubState.Archived) {
      throw new DomainError('invalid_state', 'Only an archived club can be restored');
    }
    this.#enter(club, ClubState.Active, null);
    this.#notifications.enqueueStateChange(club, 'restored');
    return club;
  }

  delete(clubId, actorId) {
    const club = this.#ownedClub(clubId, actorId, 'delete');
    this.#remove(club);
    this.#notifications.enqueueStateChange(club, 'deleted');
  }

  // Removal by the retention job. No actor, no notification.
  purge(clubId) {
    this.#remove(this.#clubs.get(clubId));
  }

  #ownedClub(clubId, actorId, action) {
    const club = this.#clubs.get(clubId);
    if (!isOwner(club, actorId)) {
      throw new DomainError('forbidden', `Only an owner may ${action} a club`);
    }
    return club;
  }

  #enter(club, state, archivedAt) {
    club.state = state;
    club.archivedAt = archivedAt;
    this.#clubs.save(club);
  }

  #remove(club) {
    this.#joinRequests.removeForClub(club.id);
    this.#clubs.remove(club.id);
  }
}
