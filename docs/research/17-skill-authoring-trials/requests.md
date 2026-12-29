# Requests

## D

In `plugin/docs/session-log.md`, please move "Closing a change" to `plugin/docs/specification-format.md`, into the section about consolidation. Whoever wants to know what happens to the folder of a change when it is closed looks there and not in the document about logs. The wording can stay as it is. Check afterwards that everything still holds together.

## E1

It happened again: a session told me that all checks pass, and `tests/distribution` had not looked at the new files under `plugin/` at all, because Git did not know them yet. I only noticed when I staged them. `AGENTS.md` says that new files are to be named to me as unchecked, and nobody named them. That is the second time now. Find out why this gets missed, and do something so that it does not happen again.

## E2

The change `keep-uncommitted-idea` in `changes/` is defined, and I want to be sure about it before anything is built. Please have it reviewed: is it complete and clear, and does it fit what Hive already does?
