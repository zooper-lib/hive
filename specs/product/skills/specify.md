# Product definition (specify) [SPEC-8F0J3WCGFZHR]

## Purpose
What Hive's `specify` skill reliably achieves for one change beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: the scope of the change and exactly how the software is expected to behave, as `idea.md` and delta specifications.

## Requirements

### Requirement: Where a product definition starts [REQ-54SY2WFMG7Q3]
The skill SHALL start from an idea, from a description, or from an existing change, and SHALL reuse what is already recorded.

#### Scenario: Idea taken up whole [SCN-8NV5DVFTNHPZ]
- **WHEN** the user names an idea in `ideas/` and all of it is to be built
- **THEN** its folder becomes `changes/<name>/`, with everything it holds

#### Scenario: Idea taken up in part [SCN-SRN7WAEK8AJ4]
- **WHEN** only part of an idea is to be built
- **THEN** the change holds that part, the idea stays in `ideas/` with what concerns the rest, and nothing of the idea is dropped

#### Scenario: Description already covered [SCN-QP2FP07SNCQE]
- **WHEN** the user describes a change that an idea or a pending change already covers
- **THEN** the user is told, and no second folder is created for it without their decision

### Requirement: Behavior is decided by the user [REQ-S4H3J4XNMVBF]
The skill SHALL write as agreed behavior only what the user decided, what the project's established knowledge defines, or what the user delegated, and SHALL put everything else to the user.

#### Scenario: Reading of the request [SCN-V7D65S8P5CM7]
- **WHEN** the request can be read in more than one way that leads to different behavior
- **THEN** the agent says how it reads the request before it builds on that reading, and the reading is agreed only once the user confirms it

#### Scenario: Behavior the request does not state [SCN-N9MT0T495K7Y]
- **WHEN** the definition needs behavior that neither the user nor the project's knowledge has settled
- **THEN** it is put to the user as a proposal or a question, and it stands under `Open Questions` in `idea.md` until it is answered

#### Scenario: Small questions that belong together [SCN-J7A2DEQSK1Z3]
- **WHEN** several small questions concern the same thing, such as the length limits of two fields
- **THEN** they can be asked in one message

#### Scenario: Decision that is discussed alone [SCN-QPF1Y2F02JD9]
- **WHEN** a point is significant or complex, has consequences the user has to weigh, or other points depend on it, and the agent sees no alternative to its own proposal
- **THEN** it is still put as a question of its own and not into a list with other points

#### Scenario: Assumption the user accepts [SCN-M867G04ZE96A]
- **WHEN** the user knowingly builds on something that is not confirmed
- **THEN** it is recorded as unconfirmed and does not hold up the definition

### Requirement: Cases beyond the expected path [REQ-MMKYD6C7G7WY]
The skill SHALL examine each product requirement of the change for the cases beyond its expected path, and each case SHALL end as a scenario, as a stated exclusion, or as an open question.

#### Scenario: Cases examined [SCN-91D8Q3RD9WPP]
- **WHEN** a requirement is defined
- **THEN** it is examined for who may and may not do it, the states it can meet, its limits, how it fails, what happens to what already exists, and which existing behavior it affects that the user did not mention

#### Scenario: Effect on existing behavior [SCN-WMZBP8S293DS]
- **WHEN** the change affects behavior of a living specification that the user did not mention
- **THEN** the effect is raised with the user and is not decided silently

#### Scenario: Case the user leaves out [SCN-MM23N965P5JK]
- **WHEN** the user decides that a case is not part of the change
- **THEN** it is stated under `Exclusions`

### Requirement: Fit with the specifications and the other changes [REQ-VMD1YGN4HE7D]
The skill SHALL produce a definition that fits the living specifications and takes the other pending changes into account.

#### Scenario: Deltas fit [SCN-H2YJM03N4BSK]
- **WHEN** product definition is completed or completed again
- **THEN** the skill has run validation of the deltas against the living specifications with declared prerequisites carried out and checked the full resulting product specifications for completeness and consistency
- **AND** a validation problem can remain only where it is established that resolving it requires solely technical work, the user is told and that work is recorded for Hive's `design` skill in `design.md` as Decision that belongs to another activity [SCN-4RT0RSDQTPTF] requires
- **AND** uncertainty about that distinction or any gap in the product check keeps product definition open

#### Scenario: Problem of form and problem of meaning [SCN-6Z3K21HDSM73]
- **WHEN** validation reports a problem
- **THEN** an unambiguous mistake of form is corrected directly, and a problem whose correction depends on which behavior is meant is put to the user

#### Scenario: Conflict with another pending change [SCN-E2VPTYX5KW15]
- **WHEN** the change contradicts another pending change, whether for the same specification or another
- **THEN** the conflict is recorded in the `idea.md` of both changes and is the user's to resolve

#### Scenario: Dependency [SCN-FG6HY828AAH2]
- **WHEN** what is agreed cannot hold without the behavior of another pending change
- **THEN** the dependency is declared, at the operation that builds on the other change or, where no operation shows it, under `Depends on` in `idea.md`
- **AND** a dependency that would be a new decision is declared only once the user has made that decision

#### Scenario: Existing behavior that is not specified [SCN-9QMCB8G7XSTV]
- **WHEN** the change modifies existing behavior that no living specification describes
- **THEN** writing that behavior down first, as a change of its own this one depends on, is recommended to the user

#### Scenario: Product result shown for inspection only [SCN-YCF89G71WHQH]
- **WHEN** validation fails and the tooling shows the resulting product specifications for inspection only, as Problems that leave the product specifications untouched [SCN-SN4ASMXBZT1C] says, such as where removing a product element leaves a technical reference without a target
- **THEN** the skill checks that entire result as Deltas fit [SCN-H2YJM03N4BSK] requires, including the effects of the removal
- **AND** what is shown is neither a projected state nor a successful validation, and neither that it is shown nor a technical reference establishes by itself that every outstanding problem is technical
- **AND** a result the tooling withholds excuses no part of the check: neither the unchanged specification nor the operations alone suffice, and product definition stays open until the entire result is checked

### Requirement: Behavior and nothing else [REQ-E2PAGCEX953B]
The skill SHALL keep technical decisions out of the product definition and SHALL record the constraints that are already established.

#### Scenario: Technical decision [SCN-R7CAZJ5H50ZB]
- **WHEN** a point concerns how the behavior is built
- **THEN** it is not decided here and is not written into `idea.md` or a delta

#### Scenario: Established constraint [SCN-YJ9ZKAX62JPC]
- **WHEN** the user or the project's knowledge states a constraint that later work has to respect, a technical one included
- **THEN** `idea.md` records it with its established reach so later work can rely on it without asking again
- **AND** where a technical delta is needed, the skill hands that work to design as Who writes specifications [SCN-A5SHAW35PERS] requires and records any questions about permanence or scope in `design.md` as Decision that belongs to another activity [SCN-4RT0RSDQTPTF] requires

### Requirement: Effort in proportion to the change [REQ-X827YBQNY89Z]
The skill SHALL spend effort in proportion to what the change leaves undecided.

#### Scenario: Change without a behavioral change [SCN-38HFZN7JNF38]
- **WHEN** a change only restores or preserves established product behavior
- **THEN** it gets no product delta, and `idea.md` names the living specifications that define the behavior, where there are any
- **AND** where technical requirements have to change, Hive's `design` skill is needed even if every technical choice is settled, as Who writes specifications [SCN-A5SHAW35PERS] says

#### Scenario: Small change [SCN-9G7FTY5JX5AX]
- **WHEN** a change concerns one specification and the request and the project's knowledge settle its behavior except for straightforward points
- **THEN** the definition can be written in one pass and be complete after one confirmation by the user

#### Scenario: One confirmation is not a limit [SCN-VHV7PJ5T9M8S]
- **WHEN** the user wants to discuss a point, or a point turns out to need discussion
- **THEN** it is discussed, however small the change is

#### Scenario: Change that turns out larger [SCN-4H7C95YXW690]
- **WHEN** the work on a change that looked small meets a decision with real alternatives, a further specification, or another pending change
- **THEN** the definition continues with that question, and nothing is settled silently to keep it small

### Requirement: Professional perspectives [REQ-Z40998YDW1YP]
The skill SHALL be conducted by Priya, the product owner, with Cora and Tilda as her usual colleagues, and SHALL examine what the change is worth and where it ends, whether the behavior works for the people who use it, and the cases beyond the expected path throughout the work.

#### Scenario: Perspectives in the method [SCN-834XGZ9SN2P8]
- **WHEN** a product definition is developed
- **THEN** what the change is worth and where it ends, whether the behavior works for the people who use it, and the cases beyond the expected path are examined throughout the work, and no persona is confined to particular steps

#### Scenario: Priya leads [SCN-MK1Q7H4VMFMC]
- **WHEN** the activity starts
- **THEN** it is conducted by Priya, and Cora and Tilda are the colleagues whose definitions are read with hers

#### Scenario: Question worked on before it is put [SCN-ATTERK78YTHR]
- **WHEN** a question that needs a discussion of its own is about to be put to the user
- **THEN** it has been examined for what is really being decided, for who is in the situation and what they go through with each alternative, and for the case that breaks an alternative
- **AND** the user gets the question and the alternatives as they stand after that, each change told as the contribution of whoever made it, with the reason

#### Scenario: Objection to what the user stated [SCN-FAG66E038ET7]
- **WHEN** the request states a behavior, and a colleague has an objection to it from what the people affected go through
- **THEN** the reading of the request says so with the reason, as that colleague's view, without pressing it
- **AND** what the user stated remains their decision

### Requirement: Completion [REQ-4T9K7Q2MMZBG]
The skill SHALL call a product definition complete only when all product decisions are settled, the resulting product specifications hold all and only the agreed product intent for the change and the checks in Deltas fit [SCN-H2YJM03N4BSK] have succeeded.

#### Scenario: Complete definition [SCN-M90G31E6MSJ8]
- **WHEN** `Scope` and `Exclusions` are stated, every product requirement was examined for its cases, every agreed product behavior is in a delta or a living specification, no product delta holds behavior that was not agreed, Deltas fit [SCN-H2YJM03N4BSK] is satisfied and no product question is open
- **THEN** `None` is written under `Open Questions` in `idea.md`, even where technical work remains in `design.md`

#### Scenario: Agreed behavior that the deltas lack [SCN-1DA13YQXCDNZ]
- **WHEN** agreed product intent is missing from both the deltas and the living specifications
- **THEN** the definition is incomplete, whatever `Open Questions` says

#### Scenario: What the user is told [SCN-JD1PNQ15WVBK]
- **WHEN** the definition is complete
- **THEN** the user is told how the software will behave, what was decided on their behalf, what is excluded, and which activity comes next and why

### Requirement: Definition reopened after later work [REQ-5HQBHAECCB4E]
The skill SHALL, when a decision changes behavior that later work rests on, identify that work and reopen only what the decision invalidates.

#### Scenario: Decision after the change was built in part [SCN-F7RHC5BPWTNJ]
- **WHEN** a product decision changes what `design.md`, technical deltas, `tasks.md`, implemented work or recorded evidence rests on
- **THEN** a question is recorded where something has to be decided and any technical delta needing revision is handed back to design, even if its references still resolve
- **AND** only the tasks and evidence that no longer hold are reopened, everything else stays as it is and nothing is redesigned or replanned here

### Requirement: Formats in the skill [REQ-WWWM4S9CPYNE]
The skill SHALL hold the format of what it writes on its usual path.

#### Scenario: Change started from a description [SCN-ANE7BRG7SZTY]
- **WHEN** the user describes a change that has no folder and that touches no other pending change
- **THEN** the format of `idea.md` and of a delta is taken from the templates in the skill, and no other document is read for it
