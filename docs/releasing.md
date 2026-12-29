# Developing and releasing Hive

For maintainers. D74 in [design/distribution.md](design/distribution.md) records the decisions. Users install from release tags (see [installation.md](installation.md)).

## Day to day: GitHub flow

1. Start a branch from `main`: `git switch -c <topic> origin/main`.
2. Describe what changes for users under `## [Unreleased]` in [CHANGELOG.md](../CHANGELOG.md), in plain language.
3. Open a pull request into `main`. Merge when CI passes (see below).

`main` is always in a working state but is not a release. Leave the version in the plugin manifests alone.

## Using Hive on Hive

This repository uses its own skills. `.claude/skills/hive` is a symlink to `plugin/`, which Claude Code loads as a plugin once you have trusted the folder. Invoke the skills as usual, for example `/hive:specify`. There is nothing to install.

- **You run the version in your working tree.** After a change in `plugin/`, start a new session or run `/reload-plugins`. A half-finished change to a skill is what you get when you use that skill.
- **To work with a stable version instead,** check out `main` in a second worktree and start Claude Code here with it. It takes precedence over the symlink:

  ```bash
  git worktree add ../hive-stable main
  claude --plugin-dir ../hive-stable/plugin
  ```

- **If the skills are missing,** look under `/plugin`, tab "Errors". Claude Code's documentation does not cover a symlink to a whole plugin (it worked with 2.1.348). `claude --plugin-dir ./plugin` does the same for one session.

Codex is not set up for this.

## A release

In Claude Code, in this repository:

```
/release
```

The agent releases what is on `main`:

1. Determines the version from what changed since the last release tag. It never chooses 1.0.0 on its own: to set a version, name it, as in `/release 1.0.0`.
2. Creates the branch `v<version>`, writes the version into both plugin manifests, the changelog heading and the installation examples, and completes the changelog where incompatible changes are not described.
3. Runs the tests, the checks of the presentation module, the distribution checks and the native validation of both agents.
4. Merges the branch into `main`, deletes it and creates the tag `v<version>`.
5. Reports the version and why, and gives you the command to publish:

```bash
git push --atomic origin main v<version>
```

It stops without merging when a check fails, when there is nothing to release, or when the integration changed so that Tier 2 of [design/distribution-verification.md](design/distribution-verification.md) has to be carried out first.

After the push, `/release verify` installs the published version in both agents, checks it, records the result and commits it on `main`. Push that commit too.

## What CI checks

[Testing Hive](testing.md) explains how these checks fit together with evaluations of agent behavior.

`.github/workflows/ci.yml` runs on every pull request into `main` and every push to `main`. It only checks; it creates no version and no tag.

| Suite | What it checks |
| --- | --- |
| `tests/instructions` | The skills and documents in `plugin/`: links resolve, passages meant to be identical are, commands named in the instructions exist, skills stay within their size budgets. Outside `plugin/`: the authoring standard, `AGENTS.md`, the `skill-authoring` skill and the origin record in `THIRD-PARTY-NOTICES.md` |
| `tests/tooling` | `plugin/scripts/hive.py`, evaluation catalogs, the evaluation runner and the deterministic checks of runs, each validated against planted violations. Tests that run the Clubhouse project need Node.js and are skipped without it |
| `tests/distribution` | What users install: links stay inside `plugin/`, nothing refers to Hive's internal files, skill names match their folders, `plugin/` holds what it should and nothing else, the manifests and the license are right, and no tracked file names a folder of one user's machine, since installing Hive downloads the whole repository. And the version check: the version in both manifests agrees with the newest version heading in the changelog and with the tags |

Run them yourself with `python3 -m unittest discover tests/<suite>`.

## What CI does not check

`tests/presentation` checks the module in `plugin/claude-code/`, which shows Hive's activity in Claude Code. It validates the module and runs its tests with the installed Claude Code (2.1.287 or later), on a temporary copy of `plugin/`, and makes no model request. CI does not install Claude Code, whose version updates by itself, so run the suite yourself when you change the module:

```bash
python3 -m unittest discover tests/presentation
```

Without `claude` the suite is skipped and says so. That is fine from day to day, but not for a release: `/release` runs it and stops when it was skipped or failed.

The tests do not show how the result looks. Try a change in a session with `claude --plugin-dir <path to this repository>/plugin`.

## Correcting an older release

Only when a correction is needed for a release that `main` has already moved past: `git switch -c release/<major>.<minor> v<version>`, correct the fault there through pull requests, and carry the correction to `main` if it applies there. A patch release from that branch is prepared the same way, by hand; the `release` skill works on `main` only.

## GitHub settings

Set once in the repository settings:

- **Rules → Rulesets → New tag ruleset** targeting `v*`: restrict updates and restrict deletions, so a published tag is never moved.
