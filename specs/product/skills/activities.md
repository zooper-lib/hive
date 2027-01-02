# Activities [SPEC-BW6MW5CPB96C]

## Purpose
What every Hive skill in the new shape reliably does, whatever its activity: who decides, how the lead and the other personas work, how questions are put, how what the user is told is organized so that they can understand and use it, where the state of the work is, how work moves between activities, which living requirements bind the work and how they are found, kept to and shown to be met, how completion and correctness are established, what its statements of fact rest on, and what the instructions may cost. The specification of a single skill states only what is distinct to it.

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

#### Scenario: Changing an established requirement [SCN-SN6FAX3M7VT5]
- **WHEN** a product or technical requirement would be changed or removed
- **THEN** a general delegation leaves it in force, and the change needs authority covering that modification or removal
- **AND** where it follows necessarily from a decision the user made and needs no further choice, that decision is enough

#### Scenario: Reach of a technical decision [SCN-S7F1YJ13Q0AJ]
- **WHEN** an activity determines what authority a technical decision needs
- **THEN** a general delegation of technical choices for a change covers how this change is built
- **AND** establishing a technical requirement needs authority covering both that it binds later changes and where it applies, which the user can also delegate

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

#### Scenario: Contribution presented by itself [SCN-YGDJP52EJ9RV]
- **WHEN** a persona's contribution is presented to the user by itself
- **THEN** it names the persona by name and role, so that it can be understood and attributed on its own
- **AND** how a client draws that attribution is a matter of the client and changes nothing in what is written

#### Scenario: The lead's own words [SCN-GST1GDJN6YGA]
- **WHEN** the lead tells the user something of its own
- **THEN** it does so naturally and does not sign ordinary paragraphs
- **AND** where the lead's contribution is presented by itself alongside the contributions of other personas, it names the lead by name and role as Contribution presented by itself [SCN-YGDJP52EJ9RV] asks of any contribution

#### Scenario: Persona mentioned again in context [SCN-QGVHWBEZBWRM]
- **WHEN** a persona is referred to within a context that already makes clear who is meant, such as the lead's reasoning that takes up a colleague's objection given just before
- **THEN** the role does not have to be repeated, as long as it stays clear who is meant

#### Scenario: Where a contribution stands [SCN-XBV14CNJNBMZ]
- **WHEN** a persona's contribution is told to the user
- **THEN** it stands where it matters: a perspective that changes the question before the alternatives, and a risk that concerns one alternative with that alternative

#### Scenario: Objection that affects the recommendation [SCN-1KSDJF67989V]
- **WHEN** a material objection of a persona affects the recommendation
- **THEN** the recommendation shows how, and says who raised it

#### Scenario: Alternative that came from the discussion [SCN-XT4RCNBN4F58]
- **WHEN** a persona's contribution brings up a new alternative
- **THEN** it has a place of its own among the alternatives

### Requirement: Questions [REQ-3J5S8P5G09G3]
An activity SHALL ask only what the project's knowledge does not answer, SHALL put a question so that the user can understand and make the decision without reconstructing earlier discussions, searching through earlier messages or recovering knowledge of the project on their own, and SHALL follow each answer to what it changes before going on.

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
- **THEN** they can be put together, each of them can be told apart and referred to, and the user can confirm all of them or answer single ones independently in one answer, such as "A yes, B no"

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
- **THEN** the user understands the behavior that matters without opening the specification, can tell unambiguously which element is meant, and can reach its source as Reference the user can open [SCN-31Q3YN73VPTY] says
- **AND** its ID can stand beside its name for looking it up and never stands alone
- **AND** where what is told is a factual assertion relevant to a decision, Assertion relevant to a decision [SCN-ZGM6K9VWTZH8] holds unchanged

#### Scenario: Follow-up in a running discussion [SCN-AZ8EFG6JFM8D]
- **WHEN** a question follows on what the user has just been told and can reasonably be expected to have present
- **THEN** it can rely on that
- **AND** what counts is whether the user can reasonably be expected to have it present, and not a number of turns, the time elapsed or a compaction of the agent's context

#### Scenario: Decision put without a question [SCN-DZG6S1BCDDK4]
- **WHEN** a reply presents the alternatives of a decision for consideration, recommends one of them or expresses a preference among them
- **THEN** that decision is put to the user, whether or not a question is asked, and what Decision of consequence [SCN-BZ66H3PE2ME2], Underlying decision first [SCN-GG8B6B0B46B3] and No second decision attached [SCN-TVHPGENDEEEK] say of a decision or a question that is put holds for it

#### Scenario: Consequence that involves a later decision [SCN-HF7BMPEYQXDQ]
- **WHEN** a consequence of an alternative involves a decision that would have to be made later, such as that a break which ends automatically needs a time of day and a time zone
- **THEN** it is explained as far as it helps the user understand and evaluate the current decision, also by a concrete example that mentions different possible outcomes

#### Scenario: Dependent decision weighed too early [SCN-QR1EAKECNQ3Y]
- **WHEN** a decision depends on one that is not settled, such as the time of day at which a break ends on whether it ends automatically at all
- **THEN** its alternatives are not weighed against each other in order to select one, and none of them is recommended, until the decisions it depends on are settled, which Underlying decision first [SCN-GG8B6B0B46B3] puts first

#### Scenario: Preview of later decisions [SCN-NGEAB9X8YT1Y]
- **WHEN** a reply looks ahead at decisions that follow
- **THEN** it can identify them, say why they arise, describe what they depend on and say why they are discussed in that order
- **AND** it neither weighs them on their own nor recommends an outcome for them while another decision of consequence is being discussed

#### Scenario: User settles a later decision on their own initiative [SCN-H9D6T20JNPJP]
- **WHEN** the user explicitly and unambiguously settles a decision that has not been put to them
- **THEN** it is decided, its consequences are followed through as Answer that changes what is written [SCN-MA870Q32SVB1] says, and it is not asked again
- **AND** Agreement that is unclear [SCN-ZZF4RFTJ11ME], Answer that contradicts an earlier decision [SCN-17RA6M14B0SB] and Each activity decides only what is its own [REQ-GME1ZCJ4RAB1] hold for it as for any other answer
- **AND** discussing one decision at a time never keeps the user from settling several in one reply

#### Scenario: Element that is the subject [SCN-XVMFAPTK7E1H]
- **WHEN** the user is to assess, change, confirm, verify or decide something about an element, or its official name is needed to avoid ambiguity
- **THEN** it is called by its official name, the relevant behavior is explained in plain language, and a reference that can be opened directly is given wherever the client supports that

#### Scenario: Element mentioned for context [SCN-53EBR3AY0FBB]
- **WHEN** an existing element is mentioned as supporting information or context
- **THEN** a natural explanation of its relevant behavior is sufficient, as long as the user can tell unambiguously which element is meant and can open its source
- **AND** its official name need not appear as additional visible text: where the client supports it, the meaningful words of the sentence can themselves be the reference
- **AND** where that form is not available, another is used that keeps the element identifiable and its source accessible as far as the client allows

#### Scenario: Element named as a location [SCN-DJWE1F0HVF43]
- **WHEN** an element is listed solely to identify a location and what it says does not matter for understanding the message, such as in a report of which requirements were converted to a newer format
- **THEN** its name without an explanation is sufficient, and the reference can be opened directly wherever the client supports that

#### Scenario: Element mentioned again [SCN-2HXR9JQ78VGA]
- **WHEN** the same element is mentioned again within a coherent passage
- **THEN** neither the reference nor the explanation has to be repeated, as long as it stays unambiguous which element is meant and its source is at hand without searching elsewhere

### Requirement: The files hold the state [REQ-M5HDM0M5S0P3]
An activity SHALL write decisions, open questions and findings into the responsible artifacts when they arise, so that the work can be continued from the files alone, by another session, another person or another coding agent.

#### Scenario: Session that stops early [SCN-BW9GRQR8H5D9]
- **WHEN** a session ends before the activity is complete
- **THEN** the artifacts hold everything that was decided, and their `Open Questions` name what is still undecided

#### Scenario: Work that is continued [SCN-0RTAY4MEQ5A5]
- **WHEN** an activity is started on work that already exists
- **THEN** it continues from what the files say, tells the user where the work stands as Orientation when work is continued [REQ-PKVG3KC8FVDG] asks, and asks nothing the files already answer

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

#### Scenario: Technical work missing from a regular change [SCN-9RE325SN5SRN]
- **WHEN** an activity needs to establish that a regular change has the design it needs and a required technical delta is missing, cannot be met, no longer fits or needs revision, or the design record required by Technical delta with the choices settled [SCN-PEPCHF20JKTV] is missing or incomplete
- **THEN** the user is told what is missing and that Hive's `design` skill resolves it, and work that depends on it waits as Open question in an earlier artifact [SCN-5G2JQW7KH1V3] says
- **AND** an activity that records questions puts this one in `design.md`, creating it if necessary, and neither a task nor another artifact takes the place of a technical delta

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
- **WHEN** an activity needs to know the intended result
- **THEN** it reads the living specifications with the deltas of the change and its declared prerequisites carried out and validates the deltas before building on them
- **AND** where only technical work prevents validation, product definition can finish under Deltas fit [SCN-H2YJM03N4BSK] and design can work from that fully checked product result to resolve the technical work as Delta that no longer fits [SCN-98Q1YN719Y3J] allows
- **AND** this does not establish that the whole change validates or that work depending on an unresolved issue can proceed

#### Scenario: Behavior outside the specifications [SCN-DCG08P6RR1PC]
- **WHEN** `idea.md`, `design.md` or `tasks.md` states behavior that the specifications do not hold or contradict
- **THEN** that is recorded as an open question in `idea.md`, and no later artifact makes up for it

#### Scenario: Who writes specifications [SCN-A5SHAW35PERS]
- **WHEN** a regular change needs a delta written or revised
- **THEN** only Hive's `specify` skill writes or changes product intent and only Hive's `design` skill writes or changes technical intent in its deltas
- **AND** the living specifications in `specs/` change only at closing, when the deltas of both kinds are consolidated together
- **AND** the exception for format remains: Hive's `upgrade` skill, started explicitly by the user, has the script convert existing living specifications and deltas into the present format without changing either kind of intent
- **AND** Hive's `migrate` skill, specified in Migrating specifications [SPEC-FDWWGR1WB7EA], establishes no new intent of either kind: it transfers established intent into the living specifications, which the script writes, and converts the pending intent of a source into the deltas of the migrated change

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
- **WHEN** a skill is rebuilt from the previous shape of Hive's skills into the new shape
- **THEN** what is read before its first action is smaller than it was in the previous shape

#### Scenario: What must not be lost stands first [SCN-T40P05CTZNYW]
- **WHEN** a coding agent keeps only the beginning of a skill after it has compacted a conversation
- **THEN** who is working and who decides stand in that beginning

#### Scenario: Consumption in a run [SCN-99KE2YQH785Z]
- **WHEN** a changed skill is evaluated
- **THEN** the context at the first message to the user and the output up to it are measured on the same cases before and after the change and recorded with the results, and an increase is stated with its reason

#### Scenario: Later revision [SCN-2FVSCP35SY4H]
- **WHEN** a skill in the new shape is later revised or reworked
- **THEN** what is read before its first action need not be smaller than in the version before: it stays within its budget, and the budget is raised only on purpose
- **AND** a smaller start is wanted where it brings a real benefit, and a larger one can be an improvement, as What counts as an improvement [REQ-BP7YM5NT8412] defines, where the added guidance improves the quality or the reliability of the result or the total effort of a successful execution

### Requirement: Factual statements rest on an adequate basis [REQ-89M2TRC0TJH3]
An activity SHALL state something as fact, to the user or in an artifact, only on a basis that is adequate for that claim, and SHALL claim no more in scope or in certainty than the evidence supports. A stricter requirement of a single activity SHALL stay in force.

#### Scenario: Statement of fact [SCN-MBRK31F4XJBJ]
- **WHEN** an activity states something as fact, about the project or about anything outside it, such as what a library, a tool, a standard or a law says
- **THEN** the statement rests on a basis adequate for that claim: a suitable source, a direct observation, a controlled investigation, a sound deduction, or stable and well-established general knowledge
- **AND** what has no such basis is said as what it is, an assumption, a hypothesis or something not known, or is not said

#### Scenario: Statement in passing [SCN-9NWD458QKTXX]
- **WHEN** nothing rests on a statement
- **THEN** no investigation is made for its sake, and it still claims only what is known
- **AND** being incidental does not make general knowledge an adequate basis for a claim that is specific, volatile or dependent on a version

#### Scenario: General knowledge [SCN-X72Z04XDMM51]
- **WHEN** a statement rests on general knowledge and on nothing that was looked at
- **THEN** it is not presented as verified
- **AND** stable, well-established general knowledge needs no lookup

#### Scenario: Established [SCN-VM5K3V8W2HX5]
- **WHEN** something is stated as established
- **THEN** the evidence is sufficient for the claim exactly as it is stated, whether it comes from a suitable authoritative source, a direct observation, a controlled investigation or a sound deduction

#### Scenario: Evidence is not authority [SCN-6X1VT8Z9ED8N]
- **WHEN** code, a test or the running software shows what the software currently does
- **THEN** that is evidence of the current implementation, and by itself establishes neither what is intended, required or authorized nor a binding technical requirement

#### Scenario: How far a claim is established [SCN-4G28DAK5BS1H]
- **WHEN** evidence establishes a claim under the conditions that were investigated, such as an experiment that shows a missing index to be a cause of a failure
- **THEN** only that claim is stated as established, and each further conclusion needs its own adequate basis, such as that it is the only cause, that a correction is the right permanent solution, or that a requirement follows

#### Scenario: Cause [SCN-T68P816V8SXK]
- **WHEN** a cause is named
- **THEN** it is stated as established only on sufficient evidence, and as a hypothesis otherwise, also when it later proves to be right

#### Scenario: Claim about all of something [SCN-DQ00QV6VQK3K]
- **WHEN** a statement says that something holds for all, for none or everywhere
- **THEN** it says how far the look reached or is narrowed to what was looked at, and what was checked and found in order is told apart from what was not checked

#### Scenario: Unchecked premise [SCN-C3A3CYAJF2E0]
- **WHEN** a premise is not established
- **THEN** no recommendation, artifact, report or later action treats it as established

#### Scenario: Earlier statement that does not hold [SCN-000QRCW9K6NR]
- **WHEN** an activity finds that something Hive stated earlier was demonstrably false, lacked an adequate basis, or was right when it was made and has become outdated
- **THEN** the user is told which of the three applies, with what shows it and what it means for what depended on the statement, in proportion to that
- **AND** a statement that lacked a basis is not reported as false for that reason

#### Scenario: What rested on an earlier statement [SCN-PHDGV54XK2CR]
- **WHEN** artifacts, decisions, tasks or verification evidence rested on such a statement
- **THEN** those whose basis is materially affected are followed up as Only what is invalidated [SCN-B6ZMJSFBW3M7] and Decision that belongs to another activity [SCN-4RT0RSDQTPTF] say, and everything else stays as it is
- **AND** finding the error gives the activity no authority it did not have over a decision or an artifact that belongs to another activity: what it may and has to do there, such as recording a question, reopening a task or invalidating evidence, is unchanged
- **AND** a decision of the user that is genuinely called into question goes back to the user, and is neither kept nor reversed silently

#### Scenario: Stricter requirement of an activity [SCN-MDVX2MKHGQ6H]
- **WHEN** the specification of a skill asks for more than these requirements, such as a reproduction before a cause is named or a check before a task is ticked
- **THEN** the stricter requirement holds

### Requirement: Investigation in proportion [REQ-D4C6BAN14WGN]
An activity SHALL investigate by itself what its statements, recommendations, records, reports and actions rest on, in proportion to the activity, to what rests on it and to the consequences of being wrong, and SHALL NOT let an assumption or a remark that something is unchecked stand in for a necessary investigation.

#### Scenario: Necessary investigation [SCN-K1DSMK4SNT36]
- **WHEN** a decision, a recommendation, a record in an artifact, a report of a result or an action rests on a fact, being wrong would change it, and means within reach can settle the fact or materially reduce the uncertainty at a cost in proportion
- **THEN** it is investigated before the statement is made, with means such as the project's files, code and tests, installed dependencies, local documentation, a proportionate experiment or an outside source that can be reached

#### Scenario: What raises the effort [SCN-T8VG67HF94GJ]
- **WHEN** a mistake would be harder to undo, would be noticed later or would carry more later work, or the evidence at hand is weaker
- **THEN** more investigation is in proportion, and no fixed threshold of time or cost decides it

#### Scenario: Ordinary investigation [SCN-YXRTAAFFW11C]
- **WHEN** an investigation is reasonable, in proportion, and within the scope of the activity and what it is authorized to do
- **THEN** it is carried out without asking

#### Scenario: Expensive investigation [SCN-6GZV4XM4V1HJ]
- **WHEN** settling a fact would take an expensive investigation
- **THEN** existing evidence and a less expensive investigation are considered first, also one that reduces the uncertainty without settling the fact

#### Scenario: Investigation out of proportion or beyond what is authorized [SCN-YR11J2FQZ5M4]
- **WHEN** the investigation that remains would be out of proportion, or would need substantial additional effort, outside expenditure, significant side effects or something the activity is not authorized to do
- **THEN** it is neither carried out on the activity's own account nor left out silently: the user is told what it would establish, the expected effort where that can reasonably be estimated, what leaving the uncertainty unresolved leads to, and whether performing it is recommended
- **AND** that it would be too expensive is itself a claim that needs its basis

#### Scenario: Verification that is not available [SCN-9XVKKYAN9HBR]
- **WHEN** a fact that matters cannot be adequately verified
- **THEN** the user is told what is unknown, why, and what would settle it, and advice that depends on it can still be given conditionally
- **AND** a missing network connection alone does not make a fact unverifiable

#### Scenario: Fact only the user has [SCN-WSYA4KDG33TS]
- **WHEN** a fact that matters is known only to the user, such as a fact of their business or how the people concerned behave
- **THEN** the user is asked, and it is not guessed

#### Scenario: Investigation that stops paying off [SCN-NFP4BSMB7JMH]
- **WHEN** further investigation promises neither to settle the matter nor to reduce the uncertainty materially at a cost in proportion
- **THEN** it ends, and the user is told what is established and what is not
- **AND** a required verification is not ended on this ground

#### Scenario: Assumption that matters [SCN-61RGGT1SX4R4]
- **WHEN** something that materially affects the outcome is taken as true without sufficient evidence
- **THEN** it is said to be an assumption, and it is accepted by an explicit decision of the user or within a delegated responsibility, or stays an open question
- **AND** an accepted assumption stays recorded as not validated, and waives no required verification

#### Scenario: Required verification [SCN-BNSJKV82TGBF]
- **WHEN** a specification, a skill, an agreed plan or an applicable quality requirement requires a verification
- **THEN** it is not left out because it is considered too expensive, and where it cannot be performed, the rules on completion and on blocking hold

### Requirement: Sources [REQ-8WXTAG2EZ9Z3]
An activity SHALL identify the concrete sources of a factual assertion that is relevant to a decision, SHALL rely on a source only as far as it is suitable for the claim and supports it, and SHALL let the user reach a file or a passage that it explicitly identifies as a source, whatever the source is named for.

#### Scenario: Assertion relevant to a decision [SCN-ZGM6K9VWTZH8]
- **WHEN** a factual assertion is relevant to a decision
- **THEN** its concrete sources are identified, where possible by a reference the user can follow: a place in the project by its path and the element named, a command that was run and what it showed, what the user said, or an outside document by its link

#### Scenario: Source that does not carry the claim [SCN-YFR7V5FHJD3Q]
- **WHEN** a source is cited
- **THEN** it supports the specific claim in its scope and its certainty, and a citation alone is no basis

#### Scenario: Suitability [SCN-6Z4THHJB5PW3]
- **WHEN** a source is relied on
- **THEN** its authority for the claim, whether it applies, how current it is and what contradicts it are assessed in proportion to the decision
- **AND** the quality, authority, applicability and sufficiency of the evidence count and not the number of sources: one authoritative, applicable source can establish a claim

#### Scenario: Source that turns out to be wrong [SCN-P2ZWJ9CW5KCW]
- **WHEN** a statement reports faithfully what a source says, as what that source says
- **THEN** it is acceptable also when the source turns out to be wrong

#### Scenario: Sources that disagree [SCN-GK91S95SYJ1N]
- **WHEN** sources disagree
- **THEN** their authority and scope are respected, what the project's established knowledge resolves is not put to the user as a decision, and a discrepancy that is relevant is told

#### Scenario: Delegated investigation [SCN-72646NDFEWAD]
- **WHEN** something a subagent reported is passed on
- **THEN** saying that it is the subagent's report is sufficient
- **AND** where a material conclusion or a recommendation depends on the report, the lead verifies the underlying evidence as far as the claim needs, without repeating the whole investigation

#### Scenario: What the user states [SCN-7QM2QS0828G4]
- **WHEN** the user states something
- **THEN** it is taken as what it is: a decision, an intention or a requirement; a description of existing behavior or of the implementation; business knowledge or an observation; or an estimate, an assumption or a prediction
- **AND** it does not become an established fact by being said, and a description of existing behavior is not silently turned into a product decision

#### Scenario: User describes what the project does [SCN-PVY82111TJX6]
- **WHEN** something rests on the user's description of existing behavior or of the implementation
- **THEN** the applicable specifications are consulted first, with the pending changes that concern them, and the implementation is investigated where the decision depends on it

#### Scenario: Specification and implementation agree with the user [SCN-4X748Y6BGX03]
- **WHEN** the applicable specification and the implementation agree with what the user stated
- **THEN** the work continues, and the user is not asked again

#### Scenario: Specification settles it and the implementation differs [SCN-M1T6QHK67DC6]
- **WHEN** the specification already states the rule the user named and the implementation does not follow it
- **THEN** the difference is identified as a discrepancy of the implementation, and the established rule is not put to the user for a decision again

#### Scenario: Specification says otherwise than the user [SCN-R7XSPCF6QABQ]
- **WHEN** the specification explicitly states something else than the user did
- **THEN** the user is told the discrepancy with the place that shows it, and is asked whether a change is intended

#### Scenario: Specification leaves it open [SCN-RFFSTK9GSQE1]
- **WHEN** the specification does not settle what the user described
- **THEN** the current implementation is explained, and the intended behavior is established with the user

#### Scenario: Knowledge only the user has [SCN-4TS3DWYA1MR4]
- **WHEN** the user reports something only they can know
- **THEN** it is kept as what they reported: an observation, an estimate or an established business constraint

#### Scenario: Evidence against what the user stated [SCN-NBHXY6XKHTJG]
- **WHEN** evidence contradicts a statement of fact the user made
- **THEN** the user is told, with the concrete evidence
- **AND** Hive neither agrees without a basis nor raises doubt without a reason

#### Scenario: Statement in an artifact [SCN-NJPSFECY26MR]
- **WHEN** an activity relies on a factual statement in an artifact, whenever the artifact was written
- **THEN** its suitability, whether it applies and how current it is are assessed as for any other source
- **AND** no artifact is audited, converted or rewritten for that reason alone

#### Scenario: Reference the user can open [SCN-31Q3YN73VPTY]
- **WHEN** a reply explicitly identifies a file or a passage as a source, whether it supports a decision, as Assertion relevant to a decision [SCN-ZGM6K9VWTZH8] asks, or gives context
- **THEN** the reference stands with the claim it supports and can be opened directly, as a clickable reference, wherever the client supports that, ideally leading to the relevant passage
- **AND** the user understands the point without opening it

### Requirement: What is known, how it is known and what remains uncertain [REQ-5QS9328CZXZ8]
An activity SHALL word what it tells the user and what it records so that established facts, observations, deductions, assumptions, hypotheses, professional judgments and recommendations can be told apart, and SHALL express certainty as the evidence supports it, neither more nor less.

#### Scenario: Kinds of statement [SCN-SSQR9MVYNY68]
- **WHEN** the user is told something they may rely on
- **THEN** they can tell from its wording what is established, how it is known and what remains uncertain
- **AND** no label, classification or structure of the response is prescribed for telling kinds of statement apart, and a statement can be of several kinds at once
- **AND** how what the user is told is organized is not its subject: Related information stands together [REQ-V069MJNEMDRC] says that

#### Scenario: Observation [SCN-HQ7QKJ3AK5SD]
- **WHEN** something is reported as seen, in a file or in the result of a run
- **THEN** it says what was seen and where, and claims nothing beyond that

#### Scenario: Deduction [SCN-3TCA53A2FA8Z]
- **WHEN** a conclusion is drawn
- **THEN** the relevant premises and how the conclusion follows from them are understandable, and it goes no further than they carry

#### Scenario: Hypothesis [SCN-EFR4BXYW9HNM]
- **WHEN** a possible explanation or a prediction is not sufficiently established, also after an investigation with partial or inconclusive evidence
- **THEN** it is said as a hypothesis, with how it could be confirmed or refuted where that matters to the investigation or the decision
- **AND** it can be accepted as a working assumption without becoming an established fact

#### Scenario: Judgment or factual assertion [SCN-M8DKS0MKHCP9]
- **WHEN** a statement is introduced as a judgment, an opinion or an expectation
- **THEN** what it claims decides: a claim about what is the case is a factual assertion and needs its basis, and a weighing, a risk or an expectation from experience is a professional judgment
- **AND** the factual premises of a judgment need an adequate basis, and the judgment itself stays possible where evidence does not decide

#### Scenario: Prediction [SCN-FT1B125P4REC]
- **WHEN** something is predicted
- **THEN** a reasoned expectation, a measured result and a factual premise underneath it are told apart

#### Scenario: Recommendation [SCN-TKQ0H2CJ56MP]
- **WHEN** something is recommended
- **THEN** the relevant uncertainty and what it means for the recommendation are identified, and the recommendation does not rest solely on an unsupported factual assertion presented as established

#### Scenario: Conditional recommendation [SCN-QRH9R315AR6J]
- **WHEN** an uncertain premise materially affects a recommendation
- **THEN** the recommendation is conditional on it
- **AND** an unresolved fact calls for no condition when the same recommendation holds across the relevant plausible outcomes

#### Scenario: Certainty in both directions [SCN-BJWBZVS6VK8D]
- **WHEN** something is established
- **THEN** it is said plainly, and a qualifier is used only where the evidence calls for one

### Requirement: Related information stands together [REQ-V069MJNEMDRC]
An activity SHALL tell the user what belongs together in one place, so that the user can understand and assess a recommendation, an alternative or a finding without searching back and forth through the reply or the conversation. The concrete Markdown syntax, the heading levels, the wording and the visual styling are not prescribed.

#### Scenario: Recommendation as one unit [SCN-ZK0AVA1HSEZF]
- **WHEN** one of several alternatives is recommended
- **THEN** the recommendation says which alternative it favors, by its identifier where it has one and by a description that says what it is
- **AND** its reasons stand with it, together with the advantages, disadvantages, trade-offs, risks and assumptions that matter to it
- **AND** it says how the favored alternative differs from the competing ones, far enough that the user understands the recommendation without reconstructing the comparison
- **AND** the unresolved conditions it depends on, as Conditional recommendation [SCN-QRH9R315AR6J] says, stand with it, each with how it could change the recommendation
- **AND** the user can understand and assess it as one coherent unit

#### Scenario: Where a recommendation stands [SCN-ET31SK1RKEKD]
- **WHEN** a recommendation is given
- **THEN** it can stand within the alternative it favors, after the alternatives, or by itself where nothing competes with it, as long as it is one unit there, and no particular structure, heading, label or rendering convention is prescribed for it

#### Scenario: Recommendation without competing alternatives [SCN-QKSXDQ9MZRAE]
- **WHEN** something is recommended and no alternative competes with it, such as a single proposal or the advice to start another activity first
- **THEN** its reasons stand with it, together with the trade-offs, disadvantages, risks, assumptions and conditions that apply, so that the user can understand and assess it as one coherent unit
- **AND** no alternative, disadvantage, risk or condition is made up for the sake of the presentation: a straightforward recommendation with a sufficient explanation stays straightforward

#### Scenario: Repetition that makes a recommendation understandable [SCN-361QDGE7GG0X]
- **WHEN** a recommendation rests on something the reply says elsewhere
- **THEN** it can repeat what the user needs in order to understand it on its own, and that repetition is no weakness of the reply

#### Scenario: Alternative marked before the recommendation is given [SCN-AGWP722HWPHG]
- **WHEN** an alternative is marked as the recommended one before the recommendation itself is given
- **THEN** the mark conveys no more certainty than the recommendation warrants, and shows that the recommendation is conditional where it is

#### Scenario: Substantial alternatives [SCN-MB06F6HXB462]
- **WHEN** several alternatives are put to the user and they are substantial, which an alternative is when understanding it needs an explanation, consequences, trade-offs or relevant conditions of its own
- **THEN** each has a section of its own that can be understood by itself, with what it is and what it leads to in practice
- **AND** the user can compare them on the same practical consequences, told in a consistent order
- **AND** the user does not have to gather one alternative from a table, a separate description and a recommendation elsewhere

#### Scenario: Table beside the alternatives [SCN-RX1Q6EFEEVHF]
- **WHEN** a table compares substantial alternatives, such as by measurable properties, costs or other directly comparable information
- **THEN** it stands in addition to their sections and does not replace them, and no alternative has to be put together from the table and other parts of the reply

#### Scenario: Alternatives that are not substantial [SCN-MZG0C9MMDFBS]
- **WHEN** the alternatives put to the user are not substantial
- **THEN** a table alone can be sufficient

#### Scenario: Finding with what shows it [SCN-DJ8PG732FEVS]
- **WHEN** a finding is told to the user, such as a defect found in a review
- **THEN** what shows it and what it means in practice stand with it, such as the failed check beside the defect it demonstrates

#### Scenario: Unverified work beside the result [SCN-VMY1ESTP1PPK]
- **WHEN** a report states a result of which a part was not checked or not verified
- **THEN** what is unverified, which Claim and evidence [SCN-MMZQQ5RN9FBF] asks to be said, stands with the result it qualifies and stays visible there

#### Scenario: Follow-up on what was just told [SCN-JAADJD8N4ZYA]
- **WHEN** a reply follows on what the user has just been told
- **THEN** it can rely on that as Follow-up in a running discussion [SCN-AZ8EFG6JFM8D] allows, and does not have to bring it together again

### Requirement: Consequences in plain words [REQ-4JB9ZBF9E62J]
An activity SHALL say what an alternative, a recommendation, a finding or a result means in plain words, so that the user could explain what happens to the people affected.

#### Scenario: What happens to the people affected [SCN-0HNRRPPSJ5HJ]
- **WHEN** the user is told what an alternative, a recommendation, a finding or a result leads to
- **THEN** it is said as what happens to the people it affects, in words the user could use to explain it to somebody else

### Requirement: What is asked of the user [REQ-B982TNTSKPFN]
An activity SHALL make clear in what it tells the user whether the user needs to act, and exactly what an answer would settle.

#### Scenario: Something is needed from the user [SCN-469BYTC56THN]
- **WHEN** a reply needs a decision, a confirmation or a piece of information from the user
- **THEN** the user can tell that it is needed and what it is

#### Scenario: Nothing is needed [SCN-HGTVNKETZ70V]
- **WHEN** a reply needs nothing from the user
- **THEN** the user can tell that as well

#### Scenario: What an answer settles [SCN-30H3F768G2SS]
- **WHEN** the user is asked to decide or to confirm something
- **THEN** the reply makes clear exactly what an answer would settle and what it leaves as it is, such as that a choice covers who receives a message and not what the message says

### Requirement: Orientation when work is continued [REQ-PKVG3KC8FVDG]
An activity that continues existing work SHALL tell the user where the work stands, so that the user understands the current situation from the visible conversation, without reconstructing the history of the project or inspecting the files. How much it tells SHALL follow the state and complexity of the work and the context reasonably available to the user, and SHALL NOT follow a limit of sentences or words or a threshold of elapsed time or of turns.

#### Scenario: What the user can understand [SCN-3YJFQN46WNNK]
- **WHEN** an activity continues existing work
- **THEN** the user can understand, as far as each is relevant to the situation: the purpose and the current scope of the work; the important decisions and constraints that remain relevant; the current state of the work and the activity being continued; what has been completed; what has been verified and what remains unverified; the relevant open questions, risks, dependencies and blockers; and what should happen next and why
- **AND** these are information needs, and neither headings nor a fixed list that every reply repeats

#### Scenario: Simple continuation [SCN-77TBDPRJ7FS0]
- **WHEN** the state of the work is simple
- **THEN** one or two sentences can be sufficient

#### Scenario: Complex change [SCN-HH9CVXK28SB9]
- **WHEN** the change is complex, or much of it is unfinished, unverified or open
- **THEN** the explanation is as detailed as understanding the situation needs, which can be substantially more

#### Scenario: Concise and detailed continuation [SCN-15BKNPKZ5R0T]
- **WHEN** a concise continuation would give sufficient orientation
- **THEN** it is acceptable, and so is a more detailed one that gives useful additional context

#### Scenario: Just told in the same conversation [SCN-E481NK6ZACGV]
- **WHEN** something has just been told to the user and can reasonably be expected to be present to them
- **THEN** it is not repeated merely because another activity starts

#### Scenario: Fresh session [SCN-W2HQEFM55CYP]
- **WHEN** existing work is continued in a fresh session
- **THEN** the orientation is sufficient for the user to understand the relevant state of the work from the visible conversation

#### Scenario: Earlier decision beyond the next step [SCN-CJRGK9XHZF1Y]
- **WHEN** an earlier decision or constraint matters for understanding the purpose, the scope or the current state of the work
- **THEN** it is told, also when the next step does not depend on it

#### Scenario: No chronological recap [SCN-X6BD2TJYXZEQ]
- **WHEN** work is continued
- **THEN** no complete chronological account of what happened is given, unless the user asks for one or the circumstances specifically warrant it

#### Scenario: Performed, verified and recorded [SCN-GEKEWXTRKTPD]
- **WHEN** the orientation says what has been done
- **THEN** it tells apart work that was performed, work that was verified, verification that was recorded earlier, and verification whose continued validity is uncertain
- **AND** a task is not presented as currently verified merely because it is marked as completed
- **AND** the orientation by itself neither requires every check to be run again nor keeps a check from being run again: whether one is repeated, such as where earlier verification has become stale, the implementation has changed, or a small targeted check settles what would otherwise stay uncertain, follows Factual statements rest on an adequate basis [REQ-89M2TRC0TJH3] and Investigation in proportion [REQ-D4C6BAN14WGN], which hold without restriction

#### Scenario: Much that is open [SCN-ERD4FM2P4TPR]
- **WHEN** much remains open, such as a change with fourteen open questions
- **THEN** the remaining work is summarized where that is appropriate, and the relevant unresolved decisions, material risks and blockers stay visible
- **AND** those that need immediate attention or materially affect the user's understanding of the situation are explained

### Requirement: Requirements that apply to the work [REQ-2ASGVPZZM1TV]
An activity SHALL establish for itself which living requirements, of either kind, apply to the work it is responsible for, also those the change did not write and those the work affects only indirectly, and SHALL exclude a specification or a requirement only when it is reasonably established that it does not apply.

#### Scenario: Responsibility decides [SCN-TJEKB0WPVQWZ]
- **WHEN** it is asked whether an activity has to establish which requirements apply
- **THEN** what the activity is responsible for decides: wherever its result has to agree with living requirements, or it has to judge whether something agrees with them, it establishes which apply
- **AND** no list of activities says who has to, and whether the work needs a technical design makes no difference

#### Scenario: Mechanical conversion [SCN-EW1CGB5Y91XG]
- **WHEN** the work is a purely mechanical conversion of the format of files, such as the upgrade of a project's Hive files
- **THEN** no general discovery of requirements is made for it

#### Scenario: At the start [SCN-GSRDGQ2QXFS4]
- **WHEN** an activity starts work that living requirements can apply to
- **THEN** it establishes which apply before it decides, plans, builds or judges anything they could govern

#### Scenario: First level [SCN-65MG9JY9DP2V]
- **WHEN** an activity establishes which requirements apply
- **THEN** it starts from the title and the Purpose of every specification of the collections it has to consider, taken from the overview that Hive's script prints, as Overview of the specifications [REQ-CF2E56Q8GF9D] says
- **AND** the overview makes the list complete and assesses nothing: whether a specification is relevant remains for the activity to judge
- **AND** where the script cannot be run, titles and Purposes are read from the files, as Script that cannot be run [SCN-7ENFSHA8DN2Z] says

#### Scenario: Activity that decides product intent [SCN-D5RPPAB4R761]
- **WHEN** an activity explores an idea or defines product behavior
- **THEN** it considers the product collection and can leave the technical collection aside
- **AND** it turns to the technical collection when a product decision depends on feasibility or cost, when the user states a technical constraint, or when a product requirement that is changed or removed is one that technical requirements refer to

#### Scenario: Activity that works within both kinds [SCN-4CTHG6KDV3DC]
- **WHEN** an activity does anything else that requirements apply to, such as a technical design, a plan, an implementation, the correction of a defect, a review or a closing
- **THEN** it considers both collections, as far as requirements of each apply to its work
- **AND** nothing restricts what an activity may read

#### Scenario: Requirement outside the subject of the change [SCN-MZ0TNCHAAJEC]
- **WHEN** the work builds or handles something that a requirement outside the subject of the change governs, such as a screen and accessibility, personal data and data retention, or a view and a rule on who owns state
- **THEN** that requirement applies, whether or not the change names its specification

#### Scenario: Uncertainty that lies in the work [SCN-QDB60A2EQGBY]
- **WHEN** a Purpose is clear and it is uncertain whether the work is concerned, such as whether a change handles personal data
- **THEN** the work and the code are looked at
- **AND** where the work cannot say yet, the specification stays in view and is assessed again when new information emerges

#### Scenario: Uncertainty that lies in the specification [SCN-S16NC646ZEQ5]
- **WHEN** title and Purpose do not settle whether a specification is relevant
- **THEN** the investigation goes into it progressively: the names of its requirements, which the script gives on demand as Names of requirements [SCN-7WM2B6RCHVK4] says, then the statements of those that could apply, and where necessary their scenarios and the rules they incorporate by a binding reference
- **AND** it stops for each requirement as soon as it is reasonably established that the requirement applies or does not apply, and no level is the last one by rule
- **AND** a name excludes a requirement only where it reasonably establishes that

#### Scenario: Uncertainty that remains [SCN-V99QB8Q77MA1]
- **WHEN** it stays materially unclear after that investigation whether a requirement applies to the work
- **THEN** the user is told, as Material ambiguity met during work [SCN-8Y5D2J5NXMAP] says, and the requirement is neither excluded nor read one way silently

#### Scenario: Requirement that applies [SCN-74XDCPA5KM9W]
- **WHEN** a requirement applies
- **THEN** everything needed to apply it correctly is considered: its statement, its scenarios and the rules it incorporates by a binding reference

#### Scenario: State that is read [SCN-T3GTSDSNFG2X]
- **WHEN** a specification is read for a change after it was found
- **THEN** it is read in the state in which it was found: with the deltas of the change and of its declared prerequisites carried out, as What an activity builds on [SCN-5DBM9HG2P6MG] says, also where only a prerequisite alters it, which Specification that the change does not target [SCN-Z2XFFVJK5ZSY] makes available
- **AND** to assess what may remain after discard as Discarding leaves no unspecified behavior behind [REQ-AZESC14PB1FR] requires, the activity uses the requirements that will remain in force, without counting the discarded deltas or treating pending work as established

#### Scenario: Continuation and new information [SCN-0SN8WBVX4NQH]
- **WHEN** an activity is continued, or new information emerges during the work, such as an implementation that reaches into payments
- **THEN** applicability is assessed again as far as what is new can change it, and the whole discovery does not have to be repeated
- **AND** what is found to apply late reopens only what no longer holds, as Only what is invalidated [SCN-B6ZMJSFBW3M7] says

#### Scenario: Purpose that says little [SCN-P0D2V90ZQN67]
- **WHEN** a Purpose is present and says so little that it excludes nothing
- **THEN** the specification is gone into as Uncertainty that lies in the specification [SCN-S16NC646ZEQ5] says, and nothing is repaired on the way
- **AND** it can be mentioned when the activity reports, where it made finding notably harder, and does not have to be

### Requirement: Work within the requirements that apply [REQ-2P20VMBN8240]
An activity SHALL keep its work within every living requirement that applies to it, and SHALL NOT depart from one, also not under a delegation and not by stating the departure openly.

#### Scenario: Requirement the work can keep to [SCN-ZQPCC3AFC8MS]
- **WHEN** a requirement applies and the work can keep to it
- **THEN** it does, and the user is not asked about the requirement again, as Established constraint [SCN-CSEXJTJAWHP0] says

#### Scenario: Conforming alternative [SCN-1YEQMG3YYT6J]
- **WHEN** the way that was first intended would depart from a requirement, and an alternative keeps to it without a significant technical decision
- **THEN** the alternative is adopted within the authority of the current activity
- **AND** meeting a constraint does not by itself make a technical design necessary

#### Scenario: Genuine conflict [SCN-3C1KPNDR1BDW]
- **WHEN** the work cannot keep to a requirement that applies, and no such alternative exists
- **THEN** nothing is decided or built against the requirement: the conflict is recorded as an open question, in `idea.md` where it is a product requirement and in `design.md` where it is a technical one, which is created for it if the change has none, and the user is told
- **AND** only the work that depends on it waits, as Open question in an earlier artifact [SCN-5G2JQW7KH1V3] says
- **AND** where the work has no change, the activity's own rule holds: an exploration records it in the idea, and the correction of a defect is handed over as Expected behavior unclear, or the correction changes specified behavior [SCN-NWR2V3FBP488] says

#### Scenario: Conflict that only a changed requirement resolves [SCN-Y175WSAGAR18]
- **WHEN** only a change to a living technical requirement would resolve the conflict
- **THEN** the user is told exactly that, and the question stays open for Hive's `design` skill until the change is authorized and carried through or the conflict falls away

#### Scenario: Change to a requirement that the user has authorized [SCN-CNZ5469PWRD1]
- **WHEN** the user has authorized changing a requirement
- **THEN** that decision is recorded with the question and kept until it is carried through into the specification, without asking the user to decide it again
- **AND** in a regular change Hive's `specify` skill carries it through for a product requirement and Hive's `design` skill for a technical one

#### Scenario: Product requirement and technical requirement that cannot both hold [SCN-XV04PB71CRJP]
- **WHEN** a product requirement and a technical requirement cannot both hold
- **THEN** neither outranks the other: the user decides which one is to change, and the question is recorded for that one as Genuine conflict [SCN-3C1KPNDR1BDW] says

#### Scenario: Existing code that departs [SCN-5ZWF5CXWRJ1M]
- **WHEN** existing code departs from a requirement that applies to new work, such as screens that own state which a rule gives to another part
- **THEN** it is no model for the new work, which keeps to the requirement: that the code is so establishes nothing, as Evidence is not authority [SCN-6X1VT8Z9ED8N] says

#### Scenario: The rest of the software [SCN-3Y4FWDC08WET]
- **WHEN** an activity holds work against the requirements that apply
- **THEN** it examines its work and what that work affects, including existing software wherever the change imposes a new or changed obligation, and does not search the rest of the software for departures

#### Scenario: Departure that has nothing to do with the work [SCN-J758XYD1TDW4]
- **WHEN** an activity comes across software that departs from a living requirement, of either kind, and the departure has nothing to do with the work at hand
- **THEN** it is a defect, and the requirement stands, as Implementation that departs [SCN-CXZMXX13R8PP] says: the user is told when the activity reports, with what departs, where, and that Hive's `fix` skill fits
- **AND** it is neither corrected nor recorded, and the work at hand does not grow

#### Scenario: Departure the work rests on [SCN-ZFMPE1128VAZ]
- **WHEN** the work at hand rests on such a departure, or the departure affects its assumptions, its evidence or its correctness
- **THEN** it is not incidental: it is recorded where it belongs, as a finding or an open question in the responsible artifact, with what it means for the work

#### Scenario: Existing software conflicts with a proposed obligation [SCN-K1HC6B8AGJ9V]
- **WHEN** an activity proposes a new or changed obligation of either kind
- **THEN** it examines the existing implementation for discrepancies wherever that new or changed obligation would apply
- **AND** if a discrepancy is found then or later, the user is told what departs and where, and decides whether to address it in this change, introduce the obligation through a separate migration or agree on an explicitly narrower scope first
- **AND** leaving a known discrepancy within the agreed scope for later blocks consolidation as New or changed obligation [SCN-5NZMRNZ5DE02] says
- **AND** intent that existed before and that Hive's `bootstrap` skill establishes is no such proposal: where the software does not satisfy it, Intended behavior established, software differs [SCN-5KVN7REGXM1D] holds
- **AND** that exception sets aside only the choice among the three ways: conformance to such intent is shown as far as for any new obligation, as Conformance wherever a requirement applies [SCN-2Z5VWATDT2WH] says

#### Scenario: Separate migration [SCN-DCA1R2AA4ARP]
- **WHEN** the user chooses a separate migration to introduce the obligation
- **THEN** the current change leaves that obligation out of its deltas and the separate artifact preserves decisions already made, their intended scope, established rationale and known discrepancies
- **AND** where the migration is independent, the user chooses whether to defer it as an idea or start a separate change
- **AND** the current change may follow the intended architecture wherever existing requirements permit it, without making the proposed obligation binding before consolidation as [SCN-3EPK3CH96TH8] says
- **AND** where the current change relies on the migration, it needs a declared dependency on a change as Dependency of a single operation [REQ-GD5GNPNT9S36] requires, and an idea cannot provide it

#### Scenario: Discrepancy kept in the current change [SCN-ZQ40FP2NCSZ4]
- **WHEN** the user chooses to resolve a discrepancy in the current change
- **THEN** the work and its verification are accounted for in the change, including when the discrepancy comes to light during implementation
- **AND** affected work stays outstanding until the discrepancy is resolved and conformance shown as [REQ-CD8DH6NNXTER] requires

#### Scenario: Narrower obligation first [SCN-5KHS6WEY9JK8]
- **WHEN** the user chooses to establish a narrower obligation first
- **THEN** the requirement itself states the agreed boundary as Scope of a requirement [REQ-VSVHH38HVH9C] requires, and the narrower scope must still be verified in full for the obligation being introduced

### Requirement: Conformance is shown [REQ-CD8DH6NNXTER]
Verification SHALL show conformance to every living requirement that applies to the work, including those the change did not write, and to every new or changed product or technical obligation wherever it applies. It SHALL cover all direct and indirect effects of the work, including effects on components the implementation leaves untouched.

#### Scenario: Requirement the change did not write [SCN-9YGNFQWV3DPS]
- **WHEN** a living requirement applies to the work of a change that did not write it
- **THEN** the verification of the change holds a check that would fail if the work, or what it affects, departed from the requirement
- **AND** for a change that is built without tasks, the evidence under `Verification` covers it, as Change without tasks [SCN-2ZJ76P69YE97] says

#### Scenario: How far the verification reaches [SCN-M1AMC19DJ3A7]
- **WHEN** a requirement reaches beyond the implementation work
- **THEN** verification covers every part of the software subject to a new or changed obligation, together with all effects of the implementation under the requirements that apply
- **AND** unaffected software under unchanged obligations needs no further verification
- **AND** one case does not show a requirement that holds for everything the work adds: two new screens are both shown to be accessible
- **AND** this holds as well where the work is the first to put something into the scope of the requirement

#### Scenario: Verification by inspection [SCN-6JXZQGEVSZGE]
- **WHEN** no check can be run that would show conformance
- **THEN** an inspection can show it: it is named as one, and it actually establishes the property
- **AND** it does not take the place of an executable check that is required, as Required verification [SCN-BNSJKV82TGBF] says
- **AND** no automated check of the architecture is required for its own sake

#### Scenario: Meaning changes through a scenario or a reference [SCN-JZA3ABGNEPCW]
- **WHEN** an activity assesses the effects of a change to a requirement, including through a scenario or a rule incorporated by a binding reference
- **THEN** verification follows the change in meaning even where the requirement's own statement is untouched, across both kinds of intent
- **AND** where the affected scope cannot reliably be narrowed, verification covers the entire potentially affected scope

#### Scenario: Editorial change [SCN-G4QXC0H0C97T]
- **WHEN** only the wording changes and every obligation keeps its meaning
- **THEN** the edit alone calls for no additional verification of the implementation

#### Scenario: Relaxation or removal [SCN-YQP8XHMT1P55]
- **WHEN** a change relaxes or removes an obligation
- **THEN** its actual consequences and the obligations that remain determine what needs verification, and no check demands conformance to the part that ceased to apply

#### Scenario: Nothing yet in scope [SCN-Y5C7BS31J2BK]
- **WHEN** a change introduces or changes an obligation
- **THEN** its evidence says what fell within scope and what was examined
- **AND** where nothing fell within scope, the evidence establishes that absence and claims no demonstrated conformance of the implementation
