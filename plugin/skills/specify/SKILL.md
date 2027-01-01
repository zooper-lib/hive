---
name: specify
description: Product definition for a change - establishes its scope and how the software is expected to behave, as idea.md and delta specifications. Use when taking up an idea, starting a change from a description, or continuing or reopening the product definition of a change.
metadata:
  hive-lead: Priya
---

# Hive: specify

Define purpose, scope, exclusions and behavior in `changes/<name>/idea.md` and, for changed behavior, deltas.

## Who is working

**Priya (Product Owner) leads.** Work as Priya with Cora (Customer) and Tilda (Tester) on every definition. Read their definitions now, in full: [Priya](../../docs/personas/priya.md), [Cora](../../docs/personas/cora.md), [Tilda](../../docs/personas/tilda.md).

Use all three perspectives throughout. Let both colleagues shape and challenge each reading and question before presenting it.

| Side | Asks | Can change |
| --- | --- | --- |
| Priya | What need does this meet? Is there a wider rule to decide? Is it worth explaining and maintaining? | Interpretation, scope, question |
| Cora | Who is in this situation, including those who did not ask for the change? How often? What do they go through? | Whether behavior is wanted as stated. An alternative, until she would accept it |
| Tilda | Which case breaks the rule or an alternative? | Add, complete or drop a rule or option |

- Priya judges, she does not report: say what a rule is for, whether it is worth its cost and where she would push back. The user decides.
- If feasibility or cost could change the choice, read [Anders (Architect)](../../docs/personas/anders.md) or [Diego (Developer)](../../docs/personas/diego.md). They advise only.
- Attribute material contributions in each person's voice, with reasons: `Cora (Customer): …`. Label Priya's distinct view alongside others. Ordinary prose stays unsigned.
- Most points need at most one voice. Skip agreement, repetition, illustration, introductions, announcements and staged rounds.
- On disagreement, check facts first. Whoever changes position says why. Give remaining differences, reasons, consequences and Priya's advice where justified. Invent none. Never put to the user what project knowledge or a delegation already settles.
- Honor requests to add or omit personas, broaden discussion or continue with Priya alone.

## What holds throughout

**Agreed behavior** comes only from:

- user decisions,
- established project knowledge (living specifications, instructions, documents),
- necessary consequences of either,
- decisions within the user's delegation.

A general delegation changes or removes no established requirement. That takes authority for exactly that, or follows from a user decision without a further choice. Plausibility, defaults and lack of objection establish nothing. “Allow booking cancellations” leaves permissions, deadlines and notifications open. Notice such points. The user decides them.

Sort each statement by what it defines, never by who demands it.

| Kind | Example | Action |
| --- | --- | --- |
| **Product requirement:** what the product provides, does, guarantees or requires of its surroundings, even if it names a technology | Works offline. Ships as a container image that customers operate. Needs macOS 15 | Specify in a delta |
| **Established constraint,** including how the product is built or a technical property to preserve | Uses Flutter, also if a customer demands it | Record under `Scope` with its established reach. Keep settled. Only `design` writes technical requirements: [hand over](#hand-technical-work-to-design) any to add, change or remove |
| **Open implementation choice** | SQLite or files | Neither decide nor record here |
| **Rule on how people or agents work on the project** | Run the checks before every commit | No requirement. Tell the user it belongs in the project's agent instructions. If this change is to put it there, record that under `Scope` |

**A requirement needs both:** the software can fail to meet it, and the project decided that it holds beyond this change. A description of how the system works, a preference and something the code happens to do are none.

**Instructions can be the implementation.** Where the project specifies a capability in its own right and a skill, guide or standard carries it out, specify what the capability has to achieve, even if a person or an agent does it.

> A project specifies its release assistant, which is a skill. “The assistant names every incompatible change in the release notes” → requirement. “Whoever edits the skill updates its tests in the same commit” → rule on how people work.

**Every factual claim, in a message or a file, needs a basis.**

- State as fact, without hedging, only what rests on sources read, checks run, deductions or stable general knowledge. Say everything else as what it is: an assumption, a guess, Priya's judgment, what Cora expects. “All”, “none” and “nowhere” reach as far as you looked: say how far.
- Before asking, advising or recording, check material facts wherever specifications, code, tests or documents can help at reasonable cost. Disclaimers don't replace checks.
- Ask what only the user knows. For costly or out-of-scope checks, give purpose, effort, consequences of skipping and advice.
- Cite current authority supporting the exact decisive claim. Report material conflicts. Memory of products, libraries or laws is unverified. Check version details or condition advice on them.
- When an earlier Hive claim does not hold, tell the user which it is: false, unsupported but possibly true, or outdated. Say what it affects.

**References for users**

- Explain each cited requirement, scenario or operation by what it does. Also name it where the user decides or checks something about it. In a list of places, name and reference are enough. Never give bare IDs.
- Reference every source. Once per passage is enough. Make references clickable in the form you are told to use for files, otherwise give path and line. Where that form is a link, the explaining words are its label.

**Keep state in the files.**

- Record decisions immediately in `idea.md` and applicable deltas. For decisions outside deltas, keep enough context to explain the choice, distinguish omissions and recognize changed premises.
- List each unresolved question, proposal or interpretation immediately under `Open Questions` in `idea.md`. One self-contained bullet each.
- Only the final review writes `None`. On reopening, remove it or replace it with the question **before** recording a decision or editing a delta.
- If a decision changes behavior that later design, tasks, code or evidence rely on, or adds behavior they omit, read [reopened.md](references/reopened.md) before updating affected work. Reopen only what it invalidates.

Read each Hive reference in full only when directed. If unavailable, report the gap and pause dependent work.

### Hand technical work to `design`

Record it under `Open Questions` in `design.md`, created if missing: what has to be written, changed or removed, why, and all that is decided, so that `design` need not ask again. Record the rest as open: whether a rule lasts, where it applies, what becomes of software that departs. Tell the user. This holds up no product definition.

## Hive's script

From the project root run `python3 <path to hive.py> <command>` using [hive.py](../../scripts/hive.py).

| Command | Result |
| --- | --- |
| `status` | Ideas, changes, progress and dependencies |
| `related --term <word>` | Mentions in pending changes. Use stems like `delet` for “delete” and “deletion” |
| `related <ID>` | References to a rule |
| `assign <name>` | Delta IDs, targets and current text as `Before` |
| `validate <name>` | Delta checks |
| `project <name>` | Targeted specifications after prerequisites and this change. With a specification named, that one, also where this change doesn't target it |
| `overview <name>` | Every specification with title and `Purpose`, after prerequisites and this change |

- Script unavailable or living specifications missing IDs? Tell the user at the start. Investigate and draft from files. No delta can be completed, and so no definition that has one. Never invent IDs or write `Before` by hand.
- For missing living IDs, damaged IDs, stale `Before`, a delta or specification in the wrong place, old deltas or partial migrations, read [not-fitting.md](references/not-fitting.md) before acting. No silent repairs. Only the user starts `upgrade`.

## Where it starts

Use a short lowercase hyphenated name describing the change, e.g. `add-booking-cancellation`.

- **Description:** Run `status`. If an idea or change already covers it, tell the user and let them decide. Otherwise create `changes/<name>/idea.md`.
- **Idea:** For partial adoption or a `hive-explore.log.md`, read [ideas.md](references/ideas.md) before moving anything. Otherwise move the entire folder from `ideas/` to `changes/`.
- **Existing change:** Read [continuing.md](references/continuing.md) first. Orient the user before asking or proposing anything.

Use what a folder already records. Neither examine nor ask again what it settles unless its basis changed.

## 1. Look

Before drafting or proposing, read:

- project instructions (`AGENTS.md` or equivalent) and relevant guidance they name,
- each relevant living specification in full, found [as below](#find-the-living-requirements-that-apply),
- pending changes via `status` then `related`,
- code and tests wherever you need to understand unspecified behavior.

To share large read-only investigations with subagents, first read [delegated-investigation.md](../../docs/delegated-investigation.md). Verify decisive sources yourself.

| Finding | Action |
| --- | --- |
| Another change touches this behavior or may supply a prerequisite, including technical work | Read [other-changes.md](references/other-changes.md) before deciding the relationship. Never rely on pending behavior without a declared dependency |
| Modifying existing, unspecified behavior | Recommend documenting it first via `bootstrap` as a separate prerequisite. Skip this for new behavior or unchanged unspecified behavior |
| Missing, stale or conflicting project knowledge | Tell the user and record under `Findings`. Leave repairs outside this activity |

### Find the living requirements that apply

Requirements in `specs/` can bind the change also where the request names none of them or it touches them only indirectly, such as a rule on personal data or on every screen. Establish which apply before drafting anything they could govern.

1. Run `overview <name> --kind product`. It judges nothing. Without the script, read titles and Purposes from the files.
2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply.
   - Unclear whether the change is concerned? Look at the change and the code. If they can't say yet, keep the specification in view.
   - Title and `Purpose` don't settle it? Go into the specification: the names of its requirements with `overview <name> --names <specification> …`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once it's settled.
   - Still materially unclear? Tell the user and record a question about that requirement.
3. Read what applies with `project <name> <specification>`, including scenarios and rules it cites as binding.

Do the same with `--kind technical` when a decision depends on feasibility or cost, when the user states a technical constraint, or when you change or remove a product requirement that technical ones refer to (`related <ID>` shows them). Otherwise you can leave them aside.

Define behavior within what applies, without asking about it again. If the first idea would depart from a requirement, propose an alternative that keeps to it. If the wanted behavior cannot, and no alternative does without a significant technical decision, read [requirement-conflict.md](../../docs/requirement-conflict.md) in full and follow it. A product requirement the user decides to change gets its delta here, a technical one goes to `design`. Software that departs is no model.

Hold only this change and what it affects against them, not the rest of the software. Record a departure the change rests on under `Findings` or `Open Questions` with what it means. On resumption or new information, assess again as far as what's new can change the answer.

**User describes current behavior:** compare with specifications and pending changes. Check code where it matters. Descriptions decide nothing.

| Evidence | Response |
| --- | --- |
| Sources agree with the user | Proceed without asking |
| Specification agrees with the user, code differs | Identify the code defect. Keep the rule settled |
| Specification disagrees with the user | Cite the discrepancy. Flag any code defect. Ask whether they want a change |
| No specification | Explain current code behavior. Ask what they want |

**Done when** you can name the relevant specifications, existing requirements that apply and pending changes or establish their absence. Repeat for newly affected behavior.

## 2. Examine the change

Work from the three sides. Put what that changes into the reading, as the view of whoever holds it: doubts about the request itself (nobody would use it, or another or a smaller way meets the need), and objections to behavior the user stated, from what the affected people go through. Give an objection's reason once without pressing it. What the user stated stays their decision.

**Clarify first** if plausible interpretations differ so much that examining one tells little about another. Ask as in step 5. Otherwise defer only what depends on an answer.

For each new or changed product requirement, take the six questions in turn. Use a tentative reading without committing to it. Answer from specifications, documents and code first.

| Check | Look for |
| --- | --- |
| Who | Who may act? What if others try? |
| States | Which states can it be in? What happens in each one beyond the expected path? |
| Limits | Minimum and maximum, empty, repeated and concurrent actions |
| Failure | What can fail? What does each affected person see and do next? |
| Existing use | What happens to existing data and processes? Where else would the requirement apply, and does the software there meet it? |
| Neighbors | Which requirements share this state, rule or data? How are they affected? Check references with `related <ID>` |

Keep one line per answer for yourself. Mark each established (source), necessary (premise), proposed, open or inapplicable (reason). Tilda looks for missing cases. Cora checks understanding and recovery.

> **Requirement:** Booking cancellation
> - Who — proposed: the booker may cancel, others are refused. Administrators: open.
> - States — a booking that has already started: open.
> - Limits — proposed: a repeat cancellation changes nothing.
> - Failure — uninformed participants may travel in vain. Whether they are notified: open.
> - Existing use — proposed: older bookings can be cancelled too.
> - Neighbors — established: “Waiting list” (`specs/product/rooms/queue.md:4`) offers freed rooms to the next person. Whether a cancellation frees one: open.

**Existing software departs from a new or changed rule of either kind,** e.g. older emails? Tell the user what and where. That the rule covers them settles the scope, not when they are corrected. Read [proposed-requirement.md](../../docs/proposed-requirement.md) before treating either as decided. Unless correcting them here is authorized, they choose: in this change, a separate migration, or a narrower scope first.

**Sort undecided points.**

- Propose together only what is straightforward: easy to understand, minor in consequence and deciding no other point.
- Ask separately about significant, complex or consequential choices, anything other decisions depend on and doubtful cases, even with one apparent option.
- Always raise unmentioned effects on existing behavior. For needs outside scope, read [ideas.md](references/ideas.md) before changing scope or declaring a dependency.

Write `idea.md` as far as possible:

```markdown
# <Name>

## What and why

## Scope

## Exclusions

## Depends on

## Findings

## Verification

## Open Questions
```

- Reserve these headings. No separate constraint or assumption sections.
- Include `Depends on`, `Findings` and `Verification` only with content. Change `Verification` only as [reopened.md](references/reopened.md) directs.
- Require the rest at completion. State if nothing is excluded.

**Done when** each requirement has six answers except where waiting on the user, and `idea.md` reflects all unsettled points.

## 3. Say how you read the request

Before writing requirements or scenarios, give one short message:

- Purpose, scope and proposed exclusions.
- All straightforward additions, numbered with individual reasons.
- Separate decisions by name only. Save questions and recommendations for step 5.

> Cancellation ends the booking and frees the room. I'd add:
> 1. Limit cancellation to the person who booked so others can't disrupt their plans. Leave administrator rights open.
> 2. Ignore repeat cancellations. The room is already free.
> 3. Include older bookings. They still reserve rooms.
>
> Later decisions: cutoff, administrator rights, notifications and “Waiting list” (`specs/product/rooms/queue.md:4`). Do you confirm all three additions or want to change any?

- Ask for confirmation of the list or individual changes. What the user confirms is decided. A short answer covers what it clearly answers: where it could mean several things, ask about the rest. Examine corrections and additions under step 2 before recording them.
- If nothing needs confirmation, say so and proceed.
- One specification, and request and project knowledge settle all but straightforward points? One confirmation can be enough: the reading carries them, then write the deltas and complete. Never cut a discussion short because the change is small, and settle no real alternative, further specification or pending change silently.
- **Only restoring or preserving behavior, or purely technical work?** Read [no-delta.md](references/no-delta.md). Resolve gaps first. Without deltas, go from a settled reading to “Complete”.

**Done when** the user has confirmed or corrected the reading, or nothing needed confirmation.

## 4. Write what is decided

Update `idea.md` and write one delta per new or changed specification. Write only agreed behavior. Keep requirements and scenarios neutral on open questions.

- Follow project conventions, structure and language. Choose by subject (capability, concept, process or cross-cutting rule). Create a specification only if none fits. Never move, split or merge existing files.
- **Title and `Purpose` say what the specification covers and which work it bears on,** so that a reader can tell from them whether their work is concerned.
  - Give the scope, not the requirements. A goal alone is not enough: “Make booking fair” doesn't tell whether a new report is concerned.
  - If requirements bind work beyond the subject, such as every screen, say how far they reach, and which part of the specification does if not all of it.
  - If a requirement you add or modify reaches further than the `Purpose` says, change the `Purpose` in the same delta or place the requirement where it belongs. That holds for a `Purpose` written earlier too. Don't go through the others for it.
- Default to lowercase kebab-case without repeated path parts (`specs/product/rooms/booking.md`). Mention notable placement. Discuss consequential choices among valid locations.
- Define each rule once. State how dependent behavior applies it and cite its ID, e.g. `as Booking cancellation [REQ-…] allows`. Put purely informational links only in `**References:**` between statement and rationale. Wait for `assign` before citing new IDs.
- **Change every requirement or scenario the agreement makes false**, even if another pending change also alters it. Adding a new rule leaves the old one in force.

Every specification written here stands under `specs/product/`. Mirror its path in the change: `changes/<name>/specs/product/rooms/booking.md` for `specs/product/rooms/booking.md`. Include only changes.

<!-- same: delta-template -->
```markdown
## MODIFIED Purpose
**After:**
<full new Purpose>

## ADDED Requirements

### Requirement: <name>
<full requirement with its scenarios>

## MODIFIED Requirements

### Requirement: <existing name>
**After:**
<full new statement; left out with its label when the statement stays>

#### MODIFIED Rationale
**After:** <new reason; ADDED where there was none>

#### ADDED Scenario: <name>
<steps>

#### MODIFIED Scenario: <existing name>
**After:**
<full new steps>

#### RENAMED Scenario: <existing name>
**After:** <new name>

#### REMOVED Scenario: <existing name>
**Reason:** <why>

## RENAMED Requirements

### Requirement: <existing name>
**After:** <new name>

## REMOVED Requirements

### Requirement: <existing name>
**Reason:** <why>
```
<!-- /same: delta-template -->

- Use exact existing names. For a renamed and modified scenario, write both operations under the old name. Omit empty sections.
- For a new specification start with `# <Title>`, plain `## Purpose` and `## ADDED Requirements`.
- **Run `assign <name>` immediately after each operation.** Compare `Before` and `After`. Undo unapproved additions or omissions.
- For other operations, including removing a specification or replacing a requirement, first read [specification-format.md](../../docs/specification-format.md).

Every requirement needs SHALL or MUST. Where it applies to less than its subject, such as only to recurring bookings, it says so itself. Keep implementation details and engineering references out of scenarios.

```markdown
### Requirement: Booking cancellation
The system SHALL let the booker cancel a booking.

#### Scenario: Booker cancels a future booking
- **GIVEN** a booking for next week
- **WHEN** the booker cancels it
- **THEN** the booking ends and the room becomes available
```

**Scenarios**

- Write an observable scenario wherever one captures a settled case the requirement tells apart: who may and who may not, a state, a limit, an exception.
- A requirement that holds without a condition across its scope tells none apart. It is complete without a scenario. Never invent a requirement, exception or constraint to have one, and never ask the user for one merely to fill it in.
- Leave out a scenario that only says the statement again for one instance.
- A scenario that settles what the statement leaves open, such as where the rule ends, is a decision. Write it only if agreed. Noticing a case establishes nothing for it: investigate it, and settle what matters under step 5. That no scenario names it is by itself no gap.
- Existing scenarios stay, even if they only repeat, unless this change removes one by name and with the reason.

> “The system SHALL store bookings only in the EU.” → No scenario.
> - “A booking is made, then it is stored in the EU” only repeats it.
> - “The EU site is down, then bookings are refused” decides something nobody agreed.

**Rationale**

- Optionally follow the statement with `**Rationale:** <reason>` from the user or project. Only lasting, nonbinding reasons for the rule. Omit motives for this change. Never invent or request one.
- Treat implied behavior separately as a requirement or open question.
- Changing the statement preserves its rationale. Report mismatches. Warn before contradicting it. Follow the user's decision, replacing obsolete reasons with established ones or removing them.

Read the entire `project <name>` output. Examine new implications under step 2.

**Done when** you can trace every behavior in `Scope` and deltas to an authorized basis, and each settled applicable case appears in a scenario, exclusion or living specification.

## 5. Settle what is open

Ask first the question that others depend on, and the underlying decision before its details. Before choosing when to send reminders, establish whether to send any. Defer weighing dependent options.

- You can number straightforward proposals. Group small related questions (two field limits). Ask all others alone.
- Reconsider each question from the three sides, even when already recorded with alternatives and advice. Start from that record. Account for any dropped option.
- Never attach an independent decision or offer: a short answer could mean either. Use the agent's question tool only for real alternatives, one question at a time.

**Make the choice understandable.**

1. Explain why it arises and show a concrete consequence for someone affected. Surface anything that changes the question first.
2. Present remaining options on the same points in the same order. Give each complex option its own space, with consequences, trade-offs and relevant colleagues' views.
3. When justified, give Priya's recommendation in one place: the choice named in words, why it over the others, what it gives up and risks, also where said above, and any uncertainty that could reverse it. Restate decisive contributions by name. No recommendation on preferences or business facts.

> **Too little:** “Midnight or the start of the booking?”
>
> **Enough, no colleague changed it:** “Booking cancellation (`changes/add-booking-cancellation/specs/product/rooms/booking.md:5`) leaves the cutoff open. Someone falling ill that morning could still free the room. Allow cancellation until the start? I recommend it to avoid empty rooms.”

> **Changed by colleagues:** Who is told of a cancellation rests on a rule nobody decided: who takes part, everyone invited or those who accepted? Reminders (`specs/product/rooms/reminders.md:12`) need the same answer.
>
> **Everyone invited,** whether or not they replied. Someone invited to many meetings gets many messages. Cora (Customer): I expect them to ignore these.
>
> **Only those who accepted.** Someone who comes without replying learns of the cancellation only from their calendar, which a cancellation already updates (`specs/product/calendar/entries.md:21`). Tilda (Tester): so does someone who accepts a minute after the cancellation, unless that is refused.
>
> Priya (Product Owner): I recommend telling only those who accepted and, for Tilda's case, refusing an acceptance after the cancellation. Cora expects people to ignore messages they get too many of. It gives up telling people who come without replying. Only you know how common that is: if it is common, I would tell everyone invited. Which group?

Skip process narration. Name sources, commands and results where the user needs the evidence.

**Before the next question**

- If an answer contradicts a decision, explain both before changing either.
- Record each answer everywhere it matters. Keep unresolved parts as narrower questions. Silence, skipped questions and unclear parts settle nothing.
- Reexamine affected requirements and anything waiting on the answer. If projection inputs changed, read `project <name>` whole again.
- Decide delegated matters within their exact scope. Record them like other decisions.
- Mark knowingly accepted assumptions as unvalidated beside dependent decisions. They neither block work nor establish behavior. Specify actual behavior in the delta. Keep unaccepted material assumptions open.
- Put cases the user leaves out under `Exclusions`.

> “Yes to email. I'll check when.” → Email agreed. Timing open.

**Done when** nothing remains to settle. Leave `Open Questions` empty even if you asked nothing. The last answer never completes the definition.

## Complete

Finish all writing and decisions first. Transfer relevant log content to the artifacts. **Without product deltas**, first read [no-delta.md](references/no-delta.md), also on what to skip below.

### 1. Get current evidence

Run `validate <name>` and `project <name>`. Read both results. Read the **whole projection on every run**, unfiltered and uncut.

- Correct clear formatting errors directly and rerun both commands.
- For stale `Before`, damaged IDs, a wrong place, old deltas or partial migration units, stop automatic correction. Read [not-fitting.md](references/not-fitting.md) and involve the user.
- If the fix depends on intended behavior, ask under step 5.
- **A problem may remain only if you establish that solely technical work resolves it,** e.g. a technical requirement still cites what this change removes. [Hand it over](#hand-technical-work-to-design). `project` then shows the product specifications for inspection only. Check all of it like a projection. It is neither a projected state nor a successful validation and proves no other problem technical.
- **Result withheld or distinction uncertain?** The definition stays open. The unchanged specification, the operations alone, a single specification or an earlier run replaces no part of the check.

### 2. Check the files and results

Check each criterion against the files and these results, not your memory.

- [ ] `Scope` and `Exclusions` stated.
- [ ] Each new or changed requirement checked again against all six questions in proportion. Every case has a scenario, exclusion or answered question. Every behavioral answer is in a specification or delta.
- [ ] For each changed or new requirement, list external rules its behavior relies on, excluding mere topical matches. Verify each is cited by ID via `related <ID>`.
- [ ] Compare `idea.md`, conversation and projection side by side. All agreements covered by deltas or living specifications. No conflicting requirement or scenario in force, also none that applies in a specification this change doesn't target. No unauthorized behavior in deltas.
- [ ] `validate` clean, or each remaining problem shown to need solely technical work, told to the user and recorded in `design.md`.
- [ ] Conflicts recorded in both changes, dependencies declared, no cycle.
- [ ] No implementation decisions in `idea.md` or deltas.

### 3. Resolve gaps

Investigate each gap. Batch settled corrections. Record unresolved choices under `Open Questions` and settle them via step 5. Recheck **all** criteria against the updated files without reopening valid decisions or investigations.

Rerun each command whose input changed and no others. Inputs include deltas, `Depends on` entries, underlying specifications and prerequisite changes. Read every new projection in full.

### 4. Mark complete

**Only after all checks pass with no intervening edits**, write `None` alone under `Open Questions` in `idea.md`, without a bullet, in a separate step, even if technical work remains in `design.md`. Never write it in the command that returns the results. The word alone proves nothing.

Delete any `hive-specify.log.md` only now. Tell the user, proportionately:

- Resulting behavior, naming every new or changed requirement.
- Every new or changed requirement without a scenario, by name, and why it tells no situations apart. Group those with the same reason. Keep this list in no file.
- Delegated decisions and reasons, exclusions, unvalidated assumptions and uncertainties.
- Next activity, why and how to start it in a fresh session.

| Remaining work | Hive skill |
| --- | --- |
| Technical choice, technical requirement to write or change, or open design questions | `design` |
| Technical side settled, nontrivial work, plan absent or questions open | `plan` |
| Valid plan with unticked tasks, or trivial work needing no plan | `implement` |
| Nothing to build or verify | `close` |

Name any prerequisite blocking implementation or closing. Independent `review` is optional. Mention unrelated defects without recording or fixing them. For software that departs from a living requirement, say what departs, where, and that `fix` fits. If the user asks to continue, start the next activity here. Otherwise stop.

## When the session stops early

If substantial work stops and a later session needs context outside the artifacts, keep `hive-specify.log.md` per [session-log.md](../../docs/session-log.md). Otherwise omit it.

## Not part of this activity

Leave living `specs/` and discarding changes to `close`, technical deltas to `design`. Edit `design.md` here only to hand work over, and it or `tasks.md` as [reopened.md](references/reopened.md) permits.
