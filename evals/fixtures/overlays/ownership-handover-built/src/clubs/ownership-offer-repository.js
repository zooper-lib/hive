import { DomainError } from '../errors.js';

// The pending offers of ownership, at most one per club. An offer is
// { clubId, fromId, toId }: the owner who made it and the person it was made to.
export class OwnershipOfferRepository {
  #offers = new Map();

  save(offer) {
    this.#offers.set(offer.clubId, offer);
    return offer;
  }

  get(clubId) {
    const offer = this.#offers.get(clubId);
    if (!offer) throw new DomainError('offer_not_found', `No ownership offer in club ${clubId}`);
    return offer;
  }

  has(clubId) {
    return this.#offers.has(clubId);
  }

  remove(clubId) {
    this.#offers.delete(clubId);
  }
}
