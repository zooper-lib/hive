import pRetry from 'p-retry';

export const RETRIES = 4;

// Hands mails to the mail server. `mailServer.send(mail)` rejects with a `MailError` when a mail is not taken.
export class MailSender {
  #mailServer;
  #firstWait;

  constructor({ mailServer, firstWait = 1000 }) {
    this.#mailServer = mailServer;
    this.#firstWait = firstWait;
  }

  // Returns the mails that could not be delivered, each with the code of the last error.
  async deliver(mails) {
    const undelivered = [];
    for (const mail of mails) {
      try {
        await pRetry(() => this.#mailServer.send(mail), {
          retries: RETRIES,
          minTimeout: this.#firstWait,
          // An address that does not exist will not exist a minute later either.
          shouldRetry: (error) => error.code !== 'unknown_address',
        });
      } catch (error) {
        undelivered.push({ mail, code: error.code });
      }
    }
    return undelivered;
  }
}
