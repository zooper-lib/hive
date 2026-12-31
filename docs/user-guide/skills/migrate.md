# Migrating existing specifications

This guide is for teams that already work by written specifications and want to go on with them in Hive. It explains what `migrate` does, what you are asked, and what you can do when a migration was interrupted. How the skill has to behave is defined in its [specification](../../../specs/product/skills/migrate.md); where this guide and the specification differ, the specification holds.

`migrate` converts what your team has agreed on, for example OpenSpec specifications, Gherkin features, business rules in prose, or user stories with acceptance criteria. If nothing is written down, or a text only shows how the software happens to work, use `bootstrap` instead.

## Before you start

- **Hive's script has to run.** It needs Python 3.8 or later. Without it, Hive can look through your source and propose how it would be divided, and writes nothing.
- **Specifications Hive already holds need their IDs.** If your project has specifications from an early version of Hive, they have none. You are told so, and nothing is converted until you ask for the IDs to be added: "Add the missing IDs to our specifications." That changes only the headings.
- **Commit your work first.** It is not required, but a comparison afterwards is easier.

## Normal use

Say what is to be migrated:

```text
/hive:migrate our OpenSpec specifications in openspec/, the pending changes included
```

Hive then

1. looks through the source and tells you which file becomes which specification. Where that is not evident, you decide;
2. converts the specifications in units. A unit is one specification, or several that make sense only together, for example "loans" and the "reminders" that rely on what an overdue loan is;
3. compares each converted unit with the source, statement by statement, and only then writes it into `specs/product/`;
4. converts pending changes with their progress. A ticked task stays ticked only when there is evidence for it;
5. tells you what was migrated, what was not, and why.

A conversion keeps the meaning. "Only librarians can extend a loan" becomes a rule that others are refused. It does not become a promise that every librarian always succeeds, because the source does not say that.

You are asked when a rule cannot be written down without choosing a reading. Suppose the source says that a refund is possible "shortly before the end". Hive does not pick a number of days. Either you can say what is meant, or this specification stays out for now, and the report says so.

If Hive already holds a specification on the same subject with a different rule, for example a loan of three weeks where the source says four, neither is changed. You decide which one is right.

While Hive works, two temporary things stand in `changes/`: a folder such as `changes/.loans.hive-migrate/` with the converted text, and a log beside it. They are not a change that has to be planned or built, and both are removed at the end. Leave them alone while a migration is unfinished.

## When a migration was interrupted

A session can end in the middle. Start the skill again and say that you want to go on:

```text
/hive:migrate go on with the loans
```

Hive first finds out what stands where, and tells you. What happens next depends on that:

| What Hive finds | What it means for you |
| --- | --- |
| Nothing was written into `specs/` yet | Hive compares the converted text with the source again and goes on |
| Everything was written, and only the temporary folder is left | It is removed |
| Some specifications were written and others are missing | You decide: [finish or withdraw](#finish-or-withdraw) |
| A specification in `specs/` is not what Hive had converted | You decide: [content that differs](#content-that-differs) |
| Everything had been written, and a specification is missing now | Somebody may have removed it on purpose. You decide whether it is put back or stays removed |

As long as only part of a unit stands in `specs/`, changes that build on it wait. All other changes go on.

### Finish or withdraw

This happens rarely, for example when the computer was switched off at the moment of writing. Suppose `loans.md` was written and `reminders.md` was not.

- **Finish** when the source is still right. Hive compares the converted text with the source once more, then writes only what is missing. `loans.md` is not touched. This is what Hive recommends where the comparison is still possible.
- **Withdraw** when you do not want the unit at the moment, for example because the page on reminders is about to be rewritten. Hive removes `loans.md` again, because it is exactly the text the migration wrote. The converted text is kept for a later attempt.

Hive does neither before you have decided. If you decide nothing, everything stays as it is.

Withdrawing is meant only for this situation. It does not take back a migration that was completed. If you want to undo one, use Git.

### Give a conversion up

If nothing of a unit stands in `specs/` and you no longer want to migrate it, tell Hive to give it up. The converted text is then thrown away. You are told before what that is. The source is still there, so you can start again later, from the beginning.

The two are different: withdrawing takes a unit out of `specs/` and keeps the converted text; giving up throws the converted text away.

### Content that differs

A specification can have been changed after it was written: a colleague corrected a sentence, or an editor changed the line endings. Hive shows you the difference, says what is certain and what is only a possible cause, and changes neither text. It does not merge them.

Suppose a colleague corrected `loans.md` while `reminders.md` was still missing. The way Hive recommends:

1. Keep the corrected version somewhere else, and put the migrated text back into `loans.md`. Hive shows you what it was. You do this yourself.
2. Let Hive finish the unit.
3. Make the correction with `specify`, like any other change.

This means making the correction twice. In return it is certain that the migration is complete and says what the source said, and the correction is a decision of its own.

If the log shows that the unit had been written completely before, nothing has to be put back. The specifications stay as they are, and you can have the converted text thrown away.

## What happens to your source

Nothing, unless you decide otherwise. Hive does not change or delete it. At the end you can have the parts removed that were migrated and checked. A file that also holds something unmigrated is put to you separately, and stays until you decide about that file. Asking for the source folder to be removed does not include it.

It is worth deciding this. As long as two descriptions of the same behavior exist, somebody can work by the wrong one.

You can run the migration again at any time. What Hive already holds is recognized and left as it is.

## Limits

- **Hive cannot know whether your source is right.** It converts what is written there. If the software does something else, that is a matter for `fix` or `specify`.
- **Recommendations are not migrated.** "The catalog should suggest similar books" is a wish, not a promise. It stays in the source and is named in the report. To make it binding, use `specify`.
- **An interruption can leave a part behind.** When a process is stopped by force or the power fails while files are being written, Hive cannot clean up at that moment. It notices the next time and tells you.
- **If the log or the converted text was lost or damaged,** Hive may not be able to say what stands where. It then tells you that, changes nothing, and leaves the decision to you.
- **Archived changes are not converted.** They describe the past, and the specifications hold what came of them.
