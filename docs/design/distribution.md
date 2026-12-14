# Distribution, installation and updates

Design record of how Hive reaches consuming projects. The numbering continues from [decisions.md](decisions.md), which ends with D55. The decisions were made under the identifiers DIST-1 to DIST-9, which are kept in the headings.

Implemented on 2026-12-10. What the implementation established or corrected is under [Established during implementation](#established-during-implementation-2026-12-10) and takes precedence over the earlier probes in this document, which are kept as they were recorded. The verification checklist and its records are in [distribution-verification.md](distribution-verification.md), the instructions for users in [docs/installation.md](../installation.md).

Evidence labels: **documented** (official documentation), **observed** (source code, files on disk, or a probe run in this session), **unverified**.

## Established

### D56 (DIST-1). Distribution mechanism: native plugins from one repository (2026-12-10)

- Hive is distributed as a native plugin for Claude Code and a native plugin for Codex, both from the single Hive repository.
- Hive stays one framework. Skills, shared documents and persona definitions are identical for every coding agent. Agent-specific material is limited to the manifests and metadata the native plugin mechanisms require. No agent-specific variants of runtime instructions are maintained.
- Only project-facing runtime resources and the metadata needed to distribute them are installed (DIST-2).
- Hive must be installable from a private repository without publication to a public marketplace. Private-repository authentication in Codex was a compatibility check at the time of this decision, not an established capability.
- The relative references (`../../docs/artifacts.md`) are kept, subject to verification in actually installed plugins (see Verification).
- Physical separation of the installed framework from the project is not write protection. The `hive:improve` boundary (D11, D23) applies regardless of what the coding agent is technically permitted to modify.
- One version per machine is not treated as an established limitation where the evidence is incomplete. No per-project version management and no custom installer are introduced for hypothetical needs.
- No secondary distribution channel, custom installer, compatibility adapter or generated skill structure is built now. Standalone skill distribution or further coding agents are considered when a concrete need arises.
- If end-to-end verification shows that a critical requirement cannot be met natively, only the affected part of the design is reconsidered.

**Why:** native plugins are the only inspected mechanism that needs no custom tooling, keeps a single copy of every runtime file, installs skills and shared documents together at one version, and keeps the framework outside the consuming repository. Standalone skill installers (`npx skills`, `gh skill`, Codex's `$skill-installer`) copy individual skill folders and drop the shared documents. Custom installers (spec-kit, OpenSpec, GSD) are the infrastructure Hive wants to avoid.

### D57 (DIST-2). Distributable boundary: the `plugin/` directory (2026-12-10)

```text
hive/                              (repository)
  .claude-plugin/marketplace.json  (catalog; exact marketplace manifests subject to verification)
  plugin/                          (the installed plugin: everything below, nothing else)
    .claude-plugin/plugin.json
    .codex-plugin/plugin.json
    skills/<name>/SKILL.md
    docs/*.md                      (the shared documents)
    docs/personas/*.md             (the five personas)
  docs/design/                     (unchanged)
  evals/                           (unchanged)
  Hive-Framework-Description.md
```

- `plugin/` is both the authoritative location of the runtime resources and the directory the native mechanisms distribute. It is not a build output. Each runtime resource exists in one place only.
- The relative structure inside it is preserved, so the existing `../../docs/…` references stay unchanged.
- Agent-specific manifests coexist in `plugin/`, provided verification shows they do not interfere with each other.
- Internal resources stay outside `plugin/`: design records, research findings, evaluation cases, fixtures and results, framework development documentation, future internal skills and maintenance resources.
- Internal resources may reference runtime resources. Runtime resources never depend on internal resources.
- The boundary is functional, not a confidentiality or security boundary. Both agents clone the marketplace repository, so the whole private repository may be physically present on a consuming machine. Three things are kept apart: what is in the installed plugin, what is discovered and used through the plugin mechanism, and what is physically on the machine. This is accepted for current use; no separate catalog repository is introduced.
- The installed plugin contains the license text and attribution notices the applicable licenses require. A license identifier in a manifest is not assumed to replace them. The minimal files are determined at implementation, without a packaging step.

**The move** (deferred until the evaluation session has finished):

- Preserve all runtime content and unrelated uncommitted work.
- Update internal references and evaluation paths that depend on the layout; keep the relative runtime references.
- Update the affected design records (D5, D35, D42, D48) and repository documentation.
- Verify that no runtime resource references anything outside `plugin/`.
- Historical evaluation results are not rewritten. The move alone does not justify rerunning the full evaluation; regression evaluations are run where the distribution change demonstrably affects runtime behavior.

**Why:** both agents install by copying one directory in full and have no exclude mechanism; Claude Code rejects component paths that leave the plugin directory; Codex silently drops symlinks. A second repository would split framework development, and a generated release branch needs packaging infrastructure. Checked on 2026-12-10: no runtime file refers to design records or evaluations, the design records hold one relative link into `skills/`, and two evaluation files reference runtime paths.

### D58 (DIST-3). Skill names without the `hive-` prefix (2026-12-10)

- The registered skill names are the activity names: `explore`, `specify`, `design`, `plan`, `implement`, `fix`, `review`, `close`, `improve`, `next`, `bootstrap`, `migrate`.
- The plugin is named `hive` and provides the Hive identity. The qualified names are `hive:explore`, `hive:specify` and so on, subject to verification of each agent's actual invocation syntax.
- Runtime text refers to another skill unambiguously and without agent-specific invocation syntax, for example "continue with Hive's `design` skill".
- No aliases or wrapper skills are introduced for the previous names.
- Session log file names keep the `hive-` prefix (`hive-specify.log.md`, `archive-hang.hive-fix.log.md`). They live in consuming projects, where no plugin namespace protects them. Session log naming is an artifact convention and need not equal the registered skill name.
- The naming is not optimized for standalone skill distribution.
- D5 is updated to this convention. The rename covers skill directories, frontmatter, runtime references (174 mentions counted on 2026-12-10), evaluation resources and internal documentation, and is carried out together with the repository move. Historical evaluation results are preserved.

**Why (owner's decision):** the invocation syntax affects every future interaction, while the rename is a one-time cost. `hive:specify` is cleaner than `hive:hive-specify`.

### D59 (DIST-4). Installation scope, activation and provisioning (2026-12-10)

- Residual manual installation commands are acceptable. No custom installer is introduced to remove native commands.
- The documented installation procedure must not leave Hive enabled in unrelated projects, and it distinguishes one-time steps per developer or machine from activation steps per project.

- Three concerns are kept apart: installation (where runtime resources are stored), activation (in which projects Hive is available), provisioning (how a developer joining a project obtains the plugin).
- Storage stays managed natively and centrally by the coding agents. Central storage does not imply global activation.
- Project-level activation is the documented default: a project that adopts Hive enables it through the coding agent's native project configuration, committed to the repository. Projects that have not adopted Hive are unaffected and need no opt-out.
- User-level activation remains an optional native capability, not the documented default.
- Committed native configuration (`.claude/settings.json`, `.codex/config.toml`, native marketplace declarations where required) is acceptable. A project configures only the agents it uses. Existing project configuration is never overwritten.
- Provisioning is as automatic as the native mechanisms reasonably permit, within authentication, repository access, approvals and organizational policy.
- Hive introduces no activation configuration, project registration, list of consuming repositories, plugin dependency manager or per-project copies of runtime resources. Skills, shared documents and personas stay independent of how the plugin is installed and activated.
- Organization-level provisioning may be described as an additional benefit; it is never a requirement for ordinary teams.

**Onboarding investigation (2026-12-10).** Tested with a throwaway marketplace repository (plugin in `./plugin`, both agents' manifests, an internal folder outside it), a consuming project that declares it, and an unrelated project. Codex ran in clean homes. Claude Code's session-level tests ran in the owner's real configuration, where the probe marketplace was unknown, because a clean configuration is not logged in; the probe was removed afterwards.

Claude Code 2.1.341:

| Step | Result | Evidence |
| --- | --- | --- |
| Committed `.claude/settings.json` with `extraKnownMarketplaces` and `enabledPlugins`; fresh clone; trust dialog accepted | Marketplace registered and cloned without a further prompt. Plugin not installed | observed; documented |
| What the developer is told | "Plugin … is enabled in project settings but isn't installed — run `claude plugin install <plugin>@<marketplace> --scope project`" | observed |
| Headless start (`-p`) in an untrusted clone | Nothing is provisioned | observed; documented |
| After the one install command | Active in the declaring project; committed settings unchanged; internal folder absent from the installed plugin | observed |
| Unrelated project | Plugin not available | observed |
| `../../docs/…` from the installed plugin, working directory unrelated to the plugin | Resolved to the cache path. Reads denied until a `Read` rule for the cache path was in the project settings; then documents and persona were read and "continue with the framework's `review` skill" led to the plugin skill | observed |
| Bare names | `/specify` reached the plugin skill; `/review` ran Claude Code's built-in review | observed |
| Loading without install | A relative-path plugin of an added git marketplace can be loaded per session with `/reload-plugins` | documented; untested |
| Fully automatic install | Only through managed settings, which also force-enable the plugin in every project | documented |

Codex 0.167.0:

| Step | Result | Evidence |
| --- | --- | --- |
| `marketplace add <git URL> --ref <tag>`, `plugin add` | Installed to the versioned cache; both agents' manifests coexisted in the plugin folder; internal folder absent from the installed plugin, present in the marketplace clone | observed |
| Default after `plugin add` | `[plugins."<id>"] enabled = true` is written to the user configuration: active in every project. No flag installs without enabling | observed |
| Per-project activation | With no user-level entry (or `enabled = false`), `[plugins."<id>"] enabled = true` in a trusted project's `.codex/config.toml` makes the skills available there and nowhere else. An untrusted project's entry is ignored | observed |
| Marketplace and plugin declared only in the project (`[marketplaces.<name>]` in `.codex/config.toml`, or `.agents/plugins/marketplace.json` with a `git-subdir` source) | The CLI commands and a rendered session prompt fetched and installed nothing | observed |
| Automatic install of configured plugins during marketplace refresh | Described in the documentation and present in newer source (triggered from the interactive client), for any plugin with a configuration key | documented; source; what actually happens is under "Established during implementation" |
| Skill run from the installed plugin, sandbox reads of the cache | Works; see "Codex onboarding, verified" under D60 | observed later |
| Managed configuration | Can supply marketplaces and plugin defaults; a workspace-level plugin import is not per project | documented |

Both agents:

- Private-repository authentication was not established by this test. Both cloned `zooper-lib/hive` from clean configurations, but an anonymous `git ls-remote` also succeeds, so the repository is publicly readable and the test proves nothing. Documented (Claude Code) and source (Codex): the system `git` runs non-interactively with the machine's credential helpers and ssh-agent.
- One version per machine per agent in practice: Codex keeps a single active version per plugin (source); Claude Code registers a marketplace per user by name, so two projects declaring different refs under one name would re-fetch back and forth (documented behavior of changed sources). The later tests showed that the installed versions nevertheless stay separate per project.

**What remains manual.** The resulting steps are in [docs/installation.md](../installation.md). Both agents need one or two native commands per developer.

**Version behavior observed while preparing DIST-5 (2026-12-10)**

- Claude Code: `claude plugin install --scope project` declares the marketplace, including its `ref`, in the developer's user settings. Adding the same marketplace name with a different `ref` is refused ("its source doesn't match its extraKnownMarketplaces entry in user or managed settings"). Install records are kept per project, each with its own version and install path, and the cache holds several versions side by side. Whether two projects can stay on different versions was not established.
- Codex: `marketplace upgrade` after changing the `ref` refreshed the marketplace snapshot but left the installed plugin at the old version; running `plugin add` again installed the new version, removed the old one from the cache and wrote the user-level `enabled = true` entry again.
- Claude Code clones marketplaces shallowly; a git server that only offers the dumb HTTP protocol cannot serve one.

### D60 (DIST-5). Versioning and updates (2026-12-10)

**Release identity (approved)**

*Branching and the exclusions below were changed on 2026-12-14 by D74.*

- A release is a Git commit holding the complete, consistent runtime resources, with the same version number in both plugin manifests and a matching tag such as `v1.2.0`.
- `main` holds releases only; framework development happens on other branches. A developer following `main` receives released content.
- Published release tags are immutable: a released version always identifies the same content.
- A release includes its changelog entry and the applicable verification of the runtime resources and plugin manifests.
- No release branch, packaging process, release pipeline or version management infrastructure is introduced.

**Project versions and updates (approved)**

Desired behavior, kept apart from what the native mechanisms can do:

- A team project can declare its intended Hive version.
- Developers on the same project use a consistent version.
- Independent projects choose their update schedules independently. "Every Hive project on a machine uses the same version" is not accepted as a requirement; if the native mechanisms impose it, that is documented as a limitation together with the smallest supported workaround.
- A version mismatch is visible, not silently ignored.
- Updating a project is an explicit decision. Automatic updates are not the default.

Rules:

- Pinning a release tag in the committed native configuration is the preferred approach for teams, where the native mechanisms can enforce it reliably. Following `main` without a pin stays acceptable for projects that do not need strict consistency.
- A marketplace pin is not presented as a guarantee of the installed plugin version unless the installed version is actually verified.
- Changing the pin is an ordinary reviewed repository change. Changing the pin and updating the locally installed plugin are separate operations, and the documented procedure explains both.
- Updating or reinstalling must not leave Hive enabled globally (observed risk in Codex).
- Rollback distinguishes restoring a previous plugin version from restoring project artifacts. Reverting a pin does not undo artifact changes made with a newer Hive version.
- No custom version manager, duplicate plugin registrations, artificial marketplace identities or unsupported configuration manipulation.

How the native mechanisms behave when projects differ in their versions, when the installed version differs from the declared one, and after a pin changes is under "Established during implementation".

**Semantic versioning (approved)**

Versions follow the compatibility of Hive's public framework contract:

- Major: incompatible changes to supported behavior, skill interfaces, specification formats, artifact conventions or other established public contracts.
- Minor: backward-compatible capabilities and extensions.
- Patch: backward-compatible corrections.

Backward compatibility and the continued validity of existing work are different things. A major release may require artifact changes, but that is not its only possible consequence. A minor or patch release may still require attention: correcting a verification or specification integrity rule can show that a change was wrongly considered complete.

**Changelog (approved)**

`CHANGELOG.md` in the Hive repository states for each release the relevant changes and their impact on consuming projects, where applicable: incompatible changes, required artifact adjustments, effects on active changes, changes that warrant renewed review or verification, changed installation or update instructions, manual migration steps.

A team may prefer to adopt an incompatible release between changes; finishing every active change before updating is not a universal requirement.

**Not introduced:** a migration system, version stamps in project artifacts, a Hive version registry, compatibility checks at skill invocation. Native version information, release tags, committed project configuration and the changelog are used where they suffice; further mechanisms need a demonstrated need.

**Codex onboarding, verified (2026-12-10, Codex 0.167.0, isolated logged-in home)**

| Step | Result |
| --- | --- |
| Fresh project with `[marketplaces.<name>]` and `[plugins."<id>"] enabled = true` in `.codex/config.toml`; project trusted; nothing registered on the machine | Nothing provisioned, also not after the plugin screen had loaded |
| One-time per machine: `codex plugin marketplace add <git URL> --ref <tag>` | Marketplace registered in the user configuration; no plugin entry written |
| Next session in the trusted project | Plugin installed into the cache automatically; skills available; no user-level enable entry created |
| Installed skill run with the consuming project as working directory, read-only sandbox | Shared document and persona read from the plugin cache through the relative references; "continue with the framework's `review` skill" led to `probe:review` |
| Unrelated project | Plugin absent |
| `codex plugin add` | Not needed, and harmful to opt-in: it writes `enabled = true` to the user configuration and makes the plugin active everywhere |

Resulting Codex procedure: once per machine, register the marketplace; per project, trust the project. `codex plugin add` is not part of the procedure.

**Cross-project versions, findings so far (2026-12-10)**

- Codex: a project's `[marketplaces.<name>] ref` overrides the machine's registration for sessions in that project. A session in a project asking for v0.2.0 installed and used 0.2.0; a following session in a project on v0.1.0 reinstalled and used 0.1.0. The cache holds one version at a time, so each switch re-provisions. Sequential work on projects with different pins works; sessions running at the same time in projects with different pins interfere, because one session's version is removed while the other installs its own (see D61).
- Claude Code, as far as the commands show it: the marketplace and its `ref` are stored once per developer, a second `ref` under the same name is refused by the CLI, install records are per project and the cache keeps several versions.

### D61 (DIST-6). Read access, protection of installed resources, framework findings (2026-12-10)

**Read access in Claude Code (approved; revised the same day)**

First approved: a skill-level grant, `allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**)` in each skill's frontmatter, conditional on verification. Verification showed that the grant ends with the turn that invokes the skill (see the findings below), so it does not give consistent behavior over a multi-turn activity. It is not introduced.

- Baseline: Claude Code's native permission prompt, which offers to allow reading from the folder for the session.
- Recommended one-time setup per developer and machine: a narrowly scoped, persistent read permission in the developer's own user settings.
  - It uses the developer's actual Claude configuration directory, so relocated configuration directories are covered.
  - Where supported it is scoped to Hive's installed plugin directory across versions, not to one version directory, so an update does not require recreating it.
  - It never covers the whole plugin cache, all installed plugins or the whole configuration directory.
- No skill-level `allowed-tools` grant. No plugin hook at this stage. No hardcoded installation path in committed project configuration.
- The exact native permission configuration is verified and documented, including its behavior across turns, resumed sessions, subagents, unattended execution and plugin updates.
- Principle kept from the first approval: Hive's methodology, procedures, personas and shared instructions stay agent-independent; narrowly scoped metadata that integrates them into one coding agent is acceptable where the same runtime files remain usable by the other supported agents.

**Protection of installed resources (approved)**

- Hive is a development framework, not a filesystem security or sandboxing mechanism. It relies on its responsibility boundaries and on the coding agents' native permission and sandbox mechanisms.
- The installed Hive resources (skills, shared documents, personas, other distributed files) are outside the modification scope of every project-facing Hive activity, not only `improve`. Hive is developed and maintained only in its own source repository. The runtime text states this explicitly where needed; checked when the skills are revised for distribution.
- Physical separation, default sandbox protection and behavioral instructions are not presented as technical write protection. In permissive execution modes the coding agent may still be able to modify the installed resources.
- No write-blocking hooks, deny scripts, filesystem protection or other security infrastructure.

**Framework findings (approved; settles what D11 deferred)**

- When `improve` determines that a problem originates in Hive, it reports this to the user and does not modify the installed framework.
- The report holds what is needed to investigate in Hive's source repository, where applicable: the observed problem, the affected framework resources, evidence and reproduction conditions, the installed Hive version if it can be established, the suspected or established cause. The repository address may be given where useful.
- The user decides whether and how to continue in the Hive repository.
- Nothing is submitted, uploaded or transferred automatically. No feedback channel, integration or findings registry.

**Version isolation between sessions (from the owner's review of DIST-5)**

Hive supports independent and parallel agent sessions; an existing session must never silently combine resources from different Hive versions.

Accepted for the initial distribution, as limitations of the currently verified Codex integration and not as restrictions Hive imposes:

- Projects pinned to different Hive versions can be used one after another.
- Concurrent sessions that require different versions are not supported reliably within one Codex configuration environment.
- The installed Hive version is not updated or switched while another affected session is using it.

It is not a requirement that all projects on a machine use the same Hive version. No custom version manager or other infrastructure works around these limitations.

**Findings on the conditions above (2026-12-10)**

- Claude Code, skill-level grant `allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**)`:
  - A subagent started in the turn that invoked the skill read a plugin document successfully.
  - The grant covers only the turn in which the skill is invoked. A read of a plugin document two turns later was denied in a resumed headless session and produced the permission prompt in a live interactive session ("Yes, allow reading from <plugin>/docs during this session"). The condition "shared documents loaded later in an activity remain readable" is therefore not met. The read-access decision goes back to the owner.
- Codex, two sessions at the same time in projects pinned to different versions: when the second session installed its version, the first session's version directory was removed from the cache. The first session's later reads of its shared document and persona failed with "No such file or directory". The failure is visible and the session did not pick up files of the other version, because the version is part of every path. The same mechanism applies when a plugin is updated while a Codex session is open. Operating constraint as observed: on one machine, Codex sessions in projects that require different Hive versions cannot run at the same time, and Hive is not updated while a Codex session is using it.
- Claude Code 2.1.341, cross-project versions at the configuration level (isolated configuration directory, not logged in, so no skill was run; 2026-12-10):
  - Two projects declaring the same marketplace at v0.1.0 and v0.2.0 each got their own project-scope install record at their own version; the cache held both versions side by side.
  - Starting a session in a project re-registers the marketplace at that project's declared ref; the other project's install record and cached version stay untouched.
  - After a project's pin was changed, a session start neither updated the installed version nor reported the difference. `claude plugin update <plugin>@<marketplace> --scope project`, run in that project after a session start, moved the install to the pinned version; the same command after reverting the pin moved it back.
  - What running sessions do is under "Established during implementation".

#### Probes: read access to the installed plugin in Claude Code (2026-12-10)

Probes with a plugin loaded from a directory outside the project, headless (no one to approve a prompt):

| Mechanism | Result |
| --- | --- |
| Nothing | Every read of plugin files denied, shared documents and files in the skill's own folder alike |
| `Read(~/<config dir>/plugins/cache/<marketplace>/**)` in the project's committed settings | Works; the path depends on where the developer keeps the Claude configuration |
| `allowed-tools: Read(${CLAUDE_PLUGIN_ROOT}/**)` in the skill frontmatter | Denied (the substituted path is read as project-relative) |
| `allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**)` in the skill frontmatter | Works: grants reads inside the plugin directory only, wherever the plugin is stored |
| `allowed-tools: Read` | Works, but grants every read while the skill is active |
| Plugin `PreToolUse` hook that approves reads inside `${CLAUDE_PLUGIN_ROOT}` | Works; needs a script and an agent-specific hook file |

Codex needed no grant: the read-only sandbox allowed reads of the plugin cache.

### D62 (DIST-7). Distribution verification (2026-12-10)

*The exclusion of scripts and CI jobs was narrowed on 2026-12-14 by D74.*

- Distribution verification is separate from the behavioral evaluation of the framework (D12). The evaluations establish how Hive's instructions behave in representative development situations; distribution verification establishes that those instructions are delivered completely and can be used through the native integration mechanisms. Neither replaces the other.
- It is a written checklist with the exact native commands, carried out by hand or by an agent following it, in isolated configuration environments. The checklist is an internal development resource outside `plugin/`.
- No scripts, CI jobs, maintained probe plugins or test harnesses. A small internal automation is introduced only when repeated manual checks prove tedious or error-prone.

**Tier 1: every release, before publication**

- Every runtime file reference resolves within `plugin/`; nothing in `plugin/` refers to anything outside it.
- The required runtime resources are present.
- Each skill's name equals its directory name.
- The versions in both plugin manifests agree with each other and with the release tag.
- The changelog entry exists.
- The plugin manifests and marketplace declarations reference the intended runtime directory, and no internal development resource is included.
- Native plugin validation succeeds for both agents. For Codex, installation into a clean home counts as the validation while no smaller native mechanism exists.
- Where a check needs an actual tag or a native installation, the release candidate or the intended release commit is verified, and the published release is confirmed to correspond to the verified content.

**Tier 2: end to end, per agent, isolated environments, the real repository, the native installation path**

Performed at the initial implementation and whenever a change can affect verified integration behavior: the distribution layout, manifests, onboarding configuration, permission mechanisms, version-management behavior, or relevant native plugin capabilities of a supported agent. Ordinary changes to Hive's methodology do not require repeating it.

- Installed content equals `plugin/` at the release tag; no internal resource included.
- Team onboarding through committed project configuration.
- Project-level activation; Hive absent in a project that has not adopted it.
- Execution of an installed skill with a working directory unrelated to Hive; loading of shared documents and persona definitions.
- Access for independent reviewers and delegated agents.
- Skill discovery and the documented invocation forms. Unqualified invocation is optional where an agent reliably supports only the qualified form.
- Explicit update and rollback following the documented procedure.
- Private-repository authentication, using an actually private repository and the native authentication mechanism. Anonymous access to a public repository is no evidence.
- Read permissions across several turns and resumed sessions; relocated Claude configuration directories; validity of the permission after a plugin update.
- Correct handling when a required installed resource becomes unavailable (DIST-8).
- Version pinning, and mismatches between a project's declaration and the installed version.
- Sequential and concurrent sessions using different Hive versions; concurrent sessions using the same version.
- No unintended global activation after installation, update and rollback.

**Verification records**

Each record states the tested agent versions, the verification environment, the outcomes and known limitations, and distinguishes directly verified behavior, documented but unverified behavior, known limitations and outstanding checks. Records stay proportional; no compatibility database or automated reporting.

### D63 (DIST-8). A required resource that cannot be read (2026-12-10)

A framework integrity rule the distribution work made explicit.

- A Hive activity does not continue as though its required instructions were available when a mandatory shared document or persona definition could not be read. The cause does not matter: missing read permission, missing installed resources, an invalid reference, a plugin version removed during an active session, truncated document output.
- The agent attempts an appropriate non-destructive recovery, such as obtaining the missing permission or reading the remaining content of the document.
- If the resource stays unavailable, the agent reports the problem and suspends the work that depends on it.
- Missing framework instructions are never reconstructed from memory or assumed, and another installed version is never silently substituted.
- No compatibility checker, preflight procedure or runtime mechanism. A concise instruction consistent with the existing document-reading and blocking rules is sufficient.

### D74 (DIST-9). Branching and releases (2026-12-14)

Decided by the owner. Replaces the rule of D60 that `main` holds releases only, and narrows the exclusions of D60 and D62 as stated below.

**Branching: GitHub flow**

- `main` is the development line. It is always in a working state and may hold changes that are not released yet.
- Work happens on short-lived branches started from `main` and merged back into `main` through a pull request. There is no `develop` branch.
- A maintenance branch `release/<major>.<minor>`, started from a release tag, is created only when a correction to an older release is actually needed.

**A release is carried out by the agent, with the `release` skill**

The owner starts it with `/release` in Claude Code and does nothing else but push. The skill is internal, in `.claude/skills/release/`, outside `plugin/`.

- The agent determines the version from what changed since the last release tag, by D60's semantic versioning. Until 1.0.0 an incompatible change raises the minor version. The step to 1.0.0 is a product decision; the agent takes it only when the owner names the version.
- It creates the branch `v<version>` from `main`, writes the version into both plugin manifests, turns `## [Unreleased]` in `CHANGELOG.md` into `## [<version>] - <date>`, adds what the changelog has to say about incompatible changes and their consequences for projects (D60) if it is missing, and updates the version shown in the installation instructions.
- It runs the tests, the Tier 1 checks and the version check on the branch, merges the branch into `main` with a merge commit, deletes the branch and creates the annotated tag `v<version>` on the merge commit, with the changelog section as the tag's message. The branch is deleted before the tag is created, because a branch and a tag of the same name make `git push` ambiguous.
- It does not push. The owner pushes `main` and the tag. After the push, `/release verify` carries out the checks after publication.
- The agent stops without merging when a check fails, when nothing in `plugin/` or the user documentation changed since the last release, and when Tier 2 is due because the integration changed (D62); Tier 2 and the evaluations are not part of the skill.

**Version check**, a test in `tests/distribution/` that runs on the branch and in CI: the newest version section of the changelog is what is released. Both manifests carry that version, it is higher than every tag reachable from the commit, and no `[Unreleased]` section above it holds entries. Before the first release, the changelog has no version section and the manifests carry the intended first version.

**Checks in CI.** On every pull request into `main` and every push to `main`, a workflow runs the tests, the Tier 1 checks that need no coding agent, and the version check. CI creates no tag and no version.

**Protection.** A tag ruleset on `v*` in the repository's GitHub settings forbids updating and deleting tags, so a published tag is never moved (D60). It is set by the owner.

**Implementation.** `.claude/skills/release/SKILL.md`, `tests/distribution/` (the Tier 1 checks that need no coding agent and the version check), `.github/workflows/ci.yml`, and [docs/releasing.md](../releasing.md). No separate release tool: the last release is found with `git describe`, and the agent writes the tag message. Release versions are `X.Y.Z`; pre-release suffixes are not supported until one is needed.

**Following `main` without a pin** gives the latest development state, not a release. It stays documented for trying Hive out; teams pin a tag.

**Changes to earlier decisions**

- D60: "`main` holds releases only" is replaced by the branching above. "No release branch, packaging process, release pipeline or version management infrastructure" now reads: no packaging or build; the release is carried out by the `release` skill and checked in CI.
- D62: "No scripts, CI jobs" no longer applies to the Tier 1 checks that need no coding agent. Probe plugins and test harnesses stay excluded.

**Why:** GitHub flow is the established workflow for a project of this size; a `main` limited to releases forced every branch to wait until it was releasable. The owner wants a release to need nothing from them but the push: choosing the version needs judgment about what changed, which an agent can make from the changelog and the diff and a workflow cannot, so the agent does it and no automation derives or creates a version on its own. Pushing stays with the owner, because it publishes. Tags are created locally by the agent and pushed by the owner, so CI must not create tags as well.

## Established during implementation (2026-12-10)

No decision was changed. These points fill in what the decisions left to the implementation, or correct what the probes had suggested.

**Layout and names**

- One marketplace file, `.claude-plugin/marketplace.json`, serves both agents; Codex reads it as well. No `.agents/plugins/marketplace.json` is needed.
- The marketplace is named `hive` like the plugin, so the plugin is `hive@hive`.
- `plugin/` holds both manifests, `LICENSE`, `skills/` and `docs/`. The license file is a copy of the one at the root, because the installed plugin has to carry it and Codex drops symlinks. No third-party notice is needed: no upstream text was copied (D47).
- The first version is 0.1.0. Until 1.0.0, a minor version may contain incompatible changes, as semantic versioning allows; the changelog names them.
- Runtime text names another skill as "Hive's `specify` skill". Internal records and evaluation cases use `hive:specify`.

**D63, wording and place.** The rule stands in "Read first" of every skill and not in a shared document, because that document may be the one that cannot be read. Reviewers and delegated agents are told the same. The first wording forbade taking the content "from another installed version". In the concurrent-session test the agent then found another copy of the same version elsewhere on the disk and worked from it without saying so. The rule now forbids any other copy or version; repeated, the agent stopped and reported.

**D61, modification scope.** `plugin/docs/artifacts.md`, which all twelve skills read, says that no activity modifies Hive's own files. On Codex, an agent that had read this and the boundary in `improve` still edited the installed `plan` skill when the user told it to. Both texts now say that this holds also when the user asks, and why; three of three repetitions then declined and reported. This is an instruction, not protection.

**D59 and D60, Codex.** The earlier finding that the next session in a trusted project installs the plugin holds for `codex exec` only.

- The interactive client runs its sessions in a background daemon with a version of its own (0.175.0 beside the CLI 0.167.0). A running daemon fetched nothing for a newly configured project, and in a project with another pin it used the cached version without any notice.
- `codex plugin marketplace upgrade hive`, run in the directory of the trusted project, installs exactly the version the project pins and writes no user-level enable entry. It is the documented step for onboarding, updating, rolling back and switching between projects with different pins.
- The marketplace is registered without `--ref`. With a `--ref` equal to the project's pin, a session or an upgrade that happened in an unrelated project first left the snapshot "up to date" and the plugin was never installed in the adopting project. A project that follows `main` writes `ref = "main"` for the same reason.
- When the pinned version cannot be fetched, the cached version is used; `codex exec` shows the failed marketplace update, nothing more.

**D59 and D60, Claude Code.** `claude plugin marketplace add '<url>#<tag>' --scope project` followed by `claude plugin install` or `claude plugin update hive@hive --scope project` covers adoption, onboarding, updating and rolling back, without a session start in between. It keeps other project settings and writes nothing into the user settings. After a changed pin, `plugin update` alone reports "already at the latest version".

- A plugin that the project enables but that is not installed is not announced at the start; the reason stands under `/plugin`, tab "Errors". `claude plugin list` shows one entry per project without naming the project; `--json` does.
- Versions are separate per project. Sessions with 0.1.0 and 0.2.0 ran at the same time, each on its own documents. An activity that was resumed after its project had moved to another version went on reading the documents of the version it had started with. Claude Code marks the version no project uses any more as orphaned (`.orphaned_at`); how long it stays was not examined.

**D61, read permission.** One rule in the user settings, `Read(//<configuration directory>/plugins/cache/hive/hive/**)`, is sufficient. With it no read of Hive's files was denied: unattended, in a resumed session, for reviewers running as subagents, and for a second version without a new rule. A file of another plugin was still refused. Without it, the default mode asks and offers the folder for the session, an unattended run is refused, and auto mode reads without asking. The form with `~` was seen to work in project settings during the design (see "Read access" in the findings); in user settings only the absolute form was tested.

## Open

Nothing. What each verification covered, and what it did not, is stated in [distribution-verification.md](distribution-verification.md).

## Research findings

Versions on the owner's machine: Claude Code 2.1.341, Codex 0.167.0.

### Claude Code

- Skill locations: personal, project, nested, `--add-dir`, plugin (documented).
- A plugin is installed by copying the whole plugin directory to `plugins/cache/<marketplace>/<plugin>/<version>/`; files outside the plugin directory are not copied; no exclude mechanism (documented; layout observed on disk).
- A marketplace entry can point at a subdirectory of the marketplace repository (`"source": "./plugin"`) or at another repository (`github`, `url`, `git-subdir` with `ref` or `sha`) (documented).
- The marketplace repository itself is cloned to `plugins/marketplaces/<name>/` (observed).
- Component paths that leave the plugin directory are rejected (documented). Symlinks inside the same marketplace are dereferenced on install (documented).
- `${CLAUDE_SKILL_DIR}` and `${CLAUDE_PLUGIN_ROOT}` are substituted in skill text (documented). They are Claude-specific and not used by Hive.
- A relative link in a skill body is resolved against the skill's base directory, which the model is given (observed in a probe with `--plugin-dir`; not documented).
- Reading any file outside the working directories needs permission. In headless runs every such read was denied, for the plugin-root document and equally for a file inside the invoked skill's own folder and for files in the plugin cache (observed). This is general plugin behavior, not specific to shared documents.
- Plugin skills are namespaced `/plugin:skill` (documented). The bare name loaded the namespaced skill in a headless probe; whether the resolver or the model matched it is unverified.
- Private repositories use the machine's git credentials; Claude Code never prompts for them (documented).
- `version` in `plugin.json` pins users until it changes; without it the commit SHA is the version. Auto-update is off by default for third-party marketplaces (documented).
- Activation scopes: user, project (`.claude/settings.json`), local (`settings.local.json`) (documented).
- Old cached versions are removed 14 days after an update (documented).
- An Anthropic plugin (`claude-for-manufacturing`) keeps shared files in a plugin-root folder that its skills reference as `../../shared/…` (observed in the repository).

### Codex

- Skill locations: `.agents/skills` from the working directory up to the repository root, `~/.agents/skills`, system (documented); also `$CODEX_HOME/skills` (deprecated) and `.codex/skills` (source).
- Native plugins and marketplaces: `codex plugin marketplace add <path | owner/repo[@ref] | HTTPS or SSH git URL> [--ref] [--sparse]`, `marketplace upgrade`, `plugin add PLUGIN@MARKETPLACE`, `plugin remove` (documented; CLI observed).
- Marketplace files: `.agents/plugins/marketplace.json`, and `.claude-plugin/marketplace.json` as a legacy-compatible format (documented). Hive's single `.claude-plugin/marketplace.json` installs completely (observed later).
- Install copies the plugin root recursively to `~/.codex/plugins/cache/<marketplace>/<plugin>/<version>/` and silently skips symlinks (source; layout observed on disk).
- The loader prompt tells the model to resolve relative paths against the directory of the expanded `SKILL.md` (source). `../../docs/probe.md` from a project-level skill resolved and was readable in the read-only sandbox (observed). Reads from the plugin cache work as well (observed later).
- An OpenAI plugin (`work-pets`) keeps shared documents in a plugin-root `references/` folder that its skills reference as `../../references/…` (observed on disk).
- Plugin skills are namespaced `plugin:skill` (source; not documented).
- Plugin enablement (`[plugins.<id>] enabled`) is merged across configuration layers, including a trusted project's `.codex/config.toml` (source test; not documented).
- One active version per plugin; older cached versions are removed (source).
- Plugins cannot ship native agent definitions (source). Hive does not need this: personas are handed over as text (D7).
- Private-repository authentication for marketplaces is not documented.

### Agent Skills standard and installers

- File references are relative to the skill root; the specification is silent on files outside the skill directory. A skill's name equals its directory name and cannot contain a colon.
- `npx skills`, `gh skill` and Codex's `$skill-installer` copy skill directories only.

### Other frameworks

- Superpowers: one repository, one `skills/` tree, a native manifest per agent; skills are self-contained and name each other.
- BMAD, Compound Engineering: self-contained skills with duplicated shared files; generated distribution repository (BMAD).
- spec-kit, OpenSpec, GSD: a custom CLI copies generated, per-agent files into each project. GSD's former installer was about 11,000 lines, largely per-agent path rewriting.

## Verification list

Superseded by D62 (the tiers) and by [distribution-verification.md](distribution-verification.md).
