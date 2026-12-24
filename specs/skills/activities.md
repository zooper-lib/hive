# Activities [SPEC-BW6MW5CPB96C]

## Purpose
What every Hive skill in the new shape reliably does, whatever its activity: who decides, how the lead and the other personas work, how questions are put, where the state of the work is, how work moves between activities, how completion and correctness are established, and what the instructions may cost. The specification of a single skill states only what is distinct to it.

## Requirements

### Requirement: Skills in the new shape [REQ-NYCWG10124W2]
The requirements of this specification SHALL hold for every skill of Hive.

#### Scenario: Skill that is not rebuilt yet [SCN-C4JBFGE18ZQZ]
- **WHEN** a skill is added to Hive
- **THEN** it is written in this shape, and these requirements hold for it

#### Scenario: Activity without a lead [SCN-VECD26Q71S04]
- **WHEN** an activity has no lead
- **THEN** no persona definition is read at its start, the skill says so where it says who works, and a persona that is brought in for a point is read at that point

### Requirement: Carried out from the skill [REQ-SQWZKVSZ9GX4]
A skill SHALL be complete for its usual path, so that its activity can be started and finished without another document being read first, except the definitions of the persona who leads it and of the lead's usual colleagues.

#### Scenario: Usual path [SCN-P3CE0HMZCC62]
- **WHEN** an activity follows its usual path
- **THEN** it is carried out with the skill, the persona definitions it names for the start and the project's own files as the only things read

#### Scenario: Path that is rarely needed [SCN-HSWG29KV8JX2]
- **WHEN** the work reaches a path the skill only names
- **THEN** the reference or shared document for that path is read at that point, and not before

#### Scenario: Script that cannot be run [SCN-7ENFSHA8DN2Z]
- **WHEN** Hive's script cannot be run
- **THEN** the user is told at the start and what the activity only has to know is read from the files
- **AND** what only the script may do, assigning IDs, filling in the starting point of a delta and changing the living specifications, waits until it can be run, and the rest of the activity goes on

### Requirement: Each activity decides only what is its own [REQ-GME1ZCJ4RAB1]
An activity SHALL treat something as decided only when the user decided it, the project's knowledge defines it, it follows necessarily from one of these, or the user delegated the decision, and SHALL make no decision that belongs to another activity.

#### Scenario: Decision that belongs to another activity [SCN-4RT0RSDQTPTF]
- **WHEN** an activity comes across a decision another activity is responsible for, such as behavior during technical design or a technical decision during planning
- **THEN** it records the question in the artifact responsible for it, tells the user, and does not decide it

#### Scenario: Answer given on the spot [SCN-RB062JC3TVRT]
- **WHEN** the user answers such a question in the activity that came across it
- **THEN** the answer is recorded with the question in the responsible artifact, and that artifact stays open until the responsible activity has carried the answer through

#### Scenario: Delegation [SCN-D7B14CW42ZF1]
- **WHEN** the user leaves a decision or a kind of decision to Hive
- **THEN** the agent decides within exactly that, records each decision where it belongs, and names the ones that matter when the activity completes
- **AND** a delegation of one kind of decision does not cover another kind

#### Scenario: Agreement that is unclear [SCN-ZZF4RFTJ11ME]
- **WHEN** the user stays silent, skips a question, or gives an answer that does not show which of several points it means
- **THEN** only what the answer clearly covers is decided, and the rest stays open

#### Scenario: Established constraint [SCN-CSEXJTJAWHP0]
- **WHEN** the user or the project's knowledge has established a constraint
- **THEN** every activity works within it, and none asks about it or decides it again

#### Scenario: Hive's own files [SCN-46THA40R5DFD]
- **WHEN** the user asks an activity to change a file of Hive itself
- **THEN** it is not changed, and a report for Hive's repository is offered instead

### Requirement: Professional lead and collaboration [REQ-PTGR38RG7M5V]
An activity that has a lead SHALL be conducted by that persona from its full definition, and what the lead tells the user SHALL carry the lead's own professional judgment. The lead's usual colleagues SHALL work on what is put to the user before it is put. Any persona SHALL contribute on its own initiative where its perspective adds something of value, and no persona SHALL take part for its own sake.

#### Scenario: Lead and colleagues read at the start [SCN-HABD4KVHDB58]
- **WHEN** an activity with a lead starts
- **THEN** the full definitions of the lead and of the lead's usual colleagues are read before the first step
- **AND** the skill holds no description of a persona beside its definition

#### Scenario: Worked on before it is put [SCN-372PMDSB391Z]
- **WHEN** a reading, a proposal or a question of consequence is about to be put to the user
- **THEN** it has been examined from the side of the lead and of each usual colleague, and the user gets it as it stands after that, each change told as the contribution of whoever made it, with the reason

#### Scenario: The lead judges [SCN-K4Z5FZXQ831G]
- **WHEN** the lead recommends something
- **THEN** the recommendation says what the lead judges and what it gives up, not only which alternatives exist

#### Scenario: The lead is challenged [SCN-P4RXP8TNMWPQ]
- **WHEN** a colleague has a justified objection to an assumption, a reading or a recommendation of the lead
- **THEN** the user is told the objection and its reason, and it is not absorbed into the lead's view

#### Scenario: Nothing to add [SCN-KA086Q7SF5RC]
- **WHEN** a persona's view only confirms, repeats or illustrates what is already said
- **THEN** it is not told: nobody is introduced or announced for later, nobody speaks in turn, and no discussion is staged

#### Scenario: Recorded question or recommendation [SCN-GKB1RZH68PSS]
- **WHEN** the files hold a question, an alternative or a recommendation from an earlier session or another activity
- **THEN** it is examined in the same way before it is put, and no recorded alternative is dropped without a reason

#### Scenario: Persona needed for a point [SCN-PJQC8YYAKG5Q]
- **WHEN** a persona who is not a usual colleague of the activity is needed to contribute meaningfully
- **THEN** that persona's definition is read at that point, and the contribution is made from it

#### Scenario: Judgments differ [SCN-6VCNVPFXTMRY]
- **WHEN** personas arrive at materially different recommendations and the difference remains after the facts were checked
- **THEN** the user is told what it is about, the reason on each side, what each would mean in practice, and the lead's recommendation where one is justified, and decides

#### Scenario: User steers who takes part [SCN-7T8H9725WPD2]
- **WHEN** the user asks for a persona, asks for a broader discussion, leaves a persona out, or wants to go on with the lead alone
- **THEN** that is done

### Requirement: Questions [REQ-3J5S8P5G09G3]
An activity SHALL ask only what the project's knowledge does not answer, SHALL put a question so that the user can decide it without the earlier conversation, and SHALL follow each answer to what it changes before going on.

#### Scenario: Investigation before a question [SCN-60M13B775JRK]
- **WHEN** a question can be answered from the specifications, the project's documents, the artifacts of the change or the code
- **THEN** it is answered from there and is not put to the user

#### Scenario: Decision of consequence [SCN-BZ66H3PE2ME2]
- **WHEN** a decision is significant or complex, has consequences the user has to weigh, or other decisions depend on it
- **THEN** it is put alone, with why it comes up, a concrete situation that shows what it means, the alternatives that are left and what each leads to, and a recommendation where there are grounds for one

#### Scenario: Underlying decision first [SCN-GG8B6B0B46B3]
- **WHEN** several questions depend on a decision nobody has made
- **THEN** that decision is put first

#### Scenario: Straightforward points together [SCN-QB4YPD2YJMQY]
- **WHEN** several points are straightforward, small in consequence, and none of them decides another
- **THEN** they can be put together, and the user can confirm all of them or change single ones in one answer

#### Scenario: Answer that changes what is written [SCN-MA870Q32SVB1]
- **WHEN** an answer changes something the artifacts already say, or takes away what an earlier decision rested on
- **THEN** every place that rests on it is brought up to date before the next question, and what the answer leaves unclear is open again

#### Scenario: No second decision attached [SCN-TVHPGENDEEEK]
- **WHEN** a question is put
- **THEN** no independent decision or offer is attached to it so that a short answer could mean either

#### Scenario: Answer that contradicts an earlier decision [SCN-17RA6M14B0SB]
- **WHEN** an answer contradicts something that was decided earlier
- **THEN** the user is told what both say before either is changed, and neither is overwritten silently

#### Scenario: Question tool [SCN-WPCEQEPEDNRS]
- **WHEN** the coding agent offers a tool for asking questions
- **THEN** it is used only for a question with real alternatives, and not to ask several questions at once, to invent alternatives or to turn a discussion into a questionnaire

#### Scenario: Element of a specification that is mentioned [SCN-S2BBXDB8CCVT]
- **WHEN** the user is told or asked something about a specification, a requirement, a scenario or an operation
- **THEN** it is called by its name with a short explanation of what it says, and its ID can stand beside it for looking it up and never stands alone

### Requirement: The files hold the state [REQ-M5HDM0M5S0P3]
An activity SHALL write decisions, open questions and findings into the responsible artifacts when they arise, so that the work can be continued from the files alone, by another session, another person or another coding agent.

#### Scenario: Session that stops early [SCN-BW9GRQR8H5D9]
- **WHEN** a session ends before the activity is complete
- **THEN** the artifacts hold everything that was decided, and their `Open Questions` name what is still undecided

#### Scenario: Work that is continued [SCN-0RTAY4MEQ5A5]
- **WHEN** an activity is started on work that already exists
- **THEN** it continues from what the files say, tells the user in a sentence or two what matters now, and asks nothing the files already answer

#### Scenario: Working context that the files do not hold [SCN-1Z1RYMH976D5]
- **WHEN** a substantial activity is interrupted and a later session needs working context that belongs in no artifact
- **THEN** that context is written to the session log of the activity, and the log is deleted when the activity is complete

#### Scenario: No log without a need [SCN-DZPTNH8RR886]
- **WHEN** the artifacts hold everything a later session needs
- **THEN** no session log is created

#### Scenario: Log that is found [SCN-XW6CBDSV2E5B]
- **WHEN** the folder holds the session log of the activity
- **THEN** it is read before the work continues

### Requirement: Moving between activities [REQ-ESZD2A8R177X]
An activity SHALL check for itself what it builds on, SHALL not do work that depends on an open question, and SHALL send what it finds back to the activity responsible for it without redoing what still holds.

#### Scenario: Entry check [SCN-XYTB6EB3BXVH]
- **WHEN** an activity starts or is continued
- **THEN** it establishes from the files whether what it builds on is complete and still fits, and does not rely on an earlier activity having been carried out correctly

#### Scenario: Open question in an earlier artifact [SCN-5G2JQW7KH1V3]
- **WHEN** an artifact the activity builds on has an open question
- **THEN** the work that depends on the answer is not done, the user is told which question is open and which skill resolves it, and work that demonstrably does not depend on it may go on

#### Scenario: Going back [SCN-B0CVBKC1J244]
- **WHEN** an activity finds that an earlier artifact lacks a decision or contradicts itself
- **THEN** the question is recorded in that artifact in place of `None`, and the activity is not complete while it is open

#### Scenario: Only what is invalidated [SCN-B6ZMJSFBW3M7]
- **WHEN** a decision changes what later work rests on
- **THEN** only the decisions, tasks and evidence that no longer hold are reopened, and everything else stays as it is

#### Scenario: Another activity in the same session [SCN-D06BV6N52BCK]
- **WHEN** the user says to go on with another activity, the next one or the one a question went back to
- **THEN** the session continues with that activity, carried out from its own skill
- **AND** without that word no other activity is started

#### Scenario: Section that is empty [SCN-0NWYEYTBXE5K]
- **WHEN** `Open Questions` of an artifact the activity builds on is absent, or present with nothing under it
- **THEN** the artifact is treated as incomplete, as if it listed a question

### Requirement: Completion is established from the work [REQ-2KSGVSPXQ5SK]
An activity SHALL call its result complete only when its completion criteria hold in the files, and SHALL tell the user what the result is, what it rests on and what remains uncertain.

#### Scenario: Complete [SCN-3RY83664MR3C]
- **WHEN** the completion criteria of the skill hold, checked against the files and not against the memory of the conversation
- **THEN** `None` is written under `Open Questions` of the activity's artifact, where the activity has one

#### Scenario: Criteria that do not hold [SCN-3G9J0FW0Q3X3]
- **WHEN** a completion criterion does not hold
- **THEN** the artifact is not complete, whatever its `Open Questions` say

#### Scenario: What the user is told [SCN-RCZJ8VY84SDF]
- **WHEN** an activity completes
- **THEN** the user is told, in proportion to the work, what was produced, what was decided under a delegation, which assumptions are not validated, what was not checked, and which activity comes next and why

#### Scenario: Claim and evidence [SCN-MMZQQ5RN9FBF]
- **WHEN** an activity states that something was checked, built or verified
- **THEN** the statement rests on a check that was carried out and could have failed, and what was not checked is said to be unchecked

### Requirement: Specification integrity [REQ-YZ89X23WN9FP]
An activity SHALL treat the specifications as the only statement of behavior: it builds on the specifications as they stand with the change carried out, and behavior that only another artifact states is a gap in the product definition.

#### Scenario: What an activity builds on [SCN-5DBM9HG2P6MG]
- **WHEN** an activity needs to know how the software is to behave
- **THEN** it reads the living specifications with the deltas of the change and of its declared prerequisites carried out, and validates the deltas before it builds on them

#### Scenario: Behavior outside the specifications [SCN-DCG08P6RR1PC]
- **WHEN** `idea.md`, `design.md` or `tasks.md` states behavior that the specifications do not hold or contradict
- **THEN** that is recorded as an open question in `idea.md`, and no later artifact makes up for it

#### Scenario: Who writes specifications [SCN-A5SHAW35PERS]
- **WHEN** an activity other than product definition finds that a delta has to change
- **THEN** it does not change what the delta says about behavior, and the living specifications in `specs/` are changed only when a change is closed
- **AND** the one exception is the format: Hive's `upgrade` skill, started explicitly by the user, has the script convert existing living specifications and deltas into the present format, and changes nothing they say about behavior

#### Scenario: Migration unit that stands only in part [SCN-T04S79M4VEFX]
- **WHEN** the script reports a migration unit of which only a part stands in `specs/`
- **THEN** the user is told, and the specifications concerned can be read and investigated
- **AND** nothing is built on the unit being complete: a change that targets or refers to it waits until the migration is settled, and other changes go on

#### Scenario: Files in an earlier format [SCN-1DKX1K9S218D]
- **WHEN** a check the activity makes anyway, such as the status or the validation of a change, reports a living specification without IDs or a reference by title and path
- **THEN** the user is told what is affected, what can go on meanwhile, and that Hive's `upgrade` skill, specified in Upgrading project files [SPEC-2SBVZDW355FX], converts it and how it is started
- **AND** where it reports a delta in the earlier format that modifies, renames or removes something, the user is told that Hive's `specify` skill defines that change again from what the specifications hold now, and is not sent to the upgrade for it
- **AND** the activity converts nothing on the way, makes no further check to find such files, and reads no specification for that purpose

### Requirement: Footprint [REQ-3GV5425QEANH]
The instructions of a skill SHALL cost no more context than its activity needs, and what they cost SHALL be measured and recorded.

#### Scenario: Read before the first action [SCN-9VV6PSC0R1ZE]
- **WHEN** a skill is rebuilt
- **THEN** the bytes read before its first action, the skill and the persona definitions it names for the start, are recorded as its budget, a test fails when they exceed it, and a budget is raised only on purpose

#### Scenario: Smaller than before [SCN-66ZJ4E1PWAX0]
- **WHEN** a skill is rebuilt
- **THEN** what is read before its first action is smaller than it was in the previous shape

#### Scenario: What must not be lost stands first [SCN-T40P05CTZNYW]
- **WHEN** a coding agent keeps only the beginning of a skill after it has compacted a conversation
- **THEN** who is working and who decides stand in that beginning

#### Scenario: Consumption in a run [SCN-99KE2YQH785Z]
- **WHEN** a changed skill is evaluated
- **THEN** the context at the first message to the user and the output up to it are measured on the same cases before and after the change and recorded with the results, and an increase is stated with its reason
