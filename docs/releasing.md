# Developing and releasing Hive

For maintainers. D74 in [design/distribution.md](design/distribution.md) records the decisions. Users install from release tags (see [installation.md](installation.md)).

## Day to day: GitHub flow

1. Start a branch from `main`: `git switch -c <topic> origin/main`.
2. Describe what changes for users under `## [Unreleased]` in [CHANGELOG.md](../CHANGELOG.md), in plain language.
3. Open a pull request into `main`. Merge when CI passes (see below).

`main` is always in a working state but is not a release. Leave the version in the plugin manifests alone.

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

`.github/workflows/ci.yml` runs on every pull request into `main` and every push to `main`. It only checks; it creates no version and no tag.

| Suite | What it checks |
| --- | --- |
| `tests/instructions` | The skills and documents in `plugin/`: links resolve, passages meant to be identical are, commands named in the instructions exist, skills stay within their size budgets |
| `tests/tooling` | `plugin/scripts/hive.py`, the script that checks and merges specifications in users' projects |
| `tests/distribution` | What users install: links stay inside `plugin/`, nothing refers to Hive's internal files, skill names match their folders, `plugin/` holds what it should and nothing else, the manifests and the license are right. And the version check: the version in both manifests agrees with the newest version heading in the changelog and with the tags |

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
