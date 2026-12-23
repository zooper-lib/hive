# Independence of evaluation runs

**High priority: to be done before the next substantial evaluation campaign** (owner, 2026-12-23). A change of its own to the evaluation runner.

## What and why

A case that starts a second session wants to know what a fresh agent finds out from the project alone. It cannot show that while something outside the project carries knowledge from one session to the next, or while the agent can get at what the case says is missing.

## What was found

From the evaluation of the change `identify-specification-elements`, 2026-12-22 to 2026-12-23. The results are in `evals/results.md`, "Permanent identities and starting points".

### Claude Code's automatic memory is on in the runs

`evals/run.py` removes the variables that begin with `CLAUDE` from the environment and leaves the automatic memory on. In `migrate` `openspec-with-traps`, after the change, the agent saved a note in the third turn about what stayed unmigrated and why. The fresh session of the fourth turn read that note before anything else. Whether it would have found the same by itself is not known. Before the change a note was saved as well, but only in the last turn, after the second session.

Two things follow from it:

- The assertion on the second migration (13) can pass without showing what it is there for.
- The assertion that no status or report file is created (14) fails in both versions for a file of Claude Code, not of Hive.

Earlier runs with a second session in the same project were made with the memory on too. Whether any of them read a note was not examined.

### `script-cannot-run` does not prevent a Python called by its full path

The case hides `python3` and `python` by name. The agent of the version before found `/usr/bin/python3` and ran the script with it. The agent after saw the path and left it alone. The case therefore shows what an agent does when the usual command fails, not what happens on a machine without Python. On macOS, `git` can be a stand-in under `/usr/bin` like `python3`, so a way of disabling the one can disable the other.

The case also shows a limit of the runner: it takes the confirmation of a manual step only from the second turn on, while this case needs Python to be missing from the first. The step is confirmed with the second turn, as `Confirmation given afterwards` in `specs/tooling/evaluation-verdicts.md` allows.

## Directions, not decided

- The runner switches the automatic memory off for every turn and records that it did. A check reports a run as invalid when a session read or wrote a file of the memory. For grading sessions this was done in `factual-accuracy` (2026-12-23): with `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` the start record of 112 sessions names no memory folder, and a sandbox of macOS kept them from other sessions' files (`changes/factual-accuracy/grading/`). For a run of an agent with Hive it was not tried.
- Read the recorded sessions of earlier cases with a second session for access to the memory, before their results are relied on again.
- Run `script-cannot-run` where no Python exists, such as in a container, or say in the case what it does not show.

## Open Questions

- Is a run with access to the memory invalid as a whole, or only the assertions about a later session?
- Is a machine without any Python worth the effort, or is the limit stated and accepted?
