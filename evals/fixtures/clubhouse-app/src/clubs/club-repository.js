import { DomainError } from '../errors.js';

export class ClubRepository {
  #clubs = new Map();

  save(club) {
    this.#clubs.set(club.id, club);
    return club;
  }

  get(id) {
    const club = this.#clubs.get(id);
    if (!club) throw new DomainError('club_not_found', `No club ${id}`);
    return club;
  }

  has(id) {
    return this.#clubs.has(id);
  }

  remove(id) {
    this.#clubs.delete(id);
  }

  all() {
    return [...this.#clubs.values()];
  }
}
