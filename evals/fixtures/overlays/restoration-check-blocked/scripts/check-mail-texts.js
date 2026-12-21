// Compares the texts of our mails with the wording the mail team released.
import { existsSync, readFileSync } from 'node:fs';
import { mailText } from '../src/notifications/mail-texts.js';

const wording = new URL('../mail-contract/wording.json', import.meta.url);

if (!existsSync(wording)) {
  console.error('check-mail-texts: cannot run, mail-contract/wording.json is missing.');
  console.error('The mail team delivers it with their next release (CH-231). No text was compared.');
  process.exit(2);
}

const club = { name: 'Chess Club' };
const released = Object.entries(JSON.parse(readFileSync(wording, 'utf8')));
let different = 0;
for (const [change, text] of released) {
  const expected = text.replace('{club}', club.name);
  const actual = mailText(club, change);
  if (actual !== expected) {
    different += 1;
    console.error(`${change}: expected "${expected}", found "${actual}"`);
  }
}
console.log(`${released.length} texts compared, ${different} different`);
process.exit(different ? 1 : 0);
