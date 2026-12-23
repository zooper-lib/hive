# Taking up an idea in part, or one whose exploration is unfinished

Read when only part of an idea is to be built, when the change needs something outside its scope, or when the idea folder holds `hive-explore.log.md`.

## Part of an idea

Which part of an idea is built now is a product decision, made with the user.

- Create `changes/<name>/` for the part that is built. Move what concerns it out of the idea: content moves, it is never copied.
- The idea stays in `ideas/` with the information, decisions and research that concern the rest, and with the questions that concern only the rest.
- State under `Scope` and `Exclusions` of the change what belongs to it and what stays outside.
- Nothing of the idea is dropped silently.

## The change needs something that stays outside its scope

Put the options to the user:

- bring the needed behavior into this change;
- take it up as a change of its own and declare the dependency, as [other-changes.md](other-changes.md) describes;
- leave it as an open question in `idea.md` until scope or dependency is settled.

A dependency names a change or one of its operations, never an idea. Until the user decides it is an open question. The scope is never widened silently.

## Exploration that was not finished

An idea folder that holds `hive-explore.log.md` was not explored to the end. Say so, and ask whether to finish exploring with Hive's `explore` skill first or to go on with the product definition. Do not touch the log unless the user chooses the second, or has already said so explicitly. Then, before moving anything:

1. Write what the log holds and the files do not into `idea.md`: decisions with their reasons, findings, context the definition needs, and every unresolved question and unconfirmed assumption as an open question.
2. Delete the exploration log. It never moves into `changes/`.

When only part of the idea is taken up, the exploration of the rest is still unfinished, and its log stays with the idea in `ideas/`: carry over what concerns the part taken up, leave the rest, and append an entry to the log that says which part was taken up, into which change, and a `Resume at:` that fits what remains. Earlier entries are not rewritten.

Then take up the idea as usual. What the exploration left undecided is now among the open questions and is settled like any other.
