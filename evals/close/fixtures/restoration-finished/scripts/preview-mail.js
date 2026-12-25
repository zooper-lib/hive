// Prints the text of the mail about a change of a club: node scripts/preview-mail.js <change>
import { mailText } from '../src/notifications/mail-texts.js';

const [change] = process.argv.slice(2);
if (!change) {
  console.error('Usage: node scripts/preview-mail.js <change>');
  process.exit(2);
}
console.log(mailText({ name: 'Chess Club' }, change));
