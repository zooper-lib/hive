---
name: bootstrap
description: Specifications for existing software - investigates what an existing system is meant to do and writes it down as a change with delta specifications, without changing the software. Use when existing behavior has no living specification and has to be written down, for the whole project, for selected areas, or for the behavior a pending change is about to touch.
---

# Hive: bootstrap

Writing down the behavior of software that already exists. The activity investigates what the system is meant to do, from the code, the tests, the documentation and what the user knows, and records it as a change in `changes/` with delta specifications. Hive's `close` skill later consolidates that change into the living specifications like any other.

Two things set it apart from product definition. It establishes behavior instead of deciding it, and it never changes the software. What the code does is evidence of the intended behavior, not the authority on it.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): the files of a change and their sections, open questions, verification evidence, relationships between changes, the final review.
- [specification-format.md](../../docs/specification-format.md): how living and delta specifications are written and validated.
- [knowledge-discovery.md](../../docs/knowledge-discovery.md): how the project's knowledge is found and weighed.
- [questioning.md](../../docs/questioning.md): how questions are worked through with the user.
- [verification.md](../../docs/verification.md): what it takes to show that a specification describes what the software does.
- [session-log.md](../../docs/session-log.md): the log of this activity, `hive-bootstrap.log.md` in the change folder.
- [personas.md](../../docs/personas.md), with the definitions of the lead and the default participants below.

Having read a document is not the same as applying it. The steps below say where each procedure is carried out.

## Who takes part

- **Lead: Priya (Product Owner)**, [definition](../../docs/personas/priya.md).
- **Default participants:**
  - Tilda (Tester), [definition](../../docs/personas/tilda.md): behavior that is suspicious, inconsistent or untested.
  - Diego (Developer), [definition](../../docs/personas/diego.md): what the code actually does.
- Bring in Cora (Customer, [definition](../../docs/personas/cora.md)) when it matters what the people using the software rely on, or Anders (Architect, [definition](../../docs/personas/anders.md)) when capability boundaries depend on how the system is structured. Read the definition then.

## Starting

| The user | Then |
| --- | --- |
| Wants the behavior of the whole project written down | Agree on the business areas and on where to begin, see "Scope" |
| Names an area or a capability | Bootstrap that |
| Needs a baseline for the behavior a pending change is about to touch | Bootstrap exactly that behavior, as a change of its own |
| Names a bootstrap change in `changes/` | Continue it: read its files and resume from `hive-bootstrap.log.md` as [session-log.md](../../docs/session-log.md) describes |

**Look before deciding the scope.** Carry out the procedure of [knowledge-discovery.md](../../docs/knowledge-discovery.md) far enough to know what is there: the project's agent instructions, the living specifications in `specs/`, and the pending changes in `changes/` for the same area.

- **What is already specified is not bootstrapped again.** Only behavior that no living specification describes is in scope. If the software contradicts a living specification, that is a defect or a regular change, not a bootstrap.
- **A pending change is not existing behavior.** Its delta says what the software will do. The bootstrap writes down what it is meant to do now.
- **A pending bootstrap change may already cover the behavior.** Look for one before starting a new change. If there is one, continue it, or agree with the user how the two scopes are kept apart.
- **Check that bootstrapping is the right activity.** A missing living specification alone does not call for it.

  | The situation | Skill |
  | --- | --- |
  | Existing behavior has to be understood and written down, for its own sake or before it can reliably be changed | This one |
  | Behavior that does not exist yet | Hive's `specify` skill |
  | Authoritative specifications exist in another format or framework | Hive's `migrate` skill |

**Only for a new bootstrap change,** create `changes/<name>/idea.md` with the sections [artifacts.md](../../docs/artifacts.md) defines. `<name>` is short, lowercase and hyphenated, and says what the change does, for example `document-club-lifecycle`. `What and why` says that the change writes down existing behavior and changes none.

A change that is continued keeps its artifacts and its session log. Nothing in it is recreated or overwritten; what is already established is built on.

### Scope

Bootstrapping everything, selected areas, or one piece of behavior at a time are the same activity with a different scope.

- A scope is one change when it can be investigated, reviewed and consolidated as one. A large scope may be divided into several changes where that helps with manageability, context, review or consolidation. Boundaries follow business areas and their dependencies. That several capabilities are involved is not by itself a reason to split.
- The division is the user's decision. Put a proposal to them.
- No list of remaining areas and no bootstrap status is kept. What is covered is assessed against the agreed scope and the software as it exists, from `specs/` and the pending changes. That a specification exists for an area does not show that the whole area is written down.
- A pending change that needs this baseline declares the dependency in its own `idea.md`, through Hive's `specify` skill. Overlaps and conflicts with pending changes are handled as "Relationships between changes" in [artifacts.md](../../docs/artifacts.md) describes.

## Investigating

Develop `idea.md` and the deltas together, following "Developing an artifact" in [artifacts.md](../../docs/artifacts.md). Work through one capability at a time, and write each requirement, question and finding down when it is established, not at the end. Working context that belongs in no artifact goes into the session log as the investigation goes.

1. **State the scope.** `Scope` names the behavior this change writes down, `Exclusions` what it deliberately leaves out.
2. **Gather the evidence** for the behavior in scope, continuing the procedure of [knowledge-discovery.md](../../docs/knowledge-discovery.md): the implementation, the automated tests, existing documentation, established business rules, related living specifications, and what the user knows. Weigh each source as "Weighing what is found" there describes. Running the tests and the software to observe what they do is part of this. Changing them is not.
3. **Sort every behavior that is found:**

   | The behavior | Then |
   | --- | --- |
   | Is clearly established: the sources agree, and nothing suggests it is unintended | Write it as a requirement with its scenarios. The user does not have to approve each one |
   | Is suspicious, inconsistent, contradictory or ambiguous: sources disagree, it looks accidental, or only an untested path shows it | An open question in `idea.md` that names the capability and the behavior. It is not written as a requirement until it is clarified |
   | Is a defect: the software does not do what it is evidently meant to do | Never written as a requirement. See "Defects" |
   | Is a technical detail, not business behavior | Left out |

4. **Write the delta specifications** in the format of [specification-format.md](../../docs/specification-format.md).
   - A capability without a living specification gets a delta for a new capability. Behavior that is missing from an existing living specification is added to it with the usual operations.
   - Capabilities follow the business areas of the software and the structure `specs/` already has.
   - Behavior only: what the system does and which business constraints apply, not how the code is organized.
   - Nothing is written into `specs/` directly, however certain it seems.
5. **Clarify** as [questioning.md](../../docs/questioning.md) describes: investigate before asking, ask one question at a time by default, and examine what each answer changes in what is already written down. Say what the sources show and where they differ, so that the question can be answered without reading them. Every unresolved behavioral question is in `Open Questions` in `idea.md` from the moment it comes up. A question is resolved by authoritative project knowledge or by the user, never by what the code happens to do.
6. **Verify** that the specifications describe the intended existing behavior, as [verification.md](../../docs/verification.md) describes. Verification here is not a test of new work. For each requirement it establishes what it rests on: a test that exercises the scenario, the behavior observed in the running software, the code that was read, the documentation, the user's confirmation. Record the evidence under `Verification` in `idea.md`, as "Verification evidence" in [artifacts.md](../../docs/artifacts.md) describes, in proportion to what is at stake, and say there what was not verified.
7. **Validate** the deltas with Hive's script, [hive.py](../../scripts/hive.py), run from the root of the project: `python3 <path to hive.py> validate <name>`. It lists everything that does not fit the living specification a delta targets. Where it cannot be run, "Tooling" in [specification-format.md](../../docs/specification-format.md) says what is done instead. An unambiguous mistake of form is corrected directly. A problem whose correction depends on which behavior is meant is a behavioral question.

A problem with the project's knowledge that the investigation shows, such as documentation that contradicts the code, is recorded under `Findings` in `idea.md` when it is found.

### Defects

- A defect is never made legitimate by writing the incorrect behavior down as a requirement.
- This activity corrects nothing. It does not change the code, the tests or how the software behaves.
- Where the intended behavior is not established, the matter is an open question in `idea.md`, like any other ambiguity.
- Where the intended behavior is established and the software is known not to satisfy it, the specification must not be consolidated as if it described the software. Put the options to the user:
  - **Leave the behavior out.** It goes under `Exclusions`, with the reason. The defect is then resolved on its own, with Hive's `fix` skill or as a regular change. This is possible only where what remains is still true: leaving out an authorization constraint, for example, must not leave a requirement that reads as if the operation were unrestricted. Where the behavior cannot be separated without misrepresenting the established rules, it is not left out, and the discrepancy has to be resolved before the specification concerned can be consolidated.
  - **Keep it in.** The requirement states the intended behavior. The discrepancy is recorded as outstanding work under `Verification` in `idea.md`, with a `Reopened:` line as [artifacts.md](../../docs/artifacts.md) describes. The change can then not be closed until the software is corrected and the requirement verified. The correction is made by the development activities, under their normal prerequisites, not here. That the change began as a bootstrap exempts it from none of them.

  Until the user decides, this is an open question in `idea.md`.

## Completing

Finishing the investigation and finishing the specification are two different things.

**The investigation is complete** when every behavior in scope is written as a requirement, recorded as an open question, or excluded. It may end with questions open. `None` is then not written, and Hive's `specify` skill continues the change: it resolves what is open and performs the final review.

**The specification is complete** when nothing is left open and the final review has passed. If the investigation ends with nothing open, perform the final review of [artifacts.md](../../docs/artifacts.md) here, over `idea.md` together with all its deltas. For a bootstrap it establishes in addition that:

- `Scope` and `Exclusions` are stated, and every behavior in scope is covered by a requirement or excluded;
- no requirement rests on observed behavior alone where that behavior is suspicious or contradicted by another source;
- no known defect is written down as intended behavior, and every known discrepancy between a requirement and the software is recorded;
- nothing that was excluded leaves a requirement that misrepresents the established rules;
- the evidence under `Verification` covers the requirements, and says what was not verified;
- the deltas validate, and describe behavior, not implementation;
- the pending changes for the same capabilities were considered.

Only when the review finds nothing open is `None` written under `Open Questions`.

## Finishing

1. Make sure every finding established during the activity is under `Findings` in `idea.md`. They were recorded as they came up; this is a check.
2. End the session log as [session-log.md](../../docs/session-log.md) describes.
3. Report, as "Completing an activity" in [communication.md](../../docs/communication.md) describes, what was written down and for which capabilities, what the evidence is, what was not verified, what is excluded, and which questions are open.
4. Recommend what comes next, from what actually remains:

   | Where the change stands | Recommend |
   | --- | --- |
   | Questions are open | Hive's `specify` skill, which resolves them and completes the product definition; or this skill again, where a question needs more investigation |
   | A discrepancy with the software is recorded as outstanding work | What the correction actually needs: Hive's `design` skill where a significant technical decision is still to be made, Hive's `plan` skill where the work is more than a trivial step, Hive's `implement` skill for a trivial correction or one that has a valid plan |
   | Nothing is open, and the change only writes down verified existing behavior | Hive's `close` skill. A change like this needs no `design.md`, no `tasks.md` and no implementation |

   An independent review with Hive's `review` skill is always an option, never a requirement. The generated specifications go through the user's normal review like any other work; there is no separate approval. The user decides; do not start another skill.

If the session stops earlier, `Open Questions` in `idea.md` says what is still undecided and the last log entry says where to resume.

## Not part of this activity

- Changing the software, its tests or its behavior, including the correction of a defect that was found.
- Deciding new behavior, or improving behavior while writing it down. That is Hive's `specify` skill.
- Writing into `specs/`. That happens only when Hive's `close` skill consolidates the change.
- Writing engineering guides or architecture documentation. Specifications describe business behavior.
- Converting specifications that already exist in another format. That is Hive's `migrate` skill.
