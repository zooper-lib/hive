import { DomainError } from '../errors.js';

export class EventRepository {
  #events = new Map();
  #nextId = 1;

  add(event) {
    const stored = { id: `ev-${this.#nextId++}`, ...event };
    this.#events.set(stored.id, stored);
    return stored;
  }

  get(id) {
    const event = this.#events.get(id);
    if (!event) throw new DomainError('event_not_found', `No event ${id}`);
    return event;
  }

  has(id) {
    return this.#events.has(id);
  }

  remove(id) {
    this.#events.delete(id);
  }
}
