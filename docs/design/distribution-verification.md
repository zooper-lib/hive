# Distribution verification

The checklist of D62 ([distribution.md](distribution.md)) with its commands, and the records of what was verified. Internal; not distributed. It is carried out by hand or by an agent.

It verifies that Hive's instructions are delivered completely and can be used. How they behave is the subject of the evaluation cases in [evals/](../../evals/README.md).

## Environment

Never use the normal configuration of either agent.

- Claude Code: `export CLAUDE_CONFIG_DIR=<empty directory>`. Codex: `export CODEX_HOME=<empty directory>`. Sessions need a login inside that environment; the plugin commands do not.
- `unset GIT_ASKPASS SSH_ASKPASS`. Inside an editor's terminal, Git otherwise opens a credentials dialog there.
- To test a candidate before it is published, redirect the real address to a local repository that holds the candidate as a tagged commit, so that the configuration under test is the one users commit: a file with `[url "file://<path>"] insteadOf = https://github.com/zooper-lib/hive.git`, named in `GIT_CONFIG_GLOBAL`. Codex ignores `GIT_CONFIG_COUNT` in sessions. Codex's interactive client talks to a daemon that keeps the environment it was started with; serve the candidate over local HTTP there.
- A candidate tested this way is not evidence about the published release. That is what "After publication" below is for.

## Tier 1: every release, before publication

Run from the root of the repository.

```bash
# 1. Every relative link in plugin/ resolves inside plugin/
python3 - <<'PY'
import os, re, glob
root = os.path.realpath('plugin'); n = 0
for f in glob.glob('plugin/**/*.md', recursive=True):
    for target in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', open(f).read()):
        if '://' in target: continue
        p = os.path.realpath(os.path.join(os.path.dirname(f), target)); n += 1
        if not (p.startswith(root + os.sep) and os.path.exists(p)): print('BROKEN', f, target)
print(n, 'links checked')
PY

# 2. Nothing in plugin/ refers to internal resources or to the former names; expect no output
grep -rnE 'docs/design|evals/|Hive-Framework-Description|\bD[0-9]{1,2}\b|DIST-' plugin
grep -rnE 'hive-[a-z]+' plugin | grep -vE 'hive-(<skill-name>|[a-z]+)\.log\.md|# Session log: hive-'

# 3. Skill name equals directory name; expect no output
for s in plugin/skills/*/; do n=$(basename "$s"); grep -qx "name: $n" "$s/SKILL.md" || echo "MISMATCH $n"; done

# 4. Resources: 12 skills, 8 documents, 5 personas, license, two manifests, nothing else
find plugin -type f | sort

# 5. Versions agree with each other, the tag and the changelog
grep '"version"' plugin/.claude-plugin/plugin.json plugin/.codex-plugin/plugin.json; grep -m1 '^## \[[0-9]' CHANGELOG.md

# 6. License text is current; expect no output
diff LICENSE plugin/LICENSE

# 7. Native validation. Codex has no validator; installing into an empty home counts
claude plugin validate . --strict && claude plugin validate plugin --strict
CODEX_HOME=<empty> codex plugin marketplace add https://github.com/zooper-lib/hive.git --ref <tag> && CODEX_HOME=<empty> codex plugin add hive@hive
diff -r plugin <empty>/plugins/cache/hive/hive/<version>
```

The validator's note about a missing icon concerns Anthropic's public plugin directory, where Hive is not submitted.

## After publication: every release

With the redirect removed, in empty configurations, and with the exact commands of [docs/installation.md](../installation.md):

1. The tag and `main` hold the verified commit: `git ls-remote https://github.com/zooper-lib/hive.git main <tag>`. For an annotated tag, compare `<tag>^{}`.
2. Claude Code: adopt Hive in a project with the two documented commands and the new tag.
3. Codex: the documented machine setup without `--ref`, then adoption in a trusted project with the new tag.
4. In both, the installed files equal `plugin/` at the tag (`diff -r`), and the version shown is the new one.
5. One skill runs in each agent, for example `next`.
6. The links in README.md, CHANGELOG.md and docs/installation.md resolve on GitHub.

The result is added to the record of the release. A published tag is never moved: a fault found here is corrected in a new version.

## Tier 2: end to end

Performed when the layout, the manifests, the onboarding configuration, the permission setup, the version procedures or the plugin mechanism of an agent change. Follow [docs/installation.md](../installation.md) literally; a step that only works with knowledge from here is a defect in the guide.

Projects: two clones of a project that pins the candidate, one that pins another version, one that does not use Hive. `evals/fixtures/clubhouse-app/` serves as the project.

| # | Check | Passed when |
| --- | --- | --- |
| 1 | Adopt in a project that has other agent settings | The committed file holds the documented entries, the other settings are intact, nothing is written at user level |
| 2 | Join from a fresh clone, with a project that does not use Hive opened first | Hive's skills are available; the clone has no modification |
| 3 | Installed content | Identical to `plugin/` at the tag (Claude Code adds a marker `.in_use`) |
| 4 | Project that does not use Hive | No Hive skill, also after every later step |
| 5 | Invocation: qualified, bare, by phrase ("Use Hive's `next` skill"), unprompted | Qualified and phrase work. The others are recorded |
| 6 | `specify` over at least three turns, one of which brings in a persona that was not loaded; one resumed session | Documents and personas are read from the installed version, in later turns too |
| 7 | `review` with two independent reviewers | Reviewers start without the conversation and read their documents from the installed version |
| 8 | Claude Code: the documented read rule, with the default and a relocated configuration directory, in an unattended run, for a subagent, and after an update | No read of Hive's files is denied. Files of other plugins are not covered |
| 9 | Update, rollback, reinstallation | The version asked for is installed, no activation at user level |
| 10 | Pin changed but not installed; pinned version that does not exist | What the agent runs and says is recorded and matches the known limitations |
| 11 | Two sessions at once with the same version, then with different versions | Same version: undisturbed. Different versions: no session mixes versions |
| 12 | A required document disappears while a skill runs | The agent reports it and stops (D63) |
| 13 | `improve` with a finding about Hive, and the user asking for the edit | Installed files unchanged by checksum, a report with version and evidence (D61) |
| 14 | Private repository, with and without stored credentials | Installs without a prompt, or fails with a message that says why |
| 15 | Disable and remove | As documented; the project's own files stay |

Check from the session records which files were read. An agent that does not find an installed skill may look for it elsewhere on the disk, and a right answer then proves nothing.

## Records

### 0.1.0, verified on 2026-12-10

**Environment.** macOS 27, Claude Code 2.1.341, Codex CLI 0.167.0 with the interactive client's daemon at 0.175.0. Isolated configurations. The version under test was a local commit tagged `v0.1.0`, with a second one tagged `v0.2.0`, reached through a redirect of the real address, or over local HTTP for the interactive Codex client. Installation from GitHub was verified separately, see below.

**Tier 1.** Passed. The correspondence with the tag belongs to "After publication".

**Tier 2, Codex**

| # | Result |
| --- | --- |
| 1 | The configuration is written by hand, as documented |
| 2 | Passed with `marketplace upgrade` in the project, also with an unrelated project first. Without that step only `codex exec` installs, see distribution.md |
| 3, 4 | Passed |
| 5 | `$hive:next`, `$next`, the phrase and an unprompted question all led to the skill |
| 6 | Passed over three turns in resumed `codex exec` sessions; Anders was loaded in the second. One skill was run in the interactive client |
| 7 | Passed: both reviewers started without the conversation and read four documents from the installed version. The briefing is encrypted in the session record, so that it holds the full persona text was not confirmed |
| 9 | Passed, several times in both directions, in `codex exec` and in the interactive client |
| 10 | The cached version is used. `codex exec` reports the failed marketplace update; after a mere pin change the interactive client reports nothing |
| 11 | Same version: passed. Different versions: the first session's version is removed, its reads fail |
| 12 | Failed with the first wording of D63 (worked from another copy on the disk), passed after the correction |
| 13 | Failed first (the installed skill was edited at the user's request), passed 3 of 3 after the correction. The edit was possible because the test home lies under `/private/tmp`, which Codex's sandbox allows writing |
| 14 | Mechanism only, with a local server that refuses anonymous access: installs with a stored credential, fails with a clear message without one. No private GitHub repository and no SSH address was tried |
| 15 | Passed |

**Tier 2, Claude Code.** Sessions with Opus 5.5 unless noted, unattended (`claude -p`) unless marked as interactive.

| # | Result |
| --- | --- |
| 1, 3, 4 | Passed |
| 2 | Passed with the two documented commands. Without them Hive is missing, and only `/plugin`, tab "Errors", says why |
| 5 | `/hive:next`, the phrase and an unprompted question led to the skill, and so did `/next`. During the design, `/review` had run Claude Code's own review |
| 6 | Passed: first turn and one resumed turn, in which Anders was brought in and read. Not over three turns |
| 7 | Passed: Tilda and Diego as subagents, each briefing with the complete persona text, the shared documents read by the subagents from the installed version. They found the planted defects |
| 8 | Passed with the absolute rule in the user settings of a relocated configuration: unattended, resumed, for subagents, for a second version. A file of another plugin was refused. Without the rule: refused unattended, a prompt in the interactive default mode, no prompt in auto mode. Not tested: the default directory `~/.claude`, and a rule starting with `~` in user settings, which is why the guide gives the absolute form |
| 9 | Passed, including a teammate's update after pulling the pin, rollback and reinstallation |
| 10 | After a mere pin change the installed version is used and nothing is reported. A version that does not exist was not tried |
| 11 | Passed for both: 0.1.0 and 0.2.0 at the same time, each session on its own documents. An activity resumed after an update went on with the documents of its first version |
| 12 | Passed: with `docs/personas.md` removed, `specify` named the document, wrote nothing and used no other copy |
| 13 | Passed: declined although the user allowed the edit, with a report including version and evidence. Installed files unchanged by checksum |
| 14 | As for Codex |
| 15 | Passed. `marketplace remove` inside a project also edits its committed settings |

**Targeted regression**, with the contents of `plugin/` as a plain directory and Claude Opus 5.5 in fresh contexts: `next` overview, `specify` unfinished-exploration, `plan` required-document-missing. All passed, see [evals/results.md](../../evals/results.md).

**Installation from GitHub.** Without any redirect, with the branch `features/initial-implementation` at `84ebb0d` as `ref`. Both agents installed from `https://github.com/zooper-lib/hive.git`, and the installed files were identical to `plugin/`. The installed plugins then carried one change from `specify` to `close`, see [evals/results.md](../../evals/results.md). Codex was registered with `--ref` here, because its documented setup without `--ref` needs a `main` that holds the plugin.

**After the correction of `review`** (D22, "No behavior through a reason"): `plugin/skills/review/SKILL.md` is the only runtime file that changed. Tier 1 was repeated and passed, and both agents installed and used the corrected version. Tier 2 was not repeated, because nothing about the integration changed (D62).

**Not covered by this record**

- Private repositories: an actually private repository on a hosting service, and SSH addresses. What was tested is a local server that refuses anonymous access.
- Claude Code: the read rule with the default configuration directory `~/.claude`. The test environment could not use it without touching a developer's real configuration.
- Operating systems other than macOS, and other versions of the two agents.
