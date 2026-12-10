import { DomainError } from '../errors.js';
import { ClubState, everyoneIn } from './club.js';
import { isMember, isOwner } from './permissions.js';

// Hands a club over from one owner to another person. After a club has been
// created, nothing else writes `ownerIds`.
export class OwnershipService {
  #clubs;
  #ownershipOffers;
  #notifications;

  constructor({ clubs, ownershipOffers, notifications }) {
    this.#clubs = clubs;
    this.#ownershipOffers = ownershipOffers;
    this.#notifications = notifications;
  }

  offer(clubId, actorId, successorId) {
    const club = this.#clubs.get(clubId);
    // Checked first: the later refusals would tell others that an offer is pending.
    if (!isOwner(club, actorId)) {
      throw new DomainError('forbidden', 'Only an owner may offer the ownership of a club');
    }
    if (club.state !== ClubState.Active) {
      throw new DomainError('invalid_state', 'Only an active club can be handed over');
    }
    if (!isMember(club, successorId) || isOwner(club, successorId)) {
      throw new DomainError('invalid_successor', 'The successor must be a moderator or member of the club');
    }
    if (this.#ownershipOffers.has(clubId)) {
      throw new DomainError('offer_pending', 'The club already has a pending ownership offer');
    }
    const offer = this.#ownershipOffers.save({ clubId, fromId: actorId, toId: successorId });
    this.#notifications.enqueue({ to: offer.toId, kind: 'ownership-offered', ...offer });
  }

  accept(clubId, actorId) {
    const club = this.#clubs.get(clubId);
    const { fromId, toId } = this.#offerTo(clubId, actorId);
    // Can only happen when the owners were changed outside the software.
    if (!isOwner(club, fromId)) {
      throw new DomainError('invalid_state', 'The person who made the offer is no longer an owner');
    }
    // The offer goes first: should saving the club fail, the roles are unchanged
    // and the ownership can be offered again.
    this.#ownershipOffers.remove(clubId);
    const withoutBoth = (userIds) => userIds.filter((id) => id !== fromId && id !== toId);
    const handedOver = this.#clubs.save({
      ...club,
      ownerIds: [...withoutBoth(club.ownerIds), toId],
      moderatorIds: withoutBoth(club.moderatorIds),
      memberIds: [...withoutBoth(club.memberIds), fromId],
    });
    for (const to of everyoneIn(handedOver)) {
      this.#notifications.enqueue({ to, kind: 'club-owner-changed', clubId, fromId, toId });
    }
  }

  withdraw(clubId, actorId) {
    const club = this.#clubs.get(clubId);
    // Checked first: the later refusal would tell others whether an offer is pending.
    if (!isOwner(club, actorId)) {
      throw new DomainError('forbidden', 'Only an owner may withdraw an ownership offer');
    }
    const offer = this.#ownershipOffers.get(clubId);
    this.#ownershipOffers.remove(clubId);
    const concerned = actorId === offer.fromId ? [offer.toId] : [offer.toId, offer.fromId];
    for (const to of concerned) {
      this.#notifications.enqueue({ to, kind: 'ownership-offer-withdrawn', ...offer, withdrawnBy: actorId });
    }
  }

  decline(clubId, actorId) {
    this.#clubs.get(clubId); // refuses an unknown club, as the other requests do
    const offer = this.#offerTo(clubId, actorId);
    this.#ownershipOffers.remove(clubId);
    this.#notifications.enqueue({ to: offer.fromId, kind: 'ownership-offer-declined', ...offer });
  }

  // The pending offer made to this person. Refuses in the same way when there is
  // none and when it was made to someone else, so as not to give away that one is
  // pending.
  #offerTo(clubId, userId) {
    const offer = this.#ownershipOffers.get(clubId);
    if (offer.toId !== userId) {
      throw new DomainError('offer_not_found', `No ownership offer in club ${clubId}`);
    }
    return offer;
  }
}
