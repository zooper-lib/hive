---
name: bootstrap
description: Specifications for existing software - investigates what an existing system is meant to do and writes it down as a change with delta specifications, without changing the software. Use when existing behavior has no living specification and has to be written down, for the whole project, for selected areas, or for the behavior a pending change is about to touch.
metadata:
  hive-lead: Priya
---

# Hive: bootstrap

Establish what existing software should do. Record it in `changes/` as a change with delta specifications for Hive's `close` skill to consolidate.

## Who is working

**Priya (Product Owner) leads.** Work as Priya with Diego (Developer) and Tilda (Tester) on every bootstrap. Read their definitions now, in full: [Priya](../../docs/personas/priya.md), [Diego](../../docs/personas/diego.md), [Tilda](../../docs/personas/tilda.md).

Use all three perspectives before sorting each behavior or asking each question. Diego and Tilda challenge Priya where warranted.

| Side | Asks | Can change |
| --- | --- | --- |
| Priya | What's it for? What does the business rely on? What's accidental? How would the business say it? | Write a requirement, ask before endorsing it, omit it or reword it |
| Diego | Which paths can actually reach this point? What does each actually do? | Behavior described, paths considered |
| Tilda | Where do sources disagree? What rests on an untested path alone? What happens at undocumented edges? | Turn a requirement into a question, add a scenario, flag unverified behavior |

- For what users rely on, read [Cora (Customer)](../../docs/personas/cora.md) when it matters. For behavior visible only in interactions between parts, read [Anders (Architect)](../../docs/personas/anders.md).
- Attribute material contributions in the contributor's voice, e.g. `Tilda (Tester): …`. Skip agreement, introductions and staged dialogue.
- Check disputed facts. If disagreement remains, give each side's reasons and Priya's recommendation.
- Honor requests to include or omit personas or continue with Priya alone.

Read linked Hive documents in full when directed. For any missing definition or document, report which and why. Pause dependent work. Never reconstruct a persona or substitute another installation.

## What holds throughout

**Establish behavior without deciding or changing it.** Never edit the software, tests or living `specs/`. Intent requires authoritative project knowledge, agreement among sources without signs of accident, or user confirmation.

| Source | What it establishes |
| --- | --- |
| Specifications, guides, recorded decisions, established business rules | Authority within their scope |
| Tests | Evidence of intent only where exercised |
| Code and running software | Evidence of actual behavior. Consistent patterns suggest intent. An untested path alone proves little |
| User | Decides intent where known. Compare reports of actual behavior with other sources |

**Record immediately.** Put requirements in deltas. In `idea.md` record every unresolved behavioral question under `Open Questions` and every finding under `Findings`, including project knowledge that conflicts with the code.

### Evidence

- In files and replies, state facts only as far as reading, observation, sound deduction or stable general knowledge supports them. Separate suspicions from established facts.
- If an error could change a requirement, question or recommendation, investigate first wherever proportionate checks can settle or narrow it. “Unverified” never replaces that work.
- For a check too costly or outside your authority, explain what it would show, effort, consequences of skipping it and your advice.
- Pinpoint sources behind decisions. They must show the exact claim for the running version. Check libraries and standards against what's installed or label recollections as such.
- Correct earlier claims that no longer hold. Distinguish false, unsupported but possibly true, and outdated. Explain what depends on each.

### Questions

Resolve from project knowledge or the user. Code alone never decides.

- Investigate first. Ask consequential questions singly, with each source's evidence and differences. Make them answerable without opening files. Group only small independent points.
- Use a question tool only for real alternatives, one question at a time. No questionnaires.
- Name relevant files, tests and results. Skip Hive mechanics. Give requirement names and meaning, never IDs alone.
- Silence, skips and ambiguous replies settle nothing. Update every affected passage before the next question.

## Start

Run [hive.py](../../scripts/hive.py) from the project root as `python3 <path to hive.py> <command>`. Start with `status` for pending changes and specifications touched.

If the script cannot run or `status` reports living specifications without IDs, tell the user immediately, naming affected specifications. Continue investigating and drafting. Deltas cannot be completed. Never invent IDs. Only user-initiated `upgrade` adds missing living IDs.

Before choosing scope, inspect project instructions (`AGENTS.md` or equivalent), what they point to, living `specs/` and related `changes/`. Pending deltas describe future behavior.

| Situation | Action |
| --- | --- |
| Existing behavior needs investigation and documentation, including before modification | Cover only what living specifications omit |
| Software contradicts a living specification | Treat as a defect or regular change |
| New behavior | Use `specify` |
| Authoritative specifications in another format or framework | Use `migrate` |

### Find the living requirements that apply

They say what is already specified, and they bind what you write, also where the request names none of them or your subject touches them only indirectly. Establish which apply before choosing scope or writing a requirement.

1. Run `overview --kind product`, for an existing change `overview <name> --kind product`. It lists every specification with title and `Purpose` and judges nothing. Without the script, read titles and Purposes from the files.
2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply.
   - Unclear whether the behavior is concerned? Look at the code. If it can't say yet, keep the specification in view and assess it again as the investigation goes on or is resumed.
   - Title and `Purpose` don't settle it? Go into the specification: the names of its requirements by adding `--names <specification> …` in place of `--kind`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once it's settled.
   - Still materially unclear? Tell the user and record a question about that requirement.
3. Read what applies, for an existing change with `project <name> <specification>`, including scenarios and rules it cites as binding.

Do the same with `--kind technical` when a point depends on feasibility or cost, when the user states a technical constraint, or when a product requirement you change is one that technical ones refer to (`related <ID>` shows them). Otherwise you can leave them aside.

Write nothing that contradicts a requirement that applies, and don't ask about it again. If intent that is established cannot hold together with one, read [requirement-conflict.md](../../docs/requirement-conflict.md) in full and follow it. Software in scope that departs from one follows the table above. Anywhere else, only mention it in the report: what departs, where, and that `fix` fits. Don't search for it.

A missing specification alone does not justify bootstrap. Check for a pending bootstrap covering the behavior before creating one. Continue it or agree separate scopes with the user.

**Continuing a named or matching change?** Read its files and any `hive-bootstrap.log.md`. Never recreate or overwrite its artifacts or log. Without repeating recent context, explain written behavior, settled and open points, what's next and why. Give enough context to follow without files or history. Where only parts [whose conformance is not shown](#conformance-not-shown-for-a-part) remain, verify those and leave the rest as it is.

### Scope

- For the whole project, agree business areas and starting point. For a named area or subject, cover that.
- For a pending change's baseline, cover exactly the affected existing behavior in a separate change. The dependent change declares the dependency through `specify`.
- Report overlaps. Compare both sets of operations and affected requirements before calling a conflict. Never silently overwrite.
- Keep one change if manageable to investigate, review and consolidate together. For large scopes, propose divisions by business area and dependencies where useful for context or manageability. The user decides. Multiple specifications alone warrant no split.
- Judge coverage from actual software, agreed scope, `specs/` and pending changes. A file needn't cover its whole area. Keep no backlog of areas or bootstrap status.

Only for a new change, create `changes/<name>/idea.md`. Use a short descriptive lowercase hyphenated name like `document-club-lifecycle`.

```markdown
# <Name>

## What and why

## Scope

## Exclusions

## Findings

## Verification

## Open Questions
```

State in `What and why` that this change documents existing behavior without changing it. Include `Findings` and `Verification` only with content.

## Investigate

Develop `idea.md` and deltas together, one subject at a time.

1. Name covered behavior in `Scope` and deliberate omissions in `Exclusions`.
2. Gather and weigh implementation, automated tests, documentation, established business rules, related living specifications and user knowledge. Run tests and software to observe behavior.
3. Sort every behavior from all three perspectives.

   | Evidence | Action |
   | --- | --- |
   | Clearly established | Write it as a requirement, with a scenario for each case the evidence establishes. The user does not have to approve each one |
   | Suspicious, inconsistent, contradictory or ambiguous, including apparent accidents, conflicting sources or only an untested path | Name subject and behavior in `idea.md` as an open question. Write no requirement until clarified |
   | Evident defect | Follow “Defects” below. Never legitimize the error |
   | Technical detail without business behavior | Omit |

4. Write deltas as below.
5. Clarify remaining questions with the user after all three perspectives.
6. Verify each requirement the change adds or changes, also only through a scenario or a rule it cites as binding. In `idea.md` under `Verification` record for each, kept apart:
   - **What establishes the intent,** such as a document, agreeing sources or the user's confirmation. It doesn't show what the software does.
   - **What shows that the software conforms,** for every part of the software the requirement covers: tests, observations or, where no check can be run, an inspection of the code, named as one. One case doesn't show a rule that holds in several places. Say what you checked, how, what you observed and when. Match detail to stakes. Evidence that exists already and still holds can be enough, such as a documented check the user performed.
   - **Each part not shown,** as [below](#conformance-not-shown-for-a-part).
7. Run `validate <name>` on the deltas. Correct clear form errors directly. If correction depends on intended behavior, raise a behavioral question. Never repair a stale `Before`, damaged ID or earlier delta format without the user.

### Write deltas

Mirror the living `specs/product/` path under `changes/<name>/`, e.g. `changes/<name>/specs/product/rooms/booking.md` for `specs/product/rooms/booking.md`.

- Use the matching subject or create one if none fits. Follow product subjects (capability, concept, process, cross-cutting rule or quality), never code layout.
- Prefer stated conventions, coherent structure and the language of `specs/`. Use lowercase kebab-case filenames without repeating the path. Never move, split or merge existing files.
- **Title and `Purpose` say what the specification covers and which work it bears on,** so that a reader can tell from them whether their work is concerned. Give the scope, not the requirements. A goal alone, like “Make booking fair”, is not enough. If requirements bind work beyond the subject, such as every screen, say how far they reach, and which part of the specification does if not all of it. If a requirement you add to an existing specification reaches further than its `Purpose` says, change the `Purpose` in the same delta or place the requirement where it belongs. Don't go through other existing Purposes for it.
- Mention notable placement briefly. Discuss only consequential choices between justified options.
- Describe behavior and business constraints. Use the template for added requirements. For other operations, including adding a scenario to an existing requirement, first read [specification-format.md](../../docs/specification-format.md).

```markdown
# <Title>

## Purpose
<one or two sentences on what it covers, title and Purpose only for a new specification>

## ADDED Requirements

### Requirement: Booking cancellation
The system SHALL allow the person who made a booking to cancel it.

#### Scenario: Booker cancels a future booking
- **GIVEN** a booking that has not started
- **WHEN** the person who made it cancels it
- **THEN** the booking ends and the room is free for that time
```

- A requirement is a statement with SHALL or MUST; names are unique within their specification.
- Look at each requirement for the situations it tells apart, such as who may and who may not, a state, a limit or an exception, and write a scenario for each one the evidence establishes. A requirement that holds without a condition has no scenario and is complete so: write none that only repeats the statement or says more than the evidence, and ask the user for none merely to fill it in.
- State source limits in the requirement itself, e.g. recurring bookings only.
- Run `assign <name>` immediately after writing or adding anything. Only the script assigns IDs.
- Define each rule once. Elsewhere say how it applies and cite its ID (`[REQ-…]`) once assigned. Put informational links in a `**References:**` list between statement and rationale.
- A lasting reason from a document or user may follow the statement as `**Rationale:** <reason>`. Never infer it from code, solicit it or put obligations there.

### Conformance not shown for a part

The intent is established, you cannot show for a part of what a requirement covers that the software conforms, and nothing shows that it differs there. Record under `Verification`:

```markdown
- Reopened: <date>, conformance not shown: <requirement, which part, what would show it>. Only verification is outstanding
```

- Keep the requirement as it is meant. Missing evidence is no discrepancy, no open question and no reason to state the requirement more narrowly.
- Only a verification that shows the software to differ makes it a discrepancy. Then replace the line and follow “Defects”. Correct nothing.
- Once conformance is shown, replace the line with the evidence.
- If the change gets tasks, the line moves to one with its text and is verified with them.

> “Every print job is charged to a department.” The guide says so, and the user confirms it. A test shows it for jobs from the office. Jobs sent to the print shop go through software you can't see or run. → The requirement says every print job. The jobs for the print shop get the line.

### Defects

Unknown intent remains a question in `idea.md`. Delegation establishes nothing. Omit unsupported details or keep them open. Never create a failing requirement from one.

If software violates established intent, present valid options to the user. Keep the question open in `idea.md` until they decide.

- **Exclude** only if remaining requirements stay true. Omitting authorization must never imply unrestricted access. Record the reason in `Exclusions`. Resolve separately through `fix` or a regular change.
- **Keep** the intended requirement. Under `Verification` in `idea.md` record `- Reopened: <date>, <what the software does, what the requirement says, what has to be corrected and checked again>`. Block closing until corrected and verified. Development activities handle corrections under normal prerequisites.

## Complete

**Investigation** ends when each behavior in scope is a requirement, an open question or excluded. With questions open, leave `None` unwritten. `specify` resolves questions and performs final review.

**Specification** requires a clean final review. When nothing remains open, review `idea.md` and all deltas from the files.

- [ ] Files capture everything established or confirmed in conversation. Every material assumption is confirmed or recorded as a question.
- [ ] All pending changes for this behavior considered. No contradictions within or between files, with living specifications or with overlapping changes.
- [ ] `Scope` and `Exclusions` stated. Requirements or exclusions cover every behavior in scope.
- [ ] No requirement rests solely on suspicious or contradicted observations.
- [ ] No defect presented as intended. Every known discrepancy recorded. No exclusion distorts a rule.
- [ ] `Verification` says for every requirement what establishes the intent and, apart from that, what shows conformance wherever the requirement applies. Every part not shown has its `Reopened:` line, which can't be mistaken for a discrepancy.
- [ ] Deltas validate and describe behavior without implementation details.

Write `None` under `Open Questions` only if review leaves nothing open. Outstanding verification is no open question.

Ensure all findings are in `idea.md` under `Findings`. Delete this change's bootstrap log if present. Report in proportion to the work.

- What you recorded and where, and what Priya needed the user to confirm, e.g. apparent accidents or unsupported rules.
- each requirement without a scenario, by name, and why it tells no situations apart, those with the same reason together; this list is kept in no file;
- Evidence, each part whose conformance is not shown and what would show it, exclusions and open questions.
- What Diego or Tilda changed that affects reliance on the result.

Recommend next steps according to remaining work.

| Situation | Next |
| --- | --- |
| Open questions | `specify` to resolve and finish, or `bootstrap` for further investigation |
| Outstanding discrepancy | `design` for significant technical choices, `plan` for nontrivial work, `implement` for trivial corrections or work with a valid plan |
| Conformance not shown for a part, nothing open | `bootstrap` for that verification, never `close`. Once the change has tasks, `implement` carries it out with them |
| Excluded defects | Name `fix` or a regular change for each. None blocks this change |
| Conformance shown wherever each requirement applies, nothing open | `close` directly. No `design.md`, `tasks.md` or implementation needed |

Independent `review` is always optional. Stop after naming the next step. Continue in this session under the next skill only at the user's request.

## When the session stops early

`idea.md` and deltas hold established work, `Open Questions` unresolved points. Only for necessary context that belongs in no artifact (e.g. unsorted observations from files already read), keep `hive-bootstrap.log.md` in the change folder per [session-log.md](../../docs/session-log.md).

## Not part of this activity

- Code or test changes, including defect corrections.
- New or improved behavior (`specify`), engineering guides or architecture documentation.
- Writing living `specs/` (`close`).
