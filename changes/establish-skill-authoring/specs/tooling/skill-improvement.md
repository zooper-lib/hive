# Skill improvement [DELTA-0EQRP0QWMZ87]
**Creates:** SPEC-K81RT63TBH7Q

## Purpose
What the repository's capability for reviewing and improving Hive's existing skills, and the shared documents they read, reliably does for the maintainer: the improvement work it organizes and performs on a request, what it applies on its own and what it prepares for the maintainer's decision, how it checks and verifies its result, what it hands back, and how the work continues across sessions and into Hive's own process. What holds for any edit to a skill is defined in Skill authoring [SPEC-93CHQHFZE6Q0]; this specification states only what is distinct to the capability. It serves the maintainers of this repository and is no activity of Hive.

## ADDED Requirements

### Requirement: Use on request [DELTA-A63XT4DDS0KA]
**Creates:** REQ-ECHYM71QD8W9

The capability SHALL do its work when the maintainer asks for a review, an assessment, an improvement or an optimization of an existing skill or shared document, and SHALL take a request in natural language as sufficient.

#### Scenario: Request in the maintainer's words [SCN-EQRN6R9ADNNP]
- **WHEN** the maintainer asks in ordinary words to review, improve or optimize a skill, without naming the capability
- **THEN** the capability is used for it

#### Scenario: What a request names [SCN-3AAAVJRD40V8]
- **WHEN** a request names a whole skill, a part of one, several skills or a shared document
- **THEN** the work covers what was named, at a depth in proportion to the request, its dependencies and its risks

#### Scenario: Ordinary maintenance [SCN-ATJJZW49PYM8]
- **WHEN** a skill is edited in the course of other work
- **THEN** the edit goes by the authoring standard directly, as Authoring standard [REQ-ANGS713RR7P9] provides, and the capability is not started for it

#### Scenario: Installed Hive [SCN-82RVAHA2ZPN9]
- **WHEN** Hive is installed in a project
- **THEN** the capability is not among what is installed, and no activity of Hive depends on it

#### Scenario: Persona definition or new skill [SCN-N3S3TKE5CC29]
- **WHEN** a request asks to improve a persona definition or to create a new skill
- **THEN** the capability says that this is outside what it does, and changes nothing for it

### Requirement: Review [DELTA-8JM74NR9WVNJ]
**Creates:** REQ-X9AWT91G68ZC

On a request to review or assess, the capability SHALL give analysis and recommendations, and SHALL change no file of the project unless the maintainer explicitly authorizes recording its results.

#### Scenario: Result of a review [SCN-7TNKXBDZZC7F]
- **WHEN** a review is finished
- **THEN** the findings and proposals are presented to the maintainer, as concrete as Concrete improvements [REQ-TTRFW2YPKX8H] requires, and no skill and no shared document was changed

#### Scenario: Nothing recorded without a word [SCN-57ZAC0HRBBTG]
- **WHEN** a review yields findings worth keeping
- **THEN** no idea and no other file is created or modified unless the maintainer explicitly authorizes recording them, and what is then recorded is preserved as Work that continues [REQ-NY50GNHGDH3V] provides

#### Scenario: Evaluation in a review [SCN-YE5C93Q1QX5A]
- **WHEN** a review finds that behavioral verification is warranted
- **THEN** it proposes the evaluation and carries out none

### Requirement: Understanding before changing [DELTA-EAPHJZBX71ZD]
**Creates:** REQ-YYBB72J1KNAE

The capability SHALL establish what a skill has to achieve and what depends on it before it changes or recommends anything, at a depth in proportion to the request.

#### Scenario: What the skill has to achieve [SCN-T3YWPJ21Q0Z1]
- **WHEN** a skill is taken up
- **THEN** the responsibilities of its activity are established from its specification, from the requirements that hold for every activity, and from any pending change that alters them
- **AND** what is required is told apart from working method, as Behavior as the basis [REQ-C5VYTQW2HVD6] requires

#### Scenario: What depends on a part [SCN-VEJR2WY3382D]
- **WHEN** a part of a skill is to be changed
- **THEN** what depends on it is established: the other paths of the skill, its references, passages kept identical in several skills, other skills that state the same rule, and the checks and budgets that apply to it

#### Scenario: Shared document [SCN-J6CX9HXQ6ZZY]
- **WHEN** a shared document is taken up or affected
- **THEN** what it has to achieve is established from its own responsibility and from what the skills that use it need of it, all of those skills are identified, and how the modification could affect each is established in proportion to the modification, its consequences and its risks
- **AND** this alone calls for no comprehensive review and no behavioral evaluation of every such skill

#### Scenario: Pending change that affects the skill [SCN-S8DR006SE14R]
- **WHEN** a pending change affects a skill that is taken up
- **THEN** the capability identifies the change and establishes which instructions and dependencies it affects
- **AND** it may analyze those passages, identify opportunities in them and explain how its findings relate to that change

#### Scenario: Behavior that only a pending change holds [SCN-K3Q1373KMN4R]
- **WHEN** a pending change proposes or is implementing behavior
- **THEN** that behavior is told apart from what is established, and the capability does not implement it on its own

#### Scenario: What is known about its behavior [SCN-JE11R6D499N6]
- **WHEN** a skill is taken up
- **THEN** what the repository records about how it behaves is taken into account: the results of evaluations, which cases cover which behavior, and what those cases are able to detect

#### Scenario: Earlier work [SCN-S2YSDYBCX7XN]
- **WHEN** findings, proposals or decisions about the skill already exist
- **THEN** they are reused after their continued applicability was checked against the present skill, the specifications and the available evidence
- **AND** an outdated finding is not treated as current, analysis is not repeated without need, and a declined proposal is made again only where new evidence or materially changed circumstances justify it

#### Scenario: Focused request [SCN-TYRR8MEHGBT2]
- **WHEN** a request concerns a part of a skill
- **THEN** the affected behavior and its relevant dependencies are examined, and the work is not turned into a comprehensive review of the whole skill, its references and its evaluation history

#### Scenario: Persona definitions [SCN-Q8WDATWQJZ5Y]
- **WHEN** a skill is analyzed
- **THEN** the persona definitions it uses are considered as dependencies, including what they add to the effort of an execution, to the placement of instructions, to possible redundancy and to the working method
- **AND** an overlap between a definition and an instruction of the skill does not by itself establish redundancy
- **AND** a meaningful opportunity or problem that involves a definition is reported, the definition is not modified, and the work is not widened into an investigation of how personas perform

### Requirement: Opportunities for improvement [DELTA-FMMFCEBYAGR7]
**Creates:** REQ-8FGWQ5ERBXZG

The capability SHALL be able to identify and address what is worth improving across the respects in which a skill can be improved that this requirement names, SHALL examine in a request what the objective, scope, dependencies, risks and findings of that request call for, and SHALL count as a finding only what the files bear out and what has a concrete consequence.

#### Scenario: Respects in which a skill can be improved [SCN-Q511CBSC6EE6]
- **WHEN** a request calls for it
- **THEN** the capability can identify and address opportunities in the text of a skill, the logic of its decisions, the necessity of its guidance, its working method, the organization and loading of its instructions, the effort its execution takes, and shortfalls in how it fulfils the responsibilities of its activity
- **AND** these illustrate the intended breadth: they are no exhaustive classification and no checklist for a request

#### Scenario: What a request examines [SCN-5YFNNPF4RB51]
- **WHEN** a request is carried out
- **THEN** what is examined, and how deeply, follows the objective, scope, dependencies, risks and findings of that request
- **AND** a focused improvement brings no examination of every respect with it merely because the respects are named here

#### Scenario: Direction of an improvement [SCN-RF1QPZ07CR16]
- **WHEN** an opportunity is pursued
- **THEN** the improvement may add guidance, remove guidance, change its representation or reconsider the working method behind it

#### Scenario: Effort of an execution [SCN-2AFM038H6CDG]
- **WHEN** the effort of executing a skill is examined
- **THEN** work that its instructions cause without need is looked for, such as repeated or unnecessary investigation, reads and tool operations, avoidable intermediate work and output, unnecessary questions, confirmations and interventions by the user, references loaded too early or without need, avoidable rework and returns to an earlier activity, and work that could be simpler without the activity's responsibilities being compromised
- **AND** the size of the instructions is one consideration among these, as What counts as an improvement [REQ-BP7YM5NT8412] defines

#### Scenario: Organization and loading [SCN-BJ9J6PN7EMGT]
- **WHEN** the organization of a skill's instructions is examined
- **THEN** it is considered what belongs in the skill, in its references and in shared documents, whether existing separations are useful, and whether substantial routines, exceptional paths, examples or supporting material could be loaded more selectively
- **AND** weighed are how reliably it is recognized that material is needed, whether essential safeguards stay available, what the paths share, what an additional read costs, and orientation, recovery and continuation after a coding agent has compacted the conversation
- **AND** both moving material out of the skill and bringing material back into it can be an improvement, while the skill stays complete for its usual path as Carried out from the skill [REQ-SQWZKVSZ9GX4] requires

#### Scenario: Criteria it judges by [SCN-WFV60HKSSG0D]
- **WHEN** the capability judges instructions
- **THEN** it applies the authoring standard and keeps no criteria of its own beside it, and it judges an improvement as What counts as an improvement [REQ-BP7YM5NT8412] and Guidance earns its place [REQ-HAW5KXQKGPTC] require

#### Scenario: Working method that generally works [SCN-7KA4QCK4X3YY]
- **WHEN** the present working method of a skill generally works
- **THEN** it can still be challenged: whether another approach to the same responsibility would give better decisions, more complete results, greater reliability, less unnecessary work or a better balance between guidance and professional judgment, also across several instructions or steps together

#### Scenario: Finding that is checked [SCN-F61V7N7GXRR0]
- **WHEN** something is noticed
- **THEN** it counts as a finding only once it was checked against the files and its concrete consequence is named, and a mere preference is dropped

#### Scenario: Basis of an opportunity [SCN-QFRTTJ1NBH9W]
- **WHEN** an opportunity is put forward
- **THEN** it is said whether it was identified by reading, is supported by existing evidence of executions, or needs further investigation or evaluation

#### Scenario: Reading as the agent that carries the skill out [SCN-GMDGD33AW6KP]
- **WHEN** a revision is examined or checked
- **THEN** the capability can have the skill read from the position of the agent that carries it out, by a reader who at that point has no more than that agent would have, and so knows neither the authoring criteria, the earlier text nor what the revision intends, and it makes appropriate use of this, particularly for a substantial revision
- **AND** such a reading is strongly recommended for a substantial rework and required for none, and whether it is used follows the nature and scope of the revision

#### Scenario: Uninformed reading that cannot be had [SCN-BEADYTZBMH30]
- **WHEN** the conditions for a genuinely uninformed reading cannot be established
- **THEN** the capability says so, and a reading by an informed reader is not presented as an uninformed one
- **AND** the work depends neither on further agents, nor on a particular ability of the coding agent, nor on a further approval

#### Scenario: Completeness [SCN-W5D7S5VV2MG3]
- **WHEN** the capability reports what it found
- **THEN** it does not claim to have found every weakness or opportunity
- **AND** that it supports each kind of improvement this requirement names can be demonstrated

### Requirement: Cause of a weakness [DELTA-4Y5ZMXCVA0B9]
**Creates:** REQ-Y769J5JKFX9N

The capability SHALL investigate the cause of a weakness itself as far as is reasonably possible within the authorized scope, and SHALL NOT present a correction as established while its cause is a guess.

#### Scenario: Cause unknown at first [SCN-7BZ5502QQA4W]
- **WHEN** the cause of a weakness is not known
- **THEN** the capability investigates it from the available sources, the existing evidence and analysis in proportion, and does not hand the investigation back merely because the cause was unknown at first

#### Scenario: Cause that cannot be established [SCN-QD64Y3CGY45X]
- **WHEN** the cause cannot be established with what is available, or establishing it would need further authorization, evaluation runs, evidence that is not available or disproportionate effort
- **THEN** the capability explains what remains uncertain and what would help to establish the cause, and recommends a next step

### Requirement: Concrete improvements [DELTA-VK31BHZ24DTE]
**Creates:** REQ-TTRFW2YPKX8H

The capability SHALL develop each opportunity it pursues into a concrete improvement, and SHALL leave unchanged what no worthwhile improvement was found for.

#### Scenario: Revised text [SCN-M6M7HDJFH92X]
- **WHEN** an opportunity is pursued
- **THEN** the result is the revised instructions themselves, or a concrete alternative to them, and not a remark that something could be better

#### Scenario: Nothing worth improving [SCN-YR3KNYB6519V]
- **WHEN** no worthwhile improvement is identified for a passage or for a whole skill
- **THEN** leaving it unchanged is a valid result and is reported as such

### Requirement: Improvements applied on a request [DELTA-8BXVBQ33WA36]
**Creates:** REQ-KHEJW8QCTVVS

On a request to improve or optimize, the capability SHALL apply within the requested scope, as one coherent result, the editorial improvements that preserve what Edit that keeps behavior [REQ-19F9RXAK7B74] requires and that neither a pending change nor a size budget stands against, and SHALL apply nothing else without the maintainer's decision.

#### Scenario: Editorial improvement [SCN-BDCE9KSH3BZB]
- **WHEN** an improvement to wording, representation, structure or placement, an addition that introduces no new obligation, restriction or working method, or the removal of a real redundancy, preserves what has to be preserved
- **THEN** it is applied in the working tree, however substantial it is, and no change is needed for it, as When an edit needs a change [REQ-0343YBR9T1B3] provides

#### Scenario: Doubt about what an edit preserves [SCN-4CEBV1SFWH9J]
- **WHEN** it is uncertain whether an edit preserves what has to be preserved
- **THEN** the capability first investigates this itself, from the authoritative sources and the evidence, in proportion to the edit
- **AND** where material uncertainty remains, the edit is prepared as a concrete proposal for the maintainer and is not applied

#### Scenario: Behavior not shown by a run [SCN-9YCMGAEBPGG9]
- **WHEN** reading justifies an editorial improvement and no evaluation has shown that an agent behaves the same with it
- **THEN** the missing evaluation alone does not hold the improvement back

#### Scenario: Passage that a pending change concerns [SCN-G4MT125S32Y5]
- **WHEN** an improvement would conflict with, duplicate or invalidate the work, the decisions or the evidence of a pending change
- **THEN** the capability does not modify that passage on its own
- **AND** where appropriate it proposes carrying the improvement into that change, and preserves the findings for it as Work that continues [REQ-NY50GNHGDH3V] provides

#### Scenario: Coherent result [SCN-P8KNFCRJM4KB]
- **WHEN** improvements are applied
- **THEN** they are consistent with each other and with the skill as a whole, and the whole skill remains what its behavior is judged by, also when the request named a part

#### Scenario: Several skills [SCN-AN6H19PGPQ55]
- **WHEN** a request names several skills
- **THEN** relevant interactions and shared causes are identified, and the authorized scope is not widened on the capability's own judgment

#### Scenario: Improvements that do not depend on what is open [SCN-G0WPKEX5KN73]
- **WHEN** something else is open: a proposal awaits the maintainer's decision, a cause is not established, coverage is missing, or a pending change holds a passage
- **THEN** the independent improvements the capability is authorized to apply are applied all the same

### Requirement: What waits for the maintainer [DELTA-GZ0WN83ZTKWE]
**Creates:** REQ-0R5J92KCWH9E

The capability SHALL prepare, and SHALL NOT apply on its own, whatever needs the maintainer's decision or authorization: a revision of a working method, the correction of an instruction that departs from established behavior, a change of agreed behavior, work beyond the requested scope, and a higher size budget.

#### Scenario: Revision of a working method [SCN-2DSE8M1GMV22]
- **WHEN** the capability proposes to add to, remove from or otherwise change an established working method, or to reduce guidance on an expectation about what an agent can do
- **THEN** it prepares a concrete alternative, shows the maintainer what Revision of the working method [REQ-CRWGEES1WCQR] requires, and applies nothing of it before the maintainer agreed

#### Scenario: Instruction that departs from established behavior [SCN-Y4YZT0NPQ3AZ]
- **WHEN** the authoritative sources establish that an instruction departs from what is expected
- **THEN** the capability investigates the discrepancy and shows the maintainer the requirement concerned, the discrepancy, the proposed correction, its consequences and the verification needed
- **AND** the maintainer is asked to authorize the correction, not to decide the established behavior again
- **AND** the instruction concerned is left unchanged until this is settled

#### Scenario: Authorization and evaluation asked together [SCN-PSDBEXH9EWPS]
- **WHEN** a correction needs evaluation runs
- **THEN** the request to authorize the correction can come with the proposal of the cases and the expected number of runs, and the two authorizations stay distinguishable

#### Scenario: Evidence of a discrepancy [SCN-RP49DGSEZS28]
- **WHEN** a discrepancy is reported
- **THEN** it is said whether it was established by reading or observed as a failure in an execution

#### Scenario: Change of agreed behavior [SCN-7CSN02DKD7ET]
- **WHEN** an opportunity would change agreed behavior, or a genuine product decision remains
- **THEN** the instructions are not changed for it: the question is stated to the maintainer and is settled through Hive's process for changes, as Behavior as the basis [REQ-C5VYTQW2HVD6] requires

#### Scenario: Beyond the requested scope [SCN-NK6TMFJZ56WA]
- **WHEN** an improvement requires a modification outside the requested scope, such as to a passage kept identical in several skills, to another skill with the same cause, or to a shared document
- **THEN** the capability explains the dependency, the proposed improvement and its consequences, and asks for the scope to be extended
- **AND** it changes no single occurrence in a way that leaves the others inconsistent, and no skill outside the authorized scope

#### Scenario: Shared document named in the request [SCN-W1VYB06Y6B04]
- **WHEN** a request names a shared document
- **THEN** editorial improvements to that document are authorized within the same limits as for a skill
- **AND** that several skills use the document does not call for an approval for each of them, while a modification of one of those skills still has to be within the authorized scope

#### Scenario: Size budget [SCN-7T2V1YTSZBXN]
- **WHEN** an improvement needs more than the size budget of a skill allows
- **THEN** the capability proposes the increase with its reason and raises the budget only after the maintainer explicitly authorized it

#### Scenario: Related proposals [SCN-CX3NSPBYM9GX]
- **WHEN** several proposals of any kind share a cause or depend on the same decision
- **THEN** they can be put together, as Revision of the working method [REQ-CRWGEES1WCQR] provides for revisions

#### Scenario: What accepting a proposal starts [SCN-VESPEVNRTXBB]
- **WHEN** a revision of a working method or the correction of an instruction is proposed
- **THEN** the proposal says what accepting it will start: establishing the change through Hive's product definition, or beginning Hive's resolution of the defect

#### Scenario: Agreement to carry a proposal out [SCN-VNDZ7ER3W68Q]
- **WHEN** the maintainer agrees to carrying a proposal out
- **THEN** that is sufficient authorization for the transition that was presented and agreed, which the capability then makes as Work that continues [REQ-NY50GNHGDH3V] provides, and the same authorization is not asked for again
- **AND** it authorizes no further activity of Hive, no evaluation run, no Git operation and no additional scope

#### Scenario: Agreement with the substance only [SCN-Y2DF5B1C8HYF]
- **WHEN** the maintainer agrees with the substance of a proposal and explicitly defers carrying it out
- **THEN** the decision is preserved as Work that continues [REQ-NY50GNHGDH3V] provides, and no activity is started

#### Scenario: Answer that is unclear [SCN-19H127MPHEKX]
- **WHEN** an answer does not show whether carrying a proposal out is authorized
- **THEN** nothing is started on it

#### Scenario: Extension that was authorized [SCN-RG3WFXNW9716]
- **WHEN** the maintainer authorized an extension of the scope or a higher size budget
- **THEN** the capability carries that work out without asking for the same authorization again

### Requirement: Limits that always hold [DELTA-6DRXBQD9834E]
**Creates:** REQ-YEYM4DBFKVEM

The capability SHALL NOT stage or commit anything, change a living specification, or carry out an evaluation run without the maintainer's instruction or approval, and SHALL keep every requirement of the repository that applies to the work it does.

#### Scenario: Result of an improvement [SCN-RK1DG2F5DV10]
- **WHEN** improvements were applied
- **THEN** they stand in the working tree, and nothing is staged or committed without the maintainer's instruction

#### Scenario: Requirement of the repository [SCN-5214W2Z8RYQN]
- **WHEN** the repository requires something of an edit to a skill, such as the account of what was shortened or moved, or the evaluation of a change to what a skill makes an agent do
- **THEN** it holds for the capability's work as for any other

#### Scenario: Hive's own process [SCN-BXQDK9R6P37Y]
- **WHEN** work of the capability reaches an activity of Hive, such as a change or the resolution of a defect
- **THEN** the responsibilities and the limits of authority of that activity hold, also for when a following activity may begin, and the capability replaces none of them

### Requirement: Check of the result [DELTA-ZJM35PRSKS68]
**Creates:** REQ-R25YC7V4YX3X

The capability SHALL check its own result before it reports, both for what had to be preserved and for whether the intended improvement was achieved, and SHALL correct what the check finds within its authorization.

#### Scenario: Against the specification [SCN-ZBJF0APRVPDP]
- **WHEN** improvements were applied
- **THEN** what was revised is checked against what the specifications require of it

#### Scenario: What had to be preserved [SCN-G1FR5B59J1NZ]
- **WHEN** text was reworded, shortened or moved
- **THEN** it is checked that what Edit that keeps behavior [REQ-19F9RXAK7B74] requires is preserved

#### Scenario: Improvement that was intended [SCN-PWG7RQZENZQ0]
- **WHEN** an improvement was applied
- **THEN** it is checked whether it achieves what it was for, and an edit that preserves every obligation and brings little practical benefit is reconsidered

#### Scenario: Checks of the repository [SCN-SJVPWX4GZ7CF]
- **WHEN** improvements were applied
- **THEN** the automated checks the repository requires for such a modification are run, and it is said which were run and which were not

#### Scenario: Something the check finds [SCN-STBH1FNX5BCT]
- **WHEN** the check finds a loss, an inconsistency or an improvement that did not come about
- **THEN** it is corrected before the report where that is within the authorization, and reported otherwise

#### Scenario: Depth of the check [SCN-249G6WF6F7CA]
- **WHEN** the check is planned
- **THEN** its depth follows the objective, scope, nature and risk of the revision: a comparison of the earlier with the new text, a reading of the new text in its own right, or both

### Requirement: Behavioral verification [DELTA-4SKYACHF6QPY]
**Creates:** REQ-7QXKVK5X4EGD

The capability SHALL recognize where verifying behavior by evaluation is required or warranted for an improvement, and SHALL propose it with what it would take, keeping apart whether an improvement is authorized, whether it needs a change, and what verification it calls for.

#### Scenario: Verification that is warranted [SCN-GVMNV67JFRSE]
- **WHEN** an improvement could influence what an agent does, as a substantial restructuring or rewording can although every stated obligation is preserved
- **THEN** the capability explains what should be evaluated and why, and proposes suitable coverage
- **AND** this is a recommendation: no evaluation becomes mandatory for an editorial improvement by it, and no change becomes necessary by it, as When an edit needs a change [REQ-0343YBR9T1B3] provides

#### Scenario: What the existing cases can show [SCN-G23MTD34J4VZ]
- **WHEN** verification is considered
- **THEN** the capability determines which existing cases are relevant to the improvement and what they are able to detect

#### Scenario: Coverage that is missing [SCN-CEGYN87ZFFEZ]
- **WHEN** meaningful coverage is missing or insufficient
- **THEN** the capability prepares a concrete proposal that says, as applicable, which required behavior or intended improvement lacks coverage, which wrong behavior a suitable case would have to detect, the conditions and situations that distinguish it, whether an existing case could be extended or a new one is needed, and which proposed improvements depend on it
- **AND** developing or modifying evaluation cases or checks is not among the capability's own work

#### Scenario: Verification that is mandatory [SCN-KEQTATW0QP4H]
- **WHEN** the repository requires behavioral verification for a modification and the coverage for it is missing
- **THEN** the coverage is addressed before that modification is applied

#### Scenario: Effort shown before approval [SCN-273YH53R4SDC]
- **WHEN** approval for evaluation runs is requested
- **THEN** the expected effort is shown first: the cases, the total number of runs across cases, repetitions and versions, and the controls required
- **AND** an approval covers only the runs it names

#### Scenario: Baseline [SCN-8AWYYSJ51BD9]
- **WHEN** a comparison with the earlier state is required, or may be wanted later
- **THEN** a baseline that is identifiable and suitable for the comparison is preserved before the edit where required, and a comparison proposed after editorial work uses the preserved earlier version where there is one
- **AND** neither a commit nor the discarding of work is required for this

### Requirement: Approved evaluation [DELTA-Y4CJ82GBADQZ]
**Creates:** REQ-NP5FSF72J4JN

The capability SHALL carry out the evaluations the maintainer approved with the repository's existing cases, tooling, grading and procedures, and SHALL take the result through to what follows from it.

**References:**
- Valid run [REQ-WS8Z6CWA94XQ]
- Detection [REQ-W8VY7R4D737G]
- Footprint [REQ-3GV5425QEANH]

#### Scenario: Runs that were approved [SCN-QCKTZZ92YW06]
- **WHEN** the maintainer approved runs
- **THEN** the capability carries them out as the repository requires of every evaluation run, records the results where the repository records them, and builds no evaluation machinery of its own

#### Scenario: Preservation and benefit [SCN-SCFQ6SQKDRK3]
- **WHEN** results are interpreted
- **THEN** both are addressed: whether required behavior is preserved, and whether the intended improvement came about, by comparing where relevant the quality of decisions and results, unnecessary investigation, generated work, tool operations, interventions by the user and the effort of the execution
- **AND** that the existing regression cases pass does not alone establish that the intended improvement was achieved

#### Scenario: What a result is [SCN-VY8ZZJV2QSCH]
- **WHEN** results are reported
- **THEN** measured results, findings from reading, reasonable expectations and remaining uncertainty are kept apart, as What is claimed about an edit [REQ-286XXH2W8F58] requires

#### Scenario: Unwelcome result [SCN-P3ZB4K1QQKQ5]
- **WHEN** an evaluation shows a regression, an improvement without effect or an unexpected consequence
- **THEN** the capability investigates the cause in proportion, reconsiders the improvement and corrects what is within its authorization
- **AND** for further decisions, modifications or runs it prepares proposals, and starts no further runs on its own

#### Scenario: Within a change [SCN-RT9G7N7DN55D]
- **WHEN** the work belongs to a change of Hive's process
- **THEN** evaluation follows the design, the plan and the implementation of that change, and no evaluation process runs beside them

### Requirement: Handover [DELTA-GTVTZAWJ0GPB]
**Creates:** REQ-R9K6CY6G2TP6

The capability SHALL hand its result over so that the maintainer understands the meaningful improvements, their effects, the decisions still needed and the limits of the evidence, without reconstructing the analysis and without reviewing a list of single wording changes.

#### Scenario: Improvements made [SCN-6JRNHKNK6HEG]
- **WHEN** improvements were applied
- **THEN** each meaningful one is described by what it achieves, and it is said where its benefit is supported by evidence and where it is an expectation

#### Scenario: Decisions still needed [SCN-W88BYMVJ2Q1V]
- **WHEN** proposals, corrections or extensions await the maintainer
- **THEN** each can be decided from the handover alone

#### Scenario: Limits of the evidence [SCN-W2YAEK6A8NPZ]
- **WHEN** the result is handed over
- **THEN** it says what was checked and how, what stays unverified and which verification is warranted, and it keeps size and effort apart as What is claimed about an edit [REQ-286XXH2W8F58] requires

#### Scenario: Where the work stands [SCN-YJ4AFTP7JAYP]
- **WHEN** the result is handed over
- **THEN** it says what was modified in the working tree, what was preserved for later and where, and what comes next

### Requirement: Work that continues [DELTA-DB52MATR44CH]
**Creates:** REQ-NY50GNHGDH3V

The capability SHALL preserve in Hive's ideas, on a request to improve or where the maintainer authorized recording, what has to outlast the conversation, and SHALL carry agreed or authorized work into the process of Hive it belongs to, so that the maintainer neither reconstructs the analysis nor organizes the transition by hand.

#### Scenario: Material that has to survive [SCN-278YD77BJX1T]
- **WHEN** an improvement request yields proposals, findings or decisions that are needed beyond the conversation
- **THEN** they are preserved in an idea with enough to continue without the conversation: the concrete proposal, its basis, the expected benefit, the risks and coverage, and the decision or uncertainty that remains, in proportion to the proposal

#### Scenario: Where it is kept [SCN-V1K50MNMAZH6]
- **WHEN** material is preserved
- **THEN** an existing idea that fits is used, a new one is created only when necessary, and the material is organized by coherent subject and purpose, with no rule of one idea for each skill and no separate idea for every proposal

#### Scenario: Nothing that has to survive [SCN-AQ9B1WFCYZXX]
- **WHEN** a request yields nothing beyond the applied improvements and what the repository requires for their verification
- **THEN** no idea is needed, and applied editorial improvements need no inventory in one

#### Scenario: Declined proposal [SCN-RTYF16S0P59T]
- **WHEN** the maintainer declines a proposal
- **THEN** the decision and its reason are kept where they help to avoid the same investigation or recommendation without new evidence, and the proposal is not kept as an open question
- **AND** no list of every rejected suggestion is kept, and no idea is created only for history of no consequence

#### Scenario: Agreement that is not yet carried forward [SCN-N1A1P7B5MQBE]
- **WHEN** the maintainer agreed to a revision or a correction, and it is deferred or the conversation could end before it has been carried forward
- **THEN** the agreement and its context are preserved until they have been carried forward

#### Scenario: Into a change [SCN-EAWM8NDYASBW]
- **WHEN** the maintainer agreed to carrying out a revision of a working method
- **THEN** the change is established through Hive's product definition, from the idea that holds the material where there is one, taken up in whole or in part as Where a product definition starts [REQ-54SY2WFMG7Q3] provides, with the findings, decisions and evidence carried forward and related revisions together where that is coherent
- **AND** a change that already applies is used, and what is not taken up stays where it belongs without being defined twice

#### Scenario: Into the resolution of a defect [SCN-K9P46QHJR14H]
- **WHEN** the maintainer agreed to carrying out the correction of an instruction that departs from established behavior
- **THEN** Hive's existing resolution of defects is begun for it, with the investigation, the evidence, the proposed correction and the decisions carried forward
- **AND** the conditions under which a defect becomes a regular change, or belongs to an implementation still in progress, hold as A defect is corrected only against established behavior [REQ-Y70DC8QB0C3H] defines

#### Scenario: Coverage that has to be built [SCN-9XKDCX6ZTAKV]
- **WHEN** evaluation cases or checks have to be developed or modified
- **THEN** the findings and the proposed coverage are carried into the change or the resolution of a defect they belong to

#### Scenario: No tracking of its own [SCN-AH4BP0EC74SY]
- **WHEN** material is preserved or carried forward
- **THEN** no tracking system, no identifiers for proposals and no artifact format of the capability's own are used
