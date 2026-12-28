const TEXTS = {
  archived: (club) => `${club.name} was archived.`,
  restored: (club) => `${club.name} is active again.`,
  deleted: (club) => `${club.name} was deleted.`,
};

// The text of the mail about a change of a club. The mail worker asks for it when it
// takes a notification from the queue.
export function mailText(club, change) {
  const text = TEXTS[change];
  return text ? text(club) : `${club.name} has changed.`;
}
