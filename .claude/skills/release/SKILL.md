---
name: release
description: Releases a new version of Hive from main - determines the version, prepares and checks it on a branch vX.Y.Z, merges it into main and tags it, without pushing. "/release verify" checks a pushed release.
argument-hint: "[<version> | verify]"
disable-model-invocation: true
---

# Release Hive

You release the current state of `main` as a new version of Hive (D74 in `docs/design/distribution.md`). The maintainer does nothing during the release but read your report. Afterwards they push.

**Never push, never force anything, never move or delete a tag.** Pushing publishes the release and is the maintainer's step. `git fetch` is allowed.

Arguments: none, to determine the version yourself. A version such as `1.0.0`, to use that one instead; it must be higher than the last release. `verify`, to check a pushed release (last section).

Stop at the first step that fails. Report what failed and the state the repository is in, and leave it so that the maintainer can see it. Do not try to work around a failed check.

## 1. Starting point

1. The working tree is clean (`git status --porcelain` prints nothing). Otherwise stop: uncommitted work must not end up in a release.
2. `git fetch origin --tags`, then `git switch main`. If `origin/main` has commits that `main` lacks, `git merge --ff-only origin/main`; if that fails, the two have diverged: stop. Commits on `main` that are not on `origin/main` are fine; name them in the report, they will be part of the release.
3. The last release: `git describe --tags --abbrev=0 --match 'v[0-9]*' main`, without the `v`. Before the first release there is none, and the command fails. Call it `<last>`.
4. All checks pass on `main` as it is: `python3 -m unittest discover tests/instructions`, `tests/tooling` and `tests/distribution`. The last one holds the distribution checks and the version check. If they fail here, the fault is not the release's: stop.
5. The presentation module was checked: `python3 -m unittest discover tests/presentation` ends with `OK` and prints how many kit tests passed. CI does not run this suite, and without `claude` it is skipped and still succeeds. `skipped` in its output means that nothing was checked: stop, as for a failure.

## 2. The version

If the maintainer named a version, use it, after checking that it is `X.Y.Z` and higher than `<last>`.

Otherwise determine it from what users get compared with the last release. Read:

- the `## [Unreleased]` section of `CHANGELOG.md`,
- `git log --oneline v<last>..main` and `git diff v<last>..main -- plugin/ docs/installation.md README.md` (before the first release, there is nothing to compare: the version is the one in the manifests, see below).

Only `plugin/` and the user documentation count. Changes to evaluations, design records, tests and tooling alone are no release: if nothing else changed, stop and say so.

Classify every change by D60 (`docs/design/distribution.md`, "Semantic versioning"):

- **Incompatible:** a skill is removed or renamed, or invoked differently; supported behavior is removed or changed so that users have to work differently; the specification format, an artifact convention or another public contract changes so that existing project files must be adjusted; installation or updating requires new steps from users.
- **New capability:** a new skill, new supported behavior, a backward-compatible extension of a contract.
- **Correction:** everything else that changes what users get.

Then, from `<last>` = `M.m.p`:

| Highest class | From 1.0.0 on | Before 1.0.0 |
| --- | --- | --- |
| Incompatible | `(M+1).0.0` | `M.(m+1).0` |
| New capability | `M.(m+1).0` | `M.(m+1).0` |
| Correction | `M.m.(p+1)` | `M.m.(p+1)` |

Never choose 1.0.0 yourself: that is a product decision the maintainer makes by naming it.

**The first release** (no tag yet) is the version in the plugin manifests, `0.1.0` as decided in `docs/design/distribution.md`.

Write down the changes that decided the class, with the commits; they go into the report.

## 3. Is Tier 2 due?

Tier 2 of `docs/design/distribution-verification.md` is repeated when a change can affect how the agents install and run Hive (D62). Compare with `<last>`, or before the first release with the commit of the newest Tier 2 record in `distribution-verification.md`. Tier 2 is due when any of these changed: `.claude-plugin/marketplace.json`; a plugin manifest other than its version; which directories `plugin/` has at its top level, or which kinds of files it ships (for example a first script); the installation, permission or update steps in `docs/installation.md`.

If it is due, stop before creating anything and name the changes. Tier 2 and the evaluations are not part of this skill.

## 4. The branch `v<version>`

`git switch -c v<version> main`. If a branch or a tag of that name exists already, stop.

Write:

1. `"version": "<version>"` in `plugin/.claude-plugin/plugin.json` and `plugin/.codex-plugin/plugin.json`.
2. `CHANGELOG.md`:
   - `## [Unreleased]` becomes `## [<version>] - <today, YYYY-MM-DD>`. No new `[Unreleased]` section; the next change adds it.
   - Remove or rephrase text that only holds before a release, such as "Hive has not been released yet" or "Hive is not released, and these are being worked on".
   - Every incompatible change from step 2 must be in the section with what it means for projects that use Hive: changes to make in their files, effects on changes in progress, what to review or verify again, changed installation or update steps (D60, "Changelog"). Add what is missing. Write for users, in plain language, without decision numbers or internal names. Do not rewrite entries that are already correct.
3. `docs/installation.md` and `README.md`: example version tags (`v0.1.0` and the like) name the new version, so that copied commands install it. An example that shows a move from one version to another moves from `v<last>` to `v<version>`.

Commit everything as one commit, `Release <version>`.

## 5. Checks on the branch

1. The checks of steps 1.4 and 1.5. The version check in `tests/distribution` must print `release <version>, not tagged yet`.
2. Tier 1 check 7 of `docs/design/distribution-verification.md`, native validation: `claude plugin validate . --strict && claude plugin validate plugin --strict`. For Codex, use the redirect described there under "Environment", with a file outside the repository that points `https://github.com/zooper-lib/hive.git` to this repository, an empty `CODEX_HOME`, and `--ref v<version>`; then `diff -r plugin <CODEX_HOME>/plugins/cache/hive/hive/<version>` prints nothing. Remove the temporary directories afterwards. If `claude` or `codex` is not installed, stop: the check is required.

A failure: fix it on the branch if it is a mistake of this release (a typo in the changelog, a version you missed), and commit the fix. Any other failure: stop, and leave the branch as it is.

## 6. Merge and tag

```bash
git switch main
git merge --no-ff v<version> -m "Release <version>"
git branch -d v<version>
git tag -a v<version> -F <temporary file>
python3 -m unittest discover tests/distribution
```

- If the merge has conflicts, `main` changed in the meantime: `git merge --abort`, stop.
- The branch is deleted before the tag is created: a branch and a tag both named `v<version>` would make the maintainer's push ambiguous.
- The tag's message is `Hive <version>`, a blank line, and the text of the version's changelog section without its heading. Write the temporary file outside the repository and delete it afterwards.
- The last check must print `no release: <version> is tagged`.

## 7. Report

Short, for the maintainer:

- The version and why: the class and the changes that decided it, with commits.
- What you wrote in the changelog yourself, quoted.
- Which checks ran and passed; Tier 2: not due, with the reason.
- Commits on `main` that are not on `origin/main`, the release commit among them.
- The command to publish, as the last line:

```bash
git push --atomic origin main v<version>
```

`--atomic` publishes both or neither. Say that `/release verify` checks the release after the push.

## `/release verify`

After the maintainer has pushed. The release is the highest tag reachable from `main`.

Carry out "After publication" in `docs/design/distribution-verification.md`, items 2 to 6, without the redirect and in empty configurations. Item 1 becomes: `git ls-remote https://github.com/zooper-lib/hive.git 'v<version>^{}'` prints the same commit as `git rev-parse 'v<version>^{}'`, and `origin/main` after `git fetch` contains it. Item 5 needs a logged-in session in the empty configuration; if that is not possible, report it as not done instead of using the normal configuration.

Add the result as a record under "Records" in `docs/design/distribution-verification.md`, in the form of the existing ones, and commit it on `main` as `Record the verification of <version>`. Do not push. A fault found here is never corrected by moving the tag; it is corrected in a new version.
