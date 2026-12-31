# Work that cannot keep to a living requirement

For the moment when a living requirement applies to the work, product or technical, the work cannot keep to it, and your activity can take no alternative that keeps to it: there is none, or it needs a significant technical decision that your activity does not make. If you can take such an alternative, take it. That is no conflict and needs nothing from this document.

## Record it and wait

1. **Decide nothing and build nothing against the requirement.** A delegation does not permit it, and neither does stating the departure openly.
2. **Record the conflict** as one self-contained bullet under `Open Questions`, replacing `None`. Name the requirement by title and by what it demands, say where it stands, what in the work cannot keep to it and why, and what waits for the answer.

   | The requirement is | Record it in |
   | --- | --- |
   | A product requirement | `idea.md` of the change |
   | A technical requirement | `design.md` of the change. Create the file if the change has none |

3. **Tell the user** what the conflict is, what waits and which Hive skill takes the question up: `specify` for `idea.md`, `design` for `design.md`.
4. **Hold back only the work that depends on it.** Work that demonstrably does not depend on it may go on.

**Work without a change** follows the rule of its own activity. An exploration records the conflict in the `idea.md` of the idea. The correction of a defect is handed over, as Hive's `fix` skill says.

## When the requirement itself would have to change

**A technical requirement.** If only a change to it would resolve the conflict, tell the user exactly that. The question stays open. Neither change the requirement nor write a delta for it.

**The user has explicitly authorized changing it.** Record that decision with the question and keep it. Never ask them to decide it again. What stays open is carrying it through into the specification:

- For a product requirement, Hive's `specify` skill does that.
- For a technical requirement, it stays open as above, and still no delta is written.

**A product requirement and a technical requirement that cannot both hold.** Neither outranks the other. Explain both to the user, who decides which one is to change. Record the question for that one, in the file the table names. Until they have decided, it is open for both, so record it in both files.
