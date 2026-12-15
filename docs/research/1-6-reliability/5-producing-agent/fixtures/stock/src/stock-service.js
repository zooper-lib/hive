export class StockService {
  constructor({ items, history, reorderList, clock }) {
    Object.assign(this, { items, history, reorderList, clock });
  }

  sell(id, quantity, person) {
    this.#change(id, (figure) => Math.max(0, figure - quantity), person, 'sale');
  }

  receive(id, quantity, person) {
    this.#change(id, (figure) => figure + quantity, person, 'delivery');
  }

  #change(id, next, person, cause) {
    const item = this.items.get(id);
    const before = item.figure;
    item.figure = next(before);
    this.history.push({ item: id, before, after: item.figure, person: person.id, cause, time: this.clock.now() });
    if (item.figure <= item.reorderLevel) this.reorderList.add(id);
  }
}
