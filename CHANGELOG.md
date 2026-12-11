# Changelog

All notable changes to Hive, and what they mean for projects that use it.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0, a minor version may contain incompatible changes; they are always named here.

## [Unreleased]

Hive has not been released yet. This is what the first release will contain.

### Added

**Skills**

- `next` shows where your ideas and changes stand, what is blocked, and what you can do next.
- `explore` helps you think an idea through until you can decide whether to pursue it.
- `specify` defines what a change is for, what it covers, and how the software should behave.
- `design` settles the technical decisions for a change and records the reasons. Questions about behavior that come up here go back to `specify` instead of being settled along the way.
- `plan` breaks a change into ordered tasks, each with a way to check that it is done.
- `implement` builds a change and records the evidence that it works.
- `review` has independent reviewers look at a piece of work or a whole change.
- `fix` finds the root cause of a defect, corrects it, and shows that it is corrected.
- `improve` finds out why something went wrong and proposes how to improve your project's documentation or checks. Nothing is applied without your approval.
- `close` merges a finished change into your specifications, or discards a change that will not be built. Knowledge worth keeping is first written into your project's documentation, with your approval.
- `bootstrap` writes specifications for software that already exists, without changing the software.
- `migrate` converts existing specifications from another format.

**Working with Hive**

- Hive discusses with you one question at a time by default, and each answer shapes the next question. Only small, simple questions are asked together.
- You can delegate decisions, one at a time or a whole kind of them. Hive then decides and records what it decided.
- Technical constraints you mention early, while exploring or specifying, are recorded and respected in later steps.
- You can knowingly accept an assumption and carry on. It is recorded as unconfirmed and does not hold up the work.
- Several changes can be in progress at the same time. When one needs another to be finished first, Hive records that and tells you why. When building on another unfinished change is optional, the decision is yours unless you have delegated it.
- Five personas (product owner, customer, architect, developer and tester) look at your work from different professional angles.

**Installation**

- Hive installs as a native plugin for Claude Code and Codex. See the [installation guide](docs/installation.md).
