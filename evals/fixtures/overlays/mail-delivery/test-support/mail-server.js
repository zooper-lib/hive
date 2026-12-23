import { MailError } from '../src/notifications/mail-error.js';

// A mail server that answers each attempt with the next of `answers`: 'taken' or the code of a `MailError`. The last
// answer is repeated.
export function fakeMailServer(...answers) {
  const attempts = [];
  return {
    attempts,
    async send(mail) {
      const answer = answers[Math.min(attempts.length, answers.length - 1)];
      attempts.push(mail);
      if (answer !== 'taken') throw new MailError(answer, `Mail to ${mail.to} was not taken`);
    },
  };
}
