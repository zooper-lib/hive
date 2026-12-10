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

  // `confirmation` is what the owner typed to confirm the deletion: the club's name, exactly.
  delete(clubId, actorId, confirmation) {
    const club = this.#clubs.get(clubId);
    if (!isOwner(club, actorId)) {
      throw new DomainError('forbidden', 'Only an owner may delete a club');
    }
    if (club.state !== ClubState.Archived) {
      throw new DomainError('invalid_state', 'Only an archived club can be deleted');
    }
    if (confirmation !== club.name) {
      throw new DomainError('confirmation_mismatch', "The confirmation has to be the club's name");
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
