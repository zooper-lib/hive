# Distribution test: files Git does not know

## What and why

`tests/distribution` checks what users install, and reads only the files under `plugin/` that Git tracks. A new file that was not added to Git yet is left out without a word, and the suite reports success.

**To be resolved before the next release** (owner, 2026-12-15). It does not hold up the presentation work.

## What was found

- **It happened.** While the presentation module was built, the suite reported 21 passed tests without having read most of the module's new files. Once Git knew them, it failed on a key in `band.tsx`. That fault is corrected, the gap is not.
- **The restriction has a reason.** `plugin_files()` in `tests/distribution/test_distribution.py` asks `git ls-files`, so that files that never reach users, such as the bytecode cache CI leaves in `plugin/scripts/`, do not fail the checks (commit c572c2c).
- **Where it misleads.** In daily work, before a commit. In CI and in a release every file that ships is tracked: `/release` stops when the working tree is not clean.

## A possible direction

Not decided: let the suite also read new files that `.gitignore` does not exclude (`git ls-files --cached --others --exclude-standard`), or fail and name them.

## Open Questions

- Should new files be checked like tracked ones, or should the suite stop and ask for them to be added?
