# A proportional look at the other pending changes

## What and why

An activity that alters something outside a pending change, or that closes a change, is responsible for finding the pending changes it may affect, also those that concern another capability. `artifacts.md` says that this look is proportional and follows "a recognizable relation", but gives no way of finding that relation. An agent either reads every pending change in full or looks only at the changes with a delta for the same capability, and nothing shows which of the two happened.

The look gets a method, and the part of it that is a search is done by the tooling: a `related` command that lists the places in the other pending changes that name what was altered.

## Scope

- A `related` command in `plugin/scripts/hive.py`: for a change, and for further words given to it, it lists the other pending changes that depend on it, have a delta for the same capability, or name what it alters, each with the place.
- The method in `plugin/docs/artifacts.md`: say what was altered in the project's words, find where the pending changes name it, read those places, decide for each change, and tell the user which changes were looked at.
- `close` and `fix` use the method for what they alter. `specify` uses the search to find the pending changes that concern the behavior it is about to define.

## Exclusions

- The command judges no effect. What a match means is decided by the activity, by the existing rules: only what is demonstrably affected is reopened.
- No search of the code, the living specifications or the project's documents. This is about pending changes.
- No record of relations between changes beyond `Depends on`.

## Findings

- Names alone do not find changes for another capability. On the fixture project, with `restrict-club-deletion` (only an archived club can be deleted) and `purge-inactive-clubs` (an `Active` club is deleted after a warning; another capability), the search for the names of the altered requirement and scenarios finds nothing in the purge. The word stem `delet` finds its idea and its delta. The two changes contradict each other. The method therefore asks for the words of the behavior, not only for what the delta names.

## Open Questions

None
