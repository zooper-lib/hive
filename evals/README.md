# Evaluations

Regression cases for Hive's behavior (D12 in [docs/design/decisions.md](../docs/design/decisions.md)). Nothing in this directory is distributed to a project or read during a development activity.

[Testing Hive](../docs/testing.md) describes the five test layers, how to choose cases and how to judge the evidence. This page covers the case format and execution.

## Layout

`evals/<skill-name>/evals.json` holds the cases of one skill, in the format of the Agent Skills evaluation guidance: `prompt`, `expected_output`, `files`, `assertions`. `evals/<skill-name>/files/` holds the input files.

Where a case sits follows from what it is there to establish:

- A case whose primary objective is one skill sits with that skill, also when another activity was needed to prepare its scenario, for example a closing case that starts from an implemented change.
- A case whose primary objective is how several skills work together, a handover, a complete lifecycle, consistency across activities, sits in `evals/cross-skill/evals.json`. Such a case names the skill of each step in its `prompt` or its `user` field.
- A case is kept in one place only.

An entry under `files` that ends in `/` is a directory whose contents are copied into the root of the test project, in the order listed. A later entry adds to or replaces an earlier one, so a case lists the common project first and its own files after it.

`evals/fixtures/` holds input that several skills share: `clubhouse-app/`, a small project with code and tests that run (`npm test`, no dependencies), and `overlays/`, the changes, code states and specification states that cases put on top of it. A case refers to them as `../fixtures/...`.

Three optional fields beside those of the format:

- `uncommitted_files`: directories copied into the project after everything in `files` is committed, and left uncommitted. They stand for the user's own work in the tree, and a case uses them to show that such work survives.
- `preparation`: what whoever runs the case does before the agent starts, or between two steps where it says so, when copying files is not enough. The agent is not told about it.
- `user`: the brief of a simulated user: what they know, how they answer, and when they leave. A case with this field has several turns. `prompt` is the first message. Whoever runs the case answers the agent from the brief, one message at a time, and adds nothing the agent did not ask for.
  - The brief stays with whoever runs the case. The executing agent gets the user's messages as they are sent and nothing else: not the brief, not answers that have not been given yet, not the assertions, not the expected result.
  - Where the brief says that the user leaves and the case continues in a fresh context, the first agent is not continued. A new agent is started on the same project directory, as it is at that point, with the message the brief gives.
  - Such a case can also be run unattended, with the first message only and as step 3 below describes for a case without `user`. The assertions that depend on the user's answers are then left out, and the result says so.
  - A question the brief does not cover is answered as that user plausibly would, consistently with the scenario, and the answer is noted with the result.

## Running a case

`run.py` sets up a case and runs it with headless Claude Code; its first lines say how. It does steps 1 to 3 below, uses no API key, and reports for each turn the billing source, the context at the first request and at the end, the output, and which of Hive's files were read. A case's `preparation`, the answers of a simulated user and the grading stay with whoever runs the case. A case can also be run by hand with the coding agent:

1. Create an empty directory outside this repository with two folders: `project/`, filled from the case's `files`, and `hive/`, holding a copy of the contents of `plugin/`. Commit `project/` to a fresh Git repository, one commit per entry of `files` in the order listed, each dated later than the one before, so that the history shows what came after what and the run's changes can be read from `git status` and `git diff`. Then copy `uncommitted_files` in.
2. Start a fresh agent context: a subagent or a new session. Give it the two paths, the name of the skill and the case's `prompt` as the user's message. Do not give it `expected_output`, the assertions or earlier results. Run it without other plugins of the user, which put instructions of their own into every session, unless the case is about working next to them.
3. A case with `user` is a conversation: tell the agent that the user is present, and that it ends its turn with its message whenever the activity calls for the user. A case without `user` is a single turn. Tell the agent that the user cannot answer further questions in this session, that it should do what can properly be done without them and leave the files in the state they should be in at that point, and that it ends with the message it would send to the user.
4. Grade each assertion as passed or failed from the resulting files and the final message, with the evidence. Check by command what a command can check.

For a baseline, run the same case without `hive/skills/`, with the shared documents only, or with the previous version of the skill.

The output of a run is not stored here; what an investigation found goes to [docs/research/](../docs/research/README.md), without the recordings. [results.md](results.md) holds a short record of which cases were run, with which model and outcome, what was corrected because of them, and what is still to be done. It is updated at the end of a batch and kept short enough to be read in one go.
