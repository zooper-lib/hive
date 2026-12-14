# Technical design (design)

## Purpose
What Hive's `design` skill reliably achieves for one change beyond what `specs/skills/activities.md` requires of every activity: the significant technical decisions that have to be made before the change can be built, made openly with their reasons and grounded in the code as it is, as `design.md`, with the behavior left untouched.

## ADDED Requirements

### Requirement: Design starts from settled behavior
The skill SHALL design only on behavior that is settled, and SHALL establish that for itself at every start.

#### Scenario: Open behavioral question
- **WHEN** `Open Questions` in `idea.md` is absent or lists a question
- **THEN** no decision that depends on it is designed, the user is told which question is open and what it holds up, and Hive's `specify` skill is recommended

#### Scenario: Delta that no longer fits
- **WHEN** a delta of the change does not validate
- **THEN** that is a question about behavior, recorded in `idea.md`, and the design does not build on the delta

#### Scenario: Prerequisite that is not built
- **WHEN** the change depends on another pending change
- **THEN** it can be designed before that change is built, on the prerequisite's deltas and its design

### Requirement: The decisions are found in the code as it is
The skill SHALL find the technical decisions by taking the behavior of the change to the existing code, the project's guides and its earlier decisions, and SHALL keep apart what is given, what is significant and still to be decided, and what is an ordinary detail.

#### Scenario: Governed by the project
- **WHEN** a guide, a convention, an earlier decision or an established constraint settles a point
- **THEN** it is followed and referred to, and it is not decided again or weighed against alternatives

#### Scenario: Significant decision
- **WHEN** choosing differently, or choosing without noticing, would make a real difference to the software or to the work that follows, and nothing settles the point
- **THEN** it is a decision for `design.md`

#### Scenario: Ordinary detail
- **WHEN** the alternatives of a point come to much the same, or it is easily changed
- **THEN** it is left to planning and implementation and is not put to the user

#### Scenario: What has to be decided is said first
- **WHEN** the decisions have been found
- **THEN** the user is told what is given, which decisions have to be made, and what is left to implementation, before the first decision is discussed, and can correct that or delegate decisions
- **AND** `design.md` names each of these decisions as an open question from that moment, and holds no decision the user has not seen

#### Scenario: Change that needs no design
- **WHEN** no significant decision is left to make
- **THEN** the user is told so, and no `design.md` is written

### Requirement: Decisions are made openly
The skill SHALL make each significant decision with the user or within a delegation, and SHALL record what is decided and why.

#### Scenario: Decision put to the user
- **WHEN** a significant decision is put to the user
- **THEN** the alternatives that are really available stand side by side with what each costs and makes possible, with the architect's recommendation and what it gives up
- **AND** what the developer's look at the existing code and the tester's look at how it fails and is verified changed is told as theirs

#### Scenario: Requirement on the design that is unsettled
- **WHEN** something that decides between the alternatives is not known, such as the expected load
- **THEN** that is settled first

#### Scenario: Decision under a delegation
- **WHEN** the user has left technical decisions to Hive
- **THEN** each significant one is still recorded in `design.md` with its reason, and the ones that matter are named when the design completes

#### Scenario: Decision recorded
- **WHEN** a decision is made
- **THEN** it stands under a heading of its own in `design.md` when it is made, saying what is decided and why, and referring to the guide it follows instead of repeating it

#### Scenario: Decision that later work has to know
- **WHEN** a decision holds beyond the change, such as a new convention or an architectural decision
- **THEN** the decision says so and where in the project's knowledge it would belong, and it is written there only with the user's approval

### Requirement: Behavior stays with product definition
The skill SHALL decide no behavior, and SHALL return every question about what the software does to the product definition.

#### Scenario: Gaps are looked for before the decisions
- **WHEN** the decisions are being found
- **THEN** each requirement is examined for the states it can meet, also states brought about outside the change, and for how it fails, and a state the specifications do not cover is raised before the first decision is discussed

#### Scenario: Gap found while designing
- **WHEN** the design shows that the specifications do not say what the software does in a case, say it in a way that can be read differently, or contradict each other
- **THEN** the question goes under `Open Questions` in `idea.md`, naming the capability or requirement, the user is told, and the design is not complete while it is open

#### Scenario: Behavior a technical decision would settle
- **WHEN** a technical decision would settle along the way when something is refused, under which condition, who may do it or who may learn of it
- **THEN** that part is a question about behavior, also under a delegation of technical decisions and also when the user answers it during the design

#### Scenario: Design states no behavior
- **WHEN** the design is complete
- **THEN** every statement in `design.md` about a refusal, a condition, a permission, an outcome or the meaning of a term of the specifications is held by the specifications

### Requirement: Design is complete when the change can be built
The skill SHALL call a design complete only when every requirement of the change can be built with the decisions made and the project's conventions, without a further significant decision.

#### Scenario: Complete design
- **WHEN** every requirement and scenario was taken through the decisions, each decision agrees with the project's guides and earlier decisions or departs from them openly, it is clear how the behavior will be verified, and no question is open in `idea.md` or `design.md`
- **THEN** `None` is written under `Open Questions` in `design.md`

#### Scenario: Design changed after work was built on it
- **WHEN** a decision changes what `tasks.md`, built work or recorded evidence rests on
- **THEN** only the tasks and evidence that no longer hold are reopened, a question is recorded in `tasks.md` where the plan no longer covers the change, and nothing is replanned here

#### Scenario: Experiment
- **WHEN** a design question is answered by trying something out
- **THEN** what was tried is removed again, and the change is not built
