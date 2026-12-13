# Product definition (specify)

## Purpose
What Hive's `specify` skill reliably achieves for one change, and how it deals with the user while doing so: the scope of the change and exactly how the software is expected to behave, as `idea.md` and delta specifications.

## Requirements

### Requirement: Carried out from the skill
The skill SHALL be complete for its main path, so that a product definition can be started and finished without reading another document first, except the definitions of the persona who leads it and of her two usual colleagues.

#### Scenario: Change started from a description
- **WHEN** the user describes a change that has no folder and that touches no other pending change
- **THEN** the product definition is developed and completed with the skill, the definitions of the personas who take part and the project's own files as the only things read
- **AND** the format of `idea.md` and of a delta is taken from the templates in the skill

#### Scenario: Path that is rarely needed
- **WHEN** the work reaches a path the skill only names, such as taking up part of an idea or a conflict with another change
- **THEN** the reference for that path is read at that point, and not before

### Requirement: Where a product definition starts
The skill SHALL start from an idea, from a description, or from an existing change, and SHALL reuse what is already recorded.

#### Scenario: Idea taken up whole
- **WHEN** the user names an idea in `ideas/` and all of it is to be built
- **THEN** its folder becomes `changes/<name>/`, with everything it holds

#### Scenario: Idea taken up in part
- **WHEN** only part of an idea is to be built
- **THEN** the change holds that part, the idea stays in `ideas/` with what concerns the rest, and nothing of the idea is dropped

#### Scenario: Existing change continued
- **WHEN** the user names a change in `changes/`
- **THEN** the work continues from what its files say, and nothing that is already answered there is asked again

#### Scenario: Description already covered
- **WHEN** the user describes a change that an idea or a pending change already covers
- **THEN** the user is told, and no second folder is created for it without their decision

### Requirement: Behavior is decided by the user
The skill SHALL write as agreed behavior only what the user decided, what the project's established knowledge defines, or what the user delegated, and SHALL put everything else to the user.

#### Scenario: Reading of the request
- **WHEN** the request can be read in more than one way that leads to different behavior
- **THEN** the agent says how it reads the request before it builds on that reading, and the reading is agreed only once the user confirms it

#### Scenario: Behavior the request does not state
- **WHEN** the definition needs behavior that neither the user nor the project's knowledge has settled
- **THEN** it is put to the user as a proposal or a question, and it stands under `Open Questions` in `idea.md` until it is answered

#### Scenario: Proposals confirmed together
- **WHEN** the agent proposes several points that are straightforward, easy to understand and of small consequence, and none of them decides another
- **THEN** they can be put as one numbered list with the reason for each, and the user can confirm all of them or change single ones in one answer

#### Scenario: Small questions that belong together
- **WHEN** several small questions concern the same thing, such as the length limits of two fields
- **THEN** they can be asked in one message

#### Scenario: Decision that is discussed alone
- **WHEN** a point is significant or complex, has consequences the user has to weigh, or other points depend on it
- **THEN** it is put as a question of its own, with the alternatives, what each means, and a recommendation where one can be given
- **AND** it is not put into a list with other points, whether or not the agent sees an alternative

#### Scenario: Agreement that is unclear
- **WHEN** the user's answer does not show which of several points it agrees to
- **THEN** only what it clearly covers is taken as decided, and the rest is asked again

#### Scenario: Delegation
- **WHEN** the user leaves a decision or a kind of decision to Hive
- **THEN** the agent decides within what was delegated, records what it decided, and tells the user the decisions that matter when the activity completes

#### Scenario: Assumption the user accepts
- **WHEN** the user knowingly builds on something that is not confirmed
- **THEN** it is recorded as unconfirmed and does not hold up the definition

#### Scenario: Investigation before a question
- **WHEN** a question can be answered from the living specifications, the project's documents or the code
- **THEN** it is answered from there and is not put to the user

### Requirement: Cases beyond the expected path
The skill SHALL examine each requirement of the change for the cases beyond its expected path, and each case SHALL end as a scenario, as a stated exclusion, or as an open question.

#### Scenario: Cases examined
- **WHEN** a requirement is defined
- **THEN** it is examined for who may and may not do it, the states it can meet, its limits, how it fails, what happens to what already exists, and which existing behavior it affects that the user did not mention

#### Scenario: Effect on existing behavior
- **WHEN** the change affects behavior of a living specification that the user did not mention
- **THEN** the effect is raised with the user and is not decided silently

#### Scenario: Case the user leaves out
- **WHEN** the user decides that a case is not part of the change
- **THEN** it is stated under `Exclusions`

### Requirement: Fit with the specifications and the other changes
The skill SHALL produce a definition that fits the living specifications and takes the other pending changes into account.

#### Scenario: Deltas fit
- **WHEN** the product definition is complete
- **THEN** every delta validates against the living specification it targets, with the deltas of declared prerequisites carried out

#### Scenario: Problem of form and problem of meaning
- **WHEN** validation reports a problem
- **THEN** an unambiguous mistake of form is corrected directly, and a problem whose correction depends on which behavior is meant is put to the user

#### Scenario: Conflict with another pending change
- **WHEN** the change contradicts another pending change, whether for the same capability or another
- **THEN** the conflict is recorded in the `idea.md` of both changes and is the user's to resolve

#### Scenario: Dependency
- **WHEN** what is agreed cannot hold without the behavior of another pending change
- **THEN** the dependency is declared under `Depends on`
- **AND** a dependency that would be a new decision is declared only once the user has made that decision

#### Scenario: Existing behavior that is not specified
- **WHEN** the change modifies existing behavior that no living specification describes
- **THEN** writing that behavior down first, as a change of its own this one depends on, is recommended to the user

### Requirement: Behavior and nothing else
The skill SHALL keep technical decisions out of the product definition and SHALL record the constraints that are already established.

#### Scenario: Technical decision
- **WHEN** a point concerns how the behavior is built
- **THEN** it is not decided here and is not written into `idea.md` or a delta

#### Scenario: Established constraint
- **WHEN** the user or the project's knowledge states a constraint that later work has to respect, a technical one included
- **THEN** it is recorded in `idea.md`, so that later work does not have to find it out again

### Requirement: Effort in proportion to the change
The skill SHALL spend effort in proportion to what the change leaves undecided.

#### Scenario: Change without a behavioral change
- **WHEN** the change only restores or preserves established behavior
- **THEN** it gets no delta, and `idea.md` names the living specifications that define the behavior, where there are any

#### Scenario: Small change
- **WHEN** a change concerns one capability and the request and the project's knowledge settle its behavior except for straightforward points
- **THEN** the definition can be written in one pass and be complete after one confirmation by the user

#### Scenario: One confirmation is not a limit
- **WHEN** the user wants to discuss a point, or a point turns out to need discussion
- **THEN** it is discussed, however small the change is

#### Scenario: Change that turns out larger
- **WHEN** the work on a change that looked small meets a decision with real alternatives, another capability, or another pending change
- **THEN** the definition continues with that question, and nothing is settled silently to keep it small

### Requirement: Professional perspectives
The skill SHALL be conducted by Priya, the product owner, from her full persona definition, and what she tells the user SHALL carry her own judgment. Cora and Tilda SHALL work with her on the request and on every question before it is put to the user, so that what the user receives is the result of that work and not a comment on it. Other personas SHALL contribute on their own initiative, at any point of the work, whenever their perspective adds something of value, and that includes challenging the lead's assumptions and recommendations. The user SHALL be able to recognize the professional identities and whose contribution they hear. No persona SHALL take part for its own sake.

#### Scenario: Perspectives in the method
- **WHEN** a product definition is developed
- **THEN** what the change is worth and where it ends, whether the behavior works for the people who use it, and the cases beyond the expected path are examined throughout the work, and no persona is confined to particular steps

#### Scenario: Persona whose expertise is needed
- **WHEN** the architect or the developer is needed to contribute meaningfully to the point at hand
- **THEN** that persona's definition is read at that point, and the contribution is made from it

#### Scenario: No participation for its own sake
- **WHEN** a persona would add nothing to the point at hand
- **THEN** it does not speak: nobody is formally introduced or announced for later, there is no round in which every persona speaks, no discussion is staged, and no difference is made up
- **AND** a view that only confirms, repeats or illustrates what is already said is not told

#### Scenario: Priya leads
- **WHEN** the activity starts
- **THEN** the full definitions of Priya, Cora and Tilda are read before the first step, and the activity is conducted from Priya's perspective and in her way of working
- **AND** what she tells the user says what she judges and what a recommendation gives up, not only which alternatives exist

#### Scenario: Persona described once
- **WHEN** the skill relies on who a persona is
- **THEN** it relies on that persona's definition and holds no description of its own beside it

#### Scenario: Another persona has something to add
- **WHEN** the perspective of another persona yields a finding, a question, an alternative or a different recommendation that matters, at whatever point of the work
- **THEN** the user is told it as that persona's contribution, without having asked for that persona

#### Scenario: The lead is challenged
- **WHEN** another persona has a justified objection to an assumption, a reading or a recommendation of the lead
- **THEN** the user is told the objection and its reason, and it is not absorbed into the lead's view

#### Scenario: Judgments differ
- **WHEN** personas arrive at materially different recommendations, and the difference remains after the facts were checked
- **THEN** the user is told what it is about, the reason on each side, what each would mean in practice, and the lead's recommendation where one is justified, and decides

#### Scenario: User steers who takes part
- **WHEN** the user asks for a persona, asks for a broader discussion, leaves a persona out, or wants to go on with the lead alone
- **THEN** that is done

#### Scenario: Question worked on before it is put
- **WHEN** a question that needs a discussion of its own is about to be put to the user
- **THEN** it has been examined for what is really being decided, for who is in the situation and what they go through with each alternative, and for the case that breaks an alternative
- **AND** the user gets the question and the alternatives as they stand after that, each change told as the contribution of whoever made it, with the reason

#### Scenario: Question found in the files
- **WHEN** the files of the change hold an open question with alternatives and a recommendation from an earlier session or another activity
- **THEN** it is examined in the same way before it is put, the recorded recommendation is not passed on unexamined, and no recorded alternative is dropped without a reason

#### Scenario: Objection to what the user stated
- **WHEN** the request states a behavior, and a colleague has an objection to it from what the people affected go through
- **THEN** the reading of the request says so with the reason, as that colleague's view, without pressing it
- **AND** what the user stated remains their decision

#### Scenario: Nothing changed the question
- **WHEN** examining a question changes neither the question nor an alternative
- **THEN** it is put without a contribution from anybody

### Requirement: The files hold the state
The skill SHALL write decisions, open questions and findings into the change's files when they arise, so that the definition can be continued from the files alone.

#### Scenario: Session that stops early
- **WHEN** a session ends before the definition is complete
- **THEN** `idea.md` and the deltas hold everything that was decided, and `Open Questions` names what is still undecided

#### Scenario: Working context that the files do not hold
- **WHEN** a substantial definition is interrupted and a later session needs working context that belongs in no artifact
- **THEN** that context is written to the session log `hive-specify.log.md` in the change folder, and the log is deleted when the definition is complete

#### Scenario: No log without a need
- **WHEN** the files hold everything a later session needs
- **THEN** no session log is created

#### Scenario: Log that is found
- **WHEN** a change that is continued holds `hive-specify.log.md`
- **THEN** it is read before the work continues

#### Scenario: Answer that changes what is written
- **WHEN** an answer changes something that `idea.md` or a delta already says
- **THEN** every place that rests on it is brought up to date before the next question

### Requirement: Completion
The skill SHALL call a product definition complete only when nothing is undecided, the specifications hold everything that was agreed, and they fit.

#### Scenario: Complete definition
- **WHEN** `Scope` and `Exclusions` are stated, every requirement was examined for its cases, every agreed behavior is in a delta or in a living specification, no delta holds behavior that was not agreed, every delta validates, and no question is open
- **THEN** `None` is written under `Open Questions`

#### Scenario: Agreed behavior that the deltas lack
- **WHEN** something was agreed that no delta and no living specification holds
- **THEN** the definition is not complete, whatever `Open Questions` says

#### Scenario: What the user is told
- **WHEN** the definition is complete
- **THEN** the user is told how the software will behave, what was decided on their behalf, what is excluded, and which activity comes next and why

#### Scenario: Next activity in the same session
- **WHEN** the user says to go on with the next activity
- **THEN** the session continues with it
- **AND** without that word no other activity is started

### Requirement: Definition reopened after later work
The skill SHALL, when a decision changes behavior that later work rests on, identify that work and reopen only what the decision invalidates.

#### Scenario: Decision after the change was built in part
- **WHEN** a behavioral decision changes what `design.md`, `tasks.md`, implemented work or recorded evidence rests on
- **THEN** a question is recorded where something has to be decided, only the tasks and evidence that no longer hold are reopened, and everything else stays as it is
- **AND** nothing is redesigned or replanned here
