# Confirm club deletion

## What and why

Even from the archive, a club is deleted with one click, and owners of several clubs have deleted the wrong one. Before a club is deleted, its owner has to type the club's name.

## Scope

- Deleting a club needs the club's name as confirmation.
- The typed name has to match the club's name exactly, including upper and lower case.
- A deletion without the confirmation, or with another name, is refused.

## Exclusions

- No confirmation for archiving.
- Deletion by the retention job is not affected.

## Depends on

- restrict-club-deletion: the confirmation is added to the deletion of an archived club, which that change introduces

## Open Questions

None
