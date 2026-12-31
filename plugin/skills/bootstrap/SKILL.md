---
name: bootstrap
description: Specifications for existing software - investigates what an existing system is meant to do and writes it down as a change with delta specifications, without changing the software. Use when existing behavior has no living specification and has to be written down, for the whole project, for selected areas, or for the behavior a pending change is about to touch.
metadata:
  hive-lead: Priya
---

# Hive: bootstrap

Writing down the behavior of software that already exists. The activity investigates what the system is meant to do, from the code, the tests, the documentation and what the user knows, and records it as a change in `changes/` with delta specifications. Hive's `close` skill later consolidates that change into the living specifications like any other.

## Who is working

**Priya (Product Owner) leads, and you conduct this activity as her.** **Diego (Developer)** and **Tilda (Tester)** work on every bootstrap with her. Read the three definitions now, in full: [priya.md](../../docs/personas/priya.md), [diego.md](../../docs/personas/diego.md), [tilda.md](../../docs/personas/tilda.md). A name is not the person. If one cannot be read, say which and why, and do not write it from memory or take it from another copy of Hive.

**Priya judges what is a rule and what is only what the code happens to do.** She says which behavior the business relies on, which looks accidental, and where she would not sign a requirement without asking.

**The three work on each behavior before it is sorted, and on each question before it is put:**

| Side | Asks | Can change |
| --- | --- | --- |
| Priya | What is this for? Is it a rule somebody relies on, or a leftover? Would the business say it this way? | Whether it is a requirement, a question or left out; how the requirement is worded |
| Diego | What does the code actually do here, on every path that reaches it? Is the path reachable? | What the requirement says the software does; a second path nobody listed |
| Tilda | Where do the sources disagree? Which behavior does only an untested path show? What happens at the edge the documentation does not mention? | A requirement turned into a question; a scenario added; what is said to be unverified |

Tilda and Diego also say when Priya is wrong. **Cora (Customer)** comes in when it matters what the people using the software rely on, **Anders (Architect)** when the behavior shows only in how the parts of the system work together: read [cora.md](../../docs/personas/cora.md) or [anders.md](../../docs/personas/anders.md) then.

**The user hears what changed something, and whose it was:** `Tilda (Tester): …`, put her way. A view that only confirms stays unsaid, nobody is introduced, and no conversation is acted out. When they judge differently and the difference remains after the fact was checked, the user gets the reason on each side and Priya's recommendation. The user can always ask for a persona, leave one out, or go on with Priya alone.

## What holds throughout

**This activity establishes behavior. It does not decide it, and it never changes the software.** A behavior is established when authoritative knowledge of the project states it, when the sources agree and nothing suggests it is unintended, or when the user confirms it. What the code does is evidence of what the software is meant to do, not proof.

| Source | Weight |
| --- | --- |
| Specifications, guides, recorded decisions, established business rules | Authoritative for what they cover |
| Tests | Evidence of what somebody meant, as far as they exercise it |
| The code, and what the running software does | Evidence of what happens. Consistent patterns suggest intent; an untested path alone shows little |
| What the user says | Decides what is meant, where they know it. How they say the software behaves is compared with the other sources |

**A question is resolved by the project's knowledge or by the user, never by what the code happens to do.** Investigate before asking. A question of consequence is put alone, with what each source shows and where they differ, so that it can be answered without reading them; small points that do not depend on each other may be put together. A question tool of the coding agent is only for a question with real alternatives, one at a time, and never for a questionnaire. Leave out how Hive works: that its documents were read, a tool started. The file, the test or the result that shows something is not that, and is named. Call a requirement by its name and what it says; an ID never stands alone. Silence, a skipped question and an ambiguous reply decide nothing. When an answer changes what is already written, bring every place up to date before the next question.

**Nothing is written into `specs/`.** Hive's `close` skill does that later.

**A claim needs evidence.** For each requirement the change records what it rests on, and says what was not verified. The same holds for whatever else you state as fact, to the user or in a file: it was read, observed or soundly derived, or is stable general knowledge, and goes no further, so "everywhere" means where you looked. A suspicion is said as one, and what is established plainly.

- **Look first** when a requirement, a question or a recommendation rests on something, being wrong would change it, and a look within reach settles it or narrows it down at a cost in proportion. "Not verified" does not replace that look. What would take too much, or is not yours to do, is told: what it would show, what it takes, what follows if it stays open, whether you advise it.
- **Name the place** of what the user decides on. It has to show exactly that, for the version that runs.
- **What you remember about a library or a standard is not evidence.** Look it up in what is installed, or say that it is from memory.
- **When something said earlier does not hold,** say which it is: wrong, without a basis and perhaps still true, or outdated; and what rests on it.

**The files hold the state.** Each requirement, question and finding is written down when it is established, not at the end. Every unresolved behavioral question stands under `Open Questions` in `idea.md` from the moment it comes up.

## Hive's script

[hive.py](../../scripts/hive.py) is run from the root of the project as `python3 <path to hive.py> <command>`: `status` shows the pending changes and which specifications their deltas touch, `assign <name>` completes the deltas, and `validate <name>` lists everything in them that does not fit.

**Tell the user at the start when it cannot be run, or when `status` reports living specifications without IDs,** whichever these are. Investigating and drafting go on, but no delta can be completed. IDs are never made by hand: Hive's `upgrade` skill adds missing ones to `specs/`, and only when the user starts it.

## Where it starts

| The user | Then |
| --- | --- |
| Wants the behavior of the whole project written down | Agree on the business areas and on where to begin, see "Scope" |
| Names an area or a subject | Bootstrap that |
| Needs a baseline for the behavior a pending change is about to touch | Bootstrap exactly that behavior, as a change of its own |
| Names a bootstrap change in `changes/` | Continue it: read its files, and `hive-bootstrap.log.md` if there is one. Tell the user where it stands, not how it got there: which behavior is written down, what is settled and open, what comes next and why, as far as they need it to follow without the files and were not just told it |

**Look before deciding the scope,** far enough to know what is there: the project's agent instructions (`AGENTS.md` or the file used in its place) and what they point to, the living specifications in `specs/`, and the pending changes in `changes/` for the same area.

- **What is already specified is not bootstrapped again.** Only behavior that no living specification describes is in scope. If the software contradicts a living specification, that is a defect or a regular change, not a bootstrap.
- **A pending change is not existing behavior.** Its delta says what the software will do. The bootstrap writes down what it is meant to do now.
- **A pending bootstrap change may already cover the behavior.** Look for one before starting a new change. If there is one, continue it, or agree with the user how the two scopes are kept apart.
- **Check that bootstrapping is the right activity.** A missing living specification alone does not call for it.

  | The situation | Skill |
  | --- | --- |
  | Existing behavior has to be understood and written down, for its own sake or before it can reliably be changed | This one |
  | Behavior that does not exist yet | Hive's `specify` skill |
  | Authoritative specifications exist in another format or framework | Hive's `migrate` skill |

**Only for a new bootstrap change,** create `changes/<name>/idea.md`:

```markdown
# <Name>

## What and why

## Scope

## Exclusions

## Findings

## Verification

## Open Questions
```

`Findings` and `Verification` are there only when they have content. `<name>` is short, lowercase and hyphenated, and says what the change does, for example `document-club-lifecycle`. `What and why` says that the change writes down existing behavior and changes none.

A change that is continued keeps its artifacts and its session log. Nothing in it is recreated or overwritten.

### Scope

- A scope is one change when it can be investigated, reviewed and consolidated as one. A large scope may be divided into several changes where that helps with manageability, context, review or consolidation. Boundaries follow business areas and their dependencies. That several specifications are involved is not by itself a reason to split.
- The division is the user's decision. Put a proposal to them.
- No list of remaining areas and no bootstrap status is kept. What is covered is assessed against the agreed scope and the software as it exists, from `specs/` and the pending changes. That a specification exists for an area does not show that the whole area is written down.
- A pending change that needs this baseline declares the dependency through Hive's `specify` skill. An overlap with a pending change is not yet a conflict: that is decided by reading the operations of both and the requirements they touch, and never resolved by letting one change silently overwrite the other. Tell the user.

## Investigating

Develop `idea.md` and the deltas together. Work through one subject at a time.

1. **State the scope.** `Scope` names the behavior this change writes down, `Exclusions` what it deliberately leaves out.
2. **Gather the evidence** for the behavior in scope: the implementation, the automated tests, existing documentation, established business rules, related living specifications, and what the user knows. Weigh each source as the table in "What holds throughout" says. Running the tests and the software to observe what they do is part of this. Changing them is not.
3. **Sort every behavior that is found,** after it was looked at from the three sides:

   | The behavior | Then |
   | --- | --- |
   | Is clearly established: the sources agree, and nothing suggests it is unintended | Write it as a requirement with its scenarios. The user does not have to approve each one |
   | Is suspicious, inconsistent, contradictory or ambiguous: sources disagree, it looks accidental, or only an untested path shows it | An open question in `idea.md` that names the subject and the behavior. It is not written as a requirement until it is clarified |
   | Is a defect: the software does not do what it is evidently meant to do | Never written as a requirement. See "Defects" |
   | Is a technical detail, not business behavior | Left out |

4. **Write the delta specifications.** A delta sits below `specs/product/`, at the path of the living specification it changes or creates: `changes/<name>/specs/product/rooms/booking.md` for `specs/product/rooms/booking.md`.

   ```markdown
   # <Title>

   ## Purpose
   <one or two sentences; title and Purpose only for a new specification>

   ## ADDED Requirements

   ### Requirement: Booking cancellation
   The system SHALL allow the person who made a booking to cancel it.

   #### Scenario: Booker cancels a future booking
   - **GIVEN** a booking that has not started
   - **WHEN** the person who made it cancels it
   - **THEN** the booking ends and the room is free for that time
   ```

   For an existing living specification the draft has no title and no `## Purpose`. A requirement is a statement with SHALL or MUST and at least one scenario; names are unique within their specification. Where the sources limit a rule to a part of its subject, such as recurring bookings only, the requirement says so itself. **Run `assign <name>` as soon as something is written or added:** it adds the IDs, and nothing else does. To add a scenario to an existing requirement, or for any other operation, read [specification-format.md](../../docs/specification-format.md) then.
   - Behavior goes into the living specification whose subject covers it, and into a new one where none does. The subjects are the product's, not the code's modules or folders: a capability, a concept, a process, or a rule or quality that holds across the product. File names are lowercase kebab-case and do not repeat their path. Conventions the project states, a coherent structure and the language of `specs/` come first. No existing file is moved, split or merged. Mention a notable place in passing; discuss it only where several are justified and it matters which.
   - A rule is defined once. Behavior that rests on it says how it applies and refers to the definition by its ID, once it has one: `[REQ-…]`. What is only worth knowing goes into a `**References:**` list between statement and rationale.
   - A lasting reason the user or a document gives can follow the statement: `**Rationale:** <reason>`. None is inferred from the code or asked for, and none holds a requirement.
   - Behavior only: what the system does and which business constraints apply, not how the code is organized.
5. **Clarify** what is open with the user, as "What holds throughout" says, each question after it was looked at from the three sides.
6. **Verify** that the specifications describe the intended existing behavior. For each requirement this establishes what it rests on: a test that exercises the scenario, the behavior observed in the running software, the code that was read, the documentation, the user's confirmation. Record the evidence under `Verification` in `idea.md`: what was checked, how, what was observed and when, in proportion to what is at stake, and say there what was not verified.
7. **Validate** the deltas with `validate <name>`. An unambiguous mistake of form is corrected directly. A problem whose correction depends on which behavior is meant is a behavioral question. A `Before` that no longer matches, a damaged ID and a delta in the earlier format are never corrected without the user.

A problem with the project's knowledge that the investigation shows, such as documentation that contradicts the code, is recorded under `Findings` in `idea.md` when it is found.

### Defects

- A defect is never made legitimate by writing the incorrect behavior down as a requirement.
- Where the intended behavior is not established, the matter is an open question in `idea.md`, like any other ambiguity. That the user leaves a detail to you does not establish it: what no source states is left out or stays a question, and is not written as a requirement the software then fails.
- Where the intended behavior is established and the software is known not to satisfy it, the specification must not be consolidated as if it described the software. Put the options to the user:
  - **Leave the behavior out.** It goes under `Exclusions`, with the reason. The defect is then resolved on its own, with Hive's `fix` skill or as a regular change. This is possible only where what remains is still true: leaving out an authorization constraint, for example, must not leave a requirement that reads as if the operation were unrestricted. Where the behavior cannot be separated without misrepresenting the established rules, it is not left out, and the discrepancy has to be resolved before the specification concerned can be consolidated.
  - **Keep it in.** The requirement states the intended behavior. The discrepancy is recorded as outstanding work under `Verification` in `idea.md`, with a line `- Reopened: <date>, <what the software does, what the requirement says, what has to be corrected and checked again>`. The change can then not be closed until the software is corrected and the requirement verified. The correction is made by the development activities, under their normal prerequisites, not here. That the change began as a bootstrap exempts it from none of them.

  Until the user decides, this is an open question in `idea.md`.

## Completing

**The investigation is complete** when every behavior in scope is written as a requirement, recorded as an open question, or excluded. It may end with questions open. `None` is then not written, and Hive's `specify` skill continues the change: it resolves what is open and performs the final review.

**The specification is complete** when nothing is left open and the final review has passed. If the investigation ends with nothing open, review `idea.md` together with all its deltas, against the files and not against the memory of the conversation:

- everything that was established or confirmed in the conversation is in the files;
- no assumption that matters is left that is neither confirmed nor recorded as a question;
- the files contradict neither each other, nor the living specifications, nor a pending change they overlap with;
- `Scope` and `Exclusions` are stated, and every behavior in scope is covered by a requirement or excluded;
- no requirement rests on observed behavior alone where that behavior is suspicious or contradicted by another source;
- no known defect is written down as intended behavior, and every known discrepancy between a requirement and the software is recorded;
- nothing that was excluded leaves a requirement that misrepresents the established rules;
- the evidence under `Verification` covers the requirements, and says what was not verified;
- the deltas validate, and describe behavior, not implementation;
- the pending changes for the same behavior were considered.

Only when the review finds nothing open is `None` written under `Open Questions`.

## Complete

Tell the user, in proportion to the work:

- what was written down and in which specifications, and what Priya would not sign without the user: the behavior that looked accidental, the rule nobody could confirm;
- what the evidence is, what was not verified, what is excluded, and which questions are open;
- what Diego's or Tilda's side changed, where it matters for what they can rely on;
- what comes next, from what actually remains:

| Where the change stands | Next |
| --- | --- |
| Questions are open | Hive's `specify` skill, which resolves them and completes the product definition; or this skill again, where a question needs more investigation |
| A discrepancy with the software is recorded as outstanding work | What the correction actually needs: Hive's `design` skill where a significant technical decision is still to be made, Hive's `plan` skill where the work is more than a trivial step, Hive's `implement` skill for a trivial correction or one that has a valid plan |
| A defect was left out of the change | Hive's `fix` skill, or a regular change, named for each such defect. It is separate from this change and does not hold it up |
| Nothing is open, and the change only writes down verified existing behavior | Hive's `close` skill. A change like this needs no `design.md`, no `tasks.md` and no implementation |

Every finding, such as documentation that contradicts the code, is under `Findings` in `idea.md`; delete the session log if there is one. An independent review with Hive's `review` skill is always possible and never required. Name the next step and stop there. When the user says to go on with another activity, continue with it in this session, from its own skill. Without that word, start nothing.

## When the session stops early

`idea.md` and the deltas hold what is established, and `Open Questions` what is undecided. Keep a session log, `hive-bootstrap.log.md` in the change folder, only when a later session needs working context that belongs in no artifact, such as which parts of the code were already read and what they showed that is not yet sorted. [session-log.md](../../docs/session-log.md) says how it is written.

## Not part of this activity

- Changing the software, its tests or its behavior, including the correction of a defect that was found.
- Deciding new behavior, or improving behavior while writing it down. That is Hive's `specify` skill.
- Writing into `specs/`. That happens only when Hive's `close` skill consolidates the change.
- Writing engineering guides or architecture documentation. Specifications describe business behavior.
