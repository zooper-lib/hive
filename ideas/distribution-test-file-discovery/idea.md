# Distribution test: files Git does not know

## What and why

`tests/distribution` checks what users install, and reads only the files under `plugin/` that Git tracks. A new file that was not added to Git yet is left out without a word, and the suite reports success.

**To be resolved before the next release** (owner, 2026-12-15). It does not hold up the presentation work.

## What was found

- **It happened.** While the presentation module was built, the suite reported 21 passed tests without having read most of the module's new files. Once Git knew them, it failed on a key in `band.tsx`. That fault is corrected, the gap is not.
- **The restriction has a reason.** `plugin_files()` in `tests/distribution/test_distribution.py` asks `git ls-files`, so that files that never reach users, such as the bytecode cache CI leaves in `plugin/scripts/`, do not fail the checks (commit c572c2c).
- **A removed file breaks it as well** (2026-12-29). A file of `plugin/` that is deleted and whose removal is not staged still stands in Git's list, and the suite fails on it.
- **Where it misleads.** In daily work, before a commit. In CI and in a release every file that ships is tracked: `/release` stops when the working tree is not clean.

## A possible direction

Not decided: let the suite also read new files that `.gitignore` does not exclude (`git ls-files --cached --others --exclude-standard`), or fail and name them.

A session of the trials of `skill-authoring` worked the first way out on 2026-12-29, as a proposal nobody has decided on: the code, a test that new files are listed and ignored or deleted ones are not, the same gap in the check of links to headings in `tests/instructions/test_plugin.py`, and the documents to adapt. It reported that both suites caught the faults it had planted in new files. What it costs: an unfinished new file of another session in the same tree can fail the run. The text is in `runs/E1/out1.jsonl` of `hive-skill-authoring-trials-2026-12-29`, beside the repository; its request was scripted and is no report of a real failure.

## Open Questions

- Should new files be checked like tracked ones, or should the suite stop and ask for them to be added?
