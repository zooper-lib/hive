/** Messages waiting to be sent. Delivery is done by the mail provider's worker. */
export class Outbox {
  #messages = [];

  email(to, subject, body) {
    this.#messages.push({ channel: 'email', to, subject, body });
  }

  get messages() {
    return [...this.#messages];
  }
}
