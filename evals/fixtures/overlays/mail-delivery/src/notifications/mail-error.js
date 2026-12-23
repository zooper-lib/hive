// What the mail server answers when it does not take a mail: `unreachable`, or `unknown_address` when the address does
// not exist.
export class MailError extends Error {
  constructor(code, message) {
    super(message);
    this.name = 'MailError';
    this.code = code;
  }
}
