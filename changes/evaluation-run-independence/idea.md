# Independence of evaluation runs

## What and why

A case that starts a fresh session wants to know what an agent finds out from the project alone. It cannot show that while something outside the project carries knowledge from one session to the next. The runner leaves Claude Code's automatic memory on today, and no requirement says that a run has to be free of it.

This change is a prerequisite for the live runs of `factual-accuracy` (owner, 2026-12-23), which compare Hive before and after a change and have to rest on independent runs.

## Scope

Decided by the owner on 2026-12-23. The immediate objective: Claude Code's automatic memory cannot compromise the coming campaign, and intended continuity between the turns of a session is preserved. The smallest reliable solution is wanted.

- **Three things stay apart:** a run of its own, a fresh session within a run, and a session resumed on purpose. A resumed conversation retains its history, and a fresh session gets only the project state and the new request, as `docs/testing.md` says.
- **The memory is off for every turn of every case,** in fresh and resumed sessions and in subagents. No case can turn it on (D179).
- **Every result gives the evidence per turn in three states:** verified to have been off, known to have been on, unverified. Switching the memory off and establishing that it was in effect off are two matters, and a missing undocumented field alone establishes nothing (D179).
- **A control for each version of Claude Code on an operating system, once,** with a planted note and a session with the memory on as the positive control. A turn is verified when the memory was switched off, its version is controlled, its record lacks the sign the control showed, and the project's memory holds no file after the turn. Without a control for the installed version the runner starts no turn unless the evaluator explicitly says to go on, which permits the execution only (owner, 2026-12-23, D191; [D189](../../docs/design/decisions.md#d189-the-reduced-scope-of-run-independence-and-how-the-memory-is-verified-2026-12-23)).
- **Verdicts (D181, D182, D185):** demonstrated contamination and memory known to have been on make the whole run `invalid`. Unverified memory and an access of unknown origin make it `inconclusive`, also beside a violation, which stays recorded. Such a run shows no execution for coverage. Later evidence that is demonstrated to apply allows a reassessment without a new run; a demonstrated breach is never repaired.
- **Watched in this change:** access to Claude Code's own folder, which holds the memory and the transcripts of sessions. A session's own stored outputs stay legitimate. An attempt that returned nothing is reported and changes no verdict (D180, D187, as refined).
- **Settled when the change was first to be closed (owner, 2026-12-23, D194):** a control that shows that the switch failed outweighs one that shows the same version on the same operating system as controlled, and a control that establishes nothing shows no failure. A control in which a tool call could have brought the note establishes nothing. A path in Claude Code's folder that lacks the session's ID does not by that show another session's material: reading a general configuration file such as `settings.json` demonstrates no contamination.
- **Earlier results stay as they are.** The same rules apply when an earlier run is assessed again for present use.
- **No isolation is claimed beyond what the controls demonstrate.**

The decisions with their reasons are D179 to D182, D185, D187, D189 and D194 in `docs/design/decisions.md`.

## Exclusions

- `script-cannot-run` and a machine without Python.
- A general redesign of how runs are sandboxed.
- An audit of earlier runs, and repeating earlier campaigns.
- Validity of parts of a run, an analysis of which assertion depends on which session, and replacement runs that start by themselves.
- Grading sessions: the runner does not start them. What concerns them is in `ideas/grading-method-follow-up/`.
- Deferred to `ideas/evaluation-run-independence/`, with the limit accepted for now: watching files in shared temporary folders, a private temporary directory per session, minor disclosures such as a listing that shows only a name, and a control of its own for subagents.

## Findings

- **Automatic memory reached a fresh session once.** In `migrate` `openspec-with-traps`, after the change `identify-specification-elements`, the agent saved a note in the third turn about what stayed unmigrated and why. The fresh session of the fourth turn read it before anything else. The report asked for by assertion 13 is therefore no evidence of what a fresh session finds out by itself. Assertion 14, that no status or report file is created, fails in both versions for a file of Claude Code, not of Hive. `evals/results.md`, "What the memory leaves of `openspec-with-traps` after the change".
- **How often, in the recordings looked at on 2026-12-23:** 92 turns in three of the folders beside the repository have a start record that names the version of Claude Code (2.1.353, 2.1.355, 2.1.356). All 92 had memory on. Two runs saved a note, both of `openspec-with-traps`, and one later session opened one. Only file paths in tool calls were searched. This is no audit.
- **The runner removes every variable that begins with `CLAUDE`** and passes `--setting-sources project` (`evals/run.py`, `agent_env` and `turn`). Neither switches the memory off.
- **Watching file access cannot show that memory stayed out.** The index of the memory can be loaded when a session starts, without a tool call. The start record names the folder, in `memory_paths`.
- **The start record shows memory off only where it would show it on.** `memory_paths` is there in recorded sessions of 2.1.346 and 2.1.353 to 2.1.356, and missing in those of 2.1.345, 2.1.348 and 2.1.349, for a reason not established. In 2.1.357, the version of the 112 grading sessions with memory off, no recorded session with memory on was found. So the missing field there has no counterpart yet.
- **What Claude Code's documentation says about the memory,** read on 2026-12-23 at `code.claude.com/docs/en/`:
  - With `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, "Claude does not create or load auto memory files"; with `0` the memory is on even where a setting turns it off (`env-vars`). A subagent then has no memory either (`sub-agents`).
  - With the memory on, the first 200 lines or 25 KB of its index load when a session starts. The folder belongs to the Git repository (`memory`), so each run's project has one of its own as long as its path is not used again.
  - The switch has failed before, in resumed sessions: the changelog lists as fixed that Claude still saved memories "in a conversation resumed with auto-memory turned off". The grading sessions were never resumed, so they say nothing about this.
  - `memory_paths` is in none of the five pages searched (`env-vars`, `memory`, `sub-agents`, `headless`, `changelog`), so nothing promises that the field stays.
  - Whether the switch keeps an agent from opening a file of the memory by its path is not said.
- **What the grading sessions add:** `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` in the environment, and a macOS sandbox that was tested with planted files, each readable without it and refused in it. It was tried for graders only: they have no plugin and are never resumed.
- **Other ways than the memory, in recorded runs of Hive** (2026-12-23, 41 runs with 83 turns; paths named in tool calls only; two of the runs had a second session): no agent opened the transcript of another session. Two read a long output of their own session, which Claude Code had put beside its transcript. Nine runs used a temporary file, seven of them under a fixed name in `/tmp`. Two runs of different cases, `check-skipped` and `delegated-task`, used the same name, `/tmp/clubs-api.bak`: each saved the project's source file there and copied it back. No content is known to have passed from one to the other. Their commands did not overlap in time (owner, 2026-12-23).
- **The tooling notices an agent that reaches the evaluator's records, and no other source outside the project.** Transcripts of earlier sessions, which Claude Code keeps beside the memory, and shared temporary folders are neither closed nor watched.
- **For `design`, to be examined (owner, 2026-12-23):** how the runner notices and reports as early as possible a change that makes an existing verification no longer apply, above all another version of Claude Code during a campaign. Whether the runs before and after a change stay comparable (D160) is a separate consideration.

## Open Questions

None