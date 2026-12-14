# Implementation planning (plan)

## Purpose
What Hive's `plan` skill reliably achieves for one change beyond what `specs/skills/activities.md` requires of every activity: tasks that a fresh session can carry out, in order, each with a check that could fail, covering every requirement and every technical decision of the change, as `tasks.md`.

## ADDED Requirements

### Requirement: Planning starts from settled behavior and settled decisions
The skill SHALL plan only on behavior and technical decisions that are settled, and SHALL establish that for itself at every start.

#### Scenario: Open question in an earlier artifact
- **WHEN** `idea.md`, or `design.md` where the change has one, has an open question
- **THEN** no task that depends on it is planned, the user is told which question is open, and the skill that resolves it is recommended

#### Scenario: No design and none needed
- **WHEN** the change has no `design.md`, and the project's guides, its conventions and the code as it is settle how it is built
- **THEN** it is planned without a design, and no design is asked for as a precaution

#### Scenario: Technical decision nobody made
- **WHEN** building the change needs a significant technical decision that nothing records
- **THEN** the question goes under `Open Questions` in `design.md`, which is created for it if the change has none, the user is told, and no task states its answer
- **AND** tasks are written only for work that everything settled already covers; a task that adds an operation, a path or stored data nothing settles waits with the decision

#### Scenario: Behavior the specifications do not hold
- **WHEN** `idea.md`, `design.md` or a task that would be needed states behavior that the specifications do not hold, in one point or in several
- **THEN** each such point goes under `Open Questions` in `idea.md` as a question of its own, and no task makes up for it, also not as a test
- **AND** tasks are written only for what demonstrably does not depend on it, and the plan says which parts wait

#### Scenario: Design compared with the specifications
- **WHEN** the change has a `design.md`
- **THEN** each of its decisions is compared with the specifications before the first task is written, whatever its `Open Questions` say

#### Scenario: Prerequisite that is not built
- **WHEN** the change depends on another pending change
- **THEN** it can be planned on what the prerequisite will provide, and the user is told what has to be built or closed first

### Requirement: The plan covers the change
The skill SHALL plan all of the work the change needs: every requirement and scenario, every decision in `design.md`, and the verification of each behavior and of the whole.

#### Scenario: Coverage
- **WHEN** the plan is complete
- **THEN** every requirement and scenario of the change and every decision in `design.md` is carried out by at least one task, and the verification of the whole change is planned as tasks of its own

#### Scenario: Code that differs from what the design assumed
- **WHEN** the code as it is differs from what `design.md` assumes
- **THEN** the plan follows the code where that needs no new decision and records the difference as a finding, and a difference that needs a decision goes back to `design.md`

#### Scenario: Change that needs no plan
- **WHEN** building and verifying the change is a trivial step
- **THEN** the user is told so, and no `tasks.md` is written

### Requirement: Tasks can be carried out without the conversation
The skill SHALL write tasks that somebody who took no part in the discussion can carry out in a fresh session.

#### Scenario: Task
- **WHEN** a task is written
- **THEN** it says what is to be done, points to the specification, decision or guide it carries out instead of repeating it, and is small enough to be completed and verified on its own

#### Scenario: Order
- **WHEN** tasks depend on each other
- **THEN** each stands after the ones it needs

#### Scenario: Ordinary detail
- **WHEN** a point changes neither agreed behavior nor a technical decision
- **THEN** it is settled in the plan or left to implementation, and it is not put to the user

### Requirement: Every task has a check that could fail
The skill SHALL give every task a check that shows this task's result and would fail if the task were not done or done wrongly.

#### Scenario: Check examined before it is written
- **WHEN** a `Verify:` line is written
- **THEN** it has been examined from the tester's side for whether it would pass without the task, and it names a check that can be run where one exists

#### Scenario: Weak check found
- **WHEN** that examination replaces a check or adds a task
- **THEN** the user is told so as the tester's contribution when the plan is reported, where it matters for what they can rely on

### Requirement: Planning does not carry out the work
The skill SHALL change no code, tick no task and record no evidence.

#### Scenario: Plan that is complete
- **WHEN** the plan is complete
- **THEN** every box is unticked unless a task was done earlier and its evidence still holds, and `None` under `Open Questions` in `tasks.md` says nothing about any task being done

#### Scenario: Plan reopened after work was done
- **WHEN** a plan is continued after tasks were ticked
- **THEN** ticked tasks and their evidence stay as they are unless what they rest on has changed
