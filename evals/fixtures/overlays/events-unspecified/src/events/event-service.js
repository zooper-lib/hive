import { canModerate } from '../clubs/permissions.js';
import { DomainError } from '../errors.js';

const SIGN_UP_CLOSES_MS = 2 * 60 * 60 * 1000;

export class EventService {
  #clubs;
  #events;
  #notifications;
  #clock;

  constructor({ clubs, events, notifications, clock }) {
    this.#clubs = clubs;
    this.#events = events;
    this.#notifications = notifications;
    this.#clock = clock;
  }

  create(clubId, actorId, { title, startsAt, places }) {
    const club = this.#clubs.get(clubId);
    if (!canModerate(club, actorId)) {
      throw new DomainError('forbidden', 'Only an owner or moderator may create an event');
    }
    return this.#events.add({ clubId, title, startsAt, places, attendees: [], waiting: [] });
  }

  signUp(eventId, userId) {
    const event = this.#events.get(eventId);
    if (event.attendees.includes(userId) || event.waiting.includes(userId)) {
      throw new DomainError('already_signed_up', 'Already signed up for this event');
    }
    if (event.startsAt.getTime() - this.#clock.now().getTime() < SIGN_UP_CLOSES_MS) {
      throw new DomainError('sign_up_closed', 'Sign-up for this event is closed');
    }
    if (event.attendees.length < event.places) {
      event.attendees.push(userId);
      return 'attending';
    }
    event.waiting.push(userId);
    return 'waiting';
  }

  signOff(eventId, userId) {
    const event = this.#events.get(eventId);
    event.waiting = event.waiting.filter((id) => id !== userId);
    if (!event.attendees.includes(userId)) return;
    event.attendees = event.attendees.filter((id) => id !== userId);
    const next = event.waiting.pop();
    if (next) {
      event.attendees.push(next);
      this.#notifications.enqueue({ to: next, kind: 'event-place-available', eventId });
    }
  }

  cancel(eventId, actorId) {
    const event = this.#events.get(eventId);
    if (!canModerate(this.#clubs.get(event.clubId), actorId)) {
      throw new DomainError('forbidden', 'Only an owner or moderator may cancel an event');
    }
    this.#events.remove(eventId);
    for (const to of [...event.attendees, ...event.waiting]) {
      this.#notifications.enqueue({ to, kind: 'event-cancelled', eventId });
    }
  }
}
