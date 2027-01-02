# Bootstrap technical intent

## What and why

Existing software embodies technical intent that nobody wrote down as binding: the team committed to a database, a module boundary or a way of owning state, and only the code, the configuration or a check shows it. Later work cannot tell such a commitment from something the code happens to do. `bootstrap` establishes this intent from evidence, with the user, and writes it as technical requirements in a change, without changing the software. Change 6 of [Technical specifications](../../ideas/technical-specifications/idea.md#division-into-changes), taken up on 2027-01-02.

## Scope

Changes 1 to 4 of that division are closed. Change 5, `migrate-technical-requirements`, is being implemented while this change is defined. The decisions that steps 5 to 7 share stay in the idea, under [Beside the project's own documents and agent instructions](../../ideas/technical-specifications/idea.md#beside-the-projects-own-documents-and-agent-instructions): `specs/technical/` as the authoritative home of all binding technical requirements, and the table of how `upgrade`, `migrate` and `bootstrap` share the work. Of that table this change takes the row for `bootstrap`: a technical requirement that stands nowhere as a binding statement, and that the code, the configuration, a check or a document nobody works by shows. The reason the table gives: intent has to be established from evidence, and the user confirms.

### What the idea held for this change

Moved here from the idea on 2027-01-02.

- **What establishes technical intent for `bootstrap`,** proposed on 2026-12-30 and not objected to. That the code is so establishes no rule. A check that enforces the property, such as an architecture test, a lint rule or a build setting, is evidence that somebody decided it, as far as the check reaches. A consistent pattern in the code alone is at most a candidate that Anders assesses and puts to the user where it is meaningful. What the user wants from now on and was not intended before is a new decision for a regular change, not something `bootstrap` establishes.
- **Said as a consequence the same day:** `bootstrap` needs the user's confirmation for technical intent more often than for behavior.
- **Where the software does not meet what is established,** the existing rule of `bootstrap` holds: the user excludes it, or the discrepancy blocks closing.
- **The model the owner agreed to on 2026-12-30** has `bootstrap`, led by Priya, establish intent of both kinds, and says that what existing code shows about technical intent is weaker evidence than what it shows about behavior. The model stays in the idea, under [What the distinction does in each activity](../../ideas/technical-specifications/idea.md#what-the-distinction-does-in-each-activity).

### What is established without a further decision

Read on 2027-01-02 in the living specifications.

- **A rule written down in a document the team works by is not bootstrapped.** The owner's table gives it to `migrate`. `bootstrap` tells the user so. This needs change 5, which lets `migrate` transfer technical requirements. - **The kind, the place, the scope, the scenarios and the rationale of a technical requirement** follow [Specifications](../../specs/product/specifications.md) as for any activity that writes specifications: `Two kinds of intent`, `Two collections`, `Scope of a requirement`, `Scenarios of a requirement`, `Rationale of a requirement`.
- **Code, a test or the running software alone establishes no binding technical requirement** (`Evidence is not authority` in [Activities](../../specs/product/skills/activities.md)).
- **Intent that existed before and that `bootstrap` establishes is no proposed obligation** (`Existing software conflicts with a proposed obligation` in Activities, which speaks of intent of either kind): the three ways of a proposed requirement do not apply, and conformance is still shown wherever the requirement applies.
- **The specifications ask for a design record only of a regular change** that holds a technical delta (`Technical delta with the choices settled` in [design](../../specs/product/skills/design.md), `Design required for technical deltas` in [next](../../specs/product/skills/next.md), `Technical work missing from a regular change` in Activities).

### Decided on 2027-01-02

The owner confirmed the reading of the change, and these points with it.

- **This change depends on change 5,** `migrate-technical-requirements`, because it sends a written rule to `migrate`. The idea's table named only changes 1, 2 and 4. The dependency is declared at the requirement `Technical intent is established with the user's confirmation` in the delta for [bootstrap](specs/product/skills/bootstrap.md).
- **Intended scope, evidence of intent and evidence of conformance are kept separate.** The coverage of a check alone neither narrows nor widens the scope a requirement is meant to have. A check that covers three of five modules does not establish that the requirement applies to exactly three. This replaces "as far as the check reaches" in the proposal of 2026-12-30.
- **A consistent pattern alone is a candidate.** Anders assesses whether it is a meaningful candidate for existing technical intent, independently of whether he considers the choice desirable. Only such a candidate is put to the user. The rest is left out without a question.
- **Unknown existing intent is told apart from a new decision.** Intent that stays unresolved may remain an open question or be omitted. The user decides that for a consequential case. Anders still filters insignificant observations without asking. Only establishing a new obligation belongs to a regular change.
- **An enforcing check is evidence of a deliberate decision, not necessarily proof of one.** That the check exists does not alone establish conformance either.
- **Technical intent is part of a bootstrap only where the agreed scope names it.** The user decides whether product intent, technical intent or both are bootstrapped, and needs no prior knowledge of what Hive can do to make that choice. Where the requested scope is ambiguous, these options are made visible while the scope is agreed. Where the request is already clear, nothing is asked. A bootstrap of technical intent alone is possible, independently of a bootstrap of product intent. For a large scope the proposed division lists technical subjects beside business areas, and the user decides it. Whether other activities recommend `bootstrap` on their own is a separate question.
- **An open question about technical intent stays in `idea.md` of the bootstrap change, and `bootstrap` resolves it.** Today `specify` is recommended for the open questions of such a change, and `specify` writes no technical requirement.
- **A change by `bootstrap` that holds technical deltas needs no `design.md`.** `Verification` in `idea.md` says what establishes the intent and what shows conformance, and the change goes to closing as today.
- **`migrate` names `bootstrap` for a technical property that is only evidenced,** as it does for behavior.
- **The specification of `bootstrap` gets a title and a `Purpose` that cover intent of both kinds.**
- **Software that departs from established technical intent** gets the two existing choices: the user excludes it, or the requirement states what is meant and the discrepancy blocks closing.
- **Priya keeps the lead.**
- **A departure from plausible existing technical intent and a recommendation of `bootstrap` are two concerns.** Preventing an unnoticed departure matters more than recommending `bootstrap` to preserve the intent permanently. The user can keep the existing approach for the change, depart from it deliberately, or establish the existing intent through `bootstrap`. `bootstrap` is a targeted option and no prerequisite. There are no general reminders, and no search beyond what an activity already examines. No second way of handling decisions is introduced beside the existing one, and the change is not expanded unnecessarily.
- **One scenario in the specification of `design` makes a meaningful departure from plausible existing technical intent a significant decision** (owner, 2027-01-02, after the examination under `Findings`). A departure that is reversible where it is made can still be significant because of the broader technical commitment it may undermine. That a code pattern is consistent is not enough. The existing rules on delegation stay as they are. `bootstrap` is offered as an option and never as a prerequisite. The existing ways of handling a decision are reused, and no redundant one is added.
- **That those ways exist does not establish that `plan`, `implement` and `fix` recognize the classification independently of `design`** (owner, 2027-01-02). Which instructions change for it is left to the technical design of this change. The evaluation addresses recognition outside `design`, including a change that at first needs no design. Both are handed over in [design.md](design.md).
- **The user confirms every technical requirement that `bootstrap` writes** (owner, 2027-01-02). Sources that agree are not enough, unlike for behavior.
  - For each requirement `bootstrap` shows the proposed wording, the scope it takes to be meant, what suggests a decision, and separately what shows conformance.
  - The confirmation establishes that the technical intent already existed, remains binding and has the stated scope. It must not silently introduce a new obligation.
  - It is independent of conformance. The user can confirm intent also where verification is outstanding or discrepancies are known.
  - Related requirements are grouped meaningfully, and the user can correct or exclude single ones. There is no separate approval phase and no artifact for it.
  - An earlier explicit confirmation that covers the intent and the scope is sufficient, and is not asked for again.

### What follows beside the behavior

- The documentation for users that describes `bootstrap` is brought up to date with the change, and the changelog names it.

## Exclusions

- The transfer of technical requirements that are written down and in force is change 5, `migrate-technical-requirements`.
- The conversion of Hive's own repository is step 7 of the idea.

## Findings

Recorded on 2027-01-02, while the change was taken up.

- **`close` and `next` ask for a design record of every technical delta.** `plugin/skills/close/SKILL.md` (the check that the specifications hold what was agreed) sends "a technical delta without the record in `design.md` of what was examined in existing software" to `design`, and `plugin/skills/next/SKILL.md` ("Check technical deltas") does the same. Neither says that this holds for a regular change only, as their specifications do. A change by `bootstrap` that holds technical deltas would be sent to `design` by both.
- **The specification of `bootstrap` leaves technical detail out today.** `Technical detail` in [bootstrap](../../specs/product/skills/bootstrap.md) says that what is how the code is organized and not business behavior is left out. Its title, its `Purpose` and the statements of its requirements speak of behavior only.
- **`migrate` sends only behavior to `bootstrap`.** `Only an authoritative source is migrated` in [migrate](../../specs/product/skills/migrate.md) sends "behavior that is only evidenced" there. Change 5 adds that no requirement is transferred from a technical property that is only evidenced, and does not say where it goes.
- **`next` names `bootstrap` for existing behavior only.** The table of requests in `plugin/skills/next/SKILL.md` has "Document existing behavior before or without changing it". A request to write down existing technical intent is not covered by that wording. The specification of `next` does not name `bootstrap`, so this is a matter of the instruction.
- **The rules for significant technical decisions carry a departure from plausible existing technical intent once it counts as significant, and do not say that it does** (read on 2027-01-02 at the owner's request, in the specifications and instructions of `design`, `plan`, `implement` and `fix`; no run has shown how an agent classifies such a departure).
  - What carries it: a significant decision that nothing settles is made with the user, with the alternatives that are really available (`Significant decision` and `Decision put to the user` in [design](../../specs/product/skills/design.md)). Under a delegation it is recorded and named when the design completes (`Decision under a delegation`). `plan`, `implement` and `fix` decide no significant technical decision that nothing records and send it to `design.md` (`Technical decision nobody made` in [plan](../../specs/product/skills/plan.md), `Technical decision that is missing or does not hold` in [implement](../../specs/product/skills/implement.md), `Expected behavior unclear, or the correction changes specified behavior` in [fix](../../specs/product/skills/fix.md)). A change goes without a design only where no significant decision remains (`Change that needs no design` in design, which `plan` and `implement` refer to), and `plan` takes that to hold where "the project's guides, conventions and existing code settle how it is built".
  - What is missing: significance is judged by what the alternatives cost. A point is an ordinary detail where "the alternatives of a point come to much the same, or it is easily changed" (`Ordinary detail` in design). One screen that owns its state differently from forty others can be read as such a detail. The instructions of `design` and `plan` say that a code pattern alone proves no decision, which keeps the pattern from settling the point and says nothing on whether departing from it is significant.

### What earlier changes left for this one

Moved here from the idea on 2027-01-02.

- **Sentences in `bootstrap` that speak of specifications as behavior only** (found while change 1 was built, 2026-12-31). They were read in context then and stayed, because none of them makes an agent adjust a specification to the software, pass over an unclear scope or move a file. As they read on 2027-01-02 in `plugin/skills/bootstrap/SKILL.md`: the row "Technical detail without business behavior: Omit", "Follow product subjects …, never code layout", "Describe behavior and business constraints", the completion criterion "Deltas validate and describe behavior without implementation details", and "engineering guides or architecture documentation" under what is not part of the activity.
- **A fault of the case `bootstrap` `events-with-defects`** ([results](../../evals/results.md#product-and-technical-specifications-told-apart-2026-12-31-claude-opus-55-8-runs-9-grading-sessions-one-of-them-invalid)). Its assertions 5 and 6 hold only where the simulated user keeps the rule on members in. The brief also has the user say "Leave it out", and an agent that follows that fails both. It happened in the run on the earlier text (`r967b`). Either the brief or the two assertions have to be corrected before the case compares texts again.

## Open Questions

None
