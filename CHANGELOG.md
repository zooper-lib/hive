# Changelog

All notable changes to Hive are documented in this file. Each entry says what changed and, where it matters, what it means for projects that use Hive: incompatible changes, artifacts that have to be adjusted, effects on changes in progress, work that should be reviewed or verified again, and changed installation steps.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0, a minor version may contain incompatible changes; they are always named here.

## [Unreleased]

### Changed

- Established constraints, accepted hypotheses, and blocking versus completion are clarified (D64). A technical constraint the user has already established is recorded during exploration and product definition and is given for later activities. `close` writes lasting knowledge that only the change holds into the project's documentation, with approval, before it deletes the change. An assumption the user knowingly accepts is recorded as an unvalidated hypothesis and no longer has to stand as an open question. No artifact has to be adjusted. The rules are defined in `docs/questioning.md` (constraints and hypotheses) and `docs/knowledge-discovery.md` (lasting knowledge); `docs/artifacts.md` says where each is recorded.
- `design` no longer settles behavior that comes up during technical design (D54, clarified). A wording of the specifications that can be read in more than one way, and who may use an operation the design adds, go back to product definition also when the user answers on the spot.
- `close` keeps findings and lasting knowledge apart: a gap in the project's documentation that was recorded as a finding is not made a condition for closing.

## [0.1.0] - 2026-12-10

First release.

### Added

- Twelve skills: `next`, `explore`, `specify`, `design`, `plan`, `implement`, `review`, `improve`, `close`, `fix`, `bootstrap`, `migrate`.
- Eight shared documents and five personas.
- Native plugins for Claude Code and Codex.

[0.1.0]: https://github.com/zooper-lib/hive/releases/tag/v0.1.0
