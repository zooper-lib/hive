# Keeping an unrelated defect for later

## What and why

Should Hive offer the user to keep a defect that has nothing to do with the work at hand, so that it can be resolved later? The owner raised this on 2026-12-30, while exploring [technical specifications](../technical-specifications/idea.md), and asked for an idea of its own because it applies beyond them.

Today an activity that comes across such a defect tells the user and records nothing. The owner's point: reporting a defect and leaving it to the user to take it up is not the same as offering to persist it. The owner's example of a form is an idea in `ideas/`. Two limits came with the request: Hive does not create a backlog automatically, and the current change does not grow.

Nothing is decided beyond exploring it separately. D55 stays unchanged for now (owner, 2026-12-30).

## What Hive does today

Read on 2026-12-30.

- **D55** ([decisions](../../docs/design/decisions.md#d55-a-defect-that-has-nothing-to-do-with-the-activity-2026-12-10)): an unrelated defect is reported when the activity completes, with enough to understand it and the activity that fits. It is not corrected, does not widen the scope and is recorded in no artifact. "The report is sufficient; there is no bug list, backlog or issue store". The user may take it up through `fix` or the regular lifecycle. A defect that affects the current change is not incidental, and the rules for findings and open questions apply to it.
- **[implement](../../specs/product/skills/implement.md), "Unrelated defect":** the same, and a defect that stands in the way of a task is recorded in the change as far as it concerns that task.
- **[fix](../../specs/product/skills/fix.md), "Handed over":** a defect that cannot be corrected directly becomes a change with an `idea.md` that states the defect, why it was not corrected, the investigation as far as it got and each open question. This is the one place where Hive writes a defect down as an idea today, and it happens after the user started `fix`.
- **The [framework description](../../Hive-Framework-Description.md)** lists building or requiring a product backlog or issue tracker among what Hive does not do.

## Where it came up

A living requirement that holds across a project, such as a rule on module boundaries, can be violated in many places that a change does not touch. Each activity that meets some of them reports them again, and nothing carries them from one session to the next. The same holds for a product requirement that holds across the product.

## Open Questions

- Should Hive offer to keep an unrelated defect at all, or does the report stay sufficient?
- In which form is it kept? An idea in `ideas/` is the owner's example.
- When is it offered: for every unrelated defect, only on the user's word, or by a condition that is still to be named?
- What does the record have to hold so that a later session understands the defect without the conversation, and what keeps it true when the defect is corrected in the meantime?
- What keeps this from becoming a backlog: Hive's status lists every idea, and many small ones would crowd it.
- Which activity writes the record, when no activity widens its own change?
