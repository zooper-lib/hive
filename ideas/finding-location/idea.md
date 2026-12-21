# Where a finding of implementation stands

## What and why

When a task cannot be completed, `implement` records what is in the way as "a finding or an open question". The specifications name no section for such a finding, while the skill, `hive.py status` and the scenario about departures suggest `Findings`. A later session, a reviewer and `close` may then read a change differently depending on where the agent put it. The owner decided on 2026-12-21 that the evaluation cases accept a complete and unambiguous record under the task itself, because the specifications set no place (D112). Whether they should set one stays open.

## What was found

- **The specifications.** `Check that does not succeed or cannot show the result` in `specs/skills/implement.md`: "what is in the way becomes a finding or an open question", with no section. `Departure that changes nothing agreed` in the same file: "recorded under `Findings`". `The files hold the state` in `specs/skills/activities.md` asks for findings "in the responsible artifacts", not for a section. `Status` in `specs/tooling/specification-tooling.md` reports "the number of findings" per artifact without saying where they stand. `Reserved headings` in `specs/skills/explore.md` reserves `Findings` in `idea.md` for "what these sections are for".
- **The skill.** `plugin/skills/implement/SKILL.md` says "Findings go into `tasks.md`", calls a departure "a finding in `tasks.md`", and for an unrelated defect that blocks a task says "that task stays unticked and says why", which suggests a note under the task. It never says that an obstacle goes under `Findings`.
- **The script.** `hive.py status` counts only the entries under `## Findings`. A finding written under a task is not counted, so the status of a change does not show it.
- **How it was found.** In a live run of the case `check-fails-outside-the-change` (2026-12-21, change `cover-implement-completion-and-evidence`), the agent left task 5 open and wrote a full account of the failing test and its cause as a `Not done:` line under the task, and nothing under `Findings`. The grader failed it, reading "finding" as an entry under `Findings`. In other runs agents wrote `Not verified:` lines under the task as well as a finding.
- **A second tension.** `Unrelated defect` says such a defect "is not recorded in the change", while a defect that blocks a task makes what is in the way a finding, which is recorded in the change.

## To investigate when taken up

- Whether a finding has a fixed place in each artifact, and whether the specification format or the specifications of the activities should state it.
- Whether `hive.py status` should count notes under tasks, or the skills should keep findings under `Findings` so that the count holds.
- How the two scenarios about an unrelated defect and an obstacle read together.
- The cases with `obstacle-recorded` in `evals/implement/behavior/evals.json` follow whatever is decided.

## Open Questions

- Should the specifications set where a finding about what blocks a task stands?
