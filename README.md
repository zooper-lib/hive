# Hive

Hive is a framework for intent-driven software development with AI coding agents, with specification-driven development at its core. It runs in **Claude Code** and **Codex**.

Software development is moving away from being centered on code. AI coding agents increasingly take over the translation of human intent into source code. As producing code gets easier, the difficult part moves elsewhere: understanding the actual need, deciding how the software should behave, making informed decisions, and establishing whether the result solves the problem it was meant to solve.

Hive is built for that part. It covers the development of software from the first idea through product discovery, behavioral specification, technical design, planning, implementation and verification to continuous improvement, and it keeps the specifications as the lasting, authoritative description of how the software is meant to behave.

Hive is deliberately lightweight. It is a coherent set of skills, shared rules and personas that your coding agent loads as a native plugin, and it keeps all of its work as Markdown files in your repository. It adds no service or account of its own. One small script does the mechanical work on specifications. It needs Python 3.8 or later. Without it you can explore, discuss and draft, but a change to specifications cannot be finished.

**Get started:** [Installation](#installation) · [Quick start](#quick-start)

## Contents

- [Why Hive](#why-hive)
- [Specifications as the foundation](#specifications-as-the-foundation)
- [Principles](#principles)
- [Who Hive is for](#who-hive-is-for)
- [How Hive works](#how-hive-works)
- [Personas](#personas)
- [Installation](#installation)
- [Quick start](#quick-start)
- [Skills](#skills)
- [Project artifacts](#project-artifacts)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

## Why Hive

Asking a coding agent to "build X" produces code quickly. What the request leaves unresolved still has to be decided: what happens in the unusual cases, who is allowed to do what, how the new behavior fits what already exists. Without a process, such decisions can be made implicitly during coding and remain recorded nowhere except in the code.

Hive combines the speed and accessibility of AI-assisted development with established engineering practice:

- **Deliberate product decisions.** What the software should do, and why, is settled before it is built.
- **Considered technical design.** Significant technical decisions are made explicitly, with their reasons, in proportion to their consequences.
- **Verification as part of the work.** Completion rests on evidence rather than on an agent's statement that it is finished.
- **Preserved knowledge.** What was agreed outlives the conversation in which it was agreed, and the project learns from its own mistakes.

Hive is not a no-code platform, not a vibe-coding tool, and not a replacement for engineering expertise. Technical expertise stays valuable; Hive lets you apply it where it matters without requiring every participant to read or write code. It also does not guarantee correct, secure or production-ready software. It provides a disciplined process whose results you can inspect and check.

## Specifications as the foundation

Hive keeps three things apart:

| | Answers | Lives in |
| --- | --- | --- |
| **Intent** | What do we want to achieve, and why? | The idea behind a change |
| **Specification** | How must the software behave? | Readable, technology-independent requirements and scenarios |
| **Implementation** | How is that behavior realized with a particular technology? | Source code |

A specification looks like this:

```markdown
### Requirement: Club deletion [REQ-4F8N2R6D7W3K]
The system SHALL allow only an owner of a club to delete it, and only while it is archived.

#### Scenario: Owner deletes an archived club [SCN-9T2H6V0QKX5B]
- **GIVEN** an `Archived` club
- **WHEN** an owner of the club deletes it
- **THEN** the club is deleted

#### Scenario: Owner tries to delete an active club [SCN-M3C8Y1ZP7J4A]
- **WHEN** an owner of the club tries to delete an `Active` club
- **THEN** the deletion is refused
- **AND** the club stays `Active`

#### Scenario: Member who is not an owner tries to delete a club [SCN-0W5EGR2S8NDT]
- **GIVEN** an `Archived` club
- **WHEN** a member who is not an owner of the club tries to delete it
- **THEN** the deletion is refused
- **AND** the club stays `Archived`
```

The code in brackets is an [ID](#names-can-change-ids-do-not). Hive adds it; you can read past it.

The source code remains essential: it is the executable implementation. It should not be the only place where the knowledge about the business behavior exists. Keeping that knowledge in specifications means:

- **Behavior can be discussed without reading code.** A product owner, a customer or a new team member can understand and review what the software is meant to do.
- **The understanding of the software outlasts its implementation.** Product specifications say nothing about classes, storage or frameworks, so they stay valid when the implementation, the technology stack, the team or the AI provider changes. Sufficiently complete specifications allow the same business behavior to be implemented again in another language, with another architecture, or by another coding agent. They do not by themselves reproduce an identical system: architecture, infrastructure and technical characteristics need technical knowledge of their own.
- **The agreed specifications are authoritative.** Code can contain defects, and a specification can turn out to be incomplete or wrong. Either way the difference is resolved deliberately: the implementation is corrected, or the specification is changed through a decision of its own. A specification is not rewritten merely to make an incorrect implementation look right.

### Living specifications and deltas

Many approaches write a specification per feature and leave it behind once the feature is built, where it goes out of date. Hive maintains **living specifications**: one evolving description of the agreed behavior of the whole software.

A change does not edit them directly. It carries **delta specifications**, which state what the change adds, modifies or removes. While the change is being defined and built, the deltas are a proposal that can be discussed and refined, and the implementation in progress intentionally follows them rather than the living specifications. When the change is built and verified, its deltas are consolidated into the living specifications and the change itself is removed. The next change starts from the updated description.

Where a delta changes something, it holds the text as it was before beside the text as it will be. You see both when you review it. It also protects your work when several changes are in progress: if somebody has changed the same rule in the meantime, Hive notices, shows you what the change expected and what holds now, and asks what you want, also when both seem to fit together.

Not every change has a delta. A purely technical change, such as a refactoring, or the correction of a defect leaves the agreed behavior as it is.

### Names can change, IDs do not

Every specification, requirement and scenario has an ID at the end of its heading. You can rename a requirement or move a file, and everything that refers to it still finds it. Hive gives the IDs and never changes them, and it checks that none is missing, used twice or refers to nothing. When Hive talks to you, it calls things by their name.

Copy a requirement by hand and its ID comes along, so that two requirements have the same one. Hive reports that. Remove the ID from the copy, and Hive gives it a new one when you ask for it.

### How specifications are organized

A product specification covers one subject of your product and holds the requirements that define it. The subject can be something the software offers, such as booking a room. It can just as well be a business concept, a process, the life of an order from placement to delivery, or something that holds everywhere, such as accessibility or how long personal data is kept.

You do not have to plan an organization. Hive sets nothing up and asks nothing about it when you start. A young project has a few files, and directories appear when they help to find something:

```text
specs/
  product/
    orders.md
    orders/
      fulfillment.md
    payments/
      refunds.md
    accessibility.md
  technical/
```

- **There are two collections.** `specs/product/` holds what your software provides, does and guarantees. `specs/technical/` holds the lasting technical requirements, such as that offline notes are stored in SQLite. The first folder below `specs/` is all that tells them apart. Hive works within both. `specify` writes the product specifications, and `design` writes a technical requirement where you decide that a technical decision is to bind later work as well. Binding technical rules you already have in agent instructions, guides or decision records belong there too, and `migrate` brings them in. Until you have one, there is no `technical/` folder.
- **Requirements apply beyond the change that wrote them.** A rule about all emails also applies to an email that is added a year later. Hive looks for the requirements that apply to a piece of work, also where the change does not name them, keeps to them, and shows that the result meets them. If the work cannot keep to one, you are asked. Software that does not meet a requirement, a technical one included, has a defect, and `fix` corrects it.
- **The title and the purpose say what a specification covers.** Hive starts from them when it looks for what applies. If you write a specification by hand, name its subject there: "What every email has to say" helps more than "Good communication".
- **A new rule goes where its subject is.** If a specification already covers the subject, the rule is added there. If none does, a new one is created. Hive mentions a new place when it means something to you, and asks only when several places make sense and the choice matters.
- **When a specification outgrows its place, new subjects settle beside it.** In the example, `orders.md` came first. Fulfillment became a subject of its own and got its file in `orders/`, while `orders.md` stayed where it was. Hive does not move, split or merge existing specifications. Their size alone is no reason to divide them.
- **A rule has one home.** Where several parts of the software depend on the same rule, such as a retention period, it is defined once, and the others refer to it. A change to the rule is then made in one place.
- **The structure follows your product, not your code.** Directories are there for finding things. They need not match modules, services or teams.
- **Your conventions win inside each collection.** State your own convention for names or directories in your project's agent instructions, or in a document they refer to, and Hive follows it. If your specifications already follow a clear structure, new ones fit into it.

### Why a requirement exists

A requirement says what the software must do. It does not say what would be lost if somebody changed it. Where the reason is worth keeping, a requirement can carry a rationale:

```markdown
### Requirement: Order cancellation
The system SHALL allow a customer to cancel an order within 30 minutes of placing it.

**Rationale:** Customers need an opportunity to correct an accidental purchase before the order is processed.
```

In intent-driven development, code can be written again at any time, and so can a requirement. What is hard to recover is the intent. Suppose that a year later somebody wants to cut the 30 minutes to 5 because the warehouse has become faster. Without the rationale, that is a number to change. With it, whoever makes the change, a person or a coding agent, sees what the number protects and can ask whether 5 minutes are enough to notice a mistake. The intent is there when it is needed, long after the conversation in which it was agreed.

- **Write one when the reason will matter to whoever changes the requirement next:** what a limit protects, why an obvious simplification was not chosen, which promise stands behind a rule.
- **Leave it out when the reason is not known, or when it would only repeat the requirement.** Most requirements explain themselves. Hive does not invent a reason, does not derive one from existing code, and does not press you for one.
- **A rationale explains and does not bind.** Only the requirement and its scenarios say what the software has to do. If a reason contains something the software must do, that becomes a requirement of its own, or a question for you.
- **It does not stand in the way of a change.** When a change goes against a rationale, Hive tells you before writing it down. You decide, and the rationale is then replaced or removed.
- **It is not a history.** Why something is being changed now belongs to the change and goes away with it.

The format, including the conventions for names and directories, is defined in [specification-format.md](plugin/docs/specification-format.md).

## Principles

### You decide how far you are involved

Hive is designed equally for people who want to concentrate almost entirely on intent and business behavior and for people who want full technical control. There is no beginner, expert or autonomous mode.

- **Delegation is a first-class choice.** You can delegate a single decision or a whole kind of decisions, for example ordinary technical decisions. Within that delegation the agent decides on its own and records what it decided, without asking you to confirm each one. This is as much for an experienced engineer who does not want to be asked about routine matters as for someone without a technical background.
- **Depth is available wherever you want it.** An architect or developer can take part in every technical decision, down to names and data structures.
- **Hive challenges, it does not only execute.** The skills are written to question assumptions, point out ambiguities and contradictions, and offer alternatives, rather than to agree with whatever is proposed.
- **Decisions, delegations and assumptions are kept apart.** A question is resolved by the project's existing knowledge, by your decision, or by a decision you delegated. An unconfirmed assumption that materially affects the outcome is to be recorded as an open question, and the work that depends on it waits. An assumption you knowingly accept as a basis is recorded as an unvalidated hypothesis and does not block.

### Evidence, in proportion

- **Verification belongs to every activity.** Each skill that produces a work product checks it before calling it complete. Implemented work is marked done only when its check was carried out and succeeded, with the evidence recorded. This holds for a small change without a task list as well.
- **What is known is told apart from what is assumed.** What an activity states as fact is to rest on something it looked at, and its source is named where a decision depends on it. A guess is said as one, and does not replace a check that is due.
- **The check fits the work.** It may be a test run, a build, a manual check or an inspection.
- **Invalidated work is reopened.** When a later decision invalidates earlier work or its evidence, that work is revisited rather than left standing.
- **Effort follows the change.** A small correction does not go through what a new product needs. Activities that a change does not need are left out.

### Knowledge lives in the project, not in the conversation

- **Focused sessions.** A whole feature in one ever-growing conversation accumulates context that is no longer relevant and depends on a history nobody else can see. Hive's activities are designed to run in separate sessions.
- **Durable artifacts.** Decisions, open questions and progress are written into the project's artifacts as they emerge. They are the common foundation across people, sessions and coding agents: a fresh session, a colleague, or the other supported coding agent can continue from them.
- **Temporary session logs.** An unfinished activity can keep its working context, such as alternatives already ruled out, in a session log. The log is deleted when the activity completes and never becomes documentation.

### The project improves with experience

Hive does not only implement changes. Its `improve` skill looks for the root cause behind a mistake, a misunderstanding, a repeated correction or a failed check. Depending on that cause it proposes a correction to the project's own guides, conventions, architecture documentation, agent instructions or automated checks, or concludes that no change is justified. Nothing is applied without your approval, and no separate collection of lessons or bug logs is kept. The corrected knowledge serves the whole project: the people working on it now, those who join later, and every later session.

### Agent and technology independence

- **Your project's rules apply.** Hive discovers, respects and follows the project's existing knowledge. It prescribes no architecture, programming language, technology stack, coding convention or documentation structure beyond its own artifacts.
- **Portable project knowledge.** The artifacts remain understandable and useful without Hive and without the coding agent that produced them. See [Project artifacts](#project-artifacts).
- **One framework, native integrations.** Hive's methodology and resources do not depend on a particular coding agent. Claude Code and Codex are the currently supported integrations and use the same skills, rules and personas; other coding agents are not supported at present. Hive does not replace the coding agent, which has its own requirements.

## Who Hive is for

Hive is designed for collaboration between people with different responsibilities, and equally for one person who holds all of them.

- **Teams.** A product owner can establish the behavior, an architect design the solution, and developers implement it. They do not need to share a conversation, a session or a coding agent. The version-controlled artifacts are the handover, so the work can happen asynchronously.
- **Product owners and people without a technical background.** You define and review behavior in plain language, without designing the implementation.
- **Architects and developers.** You work from defined behavior instead of inventing missing requirements while coding.
- **Individuals.** You take every responsibility yourself, with the [personas](#personas) helping you see what each role would see.

Several changes can be in progress at the same time. Hive's activities are designed to identify and account for dependencies between them, overlaps on the same specification, conflicting behavior, and assumptions that have become outdated. Running several coding-agent sessions at the same time is a separate matter and subject to what the coding agent's plugin management supports; see the [known limitations](docs/installation.md#known-limitations).

Hive supports the development process. It is not a project management system, issue tracker or sprint planning tool, and it holds no priorities or schedules.

## How Hive works

Development with Hive consists of activities, each provided by a skill with a responsibility of its own: behavior is decided in `specify`, technical decisions are made in `design`, the order of the work is set in `plan`. They are not phases that a change passes through once, in a fixed order. You invoke the skill, or your coding agent selects the fitting one from your request. There is no automatic workflow: no skill starts another one. When an activity completes, it tells you what can come next, and you decide.

A change usually moves forward through the activities, and back to an earlier one whenever new knowledge requires it:

```mermaid
flowchart LR
    explore --> specify --> design --> plan --> implement --> close
    design -. question about behavior .-> specify
    plan -. missing technical decision .-> design
    implement -. gap in the behavior .-> specify
```

`review` and `improve` can be used at any point along the way. What each skill does is described under [Skills](#skills), and why a change moves back under [Moving between activities](#moving-between-activities).

The order is typical, not required:

- **Each activity stands on its own.** You pick the one that fits the situation. If you already know what you want, you begin with `specify`. A developer can begin with `design` on behavior someone else defined.
- **Not every change needs every activity.** A change may need no technical design or no task list, and the skills say so.
- **Closing has two outcomes.** A change that is built and verified is consolidated: its deltas, where it has any, become part of the living specifications. A change that will not be built is discarded, and nothing is merged.
- **Lasting knowledge is carried over.** The artifacts of a change are temporary. A technical decision that later work has to keep becomes a technical requirement while the change is designed, and is merged into `specs/technical/` with it. If one is missing when the change is to be closed, the change goes back to `design`. Other knowledge that later work will need, such as why a significant decision was made or an assumption that is still in force, is written into the project's own documentation, with your approval, before the change is closed.

Hive is used for new software, new features, defect correction, refactoring and other technical changes, and existing software:

- **Defects.** `fix` corrects software that departs from its established expected behavior, whether that expectation comes from a specification or from the project's other knowledge, as with a technical defect. A correction that needs a new decision about behavior, a significant technical decision or a change to a technical requirement is handed over as a regular change.
- **Existing software without specifications** does not have to be specified before you adopt Hive. `bootstrap` writes down existing behavior for the whole project, for selected areas, or step by step for the behavior you are about to change. Such a change is closed once it is shown that the software keeps to each rule everywhere the rule holds.
- **Existing specifications** in another format are converted by `migrate` without changing their meaning. What cannot be converted faithfully without a new decision is put to you or left unconverted, not interpreted. Binding technical rules in documents such as agent instructions, guides and decision records are moved into `specs/technical/` in the same way, also in a project that already uses Hive. The [guide to migration](docs/user-guide/skills/migrate.md) explains what to expect.
- **Hive files from an earlier version** are brought into the present format by `upgrade`, which only adds IDs and changes no wording. You start it yourself, after an update of Hive or a merge of older files, and approve what it will change.

### Moving between activities

Hive is not a waterfall process. Working on a change produces knowledge that was not available before. Technical design may reveal a product decision nobody had noticed. Planning or implementation may show that a technical decision is missing, or that the specifications leave a case open. Going back is intended: it is how understanding grows while software is built, not an exceptional recovery, and not a sign that the earlier activity failed.

- **A question goes to the activity responsible for it.** A question about behavior is answered through `specify`, a technical one through `design`. The activity that came across it records it as an open question in the responsible artifact. It does not decide the question itself, and the question is not settled in code.
- **Going back does not mean starting over.** Only the affected decision is revisited, together with what rests on it: design decisions, tasks, built work and evidence. Everything else stands.
- **A question blocks what depends on it.** The work that needs the answer waits. Work that demonstrably does not depend on it can go on, so an open question does not necessarily stop the whole change.
- **The artifacts carry the work across.** Decisions, open questions and progress are in the project's artifacts, not in a conversation. Going back can therefore happen in a new session, by another person or with the other coding agent, and the work continues from where the artifacts say it stands.

Hive gives every activity a clear responsibility and every question a clear place. It does not prescribe the route a change takes.

### Independent review

`review` is an optional addition to the checks each activity performs, not a replacement for them. Reviewers receive the work and what it must agree with, and nothing of the discussion that produced it, each from the perspective of a persona. A fresh context and a different perspective make it more likely that a problem is noticed which the original discussion had come to take for granted; they do not make a review infallible. Where the coding agent cannot start a separate agent, the review runs in the current session, and you are told that it was not independent.

## Personas

A persona is a reusable professional identity: a role with its own responsibilities, expertise, priorities, communication style and principles. Personas exist so that one problem is examined from several professional angles. A product question looks different to the people who will use the software, the person who has to build it and the person who has to show that it works.

| Persona | Role | Perspective |
| --- | --- | --- |
| **Priya** | Product Owner | What the software should do and why; precise rules; a controlled scope |
| **Cora** | Customer | The people the software is for, whether they use it, pay for it or are affected by it, and whether it solves a problem they actually have |
| **Anders** | Architect | Structure, boundaries, long-term consequences, security and other non-functional properties |
| **Diego** | Developer | Code that is correct, simple and consistent with the project |
| **Tilda** | Tester | The cases beyond the expected path, and evidence that could have failed |

A persona is not a coding agent. The persona defines a perspective; the coding agent, or a subagent it starts, provides the execution. Personas contribute in different ways:

- **Leading.** One persona leads an activity, and the coding agent works from its perspective. Some activities deliberately have no lead.
- **Discussing.** Several personas take part in one conversation, voiced by the same agent so that they can react to each other. They are structured professional perspectives, not separate models or separate reasoning contexts.
- **Reviewing independently.** A persona assesses finished work in a separate agent with a fresh context, as described under [Independent review](#independent-review).
- **Delegated work.** A bounded piece of work, such as an implementation task, can be handed to a subagent where the coding agent supports it. Its result is checked before it counts.

In all of them, a persona's priorities shape how it approaches a question and do not fix the answer. Personas change their view on evidence, do not agree or disagree for the sake of it, and speak only when they have something relevant to add. They advise; the decisions stay with you. You can ask for any persona, ask for a broader discussion, or exclude one.

The definitions are in [plugin/docs/personas/](plugin/docs/personas/). How the personas work together in an activity is stated in each skill.

## Installation

Hive is installed as a native plugin of your coding agent. The recommended way is to enable it per project: the project's committed configuration declares that it uses Hive and in which version, and your other projects are not affected.

In the commands below, replace `<version>` with a release tag such as `v1.2.3`. The releases are listed in [CHANGELOG.md](CHANGELOG.md).

The committed configuration declares the version; each team member still installs it on their own machine, and again after the project moves to another version. Do not rely on the coding agent to point out a difference between the declared and the installed version. The commands that list the plugin, below, show what is installed.

### Claude Code

To adopt Hive, run in the root of the project's repository:

```bash
claude plugin marketplace add 'https://github.com/zooper-lib/hive.git#<version>' --scope project
claude plugin install hive@hive --scope project
```

Commit the changed `.claude/settings.json` and restart Claude Code if it was running.

To join a project that already uses Hive, run the same two commands in your clone, with the version from the project's `.claude/settings.json`. They change nothing in the repository.

`claude plugin list --json` shows the installed version of `hive@hive` for each project.

Hive's skills read the persona definitions and a few reference documents from the plugin's folder, which lies outside your project, so Claude Code asks for permission to read them. You can confirm the prompt or [allow it permanently](docs/installation.md#allow-claude-code-to-read-hives-files).

### Codex

Once per machine:

```bash
codex plugin marketplace add https://github.com/zooper-lib/hive.git
```

To adopt Hive, add this to `.codex/config.toml` in the root of the project's repository and commit it:

```toml
[marketplaces.hive]
source_type = "git"
source = "https://github.com/zooper-lib/hive.git"
ref = "<version>"

[plugins."hive@hive"]
enabled = true
```

Then, and also to join a project that already uses Hive:

1. Start Codex in the project, trust the project when asked, and quit again.
2. In the project's directory, run:

   ```bash
   codex plugin marketplace upgrade hive
   ```

`codex plugin list` shows `hive@hive` as installed and enabled, with its version.

Codex keeps one version of a plugin per machine. Projects that declare different versions of Hive can be used one after another, with the upgrade command run in the project you switch to, but not in sessions at the same time. Do not update Hive while a Codex session is using it.

### Further details

[docs/installation.md](docs/installation.md) is the complete guide: private repositories, updating and rolling back, using Hive in all your projects, removing it, and the [known limitations](docs/installation.md#known-limitations).

## Quick start

Invoke a skill by its full name, followed by what you want in your own words.

Claude Code:

```text
/hive:explore I'd like members to be able to pause their membership
```

Codex:

```text
$hive:explore I'd like members to be able to pause their membership
```

Short names such as `/review` or `/plan` may belong to your coding agent or to another plugin.

| Your situation | Start with |
| --- | --- |
| A new thought you are not sure about yet | `explore` |
| A change you want made | `specify` |
| Something that should already work does not | `fix` |
| Existing software without specifications | `specify` and `fix` as usual; `bootstrap` for the behavior you are about to change, or for a whole area |
| Specifications in another format, for example OpenSpec, or binding technical rules in your documents | `migrate` |
| Hive files written with an earlier version of Hive | `upgrade` |
| Work in progress, or you are unsure | `next` |

## Skills

| Skill | Purpose |
| --- | --- |
| `next` | Reports where the ideas and changes stand, what is blocked, and what can be done next. It changes nothing |
| `explore` | Explores an idea until you can decide whether to pursue it |
| `specify` | Defines what a change is for, what it covers, and how the software behaves |
| `design` | Establishes the technical decisions for a change, with their reasons, and writes down those that are to bind later work as technical requirements |
| `plan` | Turns a change into ordered tasks, each with how it is verified |
| `implement` | Builds a change and verifies the work with evidence |
| `review` | Has independent reviewers assess a work product or a whole change |
| `improve` | Finds the root cause behind a finding and, where justified and approved, improves the project's knowledge or checks |
| `close` | Consolidates a built and verified change into the living specifications, or discards a change that will not be built |
| `fix` | Finds the root cause of a defect, corrects it, and shows that it is corrected |
| `bootstrap` | Writes down the behavior of existing software as specifications, without changing the software |
| `migrate` | Converts existing specifications from another format, and binding technical rules from your documents, into Hive's specifications |
| `upgrade` | Brings your project's Hive files into the format of the installed version, without changing what they say |

## Project artifacts

Hive creates three directories at the root of the repository when they are first needed:

| Directory | Holds |
| --- | --- |
| `ideas/` | Ideas being explored |
| `changes/` | Changes being specified, designed and built |
| `specs/product/` | The living product specifications: the authoritative, agreed behavior of the software |
| `specs/technical/` | The living technical specifications: lasting technical requirements, written with `design` or brought in by `migrate` |

A change is a folder that holds, as far as the change needs them:

| File | Holds |
| --- | --- |
| `idea.md` | What the change is for, its scope and exclusions, and open questions about behavior |
| `specs/product/…` | The delta specifications, at the path of the specification each one changes |
| `design.md` | The technical decisions with their reasons, and open technical questions |
| `tasks.md` | The tasks, how each is verified, and the evidence |

What to know about them:

- **They belong to your project.** They are ordinary Markdown under your version control, not tied to Hive or to an AI provider. They can be read, reviewed and maintained by people and by other tools, and they stay when Hive is removed. Hive keeps no database and no hidden state.
- **Open questions block what depends on them.** `idea.md`, `design.md` and `tasks.md` each have an `Open Questions` section; specifications have none. An open question blocks the work that depends on its answer, not necessarily the whole change. The activity responsible for the question is not complete until it is resolved. `None` records that the final review left no known question open. It does not prove that nothing was missed, so later activities check for themselves what they rely on.
- **Progress is read from the artifacts.** There is no status field and no status registry that could contradict the contents. This is how `next` can report where things stand.
- **Finished changes are not archived.** The folder of a closed change is deleted. Its history is in Git, as far as the work was committed.
- **Session logs** of unfinished activities appear as `*.log.md` files next to the artifacts. While specifications are being migrated, a folder whose name ends in `.hive-migrate` stands in `changes/` as well. It is temporary.
- **Hive's own files are not part of the project.** The skills are instructed never to modify the installed framework, also not at your request; this is an instruction, not a technical protection. When the cause of a problem lies in Hive, `improve` prepares a report instead.

Each skill states the details for the files it works on.

## Documentation

| Document | Content |
| --- | --- |
| [docs/installation.md](docs/installation.md) | Installing, updating, rolling back and removing Hive |
| [docs/user-guide/skills/migrate.md](docs/user-guide/skills/migrate.md) | Migrating existing specifications and technical rules from documents, also after an interruption |
| [CHANGELOG.md](CHANGELOG.md) | What changed in each release and what it means for projects that use Hive. Hive uses [semantic versioning](https://semver.org) |
| [plugin/docs/](plugin/docs/) | What the skills read when they need it: the persona definitions, the specification format, the session log, debugging, and how an investigation is delegated |
| [plugin/skills/](plugin/skills/) | The skills themselves |
| [Hive-Framework-Description.md](Hive-Framework-Description.md) | The vision and conceptual foundation |
| [docs/design/](docs/design/) | The design decisions and their reasons |
| [docs/research/](docs/research/README.md) | What was investigated while developing Hive, what was found and what did not work |

## Contributing

The installed plugin is exactly the [`plugin/`](plugin/) directory. Everything else in this repository, including the design records, the research and the [evaluation cases](evals/), is for developing Hive and is not installed.

If Hive behaves wrongly in your project, bring the report that `improve` prepares to this repository, the only place where Hive is changed.

## License

[MIT](LICENSE)
