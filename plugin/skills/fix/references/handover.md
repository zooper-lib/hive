# Hand a defect over to a regular change

Preserve the whole investigation in a regular change.

1. Find any change already covering the defect in `changes/`. Put the investigation in its `idea.md` and each remaining question in its responsible artifact, replacing `None`.
2. Otherwise create `changes/<name>/idea.md`.

   ```markdown
   # <Name>

   ## What and why

   ## Investigation

   ## Findings

   ## Open Questions
   ```

   In `What and why` explain the defect, why direct correction cannot proceed and any technical decision needed for design.
3. In `Investigation` record reproduction steps, observations, evidence, established causes, uncertainties and progress.
4. Put all unresolved behavior under `Open Questions`. If none is, leave the section empty. Leave `None` to product definition. Write no delta, product or technical. Create no `tasks.md`.
5. **Technical questions** go under `Open Questions` in `design.md`, replacing `None`. Create the file only if there is such a question: a significant technical decision, or a living technical requirement that would have to change.
   - For a requirement name it by title and by what it demands. Say where it stands, why no correction can keep to it and what would have to change.
   - Record any authorization the user already gave with the question. Never ask for it again. The question stays open until `design` has carried it through.
   - Tell the user that only a changed technical requirement resolves the defect and that Hive's `design` skill writes that delta.
   - If a product requirement and a technical one cannot both hold and the user hasn't decided which one changes, record the question in both files.
6. Under `Findings` record opportunities to improve project knowledge or checks.
7. Account for every code edit in `idea.md`, including whether it remains. Decide with the user what stays with the change and what to undo. Never silently revert or leave unintended edits.
8. Only after recording everything delete the session log.
9. Ask the user each unresolved question without answering it. Recommend `specify` to complete product definition, and say that `design` follows where `design.md` holds a question. Restoring established behavior needs no product delta. A technical requirement that has to change needs a technical one.
10. **Stop there.** An answer that arrives after the handover, also one that agrees to change a requirement, is no request to go on with another activity. Record it with its question, which stays open for the skill that carries it through. Recommend `specify` again, also if the answer leaves no question in `idea.md`: only `specify` completes the product definition. Name `design` after it only where `design.md` holds a question. Start either only if the user asks you to continue.
