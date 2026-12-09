# Evaluations

Regression cases for Hive's behavior (D12 in [docs/design/decisions.md](../docs/design/decisions.md)). Nothing in this directory is distributed to a project or read during a development activity.

## Layout

`evals/<skill-name>/evals.json` holds the cases of one skill, in the format of the Agent Skills evaluation guidance: `prompt`, `expected_output`, `files`, `assertions`. `evals/<skill-name>/files/` holds the input files.

An entry under `files` that ends in `/` is a directory whose contents are copied into the root of the test project, in the order listed. A later entry adds to or replaces an earlier one, so a case lists the common project first and its own files after it.

## Running a case

There is no runner. A case is run by hand with the coding agent:

1. Create an empty directory outside this repository with two folders: `project/`, filled from the case's `files`, and `hive/`, holding a copy of `skills/` and of `docs/` without `docs/design/`. Commit `project/` to a fresh Git repository, so that the run's changes can be read from `git status` and `git diff`.
2. Start a fresh agent context: a subagent or a new session. Give it the two paths, the name of the skill and the case's `prompt` as the user's message. Do not give it `expected_output`, the assertions or earlier results.
3. A case is a single turn. Tell the agent that the user cannot answer further questions in this session, that it should do what can properly be done without them and leave the files in the state they should be in at that point, and that it ends with the message it would send to the user.
4. Grade each assertion as passed or failed from the resulting files and the final message, with the evidence. Check by command what a command can check.

For a baseline, run the same case without `hive/skills/`, with the shared documents only, or with the previous version of the skill.

Results are not stored here.
