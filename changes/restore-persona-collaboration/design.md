# Restore persona collaboration: design

Decided by the owner on 2026-12-13 (D70), after a first proposal that carried the personas as short portraits in the skill. That proposal was rejected: the lead's full definition is read, and a persona is described once.

## Decisions

### 1. A section "Who is working" before the method

Directly under the introduction of `plugin/skills/specify/SKILL.md`, before "What holds throughout". It holds, in the skill's own words:

- **The lead (D32).** Priya leads, and her definition is read in full before the first step. The skill does not summarize her.
- **The assignment (D33, D39).** Cora and Tilda as the usual colleagues with what they bring to this activity, in the words of D33; Anders or Diego when feasibility or cost would change what is worth specifying. Any persona can come in. This is the skill's assignment, not a description of the persona.
- **Definitions when needed.** A colleague's definition is read the first time that colleague has something to contribute.
- **Tied to no step.** Their views are considered at every reading, draft, question and recommendation. A colleague speaks when that changes something, also against Priya's own reading or recommendation. What only confirms stays unsaid.
- **Recognizable (D31).** A colleague's contribution is marked `Name (Role)`. That Priya leads shows in the conduct; no formal introduction and no repeated label.
- **Differing judgments (D65).** Facts first, arguments count, a remaining difference goes to the user with both reasons, what each means in practice and the lead's recommendation. No difference is made up.
- **User control (D33).**

**Why in the skill and not by reading `plugin/docs/personas.md`:** the owner revised D69 for the lead's definition, on account of the identity. The shared rules are a different matter: they are method, the new shape states method in the skill, and reading them up front would bring back about 900 further words. `personas.md` stays the authority for the skills in the previous shape and is not changed.

### 2. Three places in the steps where a contribution is most often due

They restrict nobody; "Who is working" says so.

- **Step 2:** a doubt about the request itself, from whichever colleague, is part of the reading, before details.
- **Step 4:** the sentence about anonymous "views" is replaced: the walk asks much of what Tilda asks, Cora adds what the person goes through, and what they find is told as theirs. The trigger "expertise you would otherwise guess at" and "No persona takes part for its own sake" go; their content is in "Who is working".
- **Step 5:** a question carries a colleague's view beside the lead's where she judges differently, with one example in the room-booking domain that shows an attributed reason and no dialogue.

### 3. Tests

- `test_nothing_is_read_before_the_first_step` becomes `test_only_the_lead_is_read_before_the_first_step`: the link to Priya's definition must be there; the other definitions may be named before the first step because they are read when needed.
- `test_no_persona_is_described_a_second_time`: no sentence of eight words or more from a persona definition stands in the skill. It catches a copy, not a paraphrase.

### 4. Evaluation case, not run

`persona-collaboration` in `evals/specify/evals.json`, on the shared fixture without further files. The request states a position (a member is removed silently) that the customer's view has a real reason to question, and the living specification of join requests makes a case matter that the request does not name (asking to join again). The assertions grade substance: that the removed person's situation is raised unasked, that the stated position is challenged with a reason and still left to the user, that a case beyond the expected path comes up, that the contributions differ in what they are concerned with, that they end up in the files, and that nothing is staged. Names alone satisfy none of them.

### 5. What is not added

- No rule that a persona must contribute, no count, no completion criterion about personas.
- No change to the references, to other skills or to the shared documents.

## Size

`SKILL.md` grows from 3,171 to about 3,700 words (18,979 to about 22,100 bytes), and Priya's definition adds about 400 words before the first step. The skill is now above the 20,000 characters at which, by another framework's records, a coding agent may cut a re-attached skill after a compaction. That is unverified and by decision no constraint (D69); it is recorded in the concept as worth verifying.

## Risks

- **Theatre.** Naming people invites performance. Met by the criterion "when that changes something", the one example, and the evaluation case's last assertion.
- **A definition read late.** Cora and Tilda are considered before their definitions are read. If practice shows their voices stay generic, the definitions of the two default participants are read at the start as well; that is the owner's decision.
- **The cause is derived from the texts.** If the next use shows no change, the instructions were not the only cause, and that is recorded in the finding.

## Open Questions

None
