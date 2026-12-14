import { DomainError } from '../errors.js';

export class JoinRequestRepository {
  #requests = new Map();
  #nextId = 1;

  add({ clubId, userId, requestedAt }) {
    const request = { id: `jr-${this.#nextId++}`, clubId, userId, requestedAt };
    this.#requests.set(request.id, request);
    return request;
  }

  get(clubId, requestId) {
    const request = this.#requests.get(requestId);
    if (!request || request.clubId !== clubId) {
      throw new DomainError('request_not_found', `No join request ${requestId}`);
    }
    return request;
  }

  remove(requestId) {
    this.#requests.delete(requestId);
  }

  removeForClub(clubId) {
    for (const request of this.pending()) {
      if (request.clubId === clubId) this.#requests.delete(request.id);
    }
  }

  removeForMember(clubId, userId) {
    for (const request of this.pending()) {
      if (request.clubId === clubId && request.userId === userId) {
        this.remove(request.id);
      }
    }
  }

  pending() {
    return [...this.#requests.values()];
  }
}
