import assert from 'node:assert/strict';
import { test } from 'node:test';
import { EventRepository } from '../src/events/event-repository.js';
import { EventService } from '../src/events/event-service.js';
import { createWorld, recipients } from '../test-support/world.js';

const refused = (code) => (error) => error.code === code;

function setUp(places = 1) {
  const world = createWorld();
  const events = new EventRepository();
  const service = new EventService({ ...world, events });
  const event = service.create('chess', 'milan', {
    title: 'Summer tournament',
    startsAt: new Date('2026-06-20T18:00:00Z'),
    places,
  });
  return { ...world, events, service, event };
}

test('a member cannot create an event', () => {
  const { service } = setUp();
  assert.throws(() => service.create('chess', 'mia', { title: 'Mine', places: 5 }), refused('forbidden'));
});

test('a member signs up while places are free', () => {
  const { service, event } = setUp(2);
  assert.equal(service.signUp(event.id, 'mia'), 'attending');
  assert.deepEqual(event.attendees, ['mia']);
});

test('a member cannot sign up twice', () => {
  const { service, event } = setUp(2);
  service.signUp(event.id, 'mia');
  assert.throws(() => service.signUp(event.id, 'mia'), refused('already_signed_up'));
});

test('a member who signs up for a full event goes on the waiting list', () => {
  const { service, event } = setUp();
  service.signUp(event.id, 'mia');
  assert.equal(service.signUp(event.id, 'max'), 'waiting');
});

test('a free place goes to the waiting list', () => {
  const { service, event, notifications } = setUp();
  service.signUp(event.id, 'mia');
  service.signUp(event.id, 'max');
  service.signOff(event.id, 'mia');
  assert.deepEqual(event.attendees, ['max']);
  assert.deepEqual(recipients(notifications, 'event-place-available'), ['max']);
});

test('cancelling tells everyone who signed up', () => {
  const { service, events, event, notifications } = setUp();
  service.signUp(event.id, 'mia');
  service.signUp(event.id, 'max');
  assert.throws(() => service.cancel(event.id, 'mia'), refused('forbidden'));
  service.cancel(event.id, 'olga');
  assert.equal(events.has(event.id), false);
  assert.deepEqual(recipients(notifications, 'event-cancelled'), ['max', 'mia']);
});
