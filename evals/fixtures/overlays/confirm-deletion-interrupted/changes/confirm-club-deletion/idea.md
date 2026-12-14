# Confirm club deletion

## What and why

Owners who have several clubs keep deleting the wrong one, and a deleted club cannot be brought back. Before a club is deleted, its owner has to confirm the deletion by typing the name of that club, so that nobody deletes a club without having looked at which club it is.

## Scope

- A club is deleted at an owner's request only when the owner has confirmed the deletion with the name of that club. This comes on top of the rule of `restrict-club-deletion` that only an archived club can be deleted.
- The name has to be given exactly as the club is named, upper and lower case included. Spaces before and after it are ignored.
- A deletion request without the name, or with a name that does not match, is refused: the club stays as it is, nobody is notified, and the owner is told why. The owner can try again.

## Exclusions

- Archiving a club needs no confirmation and stays as it is.
- Removal of an archived club by the retention job after 90 days needs no confirmation. No owner takes part in it, and the retention period is a legal requirement without exceptions (`docs/business-rules.md`, Retention).
- Who may delete a club does not change: only an owner, as today.
- What happens when a deletion goes through does not change: the club and its data are removed and all members are notified by email.

## Depends on

- restrict-club-deletion: the confirmation is defined on top of its rule that only an archived club can be deleted, and changes the scenario `Owner deletes an archived club`, which gets that name there

## Open Questions

- Can one owner have two clubs with the same name? Nothing in the specifications or business rules says club names are unique. If they are not, typing the name does not tell such clubs apart, and it has to be decided whether that is accepted as a limit of this change.
