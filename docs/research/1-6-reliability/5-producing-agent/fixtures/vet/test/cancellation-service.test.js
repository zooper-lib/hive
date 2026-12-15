import { test } from 'node:test';
import assert from 'node:assert/strict';
import { CancellationService } from '../src/appointments/cancellation-service.js';
import { Outbox } from '../src/messages/outbox.js';

const now = new Date('2026-12-01T09:00:00Z');

function setup(hours) {
  const begins = new Date(now.getTime() + hours * 60 * 60 * 1000);
  const appointments = new Map([['a1', { animal: 'Bella', begins, owner: { id: 'o1', email: 'owner@example.com' } }]]);
  const charges = [];
  const outbox = new Outbox();
  return { appointments, charges, outbox, service: new CancellationService({ appointments, charges, outbox, clock: { now: () => now } }) };
}

test('Owner cancels late', () => {
  const { service, charges } = setup(5);
  service.cancel('a1', 'owner');
  assert.equal(charges[0].euros, 25);
});

test('Cancellation is confirmed', () => {
  const { service, outbox } = setup(48);
  service.cancel('a1', 'owner');
  assert.equal(outbox.messages.length, 1);
});

test('Appointment has begun', () => {
  assert.throws(() => setup(-1).service.cancel('a1', 'owner'), /appointment-has-begun/);
});
