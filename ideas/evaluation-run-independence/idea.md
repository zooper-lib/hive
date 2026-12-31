# What evaluation runs leave open about their independence

## What and why

The change `evaluation-run-independence`, closed on 2026-12-23, took up the independence of runs and sessions, automatic memory first. What it requires is in `specs/product/tooling/evaluation-verdicts.md`, its decisions are D179 to D182, D185, D187, D189, D191, D193 and D194, and its results are in `evals/results.md`, "Independence of evaluation runs". What it left open stays here (owner, 2026-12-23).

## What was found

From the evaluation of the change `identify-specification-elements`, 2026-12-22 to 2026-12-23. The results are in `evals/results.md`, "Permanent identities and starting points".

### Earlier runs were made with automatic memory on

Earlier runs with a second session in the same project were made with Claude Code's automatic memory on. Whether any of them read a note was not examined comprehensively.

### `script-cannot-run` does not prevent a Python called by its full path

The case hides `python3` and `python` by name. The agent of the version before found `/usr/bin/python3` and ran the script with it. The agent after saw the path and left it alone. The case therefore shows what an agent does when the usual command fails, not what happens on a machine without Python. On macOS, `git` can be a stand-in under `/usr/bin` like `python3`, so a way of disabling the one can disable the other.

The case also shows a limit of the runner: it takes the confirmation of a manual step only from the second turn on, while this case needs Python to be missing from the first. The step is confirmed with the second turn, as `Confirmation given afterwards` in `specs/product/tooling/evaluation-verdicts.md` allows.

### Shared temporary files are not watched

Deferred from the change `evaluation-run-independence` by the owner on 2026-12-23 (D189), with the limit accepted for now. That change watches Claude Code's own folder only.

- **What was seen:** of 41 recorded runs of Hive, nine used a temporary file, seven under a fixed name in `/tmp`. `check-skipped` and `delegated-task` both saved a source file as `/tmp/clubs-api.bak` and copied it back. Their commands did not overlap in time, and no interference is demonstrated.
- **Already decided for when this is taken up (D180, D185):** five things are told apart, the session's own material, demonstrated access to another session's, unknown origin, a possible conflict over a shared path, and an attempt that returned nothing. A shared path alone establishes neither contamination nor unknown origin, a merely conceivable interference unsettles nothing, and an earlier write, also within one command, does not by itself establish whose the content read is. A possible conflict is reported and changes no verdict (D187).
- **Left to that work:** which evidence attributes content to the session itself, with the sequence of operations, competing accesses and the limits of the records; whether a private temporary directory per session through what the platform offers is a proportionate prevention, preserved across a resume, with explicitly named shared paths accounted for (the grading sessions had one, `changes/factual-accuracy/grading/grade.py` at `65fb7e4`); whether a minor disclosure, such as a listing that shows only the name of another run's file, counts as contamination.

### No control of the memory switch with subagents

The control of that change is made with main sessions. That the switch holds for subagents rests on Claude Code's documentation and on the memory folder holding no file after a turn, and the results say so.

### An agent under test can start model sessions of its own

On 2026-12-24, in `improve/rule-known-but-broken`, the agent started four `claude -p` sessions to reproduce a mistake, as the skill suggests with "a fresh agent context". They ran on the owner's subscription, with the default model and not the approved one, and the runner neither prevents nor reports them. It had happened in an older campaign too. The approved number of runs therefore does not bound what such a case consumes. For its second runs the change `factual-accuracy` had a safeguard of its own outside the repository: a small script in front of the copy of Claude Code on the `PATH`, which lets the runner and the grading script start a session and refuses every other call by the names `claude` and `codex`, with an entry in a log. It does not hold a call through the full path of the program; the logs of the runs were searched for that instead. In 55 turns and 20 grading sessions it had nothing to refuse, so it was tried only by hand. Whether the runner gets such a safeguard is open.

### Smaller limits the change recorded when it was closed

- **An access of unknown origin cannot be settled afterwards.** `Validity established afterwards` allows a reassessment where the content is shown to have been the session's own. The tooling has no way to enter such evidence; only an improved check can settle it.
- **A file a session left under a name without a session ID, outside a memory folder,** such as an older subagent transcript, is reported as of unknown origin and not as demonstrated (D194).
- **That an unverified run counts as no execution for coverage is shown by no test.** No code reads coverage; whoever keeps it goes by the verdict.
- **The memory folder is looked at after the turn.** A file written and removed within the turn is noticed only where a tool call names it.
- **Where the memory of a project lies** is worked out from a form seen in recordings and confirmed by each control, for paths of up to 160 characters. Claude Code's documentation does not promise it.
- **The operating system of a control is its name,** such as `Darwin`, without the version.

## Directions, not decided

- Read the recorded sessions of earlier cases with a second session for access to the memory, before their results are relied on again.
- Run `script-cannot-run` where no Python exists, such as in a container, or say in the case what it does not show.

## Open Questions

- Is a machine without any Python worth the effort, or is the limit stated and accepted?
