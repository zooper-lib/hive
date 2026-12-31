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
4. Put all unresolved behavior under `Open Questions`. Leave `None` to product definition. Write no delta deciding behavior. Create neither `design.md` nor `tasks.md`.
5. Under `Findings` record opportunities to improve project knowledge or checks.
6. Account for every code edit in `idea.md`, including whether it remains. Decide with the user what stays with the change and what to undo. Never silently revert or leave unintended edits.
7. Only after recording everything delete the session log.
8. Ask the user the unresolved question without answering it. Recommend `specify` to complete product definition. Restoring established behavior needs no delta.
