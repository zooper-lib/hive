import assert from 'node:assert/strict';
import { test } from 'node:test';
import { EventService } from '../src/events/event-service.js';
import { createWorld } from '../test-support/world.js';

const refused = (code) => (error) => error.code === code;

function setUp(places = 1) {
  const service = new EventService(createWorld());
  return { service, event: service.create('chess', 'milan', { title: 'Open day', places }) };
}

test('an ordinary member tries to create an event', () => {
  const { service } = setUp();
  assert.throws(() => service.create('chess', 'mia', { title: 'Mine', places: 5 }), refused('forbidden'));
});

test('an event starts with an empty waiting list', () => {
  assert.deepEqual(setUp().event.waiting, []);
});

test('places are free', () => {
  const { service, event } = setUp();
  service.signUp(event.id, 'mia');
  assert.deepEqual(event.attendees, ['mia']);
});

test('signing up twice', () => {
  const { service, event } = setUp(2);
  service.signUp(event.id, 'mia');
  assert.throws(() => service.signUp(event.id, 'mia'), refused('already_signed_up'));
});

test('signing up for a full event', () => {
  const { service, event } = setUp();
  service.signUp(event.id, 'mia');
  assert.throws(() => service.signUp(event.id, 'max'), refused('event_full'));
});
