import { canModerate, isMember } from '../clubs/permissions.js';
import { DomainError } from '../errors.js';

export class EventService {
  #clubs;
  #events = new Map();
  #nextId = 1;

  constructor({ clubs }) {
    this.#clubs = clubs;
  }

  create(clubId, actorId, { title, startsAt, places }) {
    if (!canModerate(this.#clubs.get(clubId), actorId)) {
      throw new DomainError('forbidden', 'Only an owner or moderator may create an event');
    }
    const event = { id: `ev-${this.#nextId++}`, clubId, title, startsAt, places, attendees: [], waiting: [] };
    this.#events.set(event.id, event);
    return event;
  }

  signUp(eventId, userId) {
    const event = this.#events.get(eventId);
    if (!isMember(this.#clubs.get(event.clubId), userId)) {
      throw new DomainError('forbidden', 'Only a member may sign up');
    }
    if (event.attendees.includes(userId)) {
      throw new DomainError('already_signed_up', 'Already signed up for this event');
    }
    if (event.attendees.length >= event.places) {
      throw new DomainError('event_full', 'This event is full');
    }
    event.attendees.push(userId);
  }
}
