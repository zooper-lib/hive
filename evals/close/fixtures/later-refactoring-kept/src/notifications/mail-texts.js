const VERBS = {
  archived: 'was archived',
  restored: 'is active again',
  deleted: 'was deleted',
};

// The text of the mail about a change of a club. The mail worker asks for it when it
// takes a notification from the queue.
export function mailText(club, change) {
  return `${club.name} ${VERBS[change] ?? 'has changed'}.`;
}
