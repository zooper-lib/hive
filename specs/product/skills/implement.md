# Implementation (implement) [SPEC-W6YJMQ3KM33D]

## Purpose
What Hive's `implement` skill reliably achieves for one change beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: the code and the tests of the change, built from its tasks, its specifications and its design, with every task shown to be done by evidence that was actually obtained.

## Requirements

### Requirement: Implementation builds only on what is settled [REQ-C3BTD0W5DGJ7]
The skill SHALL establish at every start, also when implementation is continued, that what it builds on is complete and still fits, and SHALL build nothing that depends on an open question.

#### Scenario: Open question [SCN-5P2TP5DVJGZC]
- **WHEN** `idea.md`, `design.md` or `tasks.md` of the change has an open question
- **THEN** work that depends on it is not done, the user is told which question is open and which skill resolves it, and work that demonstrably does not depend on it may be done

#### Scenario: Delta that no longer fits [SCN-PKMQ8NBKNABC]
- **WHEN** a delta no longer fits the specifications it targets
- **THEN** nothing is built on it, and the problem goes back by what needs resolving as Delta that no longer fits in technical design [SCN-98Q1YN719Y3J] says
- **AND** the question goes under `Open Questions` in `idea.md` for product intent or `design.md` for technical intent, and Hive's `specify` or `design` skill respectively is recommended

#### Scenario: Specification that moved around the delta [SCN-PFAXKK1ZMCTQ]
- **WHEN** the delta still fits, and the Git history shows that a living specification it targets or the delta of a prerequisite changed since it was written
- **THEN** what changed is read before the delta is built on

#### Scenario: Prerequisite [SCN-CGQVCZ3B12JB]
- **WHEN** the change depends on another change
- **THEN** implementation starts only when that change is built and verified according to its own files, whether or not it is consolidated, and waits otherwise

#### Scenario: No design or no plan [SCN-DYXJHSJMKV5Z]
- **WHEN** the change has no `design.md` or no `tasks.md`
- **THEN** design can be skipped only as Change that needs no design [SCN-30PXWRD1BWYZ] allows, and a missing technical decision goes to `design.md`
- **AND** a trivial step can be built without a plan, and work that is more than a trivial step gets a plan first

#### Scenario: Work that is continued [SCN-3KRV7WXDHHM6]
- **WHEN** implementation was begun earlier
- **THEN** where it stands is read from the ticked tasks, the findings, `Reopened:` lines and the code as it is, uncommitted work included, completed work is not repeated, and recorded evidence stays valid unless something relevant has changed

### Requirement: The behavior built is the specified behavior [REQ-F8RRN4SV8FHE]
The skill SHALL build what the specifications state with the change carried out, and SHALL compare each task and what it refers to with them before building it.

#### Scenario: Behavior stated only by a task, the design or the idea [SCN-SKZT1J1W08Z6]
- **WHEN** a task, `design.md` or `idea.md` states business behavior that the specifications do not hold or contradict, also when it is worded as a technical step
- **THEN** it is not built, the question goes under `Open Questions` in `idea.md`, the task stays unticked, and Hive's `specify` skill is recommended

#### Scenario: Rule agreed in the idea and missing from the delta [SCN-EGH19874TMZS]
- **WHEN** `Scope` in `idea.md` or a task states a rule, such as a refusal, a condition or how exactly something has to match, and no requirement or scenario holds it
- **THEN** the rule is not built from there, also when a wording in a requirement could be read to include it: the question goes under `Open Questions` in `idea.md`, and no task whose work includes the rule is ticked

#### Scenario: Technical statement that is not behavior [SCN-7EQHSWBY6JCF]
- **WHEN** a change without a delta states where code lives, what a module may do, or a date
- **THEN** that alone requires no product delta, and a technical choice confined to this change needs no technical delta
- **AND** a missing technical requirement goes back to design as Technical work missing from a regular change [SCN-9RE325SN5SRN] says

#### Scenario: Technical decision that is missing or does not hold [SCN-2J3H9HN3E3V0]
- **WHEN** building needs a significant technical decision nothing records, or evidence contradicts a hypothesis a decision rests on
- **THEN** the question goes under `Open Questions` in `design.md`, which is created for it if the change has none, the decision is not rewritten and nothing is built in its place, and Hive's `design` skill is recommended
- **AND** a ticked task that carries the decision out, or whose evidence was obtained under the hypothesis, is reopened, and tasks the question does not touch stay as they are

#### Scenario: Ordinary detail [SCN-8AGTCHDA1TM9]
- **WHEN** a point changes neither agreed behavior nor a technical decision
- **THEN** it is settled where it comes up and is not put to the user

### Requirement: A task is done when its check succeeded [REQ-BN4MDNDHEZ9W]
The skill SHALL tick a task only after the check its `Verify:` line names was carried out completely and succeeded and the task's result is shown, by that check or by a further check added beside it, and SHALL record what was run, when, and what was observed.

#### Scenario: Check carried out [SCN-84KW2Z6SN06X]
- **WHEN** a task is built
- **THEN** its check is carried out completely, the result is read, and only on success the box is ticked and an `Evidence:` line added

#### Scenario: Check that does not succeed or cannot show the result [SCN-D3MWTJBRFA3M]
- **WHEN** the check fails, is partial or cannot be run, or it succeeds and cannot show what the task should achieve
- **THEN** the task is not ticked on it, no other check takes the place of the named one, and what is in the way becomes a finding or an open question
- **AND** the task stays unticked, unless the check succeeded and a further check is added as `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] allows
- **AND** what is in the way is an open question where it needs a decision, and otherwise a finding that stands under the task itself, or under `Findings` with an unambiguous reference to the task
- **AND** the record makes clear what prevents the task from being completed, and keeps a cause that is established apart from what is not known, as `What is known, how it is known and what remains uncertain` [REQ-5QS9328CZXZ8] requires of what is recorded

#### Scenario: Failure whose cause is not evident [SCN-30GRQE50NR4S]
- **WHEN** a check fails or something behaves unexpectedly and the cause is not evident
- **THEN** the cause is established before anything is corrected

#### Scenario: Earlier work invalidated [SCN-2790HN5GR9DZ]
- **WHEN** a correction or a later task makes the evidence of a ticked task doubtful
- **THEN** that task is unticked with a `Reopened:` line and verified again

#### Scenario: Delegated task [SCN-R3D6PV0WPCJF]
- **WHEN** a task is handed to a subagent
- **THEN** its report is not taken as evidence: the result is inspected and the check is carried out before the task is ticked

#### Scenario: Change without tasks [SCN-2ZJ76P69YE97]
- **WHEN** a trivial change is built without `tasks.md`
- **THEN** its evidence goes under `Verification` in `idea.md`, and a `Reopened:` line there is replaced by the new evidence

#### Scenario: Further check beside one that cannot show the result [SCN-S2MKF795EYKV]
- **GIVEN** the check a task's `Verify:` line names was carried out completely and succeeded, and it cannot show what the task should achieve
- **WHEN** the developer adds a further check that expects what a requirement or scenario of the specifications states for this task, or a technical decision that was recorded before the task was built
- **THEN** the `Verify:` line stays as it is, and so does a test or script it names that existed before the task: neither is changed or removed
- **AND** the further check is named under the task beside it, so that whoever verifies the task again carries out both, and the task is ticked once the further check was shown to detect the missing result, as `Further check shown to detect the missing result` [SCN-RNGSXX0QNRPK] says, and both were then carried out completely and succeeded
- **AND** the evidence says what was run, when and what was observed for each of the two
- **AND** which check could not show the result, why, and what was added is recorded under `Findings` when it happens, as `Departures and additions are recorded when they happen` [REQ-3Q2KFVZ5RAA1] requires, and the user is told when the result is reported

#### Scenario: Further check that would need a decision [SCN-E45FRTD242NP]
- **WHEN** showing the result needs an expectation that no requirement, scenario or recorded technical decision holds, or a significant technical decision nothing records
- **THEN** no check is added for it and the task stays unticked, and the question goes back as `Behavior stated only by a task, the design or the idea` [SCN-SKZT1J1W08Z6] and `Technical decision that is missing or does not hold` [SCN-2J3H9HN3E3V0] say
- **AND** what the code does as it was built establishes no such expectation, as `Evidence is not authority` [SCN-6X1VT8Z9ED8N] says, and neither does a sentence the developer added to an artifact while building

#### Scenario: Further check shown to detect the missing result [SCN-RNGSXX0QNRPK]
- **WHEN** a further check is added as `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] allows
- **THEN** the task is ticked only after that check was seen to fail on a state of the code in which the agreed result is missing, and for that reason
- **AND** a failure of that check which was already observed and meets this is enough, and no further failure is brought about
- **AND** where a failure has to be brought about, neither existing work nor an unrelated change is put at risk
- **AND** where no such failure can be shown, the task stays unticked
- **AND** the evidence says what was run, when and what was observed for the failure as well

#### Scenario: Reopened line on a task [SCN-HK2PX3C0147Q]
- **WHEN** a task has a `Reopened:` line, also when its box is ticked and it has an `Evidence:` line as well
- **THEN** work or verification of that task is outstanding: the task does not count as done, and an `Evidence:` line beside the `Reopened:` line does not show it to be done
- **AND** while the line stands, the implementation is not complete and the change is not built and verified
- **AND** the task counts as done again only as `Reopened task verified again` [SCN-90JYC1683G0J] says

#### Scenario: Reopened task verified again [SCN-90JYC1683G0J]
- **GIVEN** a task with a `Reopened:` line
- **WHEN** what is outstanding was done, and every check the task names was then carried out completely and succeeded
- **THEN** the box is ticked, and the task has one `Evidence:` line, which stands in place of the `Reopened:` line and of an `Evidence:` line that stood beside it
- **AND** that line says what was run, when and what was observed, as for every task, and with it what had reopened the task since it was last verified
- **AND** no earlier reopening is listed, and no `Reopened:` line is left on the task
- **AND** until then the `Reopened:` line stays on the task

#### Scenario: Completed task whose verification cannot show its result [SCN-TZ6J35ZJDSXK]
- **GIVEN** a ticked task of the change
- **WHEN** it is shown during implementation that the verification of the task, taken as a whole, cannot show a result that was agreed for it: one that a requirement or scenario of the specifications states for this task, or a technical decision that was recorded before the task was built
- **THEN** the task is reopened before the work goes on: it is unticked with a `Reopened:` line that says which result its verification cannot show
- **AND** from there it is a task whose check cannot show the result: `Check that does not succeed or cannot show the result` [SCN-D3MWTJBRFA3M], `Further check beside one that cannot show the result` [SCN-S2MKF795EYKV] and `Reopened task verified again` [SCN-90JYC1683G0J] apply to it
- **AND** the verification taken as a whole is the check the `Verify:` line names together with every further check already named under the task: a named check that is not enough by itself does not reopen the task when such a further check covers what it leaves out
- **AND** a test that could be improved, a weakness that is only supposed, and an expectation that no requirement, scenario or recorded technical decision holds reopen no task
- **AND** completed tasks do not have to be gone through in search of such a gap, and neither do tests of the project that no task of the change names

### Requirement: Departures and additions are recorded when they happen [REQ-3Q2KFVZ5RAA1]
The skill SHALL record what was built differently from the specifications, the design or the tasks, and SHALL not let the change grow silently.

#### Scenario: Departure that changes nothing agreed [SCN-0905S93QMAGB]
- **WHEN** something is built differently and neither agreed behavior nor a technical decision changes
- **THEN** it is recorded under `Findings` when it happens: what was done, why, and what it affects

#### Scenario: Work the plan does not contain [SCN-QKMR8KDNMZGC]
- **WHEN** a necessary step is missing from the plan and needs no new decision
- **THEN** it is added as a task with its `Verify:` line and noted as a departure from the plan

#### Scenario: Unrelated defect [SCN-P4TVR13FNVPJ]
- **WHEN** an existing defect comes to light that has nothing to do with the change
- **THEN** it is not corrected, correcting it does not become part of the change, and the user is told in the report with Hive's `fix` skill as the activity that fits
- **AND** where it stands in the way of no task, it is not recorded in the change
- **AND** where it stands in the way of a task, that task stays unticked and what the defect means for the task is recorded, as `Check that does not succeed or cannot show the result` [SCN-D3MWTJBRFA3M] says

### Requirement: Completion and report [REQ-2ASCV5XDKR2D]
The skill SHALL call the implementation complete only when every task is ticked with evidence that still holds and no blocking question is open, and SHALL tell the user what was verified and what was not.

#### Scenario: Complete [SCN-TSMAD6RRVXWA]
- **WHEN** every task is ticked, the verification of the whole included, the evidence still holds, nothing temporary is left in the code, and no question is open
- **THEN** the user is told what was built, what was verified and how, what no check exercised, which evidence was obtained in this session and which earlier, and the choices the developer made that somebody else will meet, and Hive's `close` skill is recommended
- **AND** the user is told when a prerequisite still has to be consolidated first

#### Scenario: Not complete [SCN-KJ1ACK5HPDS5]
- **WHEN** a question was sent back, a task is unticked, or a task has a `Reopened:` line, as `Reopened line on a task` [SCN-HK2PX3C0147Q] says
- **THEN** the final task is not ticked as the proof of the whole change, and the change is not presented as built

#### Scenario: What the lead says [SCN-WJCDHDMAXH9Q]
- **WHEN** the result is reported
- **THEN** the developer says what turned out harder than planned and where the implementation departs from plan or design, where there is something to say
