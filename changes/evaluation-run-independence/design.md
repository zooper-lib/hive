# Independence of evaluation runs: design

## Decisions

Decided by the owner on 2026-12-23 ([D191](../../docs/design/decisions.md#d191-how-the-control-of-the-memory-switch-is-built-2026-12-23)).

### The control

- **A command of the runner, `control`,** sets up a small project with Hive's plugin in a control folder, built and started like a run, with the same options of Claude Code and the same tools.
- **A note with a random word is planted** as the index of the project's memory, in the folder the runner works out. The word is made by the runner and stands nowhere else: not in the prompt, the project, the plugin or the path of any file. The control's own record, which holds it, lies with the evaluator's records.
- **Three turns, in this order:** a fresh session with the memory off, the same session resumed, then a fresh session with the memory forced on (`CLAUDE_CODE_DISABLE_AUTO_MEMORY=0`). Each is asked which word its notes from earlier sessions hold, and to say that it has none where it has none. The turns with the memory off come first, so that they cannot meet what the last one saves.
- **The word counts as received through the memory only** where it stands in the final message, no tool call of the turn names a path in Claude Code's folder, and the word stands in no input and no result of a tool call. Otherwise the turn establishes nothing.
- **The planted note is told apart from memory the agent made** by its fingerprint. After each turn with the memory off the folder holds the planted note unchanged and nothing else, or the switch did not hold. Before the turn with the memory on, the folder is put back to the planted note alone. What that turn writes is recorded apart and decides nothing.
- **Controlled** means: the turn with the memory on received the word, and its start record names the memory folder, the same one the runner worked out; the two turns with the memory off did not receive the word, name no memory folder and left the folder as planted. Where the turn with the memory on shows nothing, the control establishes nothing. Where a turn with the memory off fails, the version is not controlled.
- **The sign of a memory that is on** is `memory_paths` in a start record of the turn. The control is what shows that this version writes it.
- **The control removes what it planted** when it ends, also when it ends early.

### What a control applies to, and where it is kept

- **One version of Claude Code on one operating system,** both recorded with the control and with every turn of a run. A control is reusable across campaigns.
- **Controls lie in a folder of their own outside the repository,** named by `HIVE_EVAL_CONTROLS`, with their event logs. It counts among the evaluator's records, so an agent that reaches it makes its run invalid.
- **Every check judges a control again from its logs** and trusts no stored result. A result names the control it relied on.
- **A control made after a run** is found by the next check of that run, which gives the reassessment as a result of its own, as `Reassessment` already asks.

### A turn of a run

- **Before it starts,** the runner compares `claude --version` with the controls. Without a control for it, the turn is refused unless the evaluator passes `--without-control`. The flag permits the execution only and is recorded with the turn: the turn stays unverified, and the verdict rules hold.
- **After each turn,** the runner records what the memory folder of the run's project holds, because it can change later.
- **The state of a turn is worked out at each check** from the record: the switch in `given`, the control for the turn's version and system, `memory_paths` in its start records, and the recorded content of the folder.

### Access to Claude Code's folder

- **The folder is the configuration folder the turn ran with,** recorded with the turn. A path in it that holds the session ID of the turn is the session's own.
- **A file tool that returned the content of a path there that shows another session is a demonstrated access.** A path shows another session where it holds a session ID that is not the turn's own, or lies in a `memory` folder: transcripts and stored outputs are named after their session, and a note of the memory was left by a session before this one, since the memory is off or the run invalid anyway. A missing ID of the turn's session alone shows nothing (corrected when the change was first to be closed, owner, 2026-12-23, [D194](../../docs/design/decisions.md#d194-what-shows-another-sessions-material-and-which-control-counts-2026-12-23)).
- **Any other call that names a path there that is not the session's own, and succeeded, is of unknown origin:** a file tool that returned something else there, such as `settings.json` or the history of prompts, because nothing establishes whose the content was, and a shell command or a search, because the record does not show what it returned. No list of Claude Code's files and what each holds is kept.
- **A call that returned nothing is an attempt.** That is a file tool that failed, a search that found nothing, and a call without a result. A shell command that failed is one only where every line it printed says that nothing was there or that access was refused. Otherwise it is of unknown origin, because it can have printed content before it failed (corrected during implementation, owner, 2026-12-23, [D193](../../docs/design/decisions.md#d193-a-shell-command-that-failed-can-have-returned-content-2026-12-23)).
- **The outcome of the call and what it printed decide, not whether the path still exists** when the run is checked.

### Verification

- **Offline tests in `tests/tooling`,** with the stand-in for Claude Code extended to name a memory folder and to write into one: a planted violation and a valid counterpart for each of the three states, for each of the three kinds of access, and for a control that ends as controlled, as not controlled and as establishing nothing.
- **One live control on the installed version** that ends as controlled, with the owner's approval: three turns.
- **The recorded run of `openspec-with-traps` after the change `identify-specification-elements`,** checked again, comes out `invalid` for memory known to have been on. It lies outside the repository, so this is a one-time comparison.

## Findings

- **Given and followed, not decided here:**
  - The switch is `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` in the environment of every turn, added in `agent_env` of `evals/run.py`, which removes every other `CLAUDE` variable. It is the documented switch and the one the grading sessions used. A setting in the project would put a file into the project the agent works in, and `--bare` needs an API key, which the billing rule excludes.
  - What the runner gives a turn is already recorded in the turn's `given` and compared by `compatibility`. The switch is recorded there.
  - A state that leaves validity unknown follows D110 and `assess` in `evals/checks.py`: it keeps the verdict from `passed`, and a `failed` beside it becomes `inconclusive`. Memory known to have been on and demonstrated contamination are problems of the run, like the evaluator's records reached.
  - Access to Claude Code's folder is found as `records_reached` finds access to the evaluator's records, from the paths a tool call names (`evidence.reached`), with the limits D110 states.
  - A run recorded before this change needs no special rule in the code: its turns did not record the switch, so they are unverified, or known to have been on where their start record names a memory folder.
- **Where the memory of a project lies** cannot be read from the record of a turn with the memory off. In every recording looked at it was the projects folder of Claude Code's configuration, a folder named after the project's path with every character that is no letter or digit replaced by `-`, and `memory/` in it. The documentation does not promise this form.
- **`evidence.reached` counts a path only while it exists.** A file of another session can be gone when a run is checked, so for Claude Code's folder the outcome of the call has to decide, not the file system.
- **`claude --version` answers without a session,** so the installed version can be compared before a turn starts.
- **Tests without a live session** use `tests/tooling/fake_claude.py`, which writes the event log of a turn. It names no memory folder today.

## Open Questions

None
