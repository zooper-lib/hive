# Skill authoring [DELTA-1H1B3D1V5B8M]
**Creates:** SPEC-93CHQHFZE6Q0

## Purpose
What holds whenever a skill of Hive, an instruction in one of its references, or a shared document that skills read is written or changed, whoever does it: which edits this covers, what an edit starts from and has to preserve, what needs the maintainer's agreement, which edits are made within a change, what may be claimed about the result, what counts as an improvement, and what the authoring standard has to provide. An author is the person or agent who makes the edit. The maintainer decides what Hive is intended to do. How instructions are best worded, represented and placed is the standard's own matter and is not specified here.

## ADDED Requirements

### Requirement: Meaningful edits [DELTA-HZ9VWYP4JR2F]
**Creates:** REQ-BXF2Q7FM1D76

The requirements of this specification SHALL hold for every meaningful edit to a skill, to the instructions in its references, or to a shared instructional or reference document that skills read, editorial edits included.

#### Scenario: Editorial edit [SCN-2DDGPYZZEQH0]
- **WHEN** an edit improves wording, structure, representation or placement and is meant to change no obligation
- **THEN** these requirements hold for it

#### Scenario: Addition inside other work [SCN-MJ5GF7RFSR1M]
- **WHEN** a rule is added to a skill as part of a change that is about something else
- **THEN** these requirements hold for that addition

#### Scenario: Trivial mechanical correction [SCN-FEDEQ0ZKPSC7]
- **WHEN** an edit is a mechanical correction with no meaningful effect on how the text is interpreted, structured or carried out, such as a typo
- **THEN** these requirements do not apply to it

#### Scenario: Shared document [SCN-17RNMM0X8Z7J]
- **WHEN** a shared document is edited
- **THEN** these requirements hold for the edit, and what is specific to the structure and execution of a single skill does not extend to the document automatically
- **AND** the distinct responsibility of the document is preserved

#### Scenario: Document that defines a format [SCN-EN6JTMRR7KPT]
- **WHEN** the wording or organization of a document that defines an established format is improved
- **THEN** the format and its agreed meaning stay as they are, and a change to the format itself follows Hive's process for changes

#### Scenario: Persona definition [SCN-J087MFYZ9Q1F]
- **WHEN** a persona definition is edited
- **THEN** this specification does not cover the edit

### Requirement: Behavior as the basis [DELTA-FFB4WDCKX4VS]
**Creates:** REQ-C5VYTQW2HVD6

An author SHALL take the behavior a passage is to produce, as the specifications establish it, as the basis of an edit, and SHALL change that behavior only through Hive's process for changes.

#### Scenario: Behavior before the wording [SCN-Q7ZMKGER6YB6]
- **WHEN** a passage is edited, also a single one
- **THEN** the edit starts from the decisions, actions, checks and outcomes the passage is to produce, and not from its wording alone

#### Scenario: Requirement and working method [SCN-V7WAV36ZRTKJ]
- **WHEN** an author establishes what a passage has to achieve
- **THEN** what a specification or another authoritative source establishes, and every established safeguard, is binding, and what the skill adds beyond these to reach it is its working method

#### Scenario: Instruction that differs from what is established [SCN-88M8XCE7NVJ4]
- **WHEN** an instruction and what is established for it differ, or seem to
- **THEN** neither is assumed to be the wrong one: which situation applies is established first, from the living specifications, the project's knowledge and, where applicable, the nature of the failure
- **AND** neither text is reworded to match the other before that

#### Scenario: Instruction that departs from established behavior [SCN-SETM3C1RKRW5]
- **WHEN** the authoritative sources establish what is expected, and the instruction departs from it
- **THEN** it is a defect and is handled as one: its correction meets what A defect is corrected only against established behavior [REQ-Y70DC8QB0C3H], No correction before the cause is known [REQ-X3WFDDDM84RY] and The correction is shown by evidence [REQ-SR92FJX8P6BC] require

#### Scenario: Instruction that goes beyond its specification [SCN-MH65WJEM51S7]
- **WHEN** an instruction asks for more than a specification states
- **THEN** it is established whether it is a legitimate safeguard, part of the working method or an unintended restriction, and it is not treated as a defect merely because no requirement states it

#### Scenario: Specification that is silent [SCN-VRPZ320PSKYK]
- **WHEN** no specification states the behavior
- **THEN** that alone leaves no product question open: what is expected can be established from the project's knowledge or the nature of the failure

#### Scenario: Product decision that remains [SCN-DWHA327PRC8W]
- **WHEN** what is expected cannot be established and a genuine product decision remains
- **THEN** it is put to the maintainer and settled through Hive's process for changes

#### Scenario: Edit that would change what is agreed [SCN-M33FMH90E909]
- **WHEN** an edit would change what an agent is expected to do under a specification
- **THEN** it is not made as an edit to the instructions: the question is stated, and the behavior is agreed through Hive's process for changes first

### Requirement: Edit that keeps behavior [DELTA-22PV0E4952VF]
**Creates:** REQ-19F9RXAK7B74

An edit that is neither an agreed change of behavior, an agreed revision of the working method nor the correction of a defect SHALL preserve every established obligation, safeguard, condition and exception, who decides, how strongly each binds, and the established working method, and SHALL add no obligation, no restriction and no working method.

#### Scenario: Reworded, restructured or moved passage [SCN-RJ6RQM8VJR7J]
- **WHEN** a passage is reworded, restructured, given another representation or moved
- **THEN** each obligation, safeguard, condition and exception of the earlier text holds in the new text, for the same cases and with the same strength

#### Scenario: Sufficiency turned into a restriction [SCN-DKB8P3Y6Y729]
- **WHEN** a rewording turns what was enough into what alone is allowed, such as "name and reference are enough" into "name and reference only"
- **THEN** the edit has not kept the behavior

#### Scenario: Instruction that also stands elsewhere [SCN-CY3677Q18659]
- **WHEN** an instruction is removed because another instruction says the same
- **THEN** the edit keeps the behavior only if every path still reaches the other instruction and nothing is lost that the removed one contributed at its place: a concrete application, a safeguard for that situation, an independent verification or necessary context

#### Scenario: Addition that improves how established guidance is communicated [SCN-3KRJ82WZNJM2]
- **WHEN** an addition introduces no new obligation, restriction or working method, such as a clarification or explanation, a reason that helps the agent apply an existing instruction correctly, an example that illustrates established behavior, an explicit statement of an obligation or condition that already applies, a better representation of existing decision logic, or guidance that makes the existing method easier to understand and apply without changing it
- **THEN** the edit keeps the behavior, and the addition is judged as Guidance earns its place [REQ-HAW5KXQKGPTC] requires

#### Scenario: Addition that asks for more [SCN-1DR2SS8D5G7D]
- **WHEN** an addition introduces something the agent is newly required to do, check, investigate, decide, produce or document, or a new restriction on how the agent may achieve the result
- **THEN** the edit has not kept the behavior: where it neither changes agreed behavior nor corrects a defect, it is a revision of the working method, as Revision of the working method [REQ-CRWGEES1WCQR] requires
- **AND** that the addition serves an objective that is already agreed does not by itself authorize it

#### Scenario: Agreed change of behavior [SCN-M6X5RAJ3H138]
- **WHEN** a change of behavior was explicitly agreed
- **THEN** the result is judged against the newly agreed behavior, and the earlier obligations it replaces are not preserved

### Requirement: Revision of the working method [DELTA-ANQAN0ZZ8MXY]
**Creates:** REQ-CRWGEES1WCQR

An author SHALL add to, remove from or otherwise change an established working method of a skill, or omit or weaken existing guidance on the expectation that an agent manages without it, only with the maintainer's agreement to that concrete revision.

**Rationale:** That an agent manages without an instruction, or would notice a shortfall, is usually an expectation and not something shown. And accumulating new obligations is not to be easier than simplifying existing ones.

#### Scenario: Opportunity seen during other work [SCN-QT5M3VYJWPYJ]
- **WHEN** an author who works on a passage sees guidance the agent probably does not need, a method that restricts without need, or a better way to the same result
- **THEN** the existing guidance is not weakened in that edit, and an opportunity that matters is raised separately

#### Scenario: Adding, removing and modifying [SCN-RXS8W4H90RJJ]
- **WHEN** a revision adds to a working method, removes from it or modifies it
- **THEN** the same agreement and the same way of carrying it out hold for each

#### Scenario: What the maintainer is shown [SCN-ME707JYN9JH9]
- **WHEN** such a revision is proposed
- **THEN** the maintainer is shown the concrete alternative, its basis, the expected benefit, the risks and what the existing coverage could detect

#### Scenario: Revisions that depend on one decision [SCN-3F94Y6X7HQ8G]
- **WHEN** several proposed revisions depend on the same decision
- **THEN** they can be put together, and single sentences are not put up for agreement one by one without need

#### Scenario: Agreed revision [SCN-2CPVQFPWC7W7]
- **WHEN** the maintainer agreed to a revision
- **THEN** it is carried out within a change, as When an edit needs a change [REQ-0343YBR9T1B3] requires, and without the same agreement being asked for again

#### Scenario: Method that is challenged [SCN-1032KGEAA4YB]
- **WHEN** an existing method, step or check is challenged on its usefulness
- **THEN** what a specification requires and every established safeguard stay binding unless a change to them was explicitly agreed, and only the way of reaching them is in question

### Requirement: When an edit needs a change [DELTA-EJZBX5M87192]
**Creates:** REQ-0343YBR9T1B3

Whether an edit to a skill is made within a change of Hive's own development process SHALL depend on the kind of the edit, and not on its extent, the number of findings or the number of sessions it takes.

#### Scenario: Editorial improvement [SCN-8M349W39YYQ1]
- **WHEN** an edit preserves what Edit that keeps behavior [REQ-19F9RXAK7B74] requires, however substantial it is
- **THEN** it can be made directly, without a change

#### Scenario: Revision of the working method [SCN-YWQWM8R1JG1P]
- **WHEN** the maintainer agreed to a revision of the working method
- **THEN** it is carried out within a change
- **AND** that change has no delta where the agreed behavior stays as it is

#### Scenario: Change of agreed behavior [SCN-9TBM5XEHV04W]
- **WHEN** an edit would change agreed behavior
- **THEN** it follows Hive's process for changes from the product definition on, as Behavior as the basis [REQ-C5VYTQW2HVD6] requires

#### Scenario: Correction of a defect [SCN-Q7X9ZX65W862]
- **WHEN** an instruction that departs from established behavior is corrected
- **THEN** no change is needed for it, unless it becomes a regular change as A defect is corrected only against established behavior [REQ-Y70DC8QB0C3H] and Result without an artifact, or a handover that loses nothing [REQ-07G3W0ZYF97R] provide

#### Scenario: Change the maintainer chooses [SCN-E4BW9C1GBDQT]
- **WHEN** the maintainer explicitly chooses to have an improvement carried out within a change
- **THEN** it is, whatever its kind

#### Scenario: Change that already applies [SCN-4AGVVYTHFY1K]
- **WHEN** a change exists that the edit belongs to
- **THEN** that change is used where appropriate, and no further one is created without need

#### Scenario: Evaluation that would be useful [SCN-8KGEQR9ZKQX1]
- **WHEN** evaluating the behavior with an edit would be useful
- **THEN** that alone does not make a change necessary

### Requirement: What is claimed about an edit [DELTA-Q52KXGK29CKP]
**Creates:** REQ-286XXH2W8F58

An author SHALL claim about an edit only what its basis supports, and SHALL keep apart what reading establishes, what is expected of an agent and what a run has shown.

**References:**
- Detection [REQ-W8VY7R4D737G]

#### Scenario: Edit justified by reading [SCN-7FQNV1W2DXQD]
- **WHEN** reading establishes that an edit keeps what it has to preserve
- **THEN** that is what is claimed, and what an agent does with the new text is reported as not shown by a run

#### Scenario: Expectation about an agent [SCN-MAC5F3MB150V]
- **WHEN** a claim rests on what an agent knows or will do and this was not observed under relevant conditions
- **THEN** it is stated as an expectation

#### Scenario: Case that passes [SCN-917BK20CTZYZ]
- **WHEN** an evaluation case passes after an edit
- **THEN** it counts as evidence only for behavior whose loss the case could have detected

#### Scenario: Smaller skill [SCN-XHHYP0CTQRP0]
- **WHEN** an edit makes a skill smaller
- **THEN** a lower effort of carrying it out is claimed only where it was observed, and otherwise only the smaller size

### Requirement: What counts as an improvement [DELTA-124Q9WTDEYYW]
**Creates:** REQ-BP7YM5NT8412

An edit SHALL count as an improvement of a skill by what it does for the result of the activity and for the effort of reaching it: first the quality and reliability of the result and the fulfilment of the activity's own responsibilities, then the total effort of a successful execution. The size of the instructions SHALL count as one part of that effort and never as the primary aim.

**References:**
- Footprint [REQ-3GV5425QEANH]

#### Scenario: Saving that costs a responsibility [SCN-991K1871XW1Q]
- **WHEN** a shorter or simpler instruction would let the activity miss a required outcome, lose a safeguard, or leave to a later activity a decision or an investigation that is its own
- **THEN** it is a regression, whatever it saves

#### Scenario: Activity judged by its own responsibilities [SCN-WNFV78N59KJK]
- **WHEN** the result of a skill is judged
- **THEN** it is judged by the responsibilities of its activity, and that the next activity can begin does not show that they are fulfilled

#### Scenario: Total effort [SCN-DDK6QVA1MKYV]
- **WHEN** the effort of an execution is judged
- **THEN** it includes what the instructions make the agent read, investigate and produce, the retries, what the user has to correct or supply, and work that returns to an earlier activity

#### Scenario: More guidance and less effort [SCN-2KH3ZEYA322Y]
- **WHEN** added guidance lets an agent reach the same or a better result with clearly less investigation, fewer corrections or less intervention by the user
- **THEN** it can be an improvement although the skill grows, also in what is read before its first action

#### Scenario: Smaller instructions [SCN-WSM4SN442AE8]
- **WHEN** an edit makes the instructions smaller and takes nothing from the result
- **THEN** it is an improvement as far as the reduction brings a real benefit

### Requirement: Guidance earns its place [DELTA-2KS90KZWNKB7]
**Creates:** REQ-HAW5KXQKGPTC

Guidance in a skill, existing or proposed, SHALL be judged by the concrete benefit it contributes to the result or to the way the result is reached, and by whether less guidance obtains that benefit as reliably.

#### Scenario: What the agent already has [SCN-289RR11VWNPN]
- **WHEN** guidance is written or judged
- **THEN** what the agent or its host reliably provides, and what the agent can readily establish from the project, is taken into account
- **AND** what is Hive's own stays: its definitions, who decides, its safeguards and the distinctions the agent needs

#### Scenario: Benefit beyond preventing a mistake [SCN-ZK839TRR2DRF]
- **WHEN** a method improves the result, spares investigation, makes the outcome more consistent or reduces intervention by the user
- **THEN** that is a benefit, also where an agent would reach a correct result without it

#### Scenario: Guidance that restricts [SCN-RP23KX75W53Q]
- **WHEN** guidance prescribes more than its benefit needs
- **THEN** the restriction it puts on a capable agent counts as a cost

#### Scenario: Benefit that is shown [SCN-WY5SV1P7KTYM]
- **WHEN** a benefit of an existing instruction is shown
- **THEN** the benefit is to be kept, and whether another way obtains it with less remains a legitimate question, which is settled as Revision of the working method [REQ-CRWGEES1WCQR] requires

### Requirement: Authoring standard [DELTA-MHGKVJMYHFJF]
**Creates:** REQ-ANGS713RR7P9

The repository SHALL hold one authoring standard for Hive's skills and the shared documents they read that an author reaches from the repository's agent instructions, whose short criteria are sufficient for ordinary maintenance, and that is applied at a depth in proportion to the scope and risk of the edit.

#### Scenario: Ordinary edit [SCN-R7S61Z5468NN]
- **WHEN** an agent changes a skill in the course of other work
- **THEN** the agent instructions lead it to the short criteria, and these are enough as the method for the edit: neither this specification nor further guidance has to be read for it

#### Scenario: Substantial revision [SCN-Q2YYRT8NGNK4]
- **WHEN** a working method is revised or a whole skill is reworked
- **THEN** more detailed guidance and the procedures for such work are available and are read as far as that work needs them
- **AND** they apply the same criteria at greater depth, not a second set

#### Scenario: One definition [SCN-FFR2WVAMJ9XE]
- **WHEN** the short criteria, the detailed guidance and the agent instructions concern the same requirement
- **THEN** one of them defines it, and another recalls or applies it only where that has value at the point of action

#### Scenario: No procedure added to an edit [SCN-98JQ1Q8VNC1N]
- **WHEN** the standard is applied to an edit
- **THEN** it asks for no written answer, classification, inventory or record for single instructions, no separate comparison of the meaning of the old and the new text for every edit, and no evaluation of a single instruction, beyond what the repository already requires

#### Scenario: Guidance refined from experience [SCN-VFQ20ZJR57E1]
- **WHEN** the practical guidance of the standard is refined: its preferences of wording and representation, its techniques, examples and procedures
- **THEN** this specification does not change, as long as its requirements are still met

#### Scenario: Standard turned against its purpose [SCN-CSWM9PDT2B9D]
- **WHEN** a revision of the standard would make a smaller text its primary aim, or would no longer have instructions judged as What counts as an improvement [REQ-BP7YM5NT8412] and Guidance earns its place [REQ-HAW5KXQKGPTC] require
- **THEN** the revision contradicts this specification

#### Scenario: Standard applied to itself [SCN-0JQ61AZYQW3J]
- **WHEN** the standard is written or changed
- **THEN** it meets its own criteria
