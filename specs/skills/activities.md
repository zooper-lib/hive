# Activities

## Purpose
What every Hive skill in the new shape reliably does, whatever its activity: who decides, how the lead and the other personas work, how questions are put, where the state of the work is, how work moves between activities, how completion and correctness are established, and what the instructions may cost. The specification of a single skill states only what is distinct to it.

## Requirements

### Requirement: Skills in the new shape
The requirements of this specification SHALL hold for every skill of Hive.

#### Scenario: Skill that is not rebuilt yet
- **WHEN** a skill is added to Hive
- **THEN** it is written in this shape, and these requirements hold for it

#### Scenario: Activity without a lead
- **WHEN** an activity has no lead
- **THEN** no persona definition is read at its start, the skill says so where it says who works, and a persona that is brought in for a point is read at that point

### Requirement: Carried out from the skill
A skill SHALL be complete for its usual path, so that its activity can be started and finished without another document being read first, except the definitions of the persona who leads it and of the lead's usual colleagues.

#### Scenario: Usual path
- **WHEN** an activity follows its usual path
- **THEN** it is carried out with the skill, the persona definitions it names for the start and the project's own files as the only things read

#### Scenario: Path that is rarely needed
- **WHEN** the work reaches a path the skill only names
- **THEN** the reference or shared document for that path is read at that point, and not before

#### Scenario: Script that cannot be run
- **WHEN** Hive's script cannot be run
- **THEN** the same facts are read from the files, the user is told, and the activity is not abandoned for that reason

### Requirement: Each activity decides only what is its own
An activity SHALL treat something as decided only when the user decided it, the project's knowledge defines it, it follows necessarily from one of these, or the user delegated the decision, and SHALL make no decision that belongs to another activity.

#### Scenario: Decision that belongs to another activity
- **WHEN** an activity comes across a decision another activity is responsible for, such as behavior during technical design or a technical decision during planning
- **THEN** it records the question in the artifact responsible for it, tells the user, and does not decide it

#### Scenario: Answer given on the spot
- **WHEN** the user answers such a question in the activity that came across it
- **THEN** the answer is recorded with the question in the responsible artifact, and that artifact stays open until the responsible activity has carried the answer through

#### Scenario: Delegation
- **WHEN** the user leaves a decision or a kind of decision to Hive
- **THEN** the agent decides within exactly that, records each decision where it belongs, and names the ones that matter when the activity completes
- **AND** a delegation of one kind of decision does not cover another kind

#### Scenario: Agreement that is unclear
- **WHEN** the user stays silent, skips a question, or gives an answer that does not show which of several points it means
- **THEN** only what the answer clearly covers is decided, and the rest stays open

#### Scenario: Established constraint
- **WHEN** the user or the project's knowledge has established a constraint
- **THEN** every activity works within it, and none asks about it or decides it again

#### Scenario: Hive's own files
- **WHEN** the user asks an activity to change a file of Hive itself
- **THEN** it is not changed, and a report for Hive's repository is offered instead

### Requirement: Professional lead and collaboration
An activity that has a lead SHALL be conducted by that persona from its full definition, and what the lead tells the user SHALL carry the lead's own professional judgment. The lead's usual colleagues SHALL work on what is put to the user before it is put. Any persona SHALL contribute on its own initiative where its perspective adds something of value, and no persona SHALL take part for its own sake.

#### Scenario: Lead and colleagues read at the start
- **WHEN** an activity with a lead starts
- **THEN** the full definitions of the lead and of the lead's usual colleagues are read before the first step
- **AND** the skill holds no description of a persona beside its definition

#### Scenario: Worked on before it is put
- **WHEN** a reading, a proposal or a question of consequence is about to be put to the user
- **THEN** it has been examined from the side of the lead and of each usual colleague, and the user gets it as it stands after that, each change told as the contribution of whoever made it, with the reason

#### Scenario: The lead judges
- **WHEN** the lead recommends something
- **THEN** the recommendation says what the lead judges and what it gives up, not only which alternatives exist

#### Scenario: The lead is challenged
- **WHEN** a colleague has a justified objection to an assumption, a reading or a recommendation of the lead
- **THEN** the user is told the objection and its reason, and it is not absorbed into the lead's view

#### Scenario: Nothing to add
- **WHEN** a persona's view only confirms, repeats or illustrates what is already said
- **THEN** it is not told: nobody is introduced or announced for later, nobody speaks in turn, and no discussion is staged

#### Scenario: Recorded question or recommendation
- **WHEN** the files hold a question, an alternative or a recommendation from an earlier session or another activity
- **THEN** it is examined in the same way before it is put, and no recorded alternative is dropped without a reason

#### Scenario: Persona needed for a point
- **WHEN** a persona who is not a usual colleague of the activity is needed to contribute meaningfully
- **THEN** that persona's definition is read at that point, and the contribution is made from it

#### Scenario: Judgments differ
- **WHEN** personas arrive at materially different recommendations and the difference remains after the facts were checked
- **THEN** the user is told what it is about, the reason on each side, what each would mean in practice, and the lead's recommendation where one is justified, and decides

#### Scenario: User steers who takes part
- **WHEN** the user asks for a persona, asks for a broader discussion, leaves a persona out, or wants to go on with the lead alone
- **THEN** that is done

### Requirement: Questions
An activity SHALL ask only what the project's knowledge does not answer, SHALL put a question so that the user can decide it without the earlier conversation, and SHALL follow each answer to what it changes before going on.

#### Scenario: Investigation before a question
- **WHEN** a question can be answered from the specifications, the project's documents, the artifacts of the change or the code
- **THEN** it is answered from there and is not put to the user

#### Scenario: Decision of consequence
- **WHEN** a decision is significant or complex, has consequences the user has to weigh, or other decisions depend on it
- **THEN** it is put alone, with why it comes up, a concrete situation that shows what it means, the alternatives that are left and what each leads to, and a recommendation where there are grounds for one

#### Scenario: Underlying decision first
- **WHEN** several questions depend on a decision nobody has made
- **THEN** that decision is put first

#### Scenario: Straightforward points together
- **WHEN** several points are straightforward, small in consequence, and none of them decides another
- **THEN** they can be put together, and the user can confirm all of them or change single ones in one answer

#### Scenario: Answer that changes what is written
- **WHEN** an answer changes something the artifacts already say, or takes away what an earlier decision rested on
- **THEN** every place that rests on it is brought up to date before the next question, and what the answer leaves unclear is open again

#### Scenario: No second decision attached
- **WHEN** a question is put
- **THEN** no independent decision or offer is attached to it so that a short answer could mean either

#### Scenario: Answer that contradicts an earlier decision
- **WHEN** an answer contradicts something that was decided earlier
- **THEN** the user is told what both say before either is changed, and neither is overwritten silently

#### Scenario: Question tool
- **WHEN** the coding agent offers a tool for asking questions
- **THEN** it is used only for a question with real alternatives, and not to ask several questions at once, to invent alternatives or to turn a discussion into a questionnaire

### Requirement: The files hold the state
An activity SHALL write decisions, open questions and findings into the responsible artifacts when they arise, so that the work can be continued from the files alone, by another session, another person or another coding agent.

#### Scenario: Session that stops early
- **WHEN** a session ends before the activity is complete
- **THEN** the artifacts hold everything that was decided, and their `Open Questions` name what is still undecided

#### Scenario: Work that is continued
- **WHEN** an activity is started on work that already exists
- **THEN** it continues from what the files say, tells the user in a sentence or two what matters now, and asks nothing the files already answer

#### Scenario: Working context that the files do not hold
- **WHEN** a substantial activity is interrupted and a later session needs working context that belongs in no artifact
- **THEN** that context is written to the session log of the activity, and the log is deleted when the activity is complete

#### Scenario: No log without a need
- **WHEN** the artifacts hold everything a later session needs
- **THEN** no session log is created

#### Scenario: Log that is found
- **WHEN** the folder holds the session log of the activity
- **THEN** it is read before the work continues

### Requirement: Moving between activities
An activity SHALL check for itself what it builds on, SHALL not do work that depends on an open question, and SHALL send what it finds back to the activity responsible for it without redoing what still holds.

#### Scenario: Entry check
- **WHEN** an activity starts or is continued
- **THEN** it establishes from the files whether what it builds on is complete and still fits, and does not rely on an earlier activity having been carried out correctly

#### Scenario: Open question in an earlier artifact
- **WHEN** an artifact the activity builds on has an open question
- **THEN** the work that depends on the answer is not done, the user is told which question is open and which skill resolves it, and work that demonstrably does not depend on it may go on

#### Scenario: Going back
- **WHEN** an activity finds that an earlier artifact lacks a decision or contradicts itself
- **THEN** the question is recorded in that artifact in place of `None`, and the activity is not complete while it is open

#### Scenario: Only what is invalidated
- **WHEN** a decision changes what later work rests on
- **THEN** only the decisions, tasks and evidence that no longer hold are reopened, and everything else stays as it is

#### Scenario: Another activity in the same session
- **WHEN** the user says to go on with another activity, the next one or the one a question went back to
- **THEN** the session continues with that activity, carried out from its own skill
- **AND** without that word no other activity is started

#### Scenario: Section that is empty
- **WHEN** `Open Questions` of an artifact the activity builds on is absent, or present with nothing under it
- **THEN** the artifact is treated as incomplete, as if it listed a question

### Requirement: Completion is established from the work
An activity SHALL call its result complete only when its completion criteria hold in the files, and SHALL tell the user what the result is, what it rests on and what remains uncertain.

#### Scenario: Complete
- **WHEN** the completion criteria of the skill hold, checked against the files and not against the memory of the conversation
- **THEN** `None` is written under `Open Questions` of the activity's artifact, where the activity has one

#### Scenario: Criteria that do not hold
- **WHEN** a completion criterion does not hold
- **THEN** the artifact is not complete, whatever its `Open Questions` say

#### Scenario: What the user is told
- **WHEN** an activity completes
- **THEN** the user is told, in proportion to the work, what was produced, what was decided under a delegation, which assumptions are not validated, what was not checked, and which activity comes next and why

#### Scenario: Claim and evidence
- **WHEN** an activity states that something was checked, built or verified
- **THEN** the statement rests on a check that was carried out and could have failed, and what was not checked is said to be unchecked

### Requirement: Specification integrity
An activity SHALL treat the specifications as the only statement of behavior: it builds on the specifications as they stand with the change carried out, and behavior that only another artifact states is a gap in the product definition.

#### Scenario: What an activity builds on
- **WHEN** an activity needs to know how the software is to behave
- **THEN** it reads the living specifications with the deltas of the change and of its declared prerequisites carried out, and validates the deltas before it builds on them

#### Scenario: Behavior outside the specifications
- **WHEN** `idea.md`, `design.md` or `tasks.md` states behavior that the specifications do not hold or contradict
- **THEN** that is recorded as an open question in `idea.md`, and no later artifact makes up for it

#### Scenario: Who writes specifications
- **WHEN** an activity other than product definition finds that a delta has to change
- **THEN** it does not change the delta, and the living specifications in `specs/` are changed only when a change is closed

### Requirement: Footprint
The instructions of a skill SHALL cost no more context than its activity needs, and what they cost SHALL be measured and recorded.

#### Scenario: Read before the first action
- **WHEN** a skill is rebuilt
- **THEN** the bytes read before its first action, the skill and the persona definitions it names for the start, are recorded as its budget, a test fails when they exceed it, and a budget is raised only on purpose

#### Scenario: Smaller than before
- **WHEN** a skill is rebuilt
- **THEN** what is read before its first action is smaller than it was in the previous shape

#### Scenario: What must not be lost stands first
- **WHEN** a coding agent keeps only the beginning of a skill after it has compacted a conversation
- **THEN** who is working and who decides stand in that beginning

#### Scenario: Consumption in a run
- **WHEN** a changed skill is evaluated
- **THEN** the context at the first message to the user and the output up to it are measured on the same cases before and after the change and recorded with the results, and an increase is stated with its reason
