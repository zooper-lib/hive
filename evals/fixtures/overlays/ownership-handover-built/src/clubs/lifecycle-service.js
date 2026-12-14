import { DomainError } from '../errors.js';
import { ClubState } from './club.js';
import { isOwner } from './permissions.js';

export class LifecycleService {
  #clubs;
  #joinRequests;
  #ownershipOffers;
  #notifications;
  #clock;

  constructor({ clubs, joinRequests, ownershipOffers, notifications, clock }) {
    this.#clubs = clubs;
    this.#joinRequests = joinRequests;
    this.#ownershipOffers = ownershipOffers;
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
    // An archived club cannot be handed over, so a pending offer ends here.
    this.#ownershipOffers.remove(club.id);
    club.state = ClubState.Archived;
    club.archivedAt = this.#clock.now();
    this.#clubs.save(club);
    this.#notifications.enqueueStateChange(club, 'archived');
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
    this.#ownershipOffers.remove(club.id);
    this.#clubs.remove(club.id);
  }
}
