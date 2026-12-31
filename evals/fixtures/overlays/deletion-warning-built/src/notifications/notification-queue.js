import { everyoneIn } from '../clubs/club.js';

export class NotificationQueue {
  #items = [];

  enqueue(notification) {
    this.#items.push(notification);
  }

  // One mail to everyone in the club about a change of its lifecycle state.
  enqueueStateChange(club, change) {
    for (const to of everyoneIn(club)) {
      this.enqueue({ to, kind: 'club-state-changed', clubId: club.id, clubName: club.name, change });
    }
  }

  // One mail to each owner, seven days before an archived club is deleted.
  enqueueDeletionWarning(club) {
    for (const to of club.ownerIds) {
      this.enqueue({ to, kind: 'club-deletion-warning', clubId: club.id, clubName: club.name });
    }
  }

  items() {
    return [...this.#items];
  }
}
