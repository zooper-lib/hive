# Defect resolution (fix) [SPEC-Y1JVG56W3KD7]

## Purpose
What Hive's `fix` skill reliably achieves for one defect beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: the root cause, the correction at the cause, and evidence that the defect is gone and nothing else changed, without a change folder; or, where the correction needs a decision, a change that holds everything the investigation found.

## Requirements

### Requirement: A defect is corrected only against established behavior [REQ-Y70DC8QB0C3H]
The skill SHALL establish what is expected of the software, its behavior or a technical property that a living requirement states, before it corrects anything, and SHALL hand the defect over as a regular change as soon as the correction needs a decision.

#### Scenario: Expected behavior established [SCN-VXB93K4M7Z1S]
- **WHEN** the living specifications, the project's knowledge, or the nature of the failure (a crash, a leak, a deadlock, an error handled wrongly) establish what is expected
- **THEN** the defect is corrected here, whether or not a specification states the behavior

#### Scenario: Expected behavior unclear, or the correction changes specified behavior [SCN-NWR2V3FBP488]
- **WHEN** the expected business behavior needs clarification or a decision, the correction would change specified behavior or a living technical requirement, a significant technical decision is needed, or the complexity, risks or dependencies call for design or planning of their own
- **THEN** nothing is corrected, and the defect is handed over as a change as soon as that is clear, also before the cause is established

#### Scenario: Size decides nothing [SCN-JT7KFHG2WA94]
- **WHEN** the correction is small or large
- **THEN** the number of files, lines or steps does not decide whether it is corrected here

#### Scenario: Failure that belongs to a change being built [SCN-VD5KC5CGX9RG]
- **WHEN** the failure belongs to a change that is still being implemented
- **THEN** it is handled in that implementation and not as a defect

#### Scenario: Departure from a living technical requirement [SCN-AFZ747W4GP3C]
- **WHEN** the software departs from a living technical requirement
- **THEN** that is a defect as a departure from established behavior is: the requirement establishes what is expected, and the departure is corrected here under the same conditions
- **AND** what reproduces it is a check that shows the departure, one that can be run or, where none can, an inspection, as Verification by inspection [SCN-6JXZQGEVSZGE] says

### Requirement: No correction before the cause is known [REQ-X3WFDDDM84RY]
The skill SHALL reproduce the failure, establish its cause, and correct it where it starts.

#### Scenario: Reproduction [SCN-8X08AQ5THTNB]
- **WHEN** a defect is investigated
- **THEN** a check is built that fails because of this defect and not a different one nearby, and it is seen to fail

#### Scenario: Failure that cannot be reproduced [SCN-YK48ZG3G3728]
- **WHEN** the failure cannot be reproduced
- **THEN** the user is told what was tried and what is missing, and conclusions drawn without a reproduction are stated as less certain

#### Scenario: Cause [SCN-3HN4GTX9T5CM]
- **WHEN** a cause is named
- **THEN** it explains why the failure happens under exactly these conditions and not under others, and a change made to see whether the symptom goes away is treated as an experiment and undone

#### Scenario: Correction [SCN-K923RYSE6B6K]
- **WHEN** the cause is known
- **THEN** the correction is made where the failure starts and not where it shows, and the same cause is looked for in other places

#### Scenario: Corrections that keep failing [SCN-KGVT453EFFAJ]
- **WHEN** several corrections in a row have failed
- **THEN** the work stops and this is put to the user before another attempt

### Requirement: The correction is shown by evidence [REQ-SR92FJX8P6BC]
The skill SHALL call a defect corrected only when the original reproduction no longer fails and the surrounding behavior is shown to be unchanged.

#### Scenario: Regression test [SCN-2BKNYKVPY5C4]
- **WHEN** a regression test is practical
- **THEN** it is written first, seen to fail because of the defect, and passes after the correction

#### Scenario: Surrounding behavior [SCN-GFZX8QXE3543]
- **WHEN** the correction is made
- **THEN** the checks that cover the surrounding behavior are run

#### Scenario: No automated reproduction [SCN-87XY4SV1Q1ZV]
- **WHEN** an automated reproduction is impractical
- **THEN** another suitable check is used, and what it leaves uncertain is said

#### Scenario: The tester's side [SCN-AS69B2Q9KZH6]
- **WHEN** the reproduction, the stated cause or the evidence is about to be relied on
- **THEN** it has been examined from the tester's side, and the user is told where that changed something

### Requirement: Pending changes are respected and followed up [REQ-TRW3SWM1RS84]
The skill SHALL not build behavior that so far exists only in a pending change, and SHALL follow its correction into the pending changes it affects.

#### Scenario: Behavior that exists only in a delta [SCN-FCG07J8461P9]
- **WHEN** a pending change describes the reported behavior as future behavior
- **THEN** the correction restores what is established today and does not implement the delta

#### Scenario: Correction alters what a pending change rests on [SCN-96HZT7Q9PAJ4]
- **WHEN** the correction alters something a pending change assumes, has implemented or has verified
- **THEN** the tasks and evidence that demonstrably no longer hold are reopened in that change, a question is recorded where something has to be decided again, everything else stays, and the user is told

### Requirement: Result without an artifact, or a handover that loses nothing [REQ-07G3W0ZYF97R]
The skill SHALL leave no change folder for a defect corrected here, and SHALL hand over a defect that becomes a change with the whole investigation.

#### Scenario: Corrected here [SCN-RZ6EA1JHMPVH]
- **WHEN** the defect is corrected
- **THEN** the report holds the root cause, the correction, the evidence with what was observed, what was not verified, and what was reopened in pending changes, the living specifications are unchanged, and no log is left

#### Scenario: Handed over [SCN-9NCY6M49RY6S]
- **WHEN** the defect becomes a regular change
- **THEN** a change that already covers it receives the results, or a new `idea.md` states the defect, why it was not corrected directly, the investigation as far as it got, and each open behavioral question, without `None`, without a delta that decides the behavior, and with every change already made to the code accounted for
- **AND** the question is put to the user without being answered, and Hive's `specify` skill is recommended

#### Scenario: Something worth improving [SCN-PHYV4NG8QWY6]
- **WHEN** the investigation shows a guide that would have prevented the defect or a check that should have caught it
- **THEN** the user is told, and Hive's `improve` skill is recommended
