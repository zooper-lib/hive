# Existing software departs from a proposed requirement

For the moment when this change introduces or changes a requirement, product or technical, and existing software does not meet it. It makes no difference whether that shows while the requirement is written, planned or built.

Three situations are different:

- Work that cannot keep to a requirement already in force follows [requirement-conflict.md](requirement-conflict.md).
- Software that departs from a requirement this change leaves as it is has a defect, which Hive's `fix` skill takes up.
- **The requirement only writes down intent that existed before,** as in a change by Hive's `bootstrap` skill. Nothing is proposed, and the user has [two other choices](#intent-that-existed-before), not the three ways below.

## Tell scope and timing apart

Settle first which of these two is decided. An answer to one is no answer to the other.

- **Scope:** which software the requirement covers, today's or only what comes later.
- **Timing:** whether what departs is corrected in this change. That the requirement covers it leaves this open, because the requirement can also be introduced later, by a migration that corrects it. Only the narrower scope is then ruled out.

**Is the correction in this change authorized?** It is where the user decided it, where established project knowledge settles it, where it necessarily follows from one of these, or where the user delegated this decision and the delegation covers it. Then ask nobody and record it as the first way below. What an activity concluded from the scope alone is no authority, also where `idea.md` or `design.md` already records it as agreed.

> - “Every form saves a draft, the old ones too.” → The old forms are in scope. When they are corrected is open: ask.
> - “Every form saves a draft. Bring the old ones into line with it now.” → Authorized: don't ask.

## Let the user choose

Where the correction is not authorized, tell the user what departs and where, for every place you found. Explain the ways that are open and recommend one. Where the scope is decided, a narrower one would change that decision. Nobody else decides this, also not under a general delegation. Until they have chosen, keep it as a question: in `idea.md` for a product requirement, in `design.md` for a technical one. What depends on it waits.

| Way | What it means | Where it is kept |
| --- | --- | --- |
| **Correct it in this change** | The software is brought into line here, and the result is verified | In the change: under `Scope` in `idea.md` or as a decision in `design.md`, then as tasks, or under `Verification` where the change has none. The affected work stays unfinished until conformance is shown |
| **Introduce the requirement through a separate migration** | This change does not establish it | [As below](#a-separate-migration) |
| **Agree on a narrower scope first** | The requirement holds for less for now | In the requirement itself, which states the boundary. Within it everything still has to conform and be verified |

Establishing the full scope and leaving a known departure for later is not one of them: such a change cannot be closed.

Only `specify` changes a product delta and only `design` a technical one. Elsewhere, record the choice with the question and recommend that skill where a delta has to change.

## A separate migration

1. **Leave the requirement out of this change's deltas.** Take it out where it is written already.
2. **Settle where the migration lives.**
   - This change relies on it: it has to be a change, `changes/<migration>/`, and this change declares the dependency on it. An idea cannot be depended on.
   - It is independent: the user chooses between an idea for later, `ideas/<migration>/`, and a separate change now.
3. **Preserve in its `idea.md`** what is settled: the decisions already made, the scope they are meant to have, established reasons, and every known departure with its place. Nothing of this is decided again later.
4. **This change may follow the intended architecture** wherever the requirements in force allow it. That is a decision for this change and binds nobody else. The requirement binds only once the migration is consolidated.

## Intent that existed before

`What and why` in `idea.md` says that the change documents existing behavior without changing it, and the requirement states what was meant all along. Software that departs from it has a defect. This holds whichever activity finds the departure, also where a verification that `bootstrap` left outstanding was moved to a task. A requirement that the same change newly proposes follows the rest of this document.

**The three ways do not apply here, also where a skill names them in short.** The intent is in force already, so there is nothing to introduce by a migration, and a defect is no reason to agree on a narrower intent.

Correct nothing unasked. That only verification was outstanding authorizes no correction, and neither does one that was agreed for another departure. Tell the user what departs and where, and let them choose:

| Choice | What it means | Where it is kept |
| --- | --- | --- |
| **Leave the behavior out of this change** | Open only if the requirements that remain are still true. What is meant does not change. The defect is corrected separately, through `fix` or a change of its own | Under `Exclusions` in `idea.md`, with the reason. `specify` adjusts the delta |
| **Keep the requirement as it is meant** | The correction becomes outstanding work of this change, which cannot be closed until it is made and verified | A `Reopened:` line with what the software does, what the requirement says and what has to be corrected and checked again: at the task, or under `Verification` in `idea.md` where the change has no tasks |

If leaving it out would make what remains untrue, say so: only the second is open. Until the user has chosen, keep the question in `idea.md`, and the task stays unticked. Never ask again about a choice they have made.

> “Every print job is charged to a department” was written down, and the check of the print shop became a task. It shows that jobs for the print shop are not charged. → Ask: leave the print shop out, with the reason, and have it corrected separately, or keep the rule for every job and correct it in this change?
