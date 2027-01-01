# Existing software departs from a proposed requirement

For the moment when this change introduces or changes a requirement, product or technical, and existing software does not meet it. It makes no difference whether that shows while the requirement is written, planned or built.

Two situations are different. Work that cannot keep to a requirement already in force follows [requirement-conflict.md](requirement-conflict.md). Software that departs from a requirement this change leaves as it is has a defect, which Hive's `fix` skill takes up.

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
