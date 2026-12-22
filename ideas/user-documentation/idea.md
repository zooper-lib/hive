# Documentation for users

## What and why

Hive explains itself to users in the README, the installation document and the changelog. What a skill offers, how it is used, which choices a user has and what they lead to is written only in the skills, which are instructions for agents, and in the specifications, which state behavior and are not written to be learned from. The owner decided on 2026-12-22 that Hive gets dedicated documentation for users, as Markdown files in the repository, kept apart from the plugin's instructions, the specifications and the design records. The living specifications stay authoritative.

The first part is built with the change `identify-specification-elements`: a guide to migration, provisionally `docs/user-guide/skills/migrate.md`. This idea holds the rest.

## What is decided

- Markdown files in the repository, written for users.
- The specifications are authoritative; the documentation explains and does not define.
- No generated documentation and no documentation skill.

## To work out when taken up

- **Structure:** which directories and files, and whether `docs/user-guide/skills/` holds one file per skill.
- **Coverage:** the other skills, and the concepts that run through them, such as specifications, changes, deltas, IDs and the personas.
- **Navigation:** how the README leads to it, and what the README and `docs/installation.md` keep.
- **Maintenance:** what `AGENTS.md` says about keeping it in step with a change, in "What to update along with a change".
- **Releases:** how `/release` notices that the documentation for users changed, or that a change to behavior left it untouched.

## Open Questions

- Which structure and which order of coverage should the documentation for users have?
