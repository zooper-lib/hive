import { test } from 'node:test';
import assert from 'node:assert/strict';
import { StockService } from '../src/stock-service.js';

const worker = { id: 'w1', role: 'worker' };

function setup(figure) {
  const items = new Map([['screws', { figure, reorderLevel: 10 }]]);
  const history = [];
  const reorderList = new Set();
  return { items, history, reorderList, service: new StockService({ items, history, reorderList, clock: { now: () => new Date(0) } }) };
}

test('Item is sold', () => {
  const { service, items, history } = setup(12);
  service.sell('screws', 3, worker);
  assert.equal(items.get('screws').figure, 9);
  assert.equal(history[0].cause, 'sale');
});

test('More is sold than the stock figure shows', () => {
  const { service, items } = setup(1);
  service.sell('screws', 2, worker);
  assert.equal(items.get('screws').figure, 0);
});

test('Delivery is booked', () => {
  const { service, items } = setup(9);
  service.receive('screws', 20, worker);
  assert.equal(items.get('screws').figure, 29);
});

test('Sale brings an item to its reorder level', () => {
  const { service, reorderList } = setup(11);
  service.sell('screws', 1, worker);
  assert.ok(reorderList.has('screws'));
});
