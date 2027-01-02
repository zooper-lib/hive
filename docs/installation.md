# Installing and maintaining Hive

Hive is a native plugin of your coding agent. Three things are worth keeping apart:

| | What it is | How often |
| --- | --- | --- |
| **Machine setup** | Your coding agent learns where Hive comes from, and may read its files | Once per developer and machine |
| **Project configuration** | The project says that it uses Hive, and which version. Committed to the repository | Once per project |
| **Maintenance** | Moving to another version | When the team decides to |

A project configures only the coding agents its team uses. Claude Code and Codex are independent of each other and can be used side by side.

Replace `v0.1.0` below with the version you want. The releases are listed in [CHANGELOG.md](../CHANGELOG.md).

Contents: [Claude Code](#claude-code) · [Codex](#codex) · [First steps](#first-steps-with-hive) · [Private repositories](#private-repositories) · [Versions](#choosing-updating-and-rolling-back-a-version) · [Removing Hive](#disabling-and-removing-hive) · [Known limitations](#known-limitations)

## Claude Code

Tested with Claude Code 2.1.341.

### Adopt Hive in a project

In the root of the project's repository, new or existing:

```bash
claude plugin marketplace add 'https://github.com/zooper-lib/hive.git#v0.1.0' --scope project
claude plugin install hive@hive --scope project
```

This adds the following to `.claude/settings.json` and leaves your other settings there as they are:

```json
{
  "extraKnownMarketplaces": {
    "hive": {
      "source": {
        "source": "git",
        "url": "https://github.com/zooper-lib/hive.git",
        "ref": "v0.1.0"
      }
    }
  },
  "enabledPlugins": {
    "hive@hive": true
  }
}
```

Commit the file. Restart Claude Code if it was running.

Do not leave out `--scope project`: without it, Hive is enabled in all your projects.

### Join a project that uses Hive

In your clone, run the same two commands, with the version that stands in the project's `.claude/settings.json`. They change nothing in the repository.

If you forget, Hive is missing from your sessions. Claude Code shows the reason only under `/plugin`, tab "Errors": the plugin "is on in project settings but isn't installed here".

### Allow Claude Code to read Hive's files

Once per machine. Hive's skills read shared documents from the plugin's folder, which lies outside your project, so Claude Code asks for permission, except in auto mode. You can confirm the prompt ("allow reading from … during this session") in every session, or allow it permanently in **your own** user settings, `~/.claude/settings.json`:

```json
{
  "permissions": {
    "allow": ["Read(//Users/you/.claude/plugins/cache/hive/hive/**)"]
  }
}
```

- The rule covers Hive only, in every installed version, so an update does not need a new one.
- Replace `/Users/you` with the path of your home directory. The two slashes at the beginning are intended: they mark an absolute path.
- If you moved your Claude configuration with `CLAUDE_CONFIG_DIR`, put the rule into the `settings.json` of that directory and use its path instead of `/Users/you/.claude`.
- Do not commit the rule to the project. The path depends on each developer's machine.
- Runs without anyone to confirm a prompt, such as `claude -p`, cannot read Hive's files without such a rule.

### Check the installation

```bash
claude plugin list --json | grep -E '"(id|version|projectPath)"'
```

lists every installation with its version and project. Look for `hive@hive` with the path of this project. Without `--json` the projects are not shown, so several entries for Hive cannot be told apart. In a session, type `/hive:` to see the skills.

### What Hive shows in Claude Code

Hive makes three things easier to see:

- **What you are working on.** A quiet line above the prompt names the Hive activity you or Claude started last in this conversation, and the persona who leads it, for example `Hive · specify · ▎Priya`. It does not say whether the activity is still running or finished. It stays when you resume or compact the conversation and goes away with `/clear`.
- **Who says what.** When a persona's contribution stands as a paragraph of its own, it is set apart with a coloured bar and the persona's name. Inside a longer paragraph, such as the one that describes an alternative, it is named in the text and gets no bar. The text is the same. While a reply is being written it looks as usual; the bars appear when it is complete.
- **Who is reviewing.** While `review` runs, the line of each running reviewer names the persona behind it: in the terminal in the list of running agents, in VS Code in the conversation with focus view on (`/focus on`).

There is nothing to set up. It needs Claude Code 2.1.287 or later. With an earlier version, or where your organization or your settings turn off plugin modules, it is missing and Hive works the same. It appears in the terminal, the desktop app and the VS Code extension, except that the desktop app does not name the reviewers. Nothing of this appears in Codex.

## Codex

Tested with Codex 0.167.0, whose interactive client ran its sessions on 0.175.0.

### Machine setup

Once per developer and machine:

```bash
codex plugin marketplace add https://github.com/zooper-lib/hive.git
```

- **Do not add `--ref`.** The version comes from each project. With a `--ref` here that equals the project's, Codex may consider everything up to date and never install the plugin.
- **Do not run `codex plugin add`.** It enables Hive in all your projects, and every repetition does so again.

### Adopt Hive in a project

1. Add this to `.codex/config.toml` in the root of the project's repository, keeping what the file already holds, and commit it:

   ```toml
   [marketplaces.hive]
   source_type = "git"
   source = "https://github.com/zooper-lib/hive.git"
   ref = "v0.1.0"

   [plugins."hive@hive"]
   enabled = true
   ```

2. Start Codex in the project, trust the project when asked, and quit again. Codex ignores the configuration of a project you do not trust.
3. Install the version the project asks for. Run this **in the project's directory**:

   ```bash
   codex plugin marketplace upgrade hive
   ```

### Join a project that uses Hive

Do the machine setup if you have not done it before, then steps 2 and 3 in your clone. They change nothing in the repository.

### Check the installation

In the project's directory:

```bash
codex plugin list | grep '^hive@hive'
```

shows `installed, enabled` and the version. In a session, type `$hive:` to see the skills. No permission for reading Hive's files is needed.

## First steps with Hive

| Your project | Start with |
| --- | --- |
| New, or a new thought | `explore`, or `specify` if you already know what you want |
| Existing software without specifications | Work as usual with `specify` and `fix`. Use `bootstrap` for the behavior you are about to change, or for a whole area if you want it written down |
| Specifications in another format, for example OpenSpec, or binding technical rules in documents such as your agent instructions | `migrate` |
| Hive files written with an earlier version of Hive | `upgrade` |
| Anything in progress | `next` |

Invoke a skill as `/hive:specify` in Claude Code and `$hive:specify` in Codex, followed by what you want. Use the full name with `hive:`. Short names such as `/review` and `/plan` may belong to your coding agent or to another plugin.

Hive creates `ideas/`, `changes/` and `specs/` in the root of your repository when it first needs them. Your specifications go into `specs/product/`, and lasting technical requirements into `specs/technical/`. If your project already uses one of these names for something else, consider that before you adopt Hive.

Hive follows your project's own instructions (`AGENTS.md` or `CLAUDE.md`) and adds nothing to them.

## Private repositories

If you install Hive from a private repository, for example your organization's own copy, replace the address everywhere above. Both coding agents fetch it with the `git` on your machine and never ask for credentials themselves. So it works once this command succeeds in a terminal without asking you anything:

```bash
GIT_TERMINAL_PROMPT=0 git ls-remote https://github.com/your-org/hive.git
```

If it fails, set up a Git credential helper first, for example with `gh auth login`. Every developer needs read access to the repository. This was tested with an HTTPS address and a stored credential; SSH addresses were not tested.

## Choosing, updating and rolling back a version

The version in the project's committed configuration is the version the team uses. Read [CHANGELOG.md](../CHANGELOG.md) before changing it: it says whether changes in progress are affected. With a fixed version, nothing updates by itself.

An update of Hive does not change your project's files. If a skill then tells you that specifications are in an earlier format, start `/hive:upgrade` (`$hive:upgrade` in Codex). It shows you what it will add before it writes anything. Do this once for work that several branches share, and bring the result into the other branches: converted separately, the same requirement gets a different ID on each.

Finish or close sessions that are using Hive before you update. In Codex, a running session loses access to its version. In Claude Code it keeps using the version it started with, also when it is resumed later.

### Claude Code

Whoever updates the project, and everyone else after pulling that commit, runs:

```bash
claude plugin marketplace add 'https://github.com/zooper-lib/hive.git#v0.2.0' --scope project
claude plugin update hive@hive --scope project
```

The first command writes the new version into `.claude/settings.json`; commit that. The second updates your installation. Restart Claude Code, then [check the version](#check-the-installation).

Pulling the new configuration alone does not update your installation, and Claude Code does not point out the difference. If you run only the second command, it may say "already at the latest version" although it is not.

### Codex

Whoever updates the project changes `ref` in `.codex/config.toml` and commits it. They, and everyone else after pulling that commit, run in the project's directory:

```bash
codex plugin marketplace upgrade hive
```

Check with `codex plugin list | grep '^hive@hive'`. The interactive client does not fetch the new version by itself and does not point out the difference.

### Rolling back

The same steps with the earlier version. This brings back the earlier Hive, not earlier files of your project: specifications and changes written in the meantime stay as they are. Use Git for those, and see the changelog for whether they fit the earlier version.

### Without a fixed version

A project that does not need everyone on the same version can leave the version out: no `#v0.1.0` in the Claude Code command, and `ref = "main"` for Codex (write it out; without a `ref` line Codex may not install the plugin). It then follows the branch `main`: Hive's latest development state, which may include changes that are not released yet.

- Claude Code: update with `claude plugin marketplace update hive`, then `claude plugin update hive@hive --scope project`.
- Codex: update with `codex plugin marketplace upgrade hive`. Codex may also do this by itself when a session starts.

Use this to try out what is coming. For a project you rely on, and for every team, use a fixed version.

## Disabling and removing Hive

| | Claude Code | Codex |
| --- | --- | --- |
| Only for yourself, in one project | `claude plugin disable hive@hive --scope local` | – |
| For the project | `claude plugin uninstall hive@hive --scope project`, remove the `hive` entry under `extraKnownMarketplaces` in `.claude/settings.json`, commit | Remove both `hive` sections from `.codex/config.toml`, commit |
| From your machine | `claude plugin marketplace remove hive`, and delete the read permission | `codex plugin remove hive@hive`, then `codex plugin marketplace remove hive` |

- Run `claude plugin marketplace remove hive` outside of projects that still use Hive. Inside one, it also takes Hive out of the committed configuration.
- `ideas/`, `changes/` and `specs/` are yours and stay. They are ordinary Markdown.

## Hive in all your projects

If you work alone and want Hive everywhere, enable it at user level instead. In Claude Code run the two installation commands without `--scope project`. In Codex run `codex plugin add hive@hive` after the machine setup. Projects then say nothing about Hive, and nobody else gets it through the repository.

## Known limitations

- **Python 3.8 or later is needed to finish a change to specifications.** Hive's script gives every new requirement its ID, compares a change with your specifications and merges it. Check with `python3 --version`. On a computer without Python, Hive tells you at the start; you can explore, discuss and draft, and finish the change on a computer that has it. Hive has not been tried on Windows.
- **Projects with different versions, Codex.** Codex keeps one version of a plugin per machine. When you switch to a project that asks for another version, run `codex plugin marketplace upgrade hive` in its directory first. Otherwise an interactive session uses the version that happens to be installed, without saying so.
- **Different versions at the same time, Codex.** Not supported. Installing the version of one project removes the one a session in another project is using. Hive then stops and says which document it cannot read. The same happens when you update while a session is open. Sessions that use the same version can run side by side.
- **A version that cannot be fetched, Codex.** If the version in the configuration does not exist or the repository cannot be reached, Codex continues with whatever version of Hive it already has. Check with `codex plugin list`.
- **Hive does not appear, Codex.** Is the project trusted, and did you run the upgrade in its directory? If both are the case, start over: `codex plugin marketplace remove hive`, then the [machine setup](#machine-setup), then the upgrade in the project.
- **Mismatch between configuration and installation, Claude Code.** It is not reported. After pulling a version change, [compare the installed version](#check-the-installation) with `.claude/settings.json`.
- **Hive's own files are not protected.** Hive's skills do not change the installed framework, but nothing technical prevents your coding agent from doing so. Changes there are lost with the next update. If you think something in Hive is wrong, the `improve` skill prepares a report you can take to Hive's repository.
- **Hidden development files.** Your coding agent clones the whole Hive repository to install from it. Only the `plugin/` directory is installed and used.
